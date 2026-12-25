"""Constructed read controls with real local subprocess ancestry and private capture."""
import copy
import hashlib
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest
import uuid
from unittest.mock import patch

from cs import operator_discovery_receipt as transport
from cs import operator_read_outcomes as outcomes

ROOT = '<read@example.test>'


def projection(root=ROOT):
    return dict(version=1, actor_uid='owner', space_id='space', thread_key=root,
        authoritative_thread_key=root, component_thread_keys=[root], component_scope_present=False,
        source_owner_uid='owner', complete=False, state='conflict', hold_auto_reply=True, task=None,
        events=[], covered_inbound=[], current_inbound=[], current_message_ids=[], covered_message_ids=[],
        reply_evidence=[], reason='RFC_ANCESTRY_CONFLICT')


class ReadOutcomeTests(unittest.TestCase):
    def test_actual_refusal_reason_reaches_run(self):
        from types import SimpleNamespace
        from cs import assignment_cli, task_assignment, config, operator_workset
        from cs import operator_read_notices as notices
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)
            argv=['assignment','status',ROOT,'--json']
            event={'message':{'content':[{'type':'tool_use','name':'Bash','id':'request',
                'input':{'command':'cs '+shlex.join(argv)}}]}}
            result={'message':{'content':[{'type':'tool_result','tool_use_id':'request',
                'is_error':True,'content':'Exit code 3\nrefused'}]}}
            settings=config.Settings(_env_file=(),engine_owner_uid='owner')
            value=projection() | {'state':'unknown','reason':'REPLY_SOURCE_UNAVAILABLE',
                'reply_evidence':[{'complete':False,'judgement':'UNKNOWN','reason':'SENT_REPLY_NOT_SYNCED'}]}
            with patch.dict(os.environ, {'CS_OPERATOR_HEALTH_CONTEXT':json.dumps({'directory':directory,'nonce':'a'*32,'owner_uid':'owner'})}), patch.object(config,'load',return_value=settings), patch.object(operator_workset,'require_root'), patch.object(task_assignment,'project',return_value=value), patch.object(sys,'argv',['cs',*argv]):
                self.assertEqual(assignment_cli.run(SimpleNamespace(assignment_action='status',thread_key=ROOT,json=True)),3)
            notices.assess([event,result],[],path)
            rows=json.loads((path/'read-notices.json').read_text())
            self.assertEqual(len(rows),1)
            self.assertEqual(rows[0]['reason'],'SENT_REPLY_NOT_SYNCED')
            self.assertEqual(rows[0]['tool_use_id'],'request')

    def test_successful_assignment_holds_are_named_in_the_run(self):
        from types import SimpleNamespace
        from cs import assignment_cli, task_assignment, config, operator_workset
        from cs import operator_read_notices as notices
        for selected in (None, 3):
            with self.subTest(selected=selected), tempfile.TemporaryDirectory() as directory:
                path = Path(directory)
                argv = ['assignment', 'status', ROOT, '--json'] if selected is None else [
                    'assignment', 'status', '--selected', str(selected), '--json']
                value = projection() | {'complete': True, 'state': 'assigned', 'reason': 'HUMAN_ASSIGNMENT_ACTIVE',
                    'task': {'state': 'assigned', 'thread_key': ROOT, 'assignee_uid': 'owner', 'creator_uid': 'owner',
                             'revision': 1, 'id': 'assignment', 'space_id': 'space'}}
                settings = config.Settings(_env_file=(), engine_owner_uid='owner')
                context = {'directory': directory, 'nonce': 'a'*32, 'owner_uid': 'owner'}
                with patch.dict(os.environ, {'CS_OPERATOR_HEALTH_CONTEXT': json.dumps(context)}), \
                     patch.object(config, 'load', return_value=settings), \
                     patch.object(operator_workset, 'require_root'), \
                     patch.object(operator_workset, 'selected_root', return_value=ROOT), \
                     patch.object(operator_workset, 'complete_root') as complete, \
                     patch.object(task_assignment, 'project', return_value=value), \
                     patch.object(sys, 'argv', ['cs', *argv]):
                    self.assertEqual(assignment_cli.run(SimpleNamespace(assignment_action='status',
                        thread_key=ROOT if selected is None else None, selected=selected, json=True)), 0)
                complete.assert_called_once_with(settings, ROOT, 'assignment_hold')
                receipt, = path.glob('read-hold-*.json')
                notice = json.loads(receipt.read_text())
                self.assertEqual(notice, {'command': 'assignment', 'conversation': ROOT,
                                         'exit_code': 0, 'reason': 'HUMAN_ASSIGNMENT_ACTIVE'})
                self.assertEqual(notices.assess([], [], path), (set(), False))
                self.assertEqual(json.loads((path/'read-notices.json').read_text()),
                                 [{**notice, 'tool_use_id': None}])

    def test_aggregate_retains_finite_projection_refusal(self):
        from cs.operator_read_notices import projection_reason
        value = {'reason': 'assignment account scope unreadable: peer account: PROJECTION_SOURCE_UNAVAILABLE'}
        self.assertEqual(projection_reason(value), 'PROJECTION_SOURCE_UNAVAILABLE')
        value = {'reason': 'assignment account scope unreadable: peer account: AMBIGUOUS_RFC_ANCESTOR_IDENTITY',
                 'reply_evidence': [{'complete': False, 'judgement': 'UNKNOWN', 'reason': 'SOURCE_UNAVAILABLE'}]}
        self.assertEqual(projection_reason(value), 'AMBIGUOUS_RFC_ANCESTOR_IDENTITY')

    def test_third_and_fourth_selected_read_receipts(self):
        from cs import operator_read_notices as notices
        for position in (3, 4, 8):
            argv = ['assignment', 'status', '--selected', str(position), '--json']
            self.assertEqual(outcomes.command_scope('.venv/bin/python -m cs ' + ' '.join(argv))['position'], position)
            self.assertEqual(notices.conversation(argv), f'selected:{position}')
            self.assertEqual(notices.target(f'selected:{position}'), f'selected:{position}')
        self.assertIsNone(outcomes.command_scope('.venv/bin/python -m cs assignment status --selected 9 --json'))

    def test_single_quoted_dollar_in_assignment_root(self):
        root = '<first$part@example.test>'
        prefix = '.venv/bin/python -m cs assignment status '
        command = prefix + shlex.quote(root) + ' --json'
        self.assertEqual(outcomes.command_scope(command)['thread_key'], root)
        self.assertIsNone(outcomes.command_scope(prefix + '"' + root + '" --json'))
        self.assertIsNone(outcomes.command_scope(prefix + root + ' --json'))
        self.assertIsNone(outcomes.command_scope(command + ' extra'))
        self.assertIsNone(outcomes.command_scope('.venv/bin/python -m cs history ' + shlex.quote(root)))

    def test_finite_scope_and_projection(self):
        command = '.venv/bin/python -m cs assignment status ' + shlex.quote(ROOT) + ' --json'
        self.assertEqual(outcomes.command_scope(command)['exit_code'], 3)
        for value in ['cs assignment status ' + ROOT + ' --json', command + ' && true',
                      command + ' --json', '.venv/bin/python -m cs assignment status --json',
                      '.venv/bin/python -m cs draft-send ' + shlex.quote(ROOT)]:
            self.assertIsNone(outcomes.command_scope(value))
        self.assertTrue(outcomes.assignment_hold(projection(), 'owner', ROOT))
        for key, value in [('actor_uid','foreign'), ('source_owner_uid','foreign'), ('complete',True),
                           ('hold_auto_reply',False), ('state','unknown'), ('task',{})]:
            changed = projection(); changed[key] = value
            self.assertFalse(outcomes.assignment_hold(changed, 'owner', ROOT))
        self.assertFalse(outcomes.assignment_hold(projection(), 'owner', '<other@example.test>'))
        member = projection()
        member.update(state='needs-assignment',reason='NEEDS_HUMAN_VERIFICATION',reply_evidence=[dict(
            version=1,actor_uid='owner',space_id='space',thread_key=ROOT,complete=True,
            judgement='MEMBER_ACTIVITY_REQUIRES_HUMAN_VERIFICATION',reason='NEEDS_HUMAN_VERIFICATION',
            source_id='source',digest='a'*64,source=dict(actor_uid='owner',thread_key=ROOT,message_id=ROOT,
                observation_only=True,mailbox_id='mailbox',provider=dict(folder='Sent',uidvalidity=1,uid=2),
                route_digest='b'*64,raw_header_digest='c'*64))])
        self.assertTrue(outcomes.assignment_hold(member,'owner',ROOT))
        peer = copy.deepcopy(member)
        peer['reason'] = 'peer reply requires explicit human verification and assignment'
        peer['reply_evidence'][0]['actor_uid'] = 'peer'
        peer['reply_evidence'][0]['source']['actor_uid'] = 'peer'
        self.assertTrue(outcomes.assignment_hold(peer,'owner',ROOT,{'colleague':'peer'}))
        self.assertFalse(outcomes.assignment_hold(peer,'owner',ROOT,{'colleague':'foreign'}))
        self.assertFalse(outcomes.assignment_hold(peer,'owner',ROOT))
        for key, value in [('complete',False),('actor_uid','foreign'),('space_id','foreign'),
                           ('thread_key','<foreign@example.test>'),('judgement','UNKNOWN'),('digest','bad')]:
            changed = copy.deepcopy(member); changed['reply_evidence'][0][key]=value
            self.assertFalse(outcomes.assignment_hold(changed,'owner',ROOT))
        for key, value in [('actor_uid','foreign'),('observation_only',False),('message_id','<foreign@example.test>'),
                           ('provider',dict(folder='Sent',uidvalidity=True,uid=2)),('raw_header_digest','bad')]:
            changed = copy.deepcopy(member); changed['reply_evidence'][0]['source'][key]=value
            self.assertFalse(outcomes.assignment_hold(changed,'owner',ROOT))

    def test_method_refused_scope(self):
        refused = ('rpc preparation.unpause', 'rpc preparation.status \'{}\'', 'rpc made.up --timeout 5',
                   '--account x rpc drafts.send \'{"draft_id": "<a@b>"}\'', 'rpc --timeout=5 chat.send')
        for prefix in ('.venv/bin/python -m cs ', '.venv/bin/python3 -m cs ', '.venv/bin/cs ', 'cs '):
            for rest in refused:
                scope = outcomes.command_scope(prefix + rest)
                self.assertEqual((scope['kind'], scope['exit_code']), ('method_refused', 3), prefix + rest)
                self.assertEqual(scope['argv'], shlex.split(rest))
            for rest in ('rpc tasks.list', 'rpc emails.list_by_thread \'{}\'', 'rpc preparation.status --help',
                         'rpc preparation.status && true', 'rpc preparation.status | cat',
                         'rpc preparation.status > out', 'rpc preparation.status "$X"', 'preparation status'):
                scope = outcomes.command_scope(prefix + rest)
                self.assertNotEqual((scope or {}).get('kind'), 'method_refused', prefix + rest)

    def test_absence_requires_complete_bound_mailbox_scope(self):
        for command in ('.venv/bin/python -m cs contacted contact@example.test --days 14',
                        '.venv/bin/python -m cs history contact@example.test --json'):
            scope = outcomes.command_scope(command)
            value = dict(owner_uid='owner',kind=scope['kind'],contact=scope['contact'],window=scope['window'],
                query=scope['query'],configured=dict(operator_mailbox='owner@example.test',account_map={},read_mailboxes=[]),
                fanout=dict(rows=[],scope=dict(read=['owner@example.test'],unreadable=[],skipped=[],complete=True),note=None))
            self.assertTrue(outcomes.absence(value,scope,'owner'))
            for field, replacement in [('owner_uid','foreign'),('contact','foreign@example.test'),
                                       ('query',dict(contact='contact@example.test',directions=['in'],days=14))]:
                changed = copy.deepcopy(value); changed[field] = replacement
                self.assertFalse(outcomes.absence(changed,scope,'owner'))
            for field, replacement in [('read',[]),('unreadable',[dict(address='other@example.test')]),
                                       ('complete',False),('read',['owner@example.test','owner@example.test'])]:
                changed = copy.deepcopy(value); changed['fanout']['scope'][field] = replacement
                self.assertFalse(outcomes.absence(changed,scope,'owner'))
            changed = copy.deepcopy(value); changed['fanout']['rows'] = [dict(subject='present')]
            self.assertFalse(outcomes.absence(changed,scope,'owner'))
            changed = copy.deepcopy(value); changed['fanout']['note'] = 'UNKNOWN'
            self.assertFalse(outcomes.absence(changed,scope,'owner'))

    def _real_control(self, case):
        repeat = {'method_refused_twice': 2, 'method_refused_9': 9, 'method_refused_16': 16,
                  'method_refused_17': 17}.get(case, 1)
        repo = Path(__file__).resolve().parents[1]
        position = {'slot_one': 1, 'slot_two': 2, 'slot_three': 3, 'slot_four': 4}.get(case)
        roots = ['<a$root@example.test>', '<b-long-' + 'x' * 64 + '@example.test>', '<c@example.test>', '<d@example.test>']
        expected_projection = projection(roots[position - 1]) if position else projection()
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary); root.chmod(0o700)
            refused = case.startswith('method_refused')
            if position or case in ('deferral','search_deferral'):
                state = root
                root = state / 'operator-runs' / 'run-control'
                root.mkdir(mode=0o700, parents=True)
                root.parent.chmod(0o700)
                (state / 'operator-workset').mkdir(mode=0o700)
            binary = root / 'versions' / 'offline-read-control'
            binary.parent.mkdir(); shutil.copyfile(Path(sys.executable).resolve(), binary); binary.chmod(0o700)
            digest = hashlib.sha256(binary.read_bytes()).hexdigest()
            (root / '.venv').symlink_to(Path(sys.prefix), target_is_directory=True)
            code = 3 if position or refused or case in ('assignment','deferral','search_deferral') else 1
            (root / 'cs.py').write_text('''import os,sys,json
from types import SimpleNamespace
from unittest.mock import patch
sys.path=[p for p in sys.path if p not in ('',os.getcwd())]
from cs import assignment_cli,cli,mailboxes,operator_discovery_receipt as transport
from cs.config import Settings
transport.CLAUDE_VERSION=os.environ['CONTROL_VERSION']
transport.CLAUDE_SHA256=os.environ['CONTROL_DIGEST']
value=json.loads(os.environ['CONTROL_VALUE'])
case=os.environ['CONTROL_CASE']
if case=='contacted_script_refusal':
 case='method_refused' if 'rpc' in sys.argv else 'contacted'
if case.startswith('slot_'):
 import argparse
 settings=SimpleNamespace(engine_owner_uid='owner',state_dir=os.environ['CONTROL_STATE'])
 parser=argparse.ArgumentParser()
 assignment_cli.register(parser.add_subparsers(required=True))
 args=parser.parse_args()
 with patch.object(assignment_cli.config,'load',return_value=settings),patch.object(assignment_cli.authority,'project',return_value=value) as project:
  result=args.func(args)
  project.assert_called_once_with(settings,value['thread_key'])
  raise SystemExit(result)
if case in ('deferral','search_deferral'):
 from cs.operator_workset import require_contact, OutsideSelectedWorkset
 from cs.operator_read_outcomes import capture_workset_deferral
 settings=SimpleNamespace(engine_owner_uid='owner',state_dir=os.environ['CONTROL_STATE'])
 if case == 'search_deferral':
  with patch.object(cli.config,'load',return_value=settings),patch.object(cli.rpc,'call_sync',side_effect=AssertionError('RPC forbidden')):
   raise SystemExit(cli.cmd_rpc(SimpleNamespace(method='emails.search',params=sys.argv[3],timeout=30)))
 try:require_contact(settings,'excluded@example.test',typed_exclusion=True)
 except OutsideSelectedWorkset as exc:
  capture_workset_deferral(settings,exc.value)
  print('Scheduled work deferred outside selected workset',file=sys.stderr)
  raise SystemExit(3)
 raise SystemExit(99)
if case.startswith('method_refused'):
 settings=Settings(engine_owner_uid='owner',email_address='owner@example.test')
 with patch.object(cli.config,'load',return_value=settings),patch.object(cli.rpc,'call_sync',side_effect=AssertionError('RPC forbidden')):
  raise SystemExit(cli.main(sys.argv[3:] if sys.argv[1]=='-m' else sys.argv[1:]))
if case != 'assignment':
 settings=Settings(engine_owner_uid='owner',email_address='owner@example.test')
 fan=mailboxes.Fanout([],['owner@example.test'],[])
 with patch.object(cli.config,'load',return_value=settings),patch.object(mailboxes,'sent_to_here',return_value=fan),patch.object(mailboxes,'sent_to_across',return_value=fan),patch.object(mailboxes,'inbound_since_across',return_value=fan):
  args=SimpleNamespace(email='contact@example.test',days=14,json=case=='history_json')
  raise SystemExit(cli.cmd_contacted(args) if case=='contacted' else cli.cmd_history(args))
with patch.object(assignment_cli.config,'load',return_value=SimpleNamespace(engine_owner_uid='owner')),patch.object(assignment_cli.authority,'project',return_value=value):
 raise SystemExit(assignment_cli.run(SimpleNamespace(assignment_action='status',thread_key=sys.argv[3],json=True)))
''')
            command = ('.venv/bin/python -m cs assignment status ' + shlex.quote(ROOT) + ' --json'
                       if case == 'assignment' else '.venv/bin/python -m cs contacted contact@example.test --days 14'
                       if case.startswith('contacted') else '.venv/bin/python -m cs history contact@example.test'
                       + (' --json' if case == 'history_json' else ''))
            if case in ('deferral','search_deferral'):
                command = ('.venv/bin/python -m cs rpc emails.search ' + shlex.quote(json.dumps(dict(query='excluded@example.test',limit=5))) if case == 'search_deferral' else '.venv/bin/python -m cs dossier excluded@example.test')
            if refused:
                command = ('.venv/bin/python -m cs rpc preparation.status' if case != 'method_refused_spelled'
                           else '.venv/bin/python3 -m cs --account=other rpc tasks.assignment.get '
                           + shlex.quote(json.dumps(dict(thread_key=ROOT))) + ' --timeout 5')
            if case == 'history_json':
                command = command.replace('contact@example.test', '"contact@example.test"')
            if position:
                command = f'.venv/bin/python -m cs assignment status --selected {position} --json'
            marker = '/tmp/claude-' + uuid.uuid4().hex + '-cwd'
            wrapper = transport.CLEANUP + ' && eval ' + shlex.quote(command) + ' < /dev/null && pwd -P >| ' + marker
            supervisor = {k:transport.proc(os.getpid())[k] for k in ('pid','started_ticks')}
            context = dict(directory=str(root), nonce='a'*32, supervisor=supervisor, owner_uid='owner', workset_enabled=False)
            if case in ('deferral','search_deferral'):
                context['workset_enabled'] = True
                def hashed(v):
                    return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':')).encode()).hexdigest()
                run = dict(digest='b'*64,selected=[hashed('<selected@example.test>')],contacts=[hashed('selected@example.test')])
                reservation = dict(nonce=context['nonce'],owner_uid='owner',**run)
                for path,value in [(root/'workset-reserved.json',reservation),(state/'operator-workset/cursor.json',dict(version=1,owner=hashed('owner'),order=1,roots={hashed('<selected@example.test>'):dict(revision='c'*64,order=1)},runs={hashed(context['nonce']):run}))]:
                    path.write_text(json.dumps(value));path.chmod(0o600)
            env = dict(os.environ, HOME=str(root), CONTROL_STATE=str(root.parent.parent), PYTHONPATH=str(repo), PYTHONHOME=sys.base_prefix,
                       CS_OPERATOR_HEALTH_CONTEXT=json.dumps(context), CONTROL_VERSION=binary.name,
                       CONTROL_DIGEST=digest, CONTROL_VALUE=json.dumps(expected_projection), CONTROL_WRAPPER=wrapper, CONTROL_CASE=case,
                       CONTROL_REPEAT=str(repeat))
            if case == 'method_refused_spelled':
                env['CS_ACCOUNTS'] = 'other:another-owner'
            if position:
                context['workset_enabled'] = True
                env['CS_OPERATOR_HEALTH_CONTEXT'] = json.dumps(context)
                env['CONTROL_SELECTION'] = json.dumps(roots)
                env['CONTROL_FIXTURE'] = """import os,json,sys
from types import SimpleNamespace
from cs import operator_workset as w, operator_health as h
s=SimpleNamespace(engine_owner_uid='owner',state_dir=os.environ['CONTROL_STATE'])
w.observe(s,'tasks',[])
w.observe(s,'review',{'drafts':[],'drafts_notes':[]})
rows=[{'thread_key':root,'email':f'fixture{i}@example.test','last_inbound_date':date,'_workset_revision':w._hash(root)}
      for i,(root,date) in enumerate(zip(json.loads(os.environ['CONTROL_SELECTION']),('2026-10-17','2026-10-20','2026-10-18','2026-10-19')))]
d={'open':rows,'resumed':[],'human_work':[],'assignment_audit':[],'escalated':[],'assignment_incomplete':False,'read_incomplete':None}
d['triage_workset']=w.reserve(s,d)
sys.argv=['fixture']+h.ARGV
h.capture((json.dumps(d,indent=2)+'\\n').encode(),d,0,'owner')
"""
            if case == 'contacted_script_refusal':
                (root / 'attempt.sh').write_text('.venv/bin/python -m cs rpc preparation.status\n')
                env['CONTROL_SCRIPT'] = (transport.CLEANUP + " && eval 'bash attempt.sh' < /dev/null && pwd -P >| "
                                         + marker)
            for key in list(env):
                if key.startswith('CS_OPERATOR_ACCEPTANCE'):
                    env.pop(key)
            driver = '''import subprocess,os,sys
print('READY',flush=True)
sys.stdin.readline()
env=dict(os.environ);env.pop('PYTHONHOME',None)
if 'CONTROL_FIXTURE' in env:
 subprocess.run([os.path.abspath('.venv/bin/python'),'-c',env['CONTROL_FIXTURE']],env=env,cwd=env['PYTHONPATH'],check=True)
if 'CONTROL_SCRIPT' in env:
 subprocess.run(['/bin/bash','-c',env['CONTROL_SCRIPT']],env=env,capture_output=True)
 Path=__import__('pathlib').Path; Path(env['CONTROL_SCRIPT'].rsplit(' ',1)[1]).unlink(missing_ok=True)
for _ in range(int(env['CONTROL_REPEAT'])):
 p=subprocess.run(['/bin/bash','-c',os.environ['CONTROL_WRAPPER']],env=env,capture_output=True)
sys.stdout.buffer.write(p.stdout);sys.stdout.buffer.flush()
sys.stderr.buffer.write(p.stderr);sys.stderr.buffer.flush()
sys.exit(p.returncode)
'''
            with patch.object(transport,'CLAUDE_VERSION',binary.name), patch.object(transport,'CLAUDE_SHA256',digest), patch.dict(os.environ,env,clear=True):
                pinned = transport.pin_native(str(binary)); self.assertIsNotNone(pinned)
                with subprocess.Popen([str(binary),'-c',driver],cwd=root,env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE) as child:
                    self.assertEqual(child.stdout.readline(), b'READY\n')
                    live = transport.proc(child.pid)
                    identity = {k:live[k] for k in ('pid','started_ticks')}
                    producer = transport.bind_native(pinned,identity)
                    stdout, stderr = child.communicate(b'continue\n',timeout=15 * repeat)
                    self.assertEqual(child.returncode,code,stderr.decode())
                Path(marker).unlink(missing_ok=True)
                if case in ('deferral','search_deferral'):
                    self.assertEqual(stdout,b'')
                    self.assertEqual(stderr,outcomes.workset_deferral_output(outcomes.command_scope(command)))
                    # Native result joins stderr for this CLI; historical stdout remains unchanged.
                    stdout = stderr
                elif refused:
                    self.assertEqual(stdout,b'')
                    self.assertEqual(stderr.decode(), outcomes.METHOD_REFUSED + '\n')
                    stdout = stderr
                elif position:
                    self.assertEqual(json.loads(stdout), expected_projection)
                    self.assertEqual(stderr, b'')
                else:
                    baseline_env = dict(env); baseline_env.pop('CS_OPERATOR_HEALTH_CONTEXT'); baseline_env.pop('PYTHONHOME',None)
                    baseline = subprocess.run(['/bin/bash','-c',wrapper],cwd=root,env=baseline_env,capture_output=True,timeout=15)
                    self.assertEqual(baseline.returncode,code,baseline.stderr.decode())
                    expected = baseline.stdout
                    self.assertEqual(stdout,expected); self.assertEqual(stderr,b'')
                notes = list((root/'business-reads').glob('failure-*.json'))
                self.assertEqual(len(notes), 1 if case == 'contacted_script_refusal' else 0)
                paths = [p for p in (root/'business-reads').glob('*.json') if p not in notes]
                self.assertEqual(len(paths),repeat)
                full = 'Exit code ' + str(code) + '\n' + stdout.decode()
                output = full.rstrip()
                if case in ('deferral','search_deferral'):
                    actual_render = json.loads((repo/'tests/fixtures/workset_deferral_native_render.json').read_text())
                    if case == 'deferral':
                        self.assertEqual(full,actual_render['native_content']+'\n')
                        self.assertEqual(output,actual_render['native_content'])
                        self.assertEqual('Error: '+output,actual_render['native_metadata'])
                events = [dict(type='system',subtype='init',session_id='session'),
                    dict(type='assistant',session_id='session',message={'content':[dict(type='tool_use',id='tool',name='Bash',input={'command':command})]}),
                    dict(type='user',session_id='session',tool_use_result='Error: '+output,message={'content':[dict(type='tool_result',tool_use_id='tool',is_error=True,content=output)]}),
                    dict(type='result',session_id='session',is_error=False,terminal_reason='completed')]
                events[0]['claude_code_version'] = binary.name
                again = []
                for index in range(1, repeat):
                    pair = copy.deepcopy(events[1:3])
                    pair[0]['message']['content'][0]['id'] = f'again-{index}'
                    pair[1]['message']['content'][0]['tool_use_id'] = f'again-{index}'
                    again += pair
                events[3:3] = again
                for index, event in enumerate(events):
                    event['uuid'] = 'constructed-' + str(index)
                if repeat > 1:
                    from cs.operator_health import native_read_failed
                    proofs = outcomes.join(events,identity,'owner',producer)
                    if repeat > transport.REFUSAL_RECEIPTS:
                        self.assertEqual(proofs,[])
                        return
                    self.assertEqual(len({proof['tool_use_id'] for proof in proofs}),repeat)
                    self.assertFalse(native_read_failed(events,proofs))
                    from cs.operator_read_notices import assess
                    with tempfile.TemporaryDirectory() as directory:
                        self.assertEqual(assess(events, proofs, Path(directory)), (set(), False))
                        notices = json.loads((Path(directory)/'read-notices.json').read_text())
                        self.assertEqual({row['tool_use_id'] for row in notices}, {proof['tool_use_id'] for proof in proofs})
                        self.assertEqual(len(notices), repeat)
                    self.assertEqual(outcomes.join(events[:1]+events[3:],identity,'owner',producer),[])
                    return
                self.assertEqual(len(outcomes.join(events,identity,'owner',producer)),1)
                if position:
                    cursor_path = state / 'operator-workset' / 'cursor-v2.json'
                    raw = cursor_path.read_bytes()
                    cursor = json.loads(raw)
                    next(iter(cursor['runs'].values()))['selected'].reverse()
                    cursor_path.write_text(json.dumps(cursor))
                    self.assertEqual(outcomes.join(events,identity,'owner',producer),[])
                    cursor_path.write_bytes(raw)
                    original = paths[0].read_bytes()
                    changed = json.loads(original)
                    other = projection(roots[position % len(roots)])
                    changed['discovery']['projection'] = other
                    changed['output'] = json.dumps(other, ensure_ascii=False, indent=2) + '\n'
                    changed['output_length'] = len(changed['output'].encode())
                    changed['output_sha256'] = transport.sha(changed['output'].encode())
                    altered_events = copy.deepcopy(events)
                    altered_content = ('Exit code 3\n' + changed['output']).rstrip()
                    altered_events[2]['message']['content'][0]['content'] = altered_content
                    altered_events[2]['tool_use_result'] = 'Error: ' + altered_content
                    paths[0].write_text(json.dumps(changed))
                    self.assertEqual(outcomes.join(altered_events, identity, 'owner', producer), [])
                    paths[0].write_bytes(original)
                if case == 'assignment':
                    self.assertTrue(full.endswith('\n'))
                    native_output = output
                    for content, metadata in (
                            (native_output, full), (full, native_output), (full, full),
                            (full + '\n', full + '\n'),
                            (''.join(full.rsplit('\n', 2)), ''.join(full.rsplit('\n', 2))),
                            (native_output + ' ', native_output + ' '),
                            (native_output.replace('owner', 'foreign'), native_output.replace('owner', 'foreign'))):
                        with self.subTest(content=content, metadata=metadata):
                            changed = copy.deepcopy(events)
                            changed[2]['message']['content'][0]['content'] = content
                            changed[2]['tool_use_result'] = 'Error: ' + metadata
                            self.assertEqual(outcomes.join(changed,identity,'owner',producer),[])
                    events[2]['message']['content'][0]['content'] = native_output
                    events[2]['tool_use_result'] = 'Error: ' + native_output
                    self.assertEqual(len(outcomes.join(events,identity,'owner',producer)),1)
                from cs.operator_native_composition import composition
                events[0]['claude_code_version'] = binary.name
                events.insert(2, dict(type='system',subtype='task_started',session_id='session',
                    task_id='task',run_id='run',tool_use_id='tool',task_type='local_bash',is_backgrounded=False))
                events.insert(3, dict(type='system',subtype='task_notification',session_id='session',
                    task_id='task',run_id='run',tool_use_id='tool',status='failed'))
                events[-1].update(subtype='success',result_index=0,num_turns=1,safety_stops=0,origin=None)
                for index, event in enumerate(events):
                    event['uuid'] = 'constructed-' + str(index)
                lifecycle = composition(events,producer)
                self.assertIsNotNone(lifecycle)
                self.assertEqual(lifecycle['proof']['tasks'][0]['exit_code'],code)
                proofs = outcomes.join(events,identity,'owner',producer,lifecycle)
                self.assertEqual(len(proofs),1)
                self.assertEqual((proofs[0]['task_id'],proofs[0]['run_id']),('task','run'))
                from cs.operator_health import native_read_failed
                self.assertFalse(native_read_failed(events,proofs))
                self.assertTrue(native_read_failed(events))
                rpc_events = copy.deepcopy(events)
                rpc_events[1]['message']['content'][0]['input']['command'] = '.venv/bin/python -m cs rpc emails.list_by_thread \'{}\''
                self.assertTrue(native_read_failed(rpc_events,proofs))
                deferred = copy.deepcopy(events)
                deferred[4]['message']['content'][0]['content'] = 'Exit code 3\nScheduled work deferred outside selected workset' + ('\n' if case in ('deferral','search_deferral') else '')
                self.assertEqual(outcomes.join(deferred,identity,'owner',producer),[])
                for index in (2,3):
                    changed = copy.deepcopy(events); changed[index]['run_id']='foreign'
                    self.assertEqual(outcomes.join(changed,identity,'owner',producer,lifecycle),[])
                from cs import operator_recovery as recovery
                from types import SimpleNamespace
                attempt = recovery.Attempt(0,events,native_producer=producer,ordinary_native=True,health_context=context)
                destination = root / 'acceptance.json'
                with patch.dict(os.environ,{'CS_OPERATOR_ACCEPTANCE_RECEIPT':str(destination),
                        'CS_OPERATOR_ACCEPTANCE_NONCE':'b'*32}), patch.object(recovery.config,'load',
                        return_value=SimpleNamespace(engine_owner_uid='owner',founder_sweep_enabled=False)):
                    recovery._write_acceptance_receipt(attempt,identity)
                self.assertTrue(json.loads(destination.read_text())[-1]['clean_terminal'])
                self.assertEqual(len(attempt.business_read_proofs),1)
                if case == 'contacted_script_refusal':
                    # The run is recorded as completed; a needed read without a proof still fails it.
                    self.assertFalse(attempt.health_failure)
                    unproved = copy.deepcopy(events[1:-1])
                    unproved[0]['message']['content'][0].update(id='other', input={'command': command.replace('contact@', 'other@')})
                    unproved = [e for e in unproved if e.get('type') != 'system']
                    unproved[-1]['message']['content'][0]['tool_use_id'] = 'other'
                    self.assertTrue(native_read_failed(events[:-1] + unproved + events[-1:], proofs))
                if os.environ.get('CS_NATIVE_BUSINESS_READ_CONTROLS'):
                    export = Path(os.environ['CS_NATIVE_BUSINESS_READ_CONTROLS'])
                    controls = json.loads(export.read_text()) if export.exists() else []
                    controls.append(dict(case=case,qualification='Real local source-owned protocol child and constructed native events; no model/provider calls and not full operational acceptance',
                        receipt=json.loads(destination.read_text())[-1],events=events,lifecycle=lifecycle,context=context))
                    export.write_text(json.dumps(controls,indent=2)+'\n')
                    export.chmod(0o600)
                original = paths[0].read_bytes()
                for key, value in [('nonce','b'*32), ('owner_uid','foreign'), ('exit_code',1 if code == 3 else 3), ('output','changed')]:
                    changed = json.loads(original); changed[key]=value; paths[0].write_text(json.dumps(changed))
                    self.assertEqual(outcomes.join(events,identity,'owner',producer),[])
                for field in ('cli_identity','native_identity','supervisor_identity'):
                    changed = json.loads(original); changed[field]['started_ticks'] += 1
                    paths[0].write_text(json.dumps(changed))
                    self.assertEqual(outcomes.join(events,identity,'owner',producer,lifecycle),[])
                changed = json.loads(original); changed['argv'] = ['draft-send','foreign']
                paths[0].write_text(json.dumps(changed))
                self.assertEqual(outcomes.join(events,identity,'owner',producer,lifecycle),[])
                paths[0].write_bytes(original)
                duplicate = paths[0].parent / '1-1.json'
                duplicate.write_bytes(original); duplicate.chmod(0o600)
                self.assertEqual(outcomes.join(events,identity,'owner',producer,lifecycle),[])
                duplicate.unlink()
                changed = copy.deepcopy(events); changed[4]['message']['content'][0]['content'] += 'changed'
                self.assertEqual(outcomes.join(changed,identity,'owner',producer),[])
                changed = copy.deepcopy(events); changed[4]['session_id']='foreign'
                self.assertEqual(outcomes.join(changed,identity,'owner',producer),[])
                self.assertEqual(outcomes.join(events,identity,'foreign',producer),[])
                paths[0].chmod(0o644)
                self.assertEqual(outcomes.join(events,identity,'owner',producer),[])
                paths[0].chmod(0o600)
                backup = root / 'retained-capture.json'
                paths[0].rename(backup)
                paths[0].symlink_to(backup)
                self.assertEqual(outcomes.join(events,identity,'owner',producer,lifecycle),[])

    def test_failed_output_as_the_pinned_build_renders_it(self):
        recorded = json.loads((Path(__file__).parent / 'fixtures/native_error_render.json').read_text())
        self.assertEqual(recorded['claude_code_version'], transport.CLAUDE_VERSION)
        for case in recorded['cases']:
            with self.subTest(case=case):
                self.assertEqual(outcomes.native_error_content(1, case['stdout'] + case['stderr']), case['content'])

    def test_real_private_reads_without_acceptance_environment(self):
        for case in ('assignment','contacted','history','history_json','deferral','search_deferral','slot_one','slot_two','slot_three','slot_four',
                     'method_refused','method_refused_spelled','method_refused_twice',
                     'method_refused_9','method_refused_16','method_refused_17',
                     'contacted_script_refusal'):
            with self.subTest(case=case):
                self._real_control(case)


if __name__ == '__main__':
    unittest.main()
