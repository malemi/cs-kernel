"""Authenticated nonexecution is prospective and grants no business credit."""
import copy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from test_operator_native_composition import constructed, producer, seal
from cs.operator_native_composition import composition

_DENIAL_MESSAGE = 'Permission for this action was denied by the Claude Code auto mode classifier.'

C33 = Path('/home/mal/.local/share/mrcall-operational-evidence/2026-10-19/ordinary-assignment-recovery-v33')
C34 = Path('/home/mal/.local/share/mrcall-operational-evidence/2026-10-20/ordinary-assignment-recovery-v34')


def fixture(count=1, command='grep -n "heading" instructions.md'):
    events = constructed()
    terminal = events.pop()
    denied = []
    for number in range(count):
        tool = 'denied-' + str(number)
        arguments = dict(command=command, description='Native request')
        events += [dict(type='assistant', message={'content': [dict(type='tool_use', id=tool, name='Bash', input=arguments)]}),
            dict(type='system', subtype='permission_check_status', tool_use_id=tool, status='checking'),
            dict(type='system', subtype='permission_check_status', tool_use_id=tool, status='done'),
            dict(type='system', subtype='permission_denied', tool_use_id=tool, tool_name='Bash',
                 decision_reason_type='classifier', decision_reason='[Auto-Mode Bypass]', message=_DENIAL_MESSAGE),
            dict(type='user', message={'content': [dict(type='tool_result', tool_use_id=tool, is_error=True, content=_DENIAL_MESSAGE)]},
                 tool_use_result='Error: ' + _DENIAL_MESSAGE, tool_result_meta=[dict(id=tool, non_execution_kind='automode-blocked',
                     permission_decision=dict(decision='reject', source='config', reason_type='classifier'))])]
        denied.append(dict(tool_name='Bash', tool_use_id=tool, tool_input=copy.deepcopy(arguments)))
    terminal['permission_denials'] = denied
    return seal(events + [terminal])


class MetadataDenialTests(unittest.TestCase):
    def test_bounded_multiple_original_nonexecutions(self):
        for count in range(1, 17):
            events = fixture(count)
            before = copy.deepcopy(events)
            actual = composition(events, producer())
            self.assertIs(actual['terminal'], events[-1])
            proof = actual['proof']
            self.assertEqual(events, before)
            self.assertEqual(proof['denied_tool_count'], count)
            self.assertTrue(all(row['execution_credit'] is False and 'producer' not in row
                for row in proof['optional_nonexecution_denials']))
            removed = {row['index'] for row in proof['removed']}
            self.assertEqual({events[i].get('subtype') for i in removed if i >= 5}, {'permission_check_status'})
            self.assertEqual(proof['event_sha256'], hashlib.sha256(json.dumps(events, sort_keys=True,
                separators=(',', ':'), ensure_ascii=True).encode()).hexdigest())
        self.assertIsNone(composition(fixture(17), producer()))

    def test_opaque_input_is_neither_execution_nor_harmlessness(self):
        for command in ['wc -l $(id)', 'rm -rf /tmp/requested', 'cat x; true', '\n',
                'python -c pass', '"unterminated', '`unknown` | other > output', 'wc -l /unrelated/file']:
            with self.subTest(command=command):
                proof = composition(fixture(command=command), producer())['proof']
                row = proof['optional_nonexecution_denials'][0]
                self.assertEqual(row['command_sha256'], hashlib.sha256(command.encode()).hexdigest())
                self.assertFalse(row['execution_credit'])
                self.assertNotIn('harmless', row)
        for command in ['', None, 1, {}]:
            self.assertIsNone(composition(fixture(command=command), producer()))

    def test_canonical_business_denials_and_failed_read_consumer(self):
        from cs.operator_health import native_read_failed
        from cs.operator_recovery import Attempt
        for prefix in ['.venv/bin/python -m cs', '.venv/bin/python3 -m cs', '.venv/bin/cs', 'cs']:
            for suffix in ['whoami', 'config', 'tasks --json', 'unanswered --json', 'review --json',
                    'assignment-status x', 'dossier x', 'draft-reply x', 'draft-send x', 'campaign pending',
                    'analysis install', 'analysis uninstall', 'analysis run', 'campaign packs']:
                events = fixture(command=prefix + ' ' + suffix)
                with self.subTest(prefix=prefix, suffix=suffix):
                    effect = suffix in ('assignment-status x', 'draft-reply x', 'draft-send x') or suffix.startswith('analysis ')
                    self.assertEqual(composition(events, producer()) is None, effect)
                    self.assertEqual(Attempt(0, events, ordinary_native=True, native_producer=producer()).result is None, effect)
                    self.assertTrue(native_read_failed(events))
                    if not effect:
                        from cs.operator_read_notices import assess
                        with tempfile.TemporaryDirectory() as directory:
                            ignored, conflict = assess(events, [], Path(directory))
                            self.assertFalse(conflict)
                            self.assertFalse(native_read_failed(events, ignored_errors=ignored))
                            self.assertEqual(json.loads((Path(directory)/'read-notices.json').read_text())[0]['reason'],
                                             'permission_denied')

    def test_denied_background_read_has_a_notice_without_task_notification(self):
        from cs.operator_health import native_read_failed
        from cs.operator_read_notices import assess
        events = fixture(command='cs dossier fixture@example.test')
        events[5]['message']['content'][0]['input']['run_in_background'] = True
        events[-1]['permission_denials'][0]['tool_input']['run_in_background'] = True
        self.assertIsNotNone(composition(events, producer()))
        self.assertFalse(any(e.get('subtype') == 'task_notification' and e.get('tool_use_id') == 'denied-0' for e in events))
        with tempfile.TemporaryDirectory() as directory:
            ignored, conflict = assess(events, [], Path(directory))
            self.assertFalse(conflict)
            self.assertFalse(native_read_failed(events, ignored_errors=ignored))
            notice, = json.loads((Path(directory)/'read-notices.json').read_text())
            self.assertEqual((notice['reason'], notice['conversation']), ('permission_denied', 'fixture@example.test'))

    def test_rpc_timeout_before_method_preserves_conversation(self):
        import shlex
        from cs.operator_read_notices import assess
        root = '<fixture@example.test>'
        for method, params, conversation in (
                ('emails.list_by_thread', {'thread_id':root}, root),
                ('emails.search', {'query':'fixture@example.test'}, 'fixture@example.test')):
            for timeout in ('--timeout 10', '--timeout=10', '--time 10', '--', '--timeout 10 --'):
                with self.subTest(method=method, timeout=timeout), tempfile.TemporaryDirectory() as directory:
                    command = 'cs rpc ' + timeout + ' ' + method + ' ' + shlex.quote(json.dumps(params))
                    events = fixture(command=command)
                    effect = ("cs draft-reply fixture --thread-id " + shlex.quote(root) if conversation == root
                              else 'cs tasks create --email fixture@example.test')
                    events[-1:-1] = [
                        dict(type='assistant', message={'content':[dict(type='tool_use', name='Bash', id='effect', input={'command':effect})]}),
                        dict(type='user', message={'content':[dict(type='tool_result', tool_use_id='effect', is_error=False, content='{}')]})]
                    ignored, conflict = assess(seal(events), [], Path(directory))
                    self.assertTrue(conflict)
                    self.assertEqual(ignored, {'denied-0'})
                    notice, = json.loads((Path(directory)/'read-notices.json').read_text())
                    self.assertEqual(notice['conversation'], conversation)

    def test_last_thread_option_controls_effect_identity(self):
        import shlex
        from cs.operator_read_notices import assess
        root, other = '<fixture@example.test>', '<other@example.test>'
        command = 'cs rpc emails.list_by_thread ' + shlex.quote(json.dumps({'thread_id':root}))
        for first, last, conflict in ((other, root, True), (root, other, False)):
            for flag in ('--thread-id ', '--thread-id=', '--thread '):
                with self.subTest(first=first, flag=flag), tempfile.TemporaryDirectory() as directory:
                    events = fixture(command=command)
                    effect = ('cs draft-reply fixture --thread-id ' + shlex.quote(first)
                              + ' ' + flag + shlex.quote(last))
                    events[-1:-1] = [
                        dict(type='assistant', message={'content':[dict(type='tool_use', name='Bash', id='effect', input={'command':effect})]}),
                        dict(type='user', message={'content':[dict(type='tool_result', tool_use_id='effect', is_error=False, content='{}')]})]
                    ignored, actual = assess(seal(events), [], Path(directory))
                    self.assertEqual(actual, conflict)
                    self.assertEqual(ignored, {'denied-0'})
        with tempfile.TemporaryDirectory() as directory:
            events = fixture(command=command)
            effect = ('cs draft-reply --thread-id ' + shlex.quote(other) + ' --thread-id ' + shlex.quote(root)
                      + ' -- ' + shlex.quote('--thread-id=' + other))
            events[-1:-1] = [
                dict(type='assistant', message={'content':[dict(type='tool_use', name='Bash', id='effect', input={'command':effect})]}),
                dict(type='user', message={'content':[dict(type='tool_result', tool_use_id='effect', is_error=False, content='{}')]})]
            ignored, conflict = assess(seal(events), [], Path(directory))
            self.assertTrue(conflict)
            self.assertEqual(ignored, {'denied-0'})

    def test_rpc_mutation_denials_keep_the_existing_failure(self):
        from cs.operator_health import native_read_failed
        from cs.operator_read_notices import assess
        for command in ('cs rpc drafts.send', 'cs rpc --timeout=10 emails.send',
                        'cs rpc tasks.complete --timeout 10'):
            with self.subTest(command=command), tempfile.TemporaryDirectory() as directory:
                events = fixture(command=command)
                self.assertIsNotNone(composition(events, producer()))
                ignored, conflict = assess(events, [], Path(directory))
                self.assertFalse(conflict)
                self.assertTrue(native_read_failed(events, ignored_errors=ignored))
                self.assertFalse((Path(directory)/'read-notices.json').exists())

    def test_last_assignment_selection_controls_read_identity(self):
        from cs.operator_read_notices import assess, conversation
        for command in ('cs assignment status --selected 1 --selected=2 --json',
                        'cs assignment status --selected=1 --sel 02 --json',
                        'cs --account first --account=second assignment status --selected 1 --selected 2 --json'):
            with self.subTest(command=command), tempfile.TemporaryDirectory() as directory:
                path = Path(directory)
                roots = ['<first@example.test>', '<second@example.test>']
                discovery = path/'discovery.json'
                discovery.write_text(json.dumps({'discovery':{'triage_workset':{'selected':[
                    {'thread_key':root} for root in roots]}}}))
                discovery.chmod(0o600)
                events = fixture(command=command)
                events[-1:-1] = [
                    dict(type='assistant', message={'content':[dict(type='tool_use', name='Bash', id='effect',
                        input={'command':"cs draft-reply fixture --thread-id '<second@example.test>'"})]}),
                    dict(type='user', message={'content':[dict(type='tool_result', tool_use_id='effect', is_error=False, content='{}')]})]
                ignored, conflict = assess(seal(events), [], path)
                self.assertTrue(conflict)
                self.assertEqual(ignored, {'denied-0'})
                notice, = json.loads((path/'read-notices.json').read_text())
                self.assertEqual(notice['conversation'], roots[1])
        self.assertEqual(conversation(['tasks','create','--email','first@example.test','--email=second@example.test']),
                         'second@example.test')

    def test_joined_rpc_refusal_does_not_count_as_an_effect(self):
        from cs.operator_health import native_read_failed
        from cs.operator_read_notices import assess
        for method in ('preparation.status', 'drafts.send'):
            with self.subTest(method=method), tempfile.TemporaryDirectory() as directory:
                events = fixture(command='cs dossier fixture@example.test')
                command = 'cs rpc ' + method
                events[-1:-1] = [
                    dict(type='assistant', message={'content':[dict(type='tool_use', name='Bash', id='refused', input={'command':command})]}),
                    dict(type='user', message={'content':[dict(type='tool_result', tool_use_id='refused', is_error=True,
                        content='Exit code 3\nMethod not allowed in a scheduled agent run')]})]
                seal(events)
                proof = {'tool_use_id':'refused','kind':'method_refused','scope':{'method':method,'argv':['rpc',method]},
                         'session_id':events[-1]['session_id'],'command_digest':hashlib.sha256(command.encode()).hexdigest(),
                         'exit_code':3}
                ignored, conflict = assess(events, [proof], Path(directory))
                self.assertFalse(conflict)
                self.assertEqual(ignored, {'denied-0'})
                self.assertFalse(native_read_failed(events, [proof], ignored_errors=ignored))
                self.assertTrue(native_read_failed(events, [], ignored_errors=ignored))
                notices = json.loads((Path(directory)/'read-notices.json').read_text())
                self.assertEqual(len(notices), 2)
                self.assertEqual(notices[0]['conversation'], 'fixture@example.test')
                self.assertEqual((notices[1]['method'], notices[1]['reason'], notices[1]['tool_use_id']),
                                 (method, 'method_refused', 'refused'))

    def test_llm_models_denial_is_a_read_notice(self):
        from cs.operator_health import native_read_failed
        from cs.operator_read_notices import assess
        for suffix in ('llm models', 'llm models --refresh'):
            with self.subTest(suffix=suffix), tempfile.TemporaryDirectory() as directory:
                events = fixture(command='cs ' + suffix)
                self.assertIsNotNone(composition(events, producer()))
                ignored, conflict = assess(events, [], Path(directory))
                self.assertFalse(conflict)
                self.assertFalse(native_read_failed(events, ignored_errors=ignored))
                notice, = json.loads((Path(directory)/'read-notices.json').read_text())
                self.assertEqual((notice['command'], notice['reason']), ('llm','permission_denied'))

    def test_multiline_task_effect_keeps_failed_read_binding(self):
        import shlex
        from cs.operator_read_notices import assess, parts
        root = '<fixture@example.test>'
        command = 'cs rpc emails.list_by_thread ' + shlex.quote(json.dumps({'thread_id':root}))
        task = ('.venv/bin/python -m cs tasks create --email fixture@example.test --title "Fixture" '
                + chr(92) + chr(10) + '  --event-id ' + shlex.quote('<message@example.test>')
                + ' --thread-id ' + shlex.quote(root))
        for effect in (task, 'cs memory\n' + task, 'cs memory # comment\n' + task,
                       'cs memory;\n' + task):
            with self.subTest(effect=effect), tempfile.TemporaryDirectory() as directory:
                events = fixture(command=command)
                events[-1:-1] = [
                    dict(type='assistant', message={'content':[dict(type='tool_use', name='Bash', id='effect', input={'command':effect})]}),
                    dict(type='user', message={'content':[dict(type='tool_result', tool_use_id='effect', is_error=False, content='{}')]})]
                ignored, conflict = assess(seal(events), [], Path(directory))
                self.assertEqual(ignored, {'denied-0'})
                self.assertTrue(conflict)
        from cs.operator_health import native_read_failed
        events = fixture(command=command.replace('rpc ', 'rpc ' + chr(92) + chr(10) + ' '))
        self.assertIsNotNone(composition(events, producer()))
        with tempfile.TemporaryDirectory() as directory:
            ignored, conflict = assess(events, [], Path(directory))
            self.assertFalse(conflict)
            self.assertFalse(native_read_failed(events, ignored_errors=ignored))
            notice, = json.loads((Path(directory)/'read-notices.json').read_text())
            self.assertEqual(notice['conversation'], root)
        literal = 'first' + chr(92) + chr(10) + 'second'
        self.assertEqual(parts("cs tasks create --title '" + literal + "' --email fixture@example.test"),
                         [['tasks','create','--title',literal,'--email','fixture@example.test']])
        self.assertEqual(parts('cs tasks create --title "' + literal + '" --email fixture@example.test'),
                         [['tasks','create','--title','firstsecond','--email','fixture@example.test']])

    def test_every_required_component(self):
        base = fixture()
        cases = []
        for i in (5, 9):
            changed = copy.deepcopy(base); del changed[i]; cases.append(changed)
        for i in (5, 8, 9, 10):
            changed = copy.deepcopy(base); changed[i]['session_id'] = 'foreign'; cases.append(changed)
        for key in ('tool_use_id', 'uuid', 'session_id'):
            changed = copy.deepcopy(base); del changed[8][key]; cases.append(changed)
        changed = copy.deepcopy(base); changed[8]['tool_use_id'] = 'foreign'; cases.append(changed)
        changed = copy.deepcopy(base); changed[9]['message']['content'][0]['is_error'] = False; cases.append(changed)
        changed = copy.deepcopy(base); changed.insert(9, dict(base[8], uuid='duplicate')); cases.append(changed)
        changed = copy.deepcopy(base); changed[-1]['permission_denials'][0]['tool_use_id'] = 'foreign'; cases.append(changed)
        for position in (6, 8, 10):
            changed = copy.deepcopy(base); changed.insert(position, dict(type='system', subtype='task_started', task_id='evil', run_id='evil', tool_use_id='denied-0', task_type='local_bash', is_backgrounded=False, session_id='session', uuid='evil')); cases.append(changed)
        for i, events in enumerate(cases):
            with self.subTest(case=i): self.assertIsNone(composition(events, producer()))

    def test_a_refusal_of_any_reason_and_shape_is_accepted(self):
        base = fixture()
        for i, key, value in [(8, 'decision_reason_type', 'rule'), (8, 'decision_reason', 'other'),
                (8, 'message', 'other'), (8, 'extra', True), (9, 'tool_result_meta', []),
                (9, 'tool_use_result', 'other'), (-1, 'permission_denials', [])]:
            changed = copy.deepcopy(base); changed[i][key] = value
            with self.subTest(index=i, key=key):
                self.assertIsNotNone(composition(changed, producer()))
        without_event = [e for e in base if e.get('subtype') not in ('permission_denied', 'permission_check_status')]
        self.assertIsNotNone(composition(without_event, producer()))
        changed = copy.deepcopy(base); changed[5]['message']['content'][0]['input']['timeout'] = 1
        for row in changed[-1]['permission_denials']: row['tool_input']['timeout'] = 1
        self.assertIsNotNone(composition(changed, producer()))

    def test_automatic_output_keeps_unknown_metadata(self):
        events = constructed('automatic', True)
        result = next(e for e in events if e['type'] == 'user')
        result['tool_use_result'].update(persistedOutputPath='/opaque/output', unknown_future_field=True)
        self.assertIsNotNone(composition(events, producer()))

    def test_mandatory_context_and_effect_consumers(self):
        from cs.operator_health import inspection_failure
        events = fixture()
        self.assertEqual(inspection_failure(events, {}, []), 'execution_phase_incomplete')
        phases = [dict(phase=phase) for phase in ['identity','configuration','tasks','discovery','review','campaigns']]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)/'discovery.json'
            path.write_text(json.dumps(dict(discovery={},exit_code=0)))
            path.chmod(0o600)
            self.assertEqual(inspection_failure(events,dict(directory=directory),phases), 'execution_phase_incomplete')
            events = fixture(command='.venv/bin/python -m cs unanswered --days 7 --json')
            self.assertEqual(inspection_failure(events,dict(directory=directory),phases), 'execution_phase_incomplete')
            events = fixture(command='.venv/bin/python -m cs draft-reply x')
            self.assertEqual(inspection_failure(events,dict(directory=directory),phases), 'execution_operation_failed')

    def test_genuine_prospective_boundaries_only(self):
        from cs.operator_health import native_read_failed
        from cs.operator_recovery import Attempt
        for case,relative,supervisor,denial_index in [(C33,'native-preserved/cafe/native-stream.jsonl','cafe-operator.supervisor.json',1537),
                (C34,'native-preserved/native-stream.jsonl','mrcall-operator.supervisor.json',627)]:
            path=case/relative
            if not path.exists(): self.skipTest('Private genuine capture unavailable: '+str(path))
            raw=path.read_bytes()
            events=[json.loads(line) for line in raw.splitlines()]
            before=copy.deepcopy(events)
            receipt=json.loads((case/supervisor).read_text())[-1]
            actual=composition(events,receipt['native_producer'])
            self.assertIsNotNone(actual)
            self.assertEqual(events,before)
            self.assertEqual(actual['proof']['denied_tool_count'],1)
            self.assertEqual(actual['proof']['optional_nonexecution_denials'][0]['denial_index'],denial_index)
            self.assertIs(Attempt(0,events,ordinary_native=True,native_producer=receipt['native_producer']).result,events[-1])
            self.assertEqual(native_read_failed(events, receipt['business_read_proofs'], discovery_proven=True), case == C34)
            self.assertEqual(path.read_bytes(),raw)


if __name__=='__main__': unittest.main()
