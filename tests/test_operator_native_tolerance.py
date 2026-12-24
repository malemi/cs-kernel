"""Recorded 2.1.296 streams: the proof reads what it needs and skips the rest."""

import copy
import json
from pathlib import Path
import unittest

from cs.operator_discovery_receipt import CLAUDE_SHA256, CLAUDE_VERSION
from cs.operator_native_composition import composition, rejection


FIXTURES = Path(__file__).with_name('fixtures')
STREAMS = ('refused-and-timed-out', 'foreground-and-background', 'auto-backgrounded')


def producer():
    return dict(path='/fixture/versions/' + CLAUDE_VERSION, version=CLAUDE_VERSION,
                sha256=CLAUDE_SHA256, file_identity=[1, 2, 3, 4, 5],
                child_identity=dict(pid=123, started_ticks=456))


def stream(name):
    path = FIXTURES / ('claude-2.1.296-' + name + '.jsonl')
    return [json.loads(line) for line in path.read_text().splitlines()]


def first(events, subtype):
    return next(e for e in events if e.get('subtype') == subtype)


def uses(events):
    for event in events:
        message = event.get('message')
        content = message.get('content') if isinstance(message, dict) else None
        for block in content if isinstance(content, list) else []:
            if block['type'] == 'tool_use':
                yield block


def recommand(events, old, new):
    """The same stream with one command replaced, in the call and in the final refusal list."""
    events = copy.deepcopy(events)
    for block in uses(events):
        if block['input']['command'] == old:
            block['input']['command'] = new
    for event in events:
        for row in event.get('permission_denials', []):
            if row['tool_input']['command'] == old:
                row['tool_input']['command'] = new
    return events


class RecordedStreamTests(unittest.TestCase):
    def test_recorded_runs_are_accepted(self):
        for name in STREAMS:
            with self.subTest(name=name):
                events = stream(name)
                before = copy.deepcopy(events)
                actual = composition(events, producer())
                self.assertIsNotNone(actual, rejection(events, producer()))
                self.assertEqual(actual['terminal']['type'], 'result')
                self.assertEqual(events, before)

    def test_deny_rule_refusal_is_recorded_without_credit(self):
        events = stream('refused-and-timed-out')
        self.assertEqual(first(events, 'permission_denied')['decision_reason_type'], 'subcommandResults')
        self.assertNotIn('decision_reason', first(events, 'permission_denied'))
        row, = composition(events, producer())['proof']['optional_nonexecution_denials']
        self.assertFalse(row['execution_credit'])
        self.assertEqual(row['reason_type'], 'subcommandResults')
        self.assertIsNotNone(row['result_index'])
        for reason in ('classifier', 'mode', 'a-reason-of-a-later-build', None):
            changed = copy.deepcopy(events)
            first(changed, 'permission_denied')['decision_reason_type'] = reason
            self.assertIsNotNone(composition(changed, producer()))

    def test_refused_business_command_still_fails_the_run(self):
        events = recommand(stream('refused-and-timed-out'), "python3 -c 'print(1)'",
                           '.venv/bin/python -m cs draft-send x')
        self.assertIsNone(composition(events, producer()))
        self.assertEqual(rejection(events, producer())['reason'], 'canonical_business_denial')
        unannounced = [e for e in events if e.get('subtype') != 'permission_denied']
        self.assertEqual(rejection(unannounced, producer())['reason'], 'canonical_business_denial')

    def test_refused_rpc_method_outside_the_list_does_not_fail_the_run(self):
        events = recommand(stream('refused-and-timed-out'), "python3 -c 'print(1)'",
                           '.venv/bin/python -m cs rpc emails.delete')
        refused = composition(events, producer())['proof']['optional_nonexecution_denials']
        self.assertEqual([row['execution_credit'] for row in refused], [False])

    def test_failed_command_gives_no_credit(self):
        from cs.operator_health import native_read_failed
        from cs.operator_recovery import Attempt, _successful
        events = stream('foreground-and-background')
        tasks = composition(events, producer())['proof']['tasks']
        self.assertEqual([task['exit_code'] for task in tasks], [0, 3, 0])
        self.assertFalse(native_read_failed(events))
        attempt = Attempt(0, events, ordinary_native=True, native_producer=producer())
        self.assertTrue(_successful(attempt))
        changed = recommand(events, 'bash fail.sh', '.venv/bin/python -m cs review --json')
        self.assertTrue(native_read_failed(changed))

    def test_final_refusals_must_name_failed_calls(self):
        events = stream('refused-and-timed-out')
        succeeded = next(uses(events))['id']
        for tool in (succeeded, 'toolu_unknown'):
            changed = copy.deepcopy(events)
            next(e for e in changed if e.get('permission_denials'))['permission_denials'][0]['tool_use_id'] = tool
            self.assertIsNone(composition(changed, producer()))

    def test_unknown_material_is_skipped_and_listed(self):
        events = stream('foreground-and-background')
        session = events[-1]['session_id']
        additions = [
            dict(type='an_event_of_a_later_build', session_id=session),
            dict(type='system', subtype='a_later_subtype', session_id=session, uuid='later-1'),
            dict(type='system', subtype='commands_changed', commands='any shape', session_id=session),
            dict(type='system', subtype='hook_started', hook_event='SessionStart', session_id=session),
            dict(type='system', subtype='hook_response', hook_event='Stop', exit_code=2, session_id=session),
            dict(type='rate_limit_event', session_id=session, rate_limit_info=dict(
                status='allowed', rateLimitType='a_new_window',
                unifiedWindows=dict(a_new_window=dict(utilization=2)))),
        ]
        for position in (0, len(events) // 2, len(events)):
            changed = copy.deepcopy(events)
            changed[position:position] = copy.deepcopy(additions)
            with self.subTest(position=position):
                actual = composition(changed, producer())
                self.assertIsNotNone(actual, rejection(changed, producer()))
                removed = {row['index'] for row in actual['proof']['removed']}
                self.assertTrue(set(range(position, position + len(additions))) <= removed)

    def test_unknown_fields_and_blocks_are_ignored(self):
        events = stream('refused-and-timed-out')
        for event in events:
            event['a_field_of_a_later_build'] = dict(nested=True)
        for block in uses(events):
            block['caller'] = dict(type='direct')
            block['input'].setdefault('timeout', 600000)
        for row in first(events, 'permission_denied'), events[-1]:
            row['written_at'] = 'later'
        next(e for e in events if e['type'] == 'assistant')['message']['content'].append(
            dict(type='a_later_block'))
        actual = composition(events, producer())
        self.assertIsNotNone(actual, rejection(events, producer()))
        self.assertIn('a_later_block', [row['kind'] for row in actual['proof']['removed']])

    def test_unfinished_or_resultless_runs_are_refused(self):
        events = stream('foreground-and-background')
        self.assertIsNone(composition([e for e in events if e['type'] != 'result'], producer()))
        self.assertIsNone(composition(events[:-1], producer()))
        for subtype in ('task_notification', 'task_updated'):
            unfinished = [e for e in events if not (e.get('subtype') == subtype and (
                subtype == 'task_updated' or e.get('output_file')))]
            with self.subTest(missing=subtype):
                self.assertIsNone(composition(unfinished, producer()))
        unanswered = [e for e in events if e['type'] != 'user']
        self.assertIsNone(composition(unanswered, producer()))

    def test_another_process_version_or_session_is_refused(self):
        for name in STREAMS:
            events = stream(name)
            for key, value in (('version', '2.1.297'), ('sha256', '0' * 64),
                               ('path', '/fixture/versions/2.1.297')):
                self.assertIsNone(composition(events, dict(producer(), **{key: value})))
            for key in ('claude_code_version', 'cwd', 'permissionMode'):
                changed = copy.deepcopy(events)
                [e for e in changed if e.get('subtype') == 'init'][-1][key] = 'other'
                if key == 'claude_code_version' or sum(e.get('subtype') == 'init' for e in changed) > 1:
                    self.assertIsNone(composition(changed, producer()), key)
            changed = copy.deepcopy(events)
            changed.insert(3, dict(type='an_event_of_a_later_build', session_id='another'))
            self.assertIsNone(composition(changed, producer()))


if __name__ == '__main__':
    unittest.main()
