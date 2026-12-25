"""`cs draft-reply` for a person: options, outcomes, causes, next steps, exit codes.

The engine is synthetic and answers in the shape of the `person_reply` contract.
Every cause is produced once and must reach the person as a sentence and a next
step that works, whatever the mail contained.
"""
import contextlib
import hashlib
import html
import io
import json
import os
from pathlib import Path
import shlex
import socket
import tempfile
import unittest
from unittest.mock import patch

from cs import config, interactive_draft, operator_executor_tools as executor, reply_refusals, rpc, state, task_assignment
from person_reply_fixture import (COLLEAGUE, CUSTOMER, HANDLE, OTHER_ID, OWN, ROOT, SOURCE_ID, Engine, mail, refusal,
                                  result, run, settings)

BASE = ('Answer', '--thread-id', ROOT)
NEW_HANDLE = 'gmail:' + 'b' * 64 + ':native'
EXISTING = {'id': HANDLE, 'to': [CUSTOMER], 'cc': [], 'subject': 'Re: Question', 'updated_at': '2026-10-22T10:00:00+00:00'}
ANSWERABLE = [{'id': OTHER_ID, 'from_email': COLLEAGUE, 'date': '2026-10-22T09:36:44+00:00', 'subject': 'Question'}]

# A conversation ID as the engine stores it, in every form that mail has brought.
STORED = {
    'plain': ROOT,
    'escaped': html.escape(ROOT),
    'escaped inside brackets': f'<{html.escape(ROOT)}>',
    'two IDs on two lines': f'{ROOT}\r\n <second@example.test>',
    'encoded word': '=?utf-8?Q?=3Croot=40example.test=3E?=',
    'text after the ID': f'{ROOT},',
    'no brackets': '0a1b2c3d-0000-4000-8000-0123456789ab',
}

# cause -> (extra arguments, engine result changes, text the next step must hold)
REFUSED = {
    'source_unknown': (('--source-id', 'unknown'), {'answerable': ANSWERABLE}, '--source-id ID'),
    'source_changed': ((), {}, 'try again'),
    'source_own_address': (('--source-id', SOURCE_ID), {'answerable': ANSWERABLE}, '--source-id ID'),
    'source_sender_unusable': (('--source-id', SOURCE_ID), {'answerable': ANSWERABLE}, '--source-id ID'),
    'no_answerable_mail': ((), {}, 'write a new mail'),
    'certified_receipt': (('--source-id', SOURCE_ID), {'refers_to': {'id': OTHER_ID, 'answerable': True}},
                          '--source-id ' + OTHER_ID),
    'certified_original_unavailable': (('--source-id', SOURCE_ID), {}, "directly to the customer's address"),
    'named_draft_gone': (('--replace', NEW_HANDLE), {'existing_draft': EXISTING}, '--replace ' + HANDLE),
    'named_draft_answers_another_mail': (('--replace', NEW_HANDLE), {}, 'to create one'),
    'named_draft_has_attachments': (('--replace', HANDLE), {}, 'draft-delete ' + HANDLE + ' --commit'),
    'drafts_unreadable': ((), {}, 'try again'),
    'text_empty': ((), {}, 'text of the reply in the file'),
    'text_too_large': ((), {}, '64 KiB'),
    'request_too_large': ((), {}, '--body-file'),
    'cc_invalid': (('--cc', 'broken'), {}, 'a complete address in place of ADDRESS'),
    'instructions_missing': ((), {}, '--body-file'),
    'instructions_changed': ((), {}, '--body-file'),
    'budget_reached': ((), {}, '--body-file'),
    'provider_error': ((), {}, '--body-file'),
    'generation_cut_off': ((), {}, '--body-file'),
    'generation_unusable': ((), {}, '--body-file'),
    'draft_not_saved': ((), {'unsaved_body': 'The generated text.'}, '--body-file'),
    'request_key_conflict': (('--operation-id', 'used'), {}, 'without --operation-id'),
    'profile_mismatch': ((), {}, 'whoami'),
}


def answering(cause, **changes):
    return Engine(answer=lambda params: refusal(params['request_key'], cause, **changes))


class Outcomes(unittest.TestCase):
    def spoken(self, reply):
        """The two sentences are in the object and, word for word, on the terminal."""
        self.assertEqual(reply.spoken.count(reply.value['message']), 1, reply.spoken)
        self.assertIn('Next: ' + reply.value['next_step'], reply.spoken)
        return reply.value

    def test_every_refusal_names_its_cause_and_a_next_step(self):
        elsewhere = {'draft_exists', 'effect_unconfirmed', 'engine_unreachable', 'engine_too_old'}
        self.assertEqual({*REFUSED, *elsewhere}, set(reply_refusals.CAUSES))
        for cause, (arguments, changes, step) in REFUSED.items():
            with self.subTest(cause=cause):
                engine = answering(cause, **changes)
                reply = run(engine, *BASE, *arguments)
                value = self.spoken(reply)
                self.assertEqual((reply.code, value['cause'], value['state']), (3, cause, 'refused'))
                self.assertEqual(value['message'], 'No draft was created: ' + reply_refusals.CAUSES[cause])
                self.assertIn(step, value['next_step'])
                self.assertEqual(len(engine.composed()), 1)

    def test_every_printed_command_runs(self):
        for cause, (arguments, changes, _) in REFUSED.items():
            value = run(answering(cause, **changes), *BASE, *arguments).value
            if 'cs draft-reply' not in value['next_step']:
                continue
            with self.subTest(cause=cause, step=value['next_step']), tempfile.TemporaryDirectory() as home:
                text = Path(home) / 'text'
                text.write_text('The text of a person.')
                command = value['next_step'][value['next_step'].rindex('cs draft-reply'):]
                words = [{'ID': SOURCE_ID, 'TEXT_FILE': str(text)}.get(word, word) for word in shlex.split(command)]
                known = Engine([mail(), mail(id=OTHER_ID, from_email=COLLEAGUE)])
                again = run(known, *words[2:], home=home)
                self.assertEqual(again.code, 3 if cause == 'source_unknown' and 'unknown' in words else 0, again.spoken)

    def test_answerable_mails_are_listed(self):
        reply = run(answering('source_own_address', answerable=ANSWERABLE), *BASE, '--source-id', SOURCE_ID)
        self.assertIn(f'  {OTHER_ID}  {COLLEAGUE}  2026-10-22T09:36:44+00:00  Question', reply.spoken)

    def test_an_existing_draft_is_named_and_the_replace_command_is_exact(self):
        engine = Engine(answer=lambda params: refusal(params['request_key'], 'draft_exists', state='draft_exists',
                        source=result('K')['source'], existing_draft=EXISTING))
        reply = run(engine, 'Say "yes" & thank', '--thread-id', ROOT, '--cc', COLLEAGUE)
        value = self.spoken(reply)
        self.assertEqual((reply.code, value['ok'], value['draft_id']), (3, False, None))
        self.assertIn(HANDLE + ', to ' + CUSTOMER, value['message'])
        command = shlex.split(value['next_step'].split('all its text: run: ')[1])
        words = command[command.index('draft-reply') + 1:]
        self.assertEqual(words, ['Say "yes" & thank', '--thread-id', ROOT, '--source-id', SOURCE_ID, '--cc', COLLEAGUE,
                                 '--replace', HANDLE])
        replaced = run(Engine(answer=lambda params: result(params['request_key'], draft_id=NEW_HANDLE, created=False,
                       replaced=params['replace_draft_id'])), *words)
        self.assertEqual((replaced.code, replaced.value['message']), (0, 'Draft replaced in Gmail Drafts: ' + NEW_HANDLE))

    def test_a_draft_that_appeared_meanwhile_returns_the_written_text(self):
        engine = Engine(answer=lambda params: refusal(params['request_key'], 'draft_exists', state='draft_exists',
                        existing_draft=EXISTING, unsaved_body='A text that took money to write.'))
        reply = run(engine, *BASE)
        self.assertEqual(reply.code, 3)
        self.assertIn('A text that took money to write.', reply.spoken)
        self.assertIn('--body-file TEXT_FILE --replace ' + HANDLE, reply.value['next_step'])

    def test_an_unknown_effect_exits_5_and_repeats_with_its_key(self):
        cases = {
            'engine result': lambda params: refusal(params['request_key'], 'effect_unconfirmed', state='uncertain',
                                                    effect_certainty='unconfirmed'),
            'timeout': lambda params: TimeoutError(),
            'connection lost': lambda params: ConnectionError('engine connection closed'),
            'engine error': lambda params: rpc.EngineError(-32603, 'Internal error'),
            'foreign receipt': lambda params: result('another key'),
            'no draft in a success': lambda params: result(params['request_key'], draft_id=None),
            'unknown success': lambda params: result(params['request_key'], state='needs_review'),
        }
        for name, answer in cases.items():
            with self.subTest(name):
                reply = run(Engine(answer=answer), *BASE)
                value = self.spoken(reply)
                self.assertEqual((reply.code, value['cause'], value['state']), (5, 'effect_unconfirmed', 'uncertain'))
                self.assertIn('--operation-id ' + value['request_key'], value['next_step'])
                self.assertTrue(value['message'].startswith('It is not certain'))

    def test_a_piped_text_is_returned_when_no_draft_holds_it(self):
        reply = run(answering('cc_invalid'), '--thread-id', ROOT, '--body-file', '-', '--cc', 'broken',
                    stdin='Text from a pipe.\n'.encode())
        self.assertEqual((reply.code, reply.value['unsaved_body']), (3, 'Text from a pipe.\n'))
        self.assertIn('Text from a pipe.', reply.spoken)

    def test_an_unreachable_or_old_engine_is_named_before_any_effect(self):
        cases = {
            'refused connection': (ConnectionRefusedError(111, 'Connect call failed'), 'engine_unreachable'),
            'unknown host': (socket.gaierror(-2, 'Name or service not known'), 'engine_unreachable'),
            'signed out': (config.ConfigError('session expired: run cs login'), 'engine_unreachable'),
            'v0.76.1 engine': ({'mailbox_reply': 1, 'mailbox_drafts': 1}, 'engine_too_old'),
            'another version': ({'mailbox_reply': 1, 'person_reply': 2}, 'engine_too_old'),
        }
        for name, (capabilities, cause) in cases.items():
            with self.subTest(name):
                engine = Engine(capabilities=capabilities)
                reply = run(engine, *BASE)
                self.assertEqual((reply.code, self.spoken(reply)['cause']), (3, cause))
                self.assertEqual(engine.composed(), [])
        # The engine went away between the two calls, before the request left.
        reply = run(Engine(answer=lambda params: ConnectionRefusedError(111, 'Connect call failed')), *BASE)
        self.assertEqual((reply.code, reply.value['cause']), (3, 'engine_unreachable'))
        self.assertIn('Connect call failed', reply.value['message'])

    def test_a_cause_the_kernel_does_not_know_is_printed_as_it_is(self):
        reply = run(answering('a_cause_of_tomorrow', detail='its_internal_name'), *BASE)
        self.assertEqual(reply.code, 3)
        self.assertEqual(self.spoken(reply)['message'], 'No draft was created: a_cause_of_tomorrow (its_internal_name)')
        rejected = run(Engine(answer=lambda params: rpc.EngineError(-32602, 'cc must be an array')), *BASE)
        self.assertEqual((rejected.code, rejected.value['cause']), (3, 'invalid_parameters'))
        self.assertIn('cc must be an array', rejected.value['message'])

    def test_a_stored_outcome_whose_draft_is_gone_is_no_success(self):
        engine = Engine(answer=lambda params: result(params['request_key'], current_draft={'exists': False}))
        reply = run(engine, *BASE, '--operation-id', 'earlier')
        self.assertEqual((reply.code, reply.value['cause'], reply.value['detail']),
                         (3, 'named_draft_gone', 'stored_draft_gone'))
        self.assertNotIn('--operation-id', reply.value['next_step'])


class Requests(unittest.TestCase):
    def sent(self, *arguments, **options):
        engine = Engine()
        reply = run(engine, *arguments, **options)
        self.assertEqual(reply.code, 0, reply.spoken)
        self.assertEqual(engine.methods(), ['system.capabilities', 'drafts.compose_reply'])
        return engine.composed()[0]

    def test_the_request_carries_exactly_what_the_person_asked(self):
        plain = self.sent('--thread-id', ROOT, changes={'self_emails': 'Second@Fixture.example'})
        key = plain.pop('request_key')
        self.assertTrue(key)
        # No default instruction and no source: the engine owns both.
        self.assertEqual(plain, {'thread_key': ROOT, 'mode': 'draft',
                                 'own_addresses': ['second@fixture.example', OWN]})
        full = self.sent(*BASE, '--source-id', SOURCE_ID, '--cc', COLLEAGUE, '--cc', 'Other, One <one@example.test>',
                         '--replace', HANDLE, '--operation-id', 'K')
        self.assertEqual(full, {'thread_key': ROOT, 'mode': 'draft', 'own_addresses': [OWN], 'request_key': 'K',
                                'source_email_id': SOURCE_ID, 'request_text': 'Answer', 'replace_draft_id': HANDLE,
                                'cc': full['cc']})

    def test_cc_forms(self):
        for typed, expected in ((('',), []), ((COLLEAGUE,), [COLLEAGUE]), (('', COLLEAGUE), [COLLEAGUE]),
                                ((COLLEAGUE + ', ' + CUSTOMER,), [COLLEAGUE, CUSTOMER]),
                                (('"Other, One" <one@example.test>',), ['one@example.test']), (('broken',), ['broken'])):
            with self.subTest(typed=typed):
                arguments = [word for value in typed for word in ('--cc', value)]
                self.assertEqual(self.sent(*BASE, *arguments)['cc'], expected)

    def test_the_text_of_a_person_is_sent_unchanged(self):
        text = '  Buongiorno,\r\n\r\nperché no?\n\n— Firma\n'
        with tempfile.TemporaryDirectory() as home:
            path = Path(home) / 'reply.txt'
            path.write_bytes(text.encode())
            sent = self.sent('--thread-id', ROOT, '--body-file', str(path), home=home)
        self.assertEqual(sent['body'], text)
        self.assertNotIn('request_text', sent)
        self.assertEqual(self.sent('--thread-id', ROOT, '--body-file', '-', stdin=text.encode())['body'], text)

    def test_a_wrong_command_line_exits_2_and_calls_nothing(self):
        with tempfile.TemporaryDirectory() as home:
            (Path(home) / 'latin').write_bytes('perché'.encode('latin-1'))
            for arguments in (('Answer',), (*BASE, '--body-file', '-'), (*BASE, '--replace', ''),
                              ('--thread-id', ROOT, '--body-file', home + '/absent'),
                              ('--thread-id', ROOT, '--body-file', home),
                              ('--thread-id', ROOT, '--body-file', home + '/latin')):
                with self.subTest(arguments=arguments):
                    engine = Engine()
                    reply = run(engine, *arguments, stdin=b'Text')
                    self.assertEqual((reply.code, reply.value, engine.calls), (2, None, []))
                    self.assertTrue(reply.spoken.strip())

    def test_an_oversized_file_never_reaches_the_engine(self):
        engine = Engine()
        reply = run(engine, '--thread-id', ROOT, '--body-file', '-', stdin=b'x' * (1024 * 1024 + 1))
        self.assertEqual((reply.code, reply.value['cause'], engine.calls), (3, 'text_too_large', []))

    def test_the_engine_gets_the_thread_id_as_typed(self):
        """It finds a mail under the ID it stored; a rewritten ID names a thread that does not exist."""
        for form, stored in STORED.items():
            for named in ((), ('--source-id', SOURCE_ID)):
                with self.subTest(form=form, named=bool(named)):
                    self.assertEqual(self.sent('Answer', '--thread-id', f' {stored}\n', *named)['thread_key'], stored)

    def test_the_next_step_repeats_the_thread_id_as_typed(self):
        for form, stored in STORED.items():
            with self.subTest(form=form):
                step = run(answering('source_changed'), 'Answer', '--thread-id', stored).value['next_step']
                words = shlex.split(step[step.index('cs draft-reply'):])
                self.assertEqual(words[words.index('--thread-id') + 1], stored)

    def test_records_hold_one_form_of_a_thread(self):
        """A draft under one form of the ID clears the refusal under another."""
        for typed in (ROOT, html.escape(ROOT)):
            with self.subTest(typed=typed), patch.object(interactive_draft, '_prepared') as prepared, \
                    patch.object(interactive_draft.observability_operations, 'person_reply') as recorded:
                self.assertEqual(run(Engine(), 'Answer', '--thread-id', typed).code, 0)
                self.assertEqual((prepared.call_args.args[1], recorded.call_args.kwargs['root']), (ROOT, ROOT))


class Reports(unittest.TestCase):
    def test_a_draft_reports_people_later_mail_omissions_warnings_and_doubts(self):
        engine = Engine(answer=lambda params: result(
            params['request_key'], cc=[COLLEAGUE], bcc=['hidden@example.test'],
            newer_messages=[{'id': OTHER_ID, 'from_email': COLLEAGUE, 'date': '2026-10-22T09:36:44+00:00', 'own': False},
                            {'id': 'own', 'from_email': OWN, 'date': '2026-10-22T09:40:00+00:00', 'own': True}],
            omitted={'older': 12, 'certified': 1, 'source_text_cut': True},
            review={'reason': 'The price is not published.', 'missing_facts': ['The delivery date']},
            warnings=[{'code': 'already_answered', 'value': None}, {'code': 'cc_unreadable', 'value': 'raw\r\nheader'},
                      {'code': 'a_warning_of_tomorrow', 'value': 'x'}]))
        reply = run(engine, *BASE)
        self.assertEqual(reply.code, 0)
        for line in ('Draft ready in Gmail Drafts: ' + HANDLE,
                     f'To: {CUSTOMER}  Cc: {COLLEAGUE}  Bcc: hidden@example.test',
                     f'After the mail you are answering: {COLLEAGUE} wrote on 2026-10-22T09:36:44+00:00',
                     f'After the mail you are answering: {OWN} (your side) wrote on 2026-10-22T09:40:00+00:00',
                     'Left out of the context: 12 older messages, 1 certified-mail message',
                     'Warning: somebody on your side wrote in this thread after the mail you are answering',
                     'Warning: the people the customer copied could not be read, so nobody is copied: raw header',
                     'Warning: a_warning_of_tomorrow: x', 'Check before sending: The price is not published.',
                     'Check before sending: The delivery date'):
            self.assertIn(line, reply.spoken.splitlines())
        self.assertIn('the end of the mail you are answering', reply.spoken)
        self.assertIn('cs draft-send ' + HANDLE, reply.value['next_step'])

    def test_the_do_not_contact_list_warns_and_never_refuses(self):
        for entry in (CUSTOMER, '*@example.test'):
            with self.subTest(entry=entry), tempfile.TemporaryDirectory() as home:
                with patch.dict(os.environ, {'HOME': home}):
                    local = state.State(settings().db_path)
                    local.suppress(entry)
                    local.conn.close()
                reply = run(Engine(), *BASE, '--cc', COLLEAGUE, home=home)
                self.assertEqual(reply.code, 0)
                self.assertIn({'code': 'do_not_contact', 'value': entry, 'address': CUSTOMER}, reply.value['warnings'])
                self.assertIn(f'Warning: {CUSTOMER} is on the do-not-contact list ({entry})', reply.spoken)
                self.assertEqual(COLLEAGUE in reply.spoken.split('do-not-contact')[0].split('Warning')[-1], False)
                self.assertEqual(len(reply.value['warnings']), 1 if entry == CUSTOMER else 2)

    def test_an_unreadable_do_not_contact_list_is_reported_beside_the_draft(self):
        with patch.object(state, 'State', side_effect=OSError('unreadable')):
            reply = run(Engine(), *BASE)
        self.assertEqual(reply.code, 0)
        self.assertEqual(reply.value['warnings'], [{'code': 'do_not_contact_unreadable', 'value': 'OSError'}])

    def test_check_reports_and_creates_nothing(self):
        engine = Engine()
        reply = run(engine, *BASE, '--check')
        self.assertEqual((reply.code, reply.value['state'], reply.value['draft_id']), (0, 'checked', None))
        self.assertIs(engine.composed()[0]['check'], True)
        self.assertIn('No draft was created', reply.value['message'])
        self.assertIn(f'To: {CUSTOMER}  Cc: nobody', reply.spoken)
        self.assertNotIn('--check', reply.value['next_step'])
        refused = run(answering('certified_receipt'), *BASE, '--check')
        self.assertEqual((refused.code, refused.value['cause']), (3, 'certified_receipt'))
        lost = run(Engine(answer=lambda params: TimeoutError()), *BASE, '--check')
        self.assertEqual((lost.code, lost.value['cause']), (3, 'engine_unreachable'))


class EngineExamples(unittest.TestCase):
    """Results the engine produced in its own tests, one per outcome, with synthetic mail."""
    EXAMPLES = json.loads((Path(__file__).parent / 'fixtures' / 'person-reply-contract.json').read_text())

    def test_every_outcome_of_the_engine_is_understood(self):
        fields = set(interactive_draft._blank('key'))
        self.assertEqual(set(reply_refusals.CAUSES) - {value['cause'] for value in self.EXAMPLES.values()},
                         {'engine_unreachable', 'engine_too_old'}, 'the engine shows every cause that is its own')
        for name, example in self.EXAMPLES.items():
            with self.subTest(name=name):
                self.assertEqual(set(example), fields)
                engine = Engine(answer=lambda params, example=example: {**example, 'request_key': params['request_key']})
                reply = run(engine, 'Answer', '--thread-id', '<customer-root@example.test>',
                            *(['--check'] if example['state'] == 'checked' else []))
                self.assertEqual(reply.code, 0 if example['ok'] else 5 if example['state'] == 'uncertain' else 3)
                for field in ('state', 'cause', 'draft_id', 'to', 'cc', 'existing_draft', 'effect_certainty'):
                    self.assertEqual(reply.value[field], example[field])
                self.assertTrue(reply.value['message'] and reply.value['next_step'])
                self.assertNotIn('None', reply.spoken)
                doubts = bool(example['review'] and example['review']['reason'])
                self.assertEqual('Check before sending: ' in reply.spoken, doubts and example['ok'])
                self.assertEqual('Missing for the reply: ' in reply.spoken, doubts and not example['ok'])
                self.assertFalse([line for line in reply.spoken.splitlines() if line != line.rstrip()])
                if not example['ok']:
                    self.assertIn(reply_refusals.WAITS.get(example['detail'], reply_refusals.CAUSES[example['cause']])
                                  if example['cause'] == 'effect_unconfirmed' else reply_refusals.CAUSES[example['cause']],
                                  reply.spoken)
                    self.assertIn('Next: ', reply.spoken)
                if example['unsaved_body']:
                    self.assertIn(example['unsaved_body'], reply.spoken)


def waits(detail, **changes):
    return lambda params: result(params['request_key'], ok=False, state='uncertain', cause='effect_unconfirmed',
                                 detail=detail, effect_certainty='unconfirmed', operation_id='other-operation',
                                 draft_id=None, created=None, current_draft=None, **changes)


class Waiting(unittest.TestCase):
    """An earlier operation on the same mail or draft must end first; this request wrote nothing."""
    CASES = {
        'source_create_unconfirmed': ((), 'another draft for this mail', 'five minutes'),
        'source_update_unconfirmed': ((), 'the draft that answers this mail', 'five minutes'),
        'source_operation_unconfirmed': ((), 'an earlier operation on this mail', 'five minutes'),
        'source_send_unconfirmed': ((), 'an answer to this mail', 'look in Sent'),
        'legacy_send_unconfirmed': ((), 'an answer to this mail', 'look in Sent'),
        'draft_update_operation_unconfirmed': (('--replace', HANDLE), 'the draft you named', 'five minutes'),
        'draft_send_operation_unconfirmed': (('--replace', HANDLE), 'the draft you named', 'look in Sent'),
    }

    def test_it_names_what_it_waits_for_and_claims_no_draft(self):
        for detail, (arguments, subject, step) in self.CASES.items():
            with self.subTest(detail=detail):
                reply = run(Engine(answer=waits(detail)), *BASE, *arguments)
                self.assertEqual(reply.code, 5)
                self.assertTrue(reply.value['message'].startswith('No draft was created: '), reply.value['message'])
                self.assertIn(subject, reply.value['message'])
                self.assertIn('other-operation', reply.value['message'])
                self.assertNotIn('It is not certain', reply.spoken)
                self.assertIn(step, reply.value['next_step'])
                self.assertNotIn('--operation-id', reply.value['next_step'])
                self.assertIn('draft-reply Answer --thread-id', reply.value['next_step'])

    def test_a_send_that_never_shows_in_sent_ends_in_gmail_and_not_in_a_loop(self):
        step = run(Engine(answer=waits('source_send_unconfirmed')), *BASE).value['next_step']
        self.assertIn('If the reply is not there after a few minutes, answer in Gmail', step)
        self.assertLess(step.index('answer in Gmail'), step.index('draft-reply'))
        self.assertTrue(step.endswith(SOURCE_ID), step)  # Nothing follows the command, so it can be copied.

    def test_a_draft_that_was_sent_is_not_named_again_as_the_one_to_replace(self):
        reply = run(Engine(answer=waits('draft_send_operation_unconfirmed')), *BASE, '--replace', HANDLE)
        self.assertIn('draft-delete ' + HANDLE + ' --commit', reply.value['next_step'])
        self.assertNotIn('--replace', reply.value['next_step'])

    def test_text_already_written_is_kept_for_the_next_request(self):
        reply = run(Engine(answer=waits('source_create_unconfirmed', unsaved_body='Written text.')), *BASE)
        self.assertIn('Written text.', reply.spoken)
        self.assertIn('--body-file TEXT_FILE', reply.value['next_step'])


class UnsavedText(unittest.TestCase):
    def test_the_text_is_not_called_lost_while_a_draft_may_hold_it(self):
        unknown = run(Engine(answer=lambda params: result(params['request_key'], ok=False, state='uncertain',
            cause='effect_unconfirmed', detail='draft_creation_unconfirmed', effect_certainty='unconfirmed',
            draft_id=None, created=None, current_draft=None, unsaved_body='Written text.')), *BASE)
        self.assertIn('Written text.', unknown.spoken)
        self.assertNotIn('which no draft holds', unknown.spoken)
        refused = run(Engine(answer=lambda params: refusal(params['request_key'], 'draft_not_saved',
                                                          unsaved_body='Written text.')), *BASE)
        self.assertIn('which no draft holds', refused.spoken)


class CopiedPeople(unittest.TestCase):
    def test_the_unusable_address_is_named(self):
        engine = Engine(answer=lambda params: refusal(params['request_key'], 'cc_invalid', detail='invalid_recipients_cc_3'))
        reply = run(engine, *BASE, '--cc', f'{COLLEAGUE}, Bo <bo@example.test>', '--cc', 'bo@example..test')
        self.assertEqual(engine.composed()[0]['cc'], [COLLEAGUE, 'bo@example.test', 'bo@example..test'])
        self.assertIn('bo@example..test', reply.value['message'])
        self.assertNotIn(COLLEAGUE, reply.value['message'])


class OperationId(unittest.TestCase):
    def test_a_step_that_repeats_the_request_leaves_the_used_operation_id_out(self):
        for cause in ('text_empty', 'text_too_large', 'cc_invalid', 'source_changed', 'provider_error', 'draft_not_saved'):
            with self.subTest(cause=cause):
                engine = Engine(answer=lambda params, cause=cause: refusal(params['request_key'], cause))
                step = run(engine, *BASE, '--operation-id', 'stored-key-0000001').value['next_step']
                self.assertNotIn('stored-key', step)
                self.assertTrue('without --operation-id' in step or 'draft-reply' in step, step)

    def test_an_operation_id_the_engine_cannot_use_is_not_called_a_conflict(self):
        engine = Engine(answer=lambda params: refusal(params['request_key'], 'request_key_conflict',
                                                      detail='stable_request_key_required'))
        reply = run(engine, *BASE, '--operation-id', 'short')
        self.assertEqual(reply.code, 3)
        self.assertIn('the operation ID is not one this command can use', reply.spoken)
        self.assertNotIn('different request', reply.spoken)
        self.assertIn('without --operation-id', reply.value['next_step'])


class Scheduled(unittest.TestCase):
    ENV = {'CS_OPERATOR_HEADLESS': '1'}
    OPTIONS = (('--body-file', '-'), ('--cc', COLLEAGUE), ('--cc', ''), ('--replace', HANDLE), ('--check',))

    def tick(self, engine, *arguments, guard=None):
        with patch.object(task_assignment, 'guard', side_effect=guard) as guarded:
            reply = run(engine, *arguments, env=self.ENV, stdin=b'Text')
        return reply, guarded

    def test_a_scheduled_session_may_use_no_option_of_a_person(self):
        for option in self.OPTIONS:
            with self.subTest(option=option):
                engine = Engine()
                reply, guarded = self.tick(engine, '--thread-id', ROOT, '--source-id', SOURCE_ID, *option)
                self.assertEqual((reply.code, engine.calls), (3, []))
                self.assertIn(option[0], reply.value['cause'])
                guarded.assert_not_called()

    def test_reply_send_does_not_know_the_options(self):
        from cs import cli
        for option in self.OPTIONS:
            with self.subTest(option=option), tempfile.TemporaryDirectory() as home, \
                 patch.dict(os.environ, {'HOME': home}), contextlib.redirect_stderr(io.StringIO()), \
                 patch.object(config, 'load', return_value=settings()), self.assertRaises(SystemExit) as stop:
                cli.main(['reply-send', '--thread-id', ROOT, '--source-id', SOURCE_ID, *option])
            self.assertEqual(stop.exception.code, 2)

    def test_a_scheduled_reply_names_its_source(self):
        engine = Engine()
        reply, guarded = self.tick(engine, *BASE)
        self.assertEqual((reply.code, engine.calls), (3, []))
        self.assertIn('--source-id', reply.value['cause'])
        guarded.assert_called_once()

    def test_the_scheduled_request_is_the_one_of_the_earlier_release(self):
        engine = Engine(capabilities={'mailbox_reply': 1})
        reply, _ = self.tick(engine, *BASE, '--source-id', SOURCE_ID, '--operation-id', 'K')
        self.assertEqual(reply.code, 0)
        self.assertEqual(engine.composed(), [{
            'thread_key': ROOT, 'source_email_id': SOURCE_ID, 'request_key': 'K', 'mode': 'draft',
            'request_text': 'Answer', 'operator_origin': 'scheduled_operator', 'operator_origin_version': 1}])

    def test_colleague_source_is_refused_even_on_older_engine(self):
        engine = Engine(rows=[mail(from_email=COLLEAGUE)], capabilities={'mailbox_reply': 1})
        with patch.object(task_assignment, 'guard'):
            reply = run(engine, *BASE, '--source-id', SOURCE_ID, env=self.ENV,
                        changes={'colleague_addresses': COLLEAGUE})
        self.assertEqual(reply.code, 3)
        self.assertIn('scheduled reply source is a colleague', reply.value['cause'])
        self.assertEqual(engine.methods(), ['system.capabilities', 'emails.list_by_thread'])
        self.assertFalse(engine.composed())

    def test_scheduled_effect_requires_colleague_protection_with_active_roster(self):
        coworker_reply = mail(id=OTHER_ID, from_email=COLLEAGUE, to_email=CUSTOMER,
                              date='2026-10-22T09:00:00', in_reply_to='<latest@example.test>')
        for mode, command in (('draft', 'draft-reply'), ('send', 'reply-send')):
            for roster, capability, allowed in ((COLLEAGUE, None, False),
                                                (COLLEAGUE, True, False),
                                                (COLLEAGUE, '1', False),
                                                (COLLEAGUE, 2, False),
                                                (COLLEAGUE, 1, True),
                                                ('', None, True)):
                with self.subTest(mode=mode, roster=roster, capability=capability):
                    caps = {'mailbox_reply': 1}
                    if capability is not None:
                        caps['scheduled_colleague_answers'] = capability
                    def respond(params):
                        if roster and capability == 1 and type(capability) is int:
                            return result(params['request_key'], state='answered',
                                          effect_certainty='not-dispatched')
                        if mode == 'send':
                            return result(params['request_key'], state='sent', message_id='<sent@example.test>')
                        return result(params['request_key'])
                    engine = Engine(rows=[mail(), coworker_reply], answer=respond, capabilities=caps)
                    env = {**self.ENV, 'CS_HEADLESS_SEND': '1' if mode == 'send' else ''}
                    with patch.object(task_assignment, 'guard'):
                        reply = run(engine, *BASE, '--source-id', SOURCE_ID, env=env, command=command,
                                    changes={'colleague_addresses': roster, 'cs_triage_mode': mode})
                    if allowed:
                        self.assertEqual(reply.code, 0)
                        self.assertEqual(len(engine.composed()), 1)
                        if roster:
                            self.assertEqual(reply.value['state'], 'answered')
                    else:
                        self.assertEqual(reply.code, 3)
                        self.assertFalse(engine.composed())
                        self.assertEqual(reply.value['effect_certainty'], 'not-dispatched')
                        self.assertIn('scheduled_colleague_answers', reply.value['cause'])

    def test_scheduled_effect_binds_normalized_colleague_roster(self):
        from cs.observability import store_for

        roster = ' TEAM@example.test, Colleague@example.test, team@EXAMPLE.TEST, , '
        expected = hashlib.sha256(b'["colleague@example.test","team@example.test"]').hexdigest()
        for mode, command in (('draft', 'draft-reply'), ('send', 'reply-send')):
            for state in ('refused', 'failed_before_dispatch', 'answered'):
                with self.subTest(mode=mode, state=state), tempfile.TemporaryDirectory() as home:
                    def respond(params):
                        if params.get('colleague_roster_sha256') != expected:
                            return result(params['request_key'], state='sent', message_id='<sent@example.test>') \
                                if mode == 'send' else result(params['request_key'])
                        if state == 'answered':
                            return result(params['request_key'], state=state, effect_certainty='not-dispatched')
                        return refusal(params['request_key'], 'colleague_roster_mismatch', state=state)

                    engine = Engine(answer=respond, capabilities={'mailbox_reply': 1, 'scheduled_colleague_answers': 1})
                    env = {**self.ENV, 'CS_HEADLESS_SEND': '1' if mode == 'send' else ''}
                    with patch.object(task_assignment, 'guard'):
                        reply = run(engine, *BASE, '--source-id', SOURCE_ID, env=env, command=command, home=home,
                                    changes={'colleague_addresses': roster, 'cs_triage_mode': mode})
                    self.assertEqual(len(engine.composed()), 1)
                    self.assertEqual(engine.composed()[0].get('colleague_roster_sha256'), expected)
                    self.assertEqual(reply.code, 0 if state == 'answered' else 3)
                    self.assertEqual(reply.value['state'], state)
                    self.assertEqual(reply.value['effect_certainty'], 'not-dispatched')
                    with patch.dict(os.environ, {'HOME': home}):
                        events = store_for(settings()).events()['events']
                    if state != 'answered':
                        self.assertEqual(reply.value['cause'], 'colleague_roster_mismatch')
                        self.assertTrue(any(event.get('causal', {}).get('cause') == 'colleague_roster_mismatch'
                                            and event['causal']['outcome'] == 'held' for event in events))
                    diagnostic = json.dumps([reply.value, reply.spoken, events])
                    self.assertNotIn(expected, diagnostic)
                    self.assertNotIn('team@example.test', diagnostic.lower())
                    self.assertNotIn(COLLEAGUE, diagnostic.lower())

    def test_a_held_scheduled_reply_recovers_only_an_admitted_operation(self):
        held = task_assignment.AssignmentUnavailable('held')
        engine = Engine(capabilities={'mailbox_reply': 1})
        reply, _ = self.tick(engine, *BASE, '--source-id', SOURCE_ID, guard=held)
        self.assertEqual((reply.code, engine.calls), (3, []))
        reply, _ = self.tick(engine, *BASE, '--source-id', SOURCE_ID, '--operation-id', 'K', guard=held)
        self.assertEqual(reply.code, 0)
        self.assertIs(engine.composed()[0]['recover_only'], True)
        with patch.object(task_assignment, 'guard', side_effect=held):
            reply = run(engine, *BASE, '--source-id', SOURCE_ID, '--operation-id', 'K',
                        env=self.ENV, changes={'colleague_addresses': COLLEAGUE})
        self.assertEqual(reply.code, 0)
        self.assertIs(engine.composed()[-1]['recover_only'], True)
        self.assertNotIn('colleague_roster_sha256', engine.composed()[-1])

    def test_the_executor_refuses_every_option_of_a_person(self):
        for option in self.OPTIONS:
            with self.subTest(option=option), self.assertRaises(executor.Refusal) as refused:
                executor.validate_argv(['draft-reply', 'Answer', '--thread-id', ROOT, '--source-id', SOURCE_ID,
                                        *(value or 'x' for value in option)],
                                       type('Config', (), {'additional_denied': (), 'founder_enabled': False})())
            self.assertEqual(str(refused.exception), 'unsupported_flag')


if __name__ == '__main__':
    unittest.main()
