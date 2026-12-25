"""Synthetic mail and a synthetic engine for the reply a person asks for.

`Engine` answers the RPC methods of the `person_reply` contract. It chooses the
source and addresses the reply as the contract states, so a test reads the
result a person would get. It still answers `emails.list_by_thread`, because an
older kernel asks for it and the incident cases must run there too.
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import tempfile
from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import patch

from cs import cli, config, gmail_archive, rpc

OWN = 'support@fixture.example'
CUSTOMER = 'customer@example.test'
COLLEAGUE = 'colleague@example.test'
ROOT = '<root@example.test>'
TARGET = '<latest@example.test>'
SOURCE_ID = '8ac7571d-778b-46a2-a55b-a08e703149f7'
OTHER_ID = '8ac7571d-778b-46a2-a55b-a08e703149f9'
HANDLE = 'gmail:' + 'a' * 64 + ':native'

SOURCE = dict(id=SOURCE_ID, from_email=CUSTOMER, from_name='Customer', to_email=OWN, cc_email='',
              date='2026-10-22T08:36:44', subject='Question', body_plain='Please answer.', body_html=None,
              is_auto_reply=False, is_user_sent=False, has_attachments=False, attachment_filenames=[],
              mailbox_id='8ac7571d-778b-46a2-a55b-a08e703149f8', mailbox_address=OWN,
              message_id_header=TARGET, original_message_id=None, pec_markers=None)


def mail(**changes):
    return {**SOURCE, **changes}


def gmail(row, uid='1', **changes):
    """The same synthetic mail as the old kernel's Gmail reader returned it."""
    return {'date': datetime.fromisoformat(row['date']).replace(tzinfo=timezone.utc), 'from_addr': row['from_email'],
            'outbound': False, 'subject': row['subject'], 'message_id': row['message_id_header'], 'references': ROOT,
            'body': row['body_plain'], 'attachments': [], 'body_complete': True, 'provider_uid': uid, **changes}


def result(key, **changes):
    """One contract result: every field present, unknown values null or empty."""
    return {'ok': True, 'state': 'completed', 'mode': 'draft', 'cause': None, 'detail': None,
            'effect_certainty': 'verified', 'request_key': key, 'operation_id': 'operation', 'draft_id': HANDLE,
            'created': True, 'replaced': None, 'current_draft': {'exists': True},
            'source': {'id': SOURCE_ID, 'thread_id': ROOT, 'from_email': CUSTOMER, 'subject': 'Question',
                       'date': '2026-10-22T08:36:44+00:00'},
            'to': [CUSTOMER], 'cc': [], 'bcc': [], 'subject': 'Re: Question', 'newer_messages': [],
            'omitted': {'older': 0, 'certified': 0, 'source_text_cut': False}, 'review': None, 'warnings': [],
            'answerable': [], 'existing_draft': None, 'unsaved_body': None, 'refers_to': None, **changes}


def refusal(key, cause, **changes):
    """A refusal before any effect, as the contract shapes it."""
    return result(key, **{'ok': False, 'state': 'refused', 'cause': cause, 'detail': 'internal_' + cause,
                          'effect_certainty': 'not-dispatched', 'draft_id': None, 'created': None,
                          'current_draft': None, 'source': None, 'to': [], 'subject': None, **changes})


class Engine:
    """Records every call; `answer(params)` may replace the contract result."""

    def __init__(self, rows=(SOURCE,), answer=None, capabilities=None):
        self.rows, self.answer = list(rows), answer
        self.capabilities = {'person_reply': 1, 'mailbox_reply': 1, 'mailbox_drafts': 1} \
            if capabilities is None else capabilities
        self.calls = []

    def methods(self):
        return [method for method, _ in self.calls]

    def composed(self):
        return [params for method, params in self.calls if method == 'drafts.compose_reply']

    def call(self, settings, method, params=None, timeout=None, **_):
        self.calls.append((method, dict(params or {})))
        if method == 'system.capabilities':
            if isinstance(self.capabilities, BaseException):
                raise self.capabilities
            return self.capabilities
        if method == 'emails.list_by_thread':
            return {'emails': self.rows}
        if method != 'drafts.compose_reply':
            raise AssertionError('unexpected engine call ' + method)
        if self.answer is not None:
            value = self.answer(params)
            if isinstance(value, BaseException):
                raise value
            return value
        return self.compose(params)

    def compose(self, params):
        key = params['request_key']
        own = {OWN, *params.get('own_addresses', ())}
        answerable = sorted((row for row in self.rows if row['from_email'] not in own),
                            key=lambda row: (row['date'], row['id']))
        wanted = params.get('source_email_id')
        chosen = next((row for row in answerable if row['id'] == wanted), None) if wanted else \
            answerable[-1] if answerable else None
        if chosen is None:
            return refusal(key, 'source_unknown' if wanted else 'no_answerable_mail')
        later = [row for row in self.rows if row['date'] > chosen['date']]
        outcome = {'state': 'checked', 'effect_certainty': 'not-dispatched', 'draft_id': None, 'created': None,
                   'current_draft': None} if params.get('check') else {}
        return result(key, to=[chosen['from_email']], cc=params.get('cc') or [],
                      source={'id': chosen['id'], 'thread_id': params['thread_key'], 'from_email': chosen['from_email'],
                              'subject': chosen['subject'], 'date': chosen['date'] + '+00:00'},
                      newer_messages=[{'id': row['id'], 'from_email': row['from_email'], 'date': row['date'] + '+00:00',
                                       'own': row['from_email'] in own} for row in later], **outcome)


def settings(**changes):
    return config.Settings(_env_file=(), **(dict(email_address=OWN, engine_owner_uid='fixture-owner', slug='fixture',
                           engine_ws_url='wss://engine.example', cs_triage_mode='draft') | changes))


def run(engine, *arguments, home=None, changes=None, messages=(), env=None, stdin=None, gmail_reader=None,
        command='draft-reply'):
    """Run the real command line; return its exit code, JSON object and spoken text.

    Every path of the clone derives from HOME, so a test never touches a real one.
    """
    if home is None:
        with tempfile.TemporaryDirectory() as home:
            return run(engine, *arguments, home=home, changes=changes, messages=messages, env=env, stdin=stdin,
                       gmail_reader=gmail_reader, command=command)

    def read(chosen, address, **options):
        options['observation']['inventory_complete'] = True
        return list(messages)

    out, err = io.StringIO(), io.StringIO()
    scheduled = {'CS_OPERATOR_HEADLESS': '', 'CS_HEADLESS_SEND': '', 'CS_OPERATOR_HEALTH_CONTEXT': ''}
    with contextlib.ExitStack() as stack:
        stack.enter_context(patch.dict(os.environ, {'HOME': str(home), **scheduled, **(env or {})}))
        stack.enter_context(patch.object(config, 'load', return_value=settings(**(changes or {}))))
        stack.enter_context(patch.object(rpc, 'call_sync', side_effect=engine.call))
        stack.enter_context(patch.object(gmail_archive, 'thread_with', side_effect=gmail_reader or read))
        if stdin is not None:
            stack.enter_context(patch('sys.stdin', SimpleNamespace(buffer=io.BytesIO(stdin), isatty=lambda: False)))
        stack.enter_context(contextlib.redirect_stdout(out))
        stack.enter_context(contextlib.redirect_stderr(err))
        try:
            code = cli.main([command, *arguments])
        except SystemExit as stop:
            code = stop.code
    text = out.getvalue()
    return SimpleNamespace(code=code, value=json.loads(text) if text.strip() else None, spoken=err.getvalue())
