"""A refused reply is visible: ordinary log, trace, collector and problem inbox."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

from cs import observability_causal as causal
from cs import reply_refusals, task_assignment
from cs.monitor_config import Component, MonitorConfig
from cs.monitor_details import safe_detail
from cs.monitor_evaluate import initial_state, observe
from cs.observability import safe_metadata, store_for
from cs.observability_store import _validate_event
from person_reply_fixture import CUSTOMER, Engine, refusal, run, settings

CANARY = 'PRIVATE_REPLY_CANARY_86741'
UNCERTAIN = 'effect_unconfirmed'


def root_of(cause):
    return '<' + cause.replace('_', '-') + '@example.test>'


def answer(cause, **changes):
    """A refusal whose every free text would betray a leak into the log."""
    def reply(params):
        if cause == UNCERTAIN:
            changes.update(state='uncertain', effect_certainty='unknown')
        return refusal(params['request_key'], cause, unsaved_body=CANARY, to=[CUSTOMER], subject=CANARY,
                       review={'reason': CANARY, 'missing_facts': []}, **changes)
    return Engine(answer=reply)


class Clone:
    """One synthetic workspace with its real event store and the real monitor."""

    def __init__(self, directory):
        self.home = Path(directory)
        manifest = self.home / 'manifest.toml'
        manifest.write_text('[company]\nslug="fixture"\n[engine]\nowner_uid="fixture-owner"\n')
        self.env = {**os.environ, 'HOME': str(self.home), 'CS_MANIFEST': str(manifest),
                    'CS_ENGINE_OWNER_UID': 'fixture-owner', 'PYTHONPATH': str(Path.cwd()),
                    'CS_OPERATOR_HEADLESS': '', 'CS_HEADLESS_SEND': '', 'CS_OPERATOR_HEALTH_CONTEXT': ''}
        with patch.dict(os.environ, self.env):
            self.store = store_for(settings())
        config = MonitorConfig(mode='filesystem', clone_label='sample', scan_seconds=600, monitor_id='a' * 32,
                               owner_uid='fixture-owner', state_dir=str(self.home / 'monitor'),
                               expected_start_utc=int(time.time()),
                               components=[Component(id='operator', kind='kernel', local_root=str(self.store.root))])
        self.config = self.home / 'monitor.json'
        self.config.write_text(config.model_dump_json())
        self.config.chmod(0o600)

    def reply(self, engine, root, *arguments, **options):
        return run(engine, 'Answer ' + CANARY, '--thread-id', root, *arguments, home=self.home, **options)

    def events(self):
        found, cursor = [], None
        while True:
            page = self.store.events(cursor=cursor, limit=100)
            found += page['events']
            if not page.get('next_cursor') or not page['events'] or page['next_cursor'] == cursor:
                return found
            cursor = page['next_cursor']

    def command(self, *arguments):
        return subprocess.run([sys.executable, '-m', 'cs', *arguments], capture_output=True, text=True, env=self.env)

    def problems(self, code):
        done = self.command('monitor', 'once', '--config', str(self.config))
        if done.returncode != code:
            raise AssertionError((done.returncode, done.stdout, done.stderr))
        return json.loads((self.home / 'monitor' / 'problems.json').read_text())['problems']


def replies(events):
    return [event for event in events if event.get('causal', {}).get('check') == 'person_reply']


class ReplyLogging(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.clone = Clone(directory.name)

    def test_every_cause_reaches_the_log_the_collector_and_the_inbox(self):
        causes = sorted(reply_refusals.CAUSES)
        self.assertEqual(causal.PAIRS['person_reply'], {*causes, 'unknown'})
        expected = {}
        for cause in causes:
            with self.subTest(cause=cause):
                before = {event['event_id'] for event in self.clone.events()}
                reply = self.clone.reply(answer(cause), root_of(cause))
                self.assertEqual(reply.code, 5 if cause == UNCERTAIN else 3)
                new = [event for event in self.clone.events() if event['event_id'] not in before]
                event, *more = replies(new)
                if cause != UNCERTAIN:
                    self.assertEqual([e['event_id'] for e in new if e['level'] in ('ERROR', 'CRITICAL')],
                                     [event['event_id']])
                    self.assertEqual((more, event['status'], event['effect_certainty']), ([], 'failed', 'none'))
                else:
                    self.assertEqual((event['status'], event['effect_certainty']), ('unknown-effect', 'unknown'))
                value = event['causal']
                self.assertEqual((value['cause'], value['detail'], value['layer'], value['method']),
                                 (cause, 'internal_' + cause, 'source', 'draft.prepare'))
                self.assertEqual((event['level'], event['command']), ('ERROR', 'draft-reply'))
                self.assertEqual(event['root_id'], safe_metadata({'root_id': root_of(cause)})['root_id'])
                self.assertEqual(safe_metadata({'causal': value})['causal'], value)
                self.assertEqual(safe_detail({'causal': value})['causal'], value)
                self.assertTrue(_validate_event(event, self.clone.store))
                expected[cause] = event
        trace = self.clone.command('logs', 'trace', '--trace-id', expected['draft_exists']['trace_id'], '--local', '--json')
        self.assertEqual(trace.returncode, 0, trace.stderr)
        self.assertIn(expected['draft_exists']['causal'],
                      [event.get('causal') for event in json.loads(trace.stdout)['local']['events']])
        problems = self.clone.problems(1)
        shown = {problem['evidence']['causal']['cause']: problem['evidence'] for problem in problems
                 if problem['evidence'].get('causal', {}).get('check') == 'person_reply'}
        self.assertEqual(set(shown), set(causes))
        for cause, event in expected.items():
            self.assertEqual(shown[cause]['causal']['detail'], 'internal_' + cause)
            self.assertEqual(shown[cause]['root_id'], event['root_id'])
        self.assertNotIn(CANARY, json.dumps(problems) + json.dumps(self.clone.events()) + trace.stdout)
        # A supervisor that finished well says nothing about these threads.
        with causal.scope():
            verified = causal.decision('supervisor_completion', 'run_verified', layer='supervisor', outcome='accepted',
                                       method='operator.tick')
        self.clone.store.emit('launch', 'result', reason='none', method='operator.tick', causal=verified)
        self.assertEqual({problem['id'] for problem in self.clone.problems(1)}, {problem['id'] for problem in problems})
        # A draft on the same thread is the evidence that clears its refusal.
        for cause in causes:
            self.assertEqual(self.clone.reply(Engine(), root_of(cause)).code, 0)
        self.assertEqual(self.clone.problems(0), [])

    def test_a_check_is_information_that_neither_raises_nor_clears_a_problem(self):
        root = root_of('provider_error')
        self.assertEqual(self.clone.reply(answer('provider_error'), root).code, 3)
        raised = self.clone.problems(1)
        before = {event['event_id'] for event in self.clone.events()}
        for engine, code in ((answer('certified_receipt'), 3), (Engine(), 0),
                             (Engine(answer=lambda params: TimeoutError()), 3)):
            for thread in (root, '<another@example.test>'):
                self.assertEqual(self.clone.reply(engine, thread, '--check').code, code)
        checks = [event for event in self.clone.events() if event['event_id'] not in before]
        self.assertEqual({event['level'] for event in checks}, {'INFO', 'DEBUG'})
        self.assertEqual({event['status'] for event in checks if event['level'] == 'DEBUG'}, {'start'})
        self.assertIn('certified_receipt', [event['causal']['cause'] for event in replies(checks)])
        self.assertEqual([problem['id'] for problem in self.clone.problems(1)], [problem['id'] for problem in raised])

    def test_a_cause_or_detail_outside_the_registry_is_logged_as_unknown(self):
        self.clone.reply(answer('a_cause_of_tomorrow', detail=CANARY + ' from ' + CUSTOMER), '<new@example.test>')
        value, = [event['causal'] for event in replies(self.clone.events())]
        self.assertEqual((value['cause'], value['detail'], value['evidence_complete']), ('unknown', 'unnamed', False))
        self.assertEqual(len(self.clone.problems(1)), 1)

    def test_an_unexpected_exception_of_the_engine_is_named_by_its_class(self):
        for number, name in enumerate(('KeyError', 'JSONDecodeError', 'ProviderException')):
            self.clone.reply(answer('generation_unusable', detail=name), f'<class-{number}@example.test>')
        self.clone.reply(answer('generation_unusable', detail='Rossi'), '<word@example.test>')
        self.assertEqual([event['causal']['detail'] for event in replies(self.clone.events())],
                         ['KeyError', 'JSONDecodeError', 'ProviderException', 'unnamed'])

    def test_an_exception_keeps_its_class_and_never_its_message(self):
        self.clone.reply(Engine(capabilities=RuntimeError(CANARY)), '<lost@example.test>')
        event, = replies(self.clone.events())
        self.assertEqual((event['causal']['cause'], event['causal']['detail'], event['error_class']),
                         ('engine_unreachable', 'unnamed', 'RuntimeError'))
        self.assertNotIn(CANARY, json.dumps(self.clone.events()))

    def test_scheduled_holds_and_an_unavailable_log_keep_their_behavior(self):
        with patch.object(task_assignment, 'guard', side_effect=task_assignment.AssignmentUnavailable('Held')):
            held = self.clone.reply(Engine(), '<held@example.test>', '--source-id', 'S', env={'CS_OPERATOR_HEADLESS': '1'})
        self.assertEqual(held.code, 3)
        self.assertEqual(replies(self.clone.events()), [])
        with patch('cs.observability.EventStore.emit', side_effect=OSError(CANARY)):
            self.assertEqual(self.clone.reply(answer('cc_invalid'), '<quiet@example.test>').code, 3)
            self.assertEqual(self.clone.reply(Engine(), '<quiet@example.test>').code, 0)

    def test_an_event_of_the_deleted_comparison_stays_readable(self):
        for check, cause in (('draft_source_body', 'source_body_different'),
                             ('draft_source_identity', 'source_identity_uncorroborated')):
            with causal.scope():
                value = causal.decision(check, cause, layer='source', method='draft.prepare', phase='review',
                                        command='draft-reply', body_comparison_performed=True, generation_started=False)
            self.assertIsNotNone(self.clone.store.emit('generation', 'failed', level='ERROR', reason='incomplete-input',
                                                       effect_certainty='none', root_id=root_of(check), causal=value,
                                                       method='draft.prepare'))
        self.assertEqual(self.clone.store.health()['gaps'], [])
        self.assertEqual(len(self.clone.problems(1)), 2)

    def test_the_request_leaves_the_decision_of_its_caller_alone(self):
        with causal.scope():
            parent = causal.decision('pause_state', 'paused', outcome='held')
            self.clone.reply(answer('provider_error'), '<nested@example.test>')
            self.assertEqual(causal.selected(), parent)
        self.assertIsNone(causal.selected())

    def test_only_a_draft_on_the_same_thread_clears_a_refusal(self):
        self.clone.reply(answer('provider_error'), '<one@example.test>')
        failure, = replies(self.clone.events())
        state = initial_state()
        observe(state, failure, time.time())
        for root, left in (('<two@example.test>', 1), ('<one@example.test>', 0)):
            self.clone.reply(Engine(), root)
            accepted = [event for event in self.clone.events()
                        if event.get('causal', {}).get('cause') == 'review_prepared'][-1]
            observe(state, accepted, time.time())
            self.assertEqual(len(state['failures']), left)


if __name__ == '__main__':
    unittest.main()
