"""The measurement tool, run as its user runs it, against a synthetic engine.

Every command is a real child process. A `sitecustomize` module replaces the
engine, Gmail and the settings in it, so `after` also starts the real
`cs draft-reply --check`. `before` runs the code of tag v0.76.1.
"""
from __future__ import annotations

import io
import json
import os
import subprocess
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / 'scripts' / 'person_reply_measure.py'
sys.path.insert(0, str(HERE))

import person_reply_fixture as fixture  # noqa: E402

OLD = 'v0.76.1'
SECOND = 'second@fixture.example'
OUTLOOK = 'Please answer.\n\n________________________________\nFrom: Support\nSent: Monday\nSubject: Question\n\nEarlier text'


def identifier(number):
    return f'8ac7571d-778b-46a2-a55b-{number:012d}'


def row(number, root, **changes):
    return fixture.mail(id=identifier(number), thread_id=root, message_id_header=f'<mail-{number}@example.test>',
                        date=f'2026-10-22T08:{number:02d}:00', **changes)


def world():
    """Inbox order as the engine returns it: pinned first, then newest first."""
    ours = {'from_email': fixture.OWN, 'is_user_sent': True}
    return {
        '<pinned@example.test>': [row(1, '<pinned@example.test>')],
        '<automatic@example.test>': [row(40, '<automatic@example.test>'),
                                     row(41, '<automatic@example.test>', is_auto_reply=True)],
        '<elsewhere@example.test>': [row(39, '<elsewhere@example.test>', mailbox_address=SECOND)],
        '<own@example.test>': [row(38, '<own@example.test>', **ours)],
        '<several@example.test>': [row(30, '<several@example.test>'),
                                   row(31, '<several@example.test>', from_email=fixture.COLLEAGUE),
                                   row(32, '<several@example.test>', **ours)],
        '<outlook@example.test>': [row(20, '<outlook@example.test>', body_plain=OUTLOOK)],
        '<certified@example.test>': [row(10, '<certified@example.test>', pec_markers={'kind': 'envelope'},
                                         original_message_id='<original@example.test>')],
    }


def install():
    """Called by `sitecustomize` in every child process of a test."""
    from cs import config, gmail_archive, rpc
    plan = json.loads(os.environ['FIXTURE_PLAN'])
    mails = world()

    def call(settings, method, params=None, timeout=None, **_):
        params = params or {}
        with open(os.environ['FIXTURE_CALLS'], 'a', encoding='utf-8') as out:
            out.write(json.dumps([method, params]) + '\n')
        if method == 'mailboxes.list':
            return {'mailboxes': [{'id': f'id of {address}', 'address': address} for address in (fixture.OWN, SECOND)]}
        if method == 'emails.list_inbox':
            here = [root for root, rows in mails.items()
                    if any(params['mailbox_id'] == f"id of {value['mailbox_address']}" for value in rows)]
            page = here[params['offset']:params['offset'] + params['limit']]
            return {'threads': [{'thread_id': root, 'pinned': 'pinned' in root} for root in page]}
        if method == 'emails.list_by_thread':
            return {'emails': mails[params['thread_id']]}
        if method == 'drafts.get':
            return {'ok': plan.get('draft_present', True), 'draft_id': params['draft_id']}
        cause = plan.get('refuse', {}).get(params.get('thread_key'))
        existing = {'id': fixture.HANDLE, 'to': [fixture.CUSTOMER], 'cc': [], 'subject': 'Re: Question',
                    'updated_at': None}
        engine = fixture.Engine(mails.get(params.get('thread_key'), ()), capabilities=plan.get('capabilities'),
            answer=(lambda value: fixture.refusal(value['request_key'], cause, state={'draft_exists': 'draft_exists',
                    'effect_unconfirmed': 'uncertain'}.get(cause, 'refused'),
                    existing_draft=existing if cause == 'draft_exists' else None)) if cause else None)
        return engine.call(settings, method, params)

    def gmail(settings, address, **options):
        options['observation']['inventory_complete'] = True
        root = options['thread_root']
        return [fixture.gmail(value, uid=str(number), references=root) for number, value in enumerate(mails[root], 1)
                if value['from_email'] == address]

    config.load = lambda *_, **__: fixture.settings()
    rpc.call_sync, gmail_archive.thread_with = call, gmail


class Measure(unittest.TestCase):
    def setUp(self):
        self.base = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.calls = self.base / 'calls.jsonl'
        (self.base / 'site').mkdir()
        (self.base / 'site' / 'sitecustomize.py').write_text(
            f'import sys\nsys.path.insert(0, {str(HERE)!r})\nimport test_person_reply_measure\ntest_person_reply_measure.install()\n')
        (self.base / 'home').mkdir()
        (self.base / 'clone').mkdir()
        self.dir = self.base / 'evidence'

    def run_tool(self, *arguments, first='', **plan):
        path = os.pathsep.join(part for part in (str(self.base / 'site'), str(first), os.environ.get('PYTHONPATH', '')) if part)
        done = subprocess.run([sys.executable, str(TOOL), *arguments, '--dir', str(self.dir)], cwd=self.base / 'clone',
                              capture_output=True, text=True, timeout=900,
                              env={**os.environ, 'HOME': str(self.base / 'home'), 'PYTHONPATH': path,
                                   'FIXTURE_CALLS': str(self.calls), 'FIXTURE_PLAN': json.dumps(plan)})
        self.assertNotIn('Traceback', done.stderr, done.stderr)
        for private in ('example.test', 'fixture.example', 'Question', '8ac7571d'):
            self.assertNotIn(private, done.stdout + done.stderr)
        return done.returncode, json.loads(done.stdout) if done.stdout else None, done.stderr

    def methods(self):
        return [json.loads(line)[0] for line in self.calls.read_text().splitlines()]

    def listed(self):
        return json.loads((self.dir / 'threads.json').read_text())

    def written(self, name):
        path, = sorted(self.dir.glob(name + '-*.json'))
        self.assertEqual(path.stat().st_mode & 0o777, 0o600)
        return {value['thread_id']: value for value in json.loads(path.read_text())}

    def test_select_keeps_threads_of_every_mailbox_that_somebody_outside_wrote(self):
        code, value, _ = self.run_tool('select')
        self.assertEqual((code, value), (0, {'command': 'select', 'threads': 5, 'several_senders': 1, 'certified': 1,
                                             'mailboxes': {'0': 4, '1': 1}}))
        rows = {value['thread_id']: value for value in self.listed()}
        self.assertEqual([(root, row['mailbox']) for root, row in rows.items()],
                         [('<pinned@example.test>', 0), ('<several@example.test>', 0), ('<outlook@example.test>', 0),
                          ('<certified@example.test>', 0), ('<elsewhere@example.test>', 1)])
        several = rows['<several@example.test>']
        self.assertEqual((several['source_id'], several['other_source_id']), (identifier(31), identifier(30)))
        self.assertEqual(self.dir.stat().st_mode & 0o777, 0o700)
        self.assertEqual((self.dir / 'threads.json').stat().st_mode & 0o777, 0o600)
        self.assertLessEqual(set(self.methods()), {'mailboxes.list', 'emails.list_inbox', 'emails.list_by_thread'})
        kept = (self.dir / 'threads.json').read_bytes()
        code, value, spoken = self.run_tool('select')
        self.assertEqual((code, value), (2, None))
        self.assertIn('never overwritten', spoken)
        self.assertEqual((self.dir / 'threads.json').read_bytes(), kept)

    def test_a_short_list_still_covers_the_whole_time_of_every_mailbox(self):
        self.assertEqual(self.run_tool('select', '--count', '2')[1]['mailboxes'], {'0': 2, '1': 1})
        self.assertEqual([value['thread_id'] for value in self.listed()],
                         ['<pinned@example.test>', '<several@example.test>', '<elsewhere@example.test>'])

    def test_an_open_folder_or_a_missing_list_is_named(self):
        code, _, spoken = self.run_tool('after')
        self.assertEqual(code, 2)
        self.assertIn('run select first', spoken)
        self.dir.chmod(0o755)
        code, _, spoken = self.run_tool('select')
        self.assertEqual(code, 2)
        self.assertIn('chmod 700', spoken)

    def test_before_replays_the_old_comparison_and_leaves_the_clone_alone(self):
        archive = subprocess.run(['git', '-C', str(HERE.parent), 'archive', OLD, 'cs'], capture_output=True, check=True)
        old = self.base / 'old'
        with tarfile.open(fileobj=io.BytesIO(archive.stdout)) as bundle:
            bundle.extractall(old, filter='data')
        self.run_tool('select')
        state = self.base / 'home' / '.fixture-cs'
        (state / 'observability').mkdir(parents=True)
        (state / 'observability' / 'event').write_text('kept')
        code, value, spoken = self.run_tool('before', first=old)
        self.assertEqual((code, value['threads'], value['clone_events'], spoken), (0, 5, 'unchanged', ''))
        rows = self.written('before')
        mismatch = 'Gmail and engine source do not identify the same latest inbound'
        unread = 'latest inbound source body is incomplete'
        foreign = 'source identity is foreign, missing or ambiguous'
        self.assertEqual({root: row['cause'] for root, row in rows.items()}, {
            '<several@example.test>': 'accepted', '<pinned@example.test>': 'accepted',
            '<outlook@example.test>': unread, '<certified@example.test>': mismatch, '<elsewhere@example.test>': foreign})
        self.assertEqual((value['refused'], value['causes']), (3, {'accepted': 2, unread: 1, mismatch: 1, foreign: 1}))
        self.assertTrue(rows['<certified@example.test>']['diagnostic'])
        self.assertEqual([path.name for path in state.rglob('*') if path.is_file()], ['event'])
        self.assertLessEqual(set(self.methods()), {'mailboxes.list', 'emails.list_inbox', 'emails.list_by_thread',
                                                   'system.capabilities'})

    def test_before_needs_the_old_kernel(self):
        self.run_tool('select')
        code, value, spoken = self.run_tool('before')
        self.assertEqual((code, value), (2, None))
        self.assertIn('v0.76.1', spoken)

    def test_after_accepts_listed_causes_only(self):
        self.run_tool('select')
        code, value, spoken = self.run_tool('after', refuse={'<outlook@example.test>': 'draft_exists',
                                                              '<certified@example.test>': 'certified_receipt',
                                                              '<pinned@example.test>': 'effect_unconfirmed'})
        self.assertEqual((code, value, spoken), (0, {'command': 'after', 'threads': 5, 'refused': 3, 'failures': {},
            'causes': {'accepted': 2, 'draft_exists': 1, 'certified_receipt': 1, 'effect_unconfirmed': 1},
            'mailboxes': {'0': 4, '1': 1}, 'refused_in_mailboxes': {'0': 3}}, ''))
        self.assertEqual({row['exit'] for row in self.written('after').values()}, {0, 3, 5})
        composed = [json.loads(line)[1] for line in self.calls.read_text().splitlines() if 'compose_reply' in line]
        self.assertEqual([params['check'] for params in composed], [True] * 5)
        self.assertEqual({params['source_email_id'] for params in composed}, {row['source_id'] for row in self.listed()})

    def test_after_fails_on_an_unlisted_cause_and_a_draft_that_is_not_there(self):
        self.run_tool('select')
        code, value, spoken = self.run_tool('after', draft_present=False, refuse={
            '<outlook@example.test>': 'draft_exists', '<several@example.test>': 'new_and_unlisted'})
        self.assertEqual((code, value['failures']), (1, {'cause_outside_the_list': 1, 'named_draft_missing': 1}))
        self.assertEqual(value['causes'], {'accepted': 3, 'unlisted': 1, 'draft_exists': 1})
        self.assertIn('2 of 5 threads failed', spoken)
        self.assertEqual(self.written('after')['<several@example.test>']['cause'], 'new_and_unlisted')

    def test_after_does_not_pass_when_the_engine_is_too_old(self):
        self.run_tool('select', '--count', '1')
        code, value, _ = self.run_tool('after', capabilities={'mailbox_reply': 1})
        self.assertEqual((code, value['failures']), (1, {'not_measured': 2}))


if __name__ == '__main__':
    unittest.main()
