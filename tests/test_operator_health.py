"""Real subprocess discovery transport and model-independent health notices."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest.mock import patch

from cs import operator_health as health, operator_recovery as recovery

# Fake emitters are not the reviewed build. An override keeps the clone copy out.
os.environ['CS_OPERATOR_NATIVE_BINARY'] = '/nonexistent/reviewed-build'
from cs.config import Settings
from cs.operational_inbox import record_notice as persist_notice, location

FAKE = '''#!/usr/bin/env python3
import json, os, subprocess, sys, shlex
if sys.argv[1:] == ['auth','status','--json']:
    print(json.dumps({'authMethod':'none'})); raise SystemExit(0)
if os.environ.get('NATIVE_CALLS'):
    with open(os.environ['NATIVE_CALLS'],'a') as stream: stream.write('model\\n')
if os.environ.get('HEALTH_CASE') != 'missing':
    code = """
import argparse,hashlib,json,os,sys
from unittest.mock import patch
from cs import cli,operator_health
from cs.config import Settings
value={'open':[], 'resumed':[], 'handled':[], 'escalated':[], 'human_work':[], 'assignment_audit':[], 'operational_fixture_discovery':[], 'read_incomplete':None, 'assignment_incomplete':False, 'assignments_unreadable':False}
case=os.environ.get('HEALTH_CASE')
if case=='unread_mailbox':
    # The end of a scheduled discovery whose sent mail could not be read.
    from cs import unanswered
    unanswered._record_unread_mailbox({'normal':False,'configuration':{'owner_uid':'owner'},'observation':{'inbound_complete':True,'sent_complete':False}})
    raise SystemExit(3)
if case in ('large','large_unread','partial','early_draft','early_chat','early_send','late_chat'): value['open']=[{'subject':'x'*1000,'thread_key':str(i)} for i in range(70)]
if case=='read_contact': value['open']=[{'thread_key':'outside','email':'contact@example.test','subject':'fixture'}]
if case=='human': value['human_work']=[{'assignment':{'complete':True,'hold_auto_reply':True,'state':'assigned'}}]
if case=='candidate':
    value['assignment_incomplete']=True
    value['human_work']=[{'assignment':{'complete':False,'hold_auto_reply':True,'state':'needs-assignment'}}]
if case in ('ancestry','ancestry_bad'):
    value['assignment_incomplete']=True
    value['human_work']=[{'thread_key':'<root@example.test>','assignment':{'version':1,'actor_uid':'owner','space_id':'space','thread_key':'<root@example.test>','complete':False,'state':'conflict','hold_auto_reply':True,'reason':'RFC_ANCESTRY_CONFLICT','task':None,'authoritative_thread_key':'<root@example.test>','component_thread_keys':['<root@example.test>'],'component_scope_present':False,'source_owner_uid':'owner','events':[],'covered_inbound':[],'current_inbound':[],'current_message_ids':[],'covered_message_ids':[],'reply_evidence':[]}}]
    if case=='ancestry_bad': value['human_work'][0]['assignment']['source_owner_uid']='foreign'
if case in ('technical','mixed','mixed_send','technical_unread','technical_workset','records_gap','unowned'):
    value['assignment_incomplete']=True
    value['human_work']=[{'assignment':{'complete':False,'hold_auto_reply':True,'state':'unknown'}}]
if case=='unowned': value['assignments_unreadable']=True
if case=='mixed': value['human_work'].append({'assignment':{'complete':False,'hold_auto_reply':True,'state':'needs-assignment'}})
if case in ('mailbox','records_mailbox'): value['read_incomplete']={'source':'unavailable'}
if case in ('records','records_mailbox','records_gap'):
    from cs import unanswered
    value['local_state_error']=unanswered._local_records(Settings(engine_owner_uid='owner',db_path=os.environ['RECORDS']))[3]
args=argparse.Namespace(days=14,json=True,all_buckets=True,crm=False)
sys.argv=['cs',*operator_health.ARGV]
for row in value['open']:
    row['thread_key']='<'+row['thread_key']+'@example.test>'
    row['_workset_revision']=hashlib.sha256(row['thread_key'].encode()).hexdigest()
for row in value['human_work']:
    row['assignment'].setdefault('actor_uid','owner')
    row['assignment'].setdefault('source_owner_uid','owner')
from cs.operator_workset import observe
observe(Settings(engine_owner_uid='owner'),'tasks',[])
observe(Settings(engine_owner_uid='owner'),'review',{'drafts':[]})
with patch.object(cli.config,'load',return_value=Settings(engine_owner_uid='owner')),patch('cs.unanswered.sweep',return_value=value):
    raise SystemExit(cli.cmd_unanswered(args))
"""
    child=subprocess.run([os.environ['HEALTH_PYTHON'],'-c',code],capture_output=True)
    if child.returncode not in (0,3): print(child.stderr.decode(),file=sys.stderr)
    case=os.environ.get('HEALTH_CASE')
    def use(command, output, identifier, error=False, background=False):
        print(json.dumps({'type':'assistant','message':{'content':[{'type':'tool_use','id':identifier,'name':'Bash','input':{'command':command,'run_in_background':background}}]}}))
        print(json.dumps({'type':'user','message':{'content':[{'type':'tool_result','tool_use_id':identifier,'is_error':error,'content':output}]}}))
    for index,command in enumerate(['whoami','config','tasks --json','review --json','campaign pending']):
        if case=='missing_phase' and command=='campaign pending': continue
        use('.venv/bin/python -m cs '+command,'{}','phase-'+str(index))
    clipped=case in ('large','large_unread','technical_unread','partial','early_draft','early_chat','early_send','late_chat')
    if case=='technical_workset':
        reserved=json.loads(os.environ['CS_OPERATOR_HEALTH_CONTEXT'])['directory']+'/workset-reserved.json'
        record=json.load(open(reserved)); record['nonce']='foreign'
        open(reserved,'w').write(json.dumps(record))
    output='[native output clipped]' if clipped else child.stdout.decode()
    if child.returncode==3: output='Exit code 3'+chr(10)+output
    use('.venv/bin/python -m cs unanswered --days 14 --json --all-buckets',output,'discovery',child.returncode!=0)
    if case in ('dec24','read_same','read_other','read_recovered','read_compound','read_contact','read_cli','read_same_task','read_same_send','read_cli_same','read_timeout_same','read_cli_timeout_same','read_duplicate_same','read_duplicate_other','read_multiline_task','read_multiline_sequence'):
        root='<outside@example.test>'
        thread='.venv/bin/python -m cs rpc emails.list_by_thread '+shlex.quote(json.dumps({'thread_id':root}))
        if case=='read_timeout_same':
            thread=thread.replace('rpc emails.list_by_thread','rpc --timeout=10 emails.list_by_thread')
        if case=='read_contact':
            use('cs dossier contact@example.test','Exit code 3'+chr(10)+'unavailable','refused',True)
        elif case not in ('read_cli_same','read_cli_timeout_same'):
            use(thread+(' 2>&1 && true' if case=='read_compound' else ''),
                'Exit code 3'+chr(10)+'Scheduled deep mail read deferred outside selected workset','refused',True)
        if case=='read_recovered':
            use(thread,json.dumps({'emails':[{'body':'fixture'}]}),'recovered')
        if case in ('read_same','read_other','read_recovered','read_contact','read_same_task','read_same_send','read_cli_same','read_timeout_same','read_cli_timeout_same','read_duplicate_same','read_duplicate_other'):
            effect_root='<different@example.test>' if case in ('read_other','read_duplicate_other') else root
            verb='tasks create --email contact@example.test' if case=='read_same_task' else 'reply-send fixture' if case=='read_same_send' else 'draft-reply fixture'
            first=' --thread-id '+shlex.quote('<different@example.test>' if case=='read_duplicate_same' else root) if case in ('read_duplicate_same','read_duplicate_other') else ''
            use('.venv/bin/python -m cs '+verb+first+' --thread-id '+shlex.quote(effect_root),'{}','effect')
        if case in ('read_multiline_task','read_multiline_sequence'):
            task='.venv/bin/python -m cs tasks create --email fixture@example.test --title "Fixture" '+chr(92)+chr(10)
            task+='  --event-id '+shlex.quote('<message@example.test>')+' --thread-id '+shlex.quote(root)
            if case=='read_multiline_sequence':
                task='cs memory # comment'+chr(10)+task
            use(task,'{}','multiline-effect')
        if case in ('read_cli','read_cli_same','read_cli_timeout_same'):
            script="""import json,os
from unittest.mock import patch
from cs import cli
from cs.config import Settings
with patch.object(cli.config,'load',return_value=Settings(engine_owner_uid='owner')),patch.object(cli,'cmd_memory',return_value=1),patch.object(cli,'cmd_rpc',return_value=3):
 args=['rpc','emails.list_by_thread',json.dumps({'thread_id':'<outside@example.test>'})] if os.environ['HEALTH_CASE']!='read_cli' else ['memory']
 if os.environ['HEALTH_CASE']=='read_cli_timeout_same':
  args[1:1]=['--timeout','10']
 raise SystemExit(cli.main(args))
"""
            result=subprocess.run([os.environ['HEALTH_PYTHON'],'-c',script],capture_output=True)
            assert result.returncode==(1 if case=='read_cli' else 3)
    if case=='analysis_install_refused': use('cs analysis install','Exit code 3'+chr(10)+'refused','analysis',True)
    if case=='rpc_send_denied': use('cs rpc drafts.send','Permission denied','rpc-send',True)
    if case=='llm_models_failed': use('cs llm models','Exit code 1'+chr(10)+'unavailable','models',True)
    if case=='packs_failed': use('cs campaign packs','Exit code 1'+chr(10)+'unavailable','packs',True)
    if case=='background_refused': use('cs dossier fixture@example.test','Exit code 3'+chr(10)+'refused','background',True,True)
    if case=='send_success': use('.venv/bin/python -m cs draft-send exact-full-id','sent and recorded','send')
    if case=='draft_missing':
        receipt=dict(ok=True,state='mailbox_source_missing',cause='mailbox_source_missing',mode='draft',
                     missing_source_hold_version=1,effect_certainty='not-dispatched',request_key='fixture-key',
                     thread_key='<missing@example.test>',source_email_id='71993202-46d4-4431-ac39-43fd0b68b051',
                     source_message_id='<missing@example.test>',review={'reason':'Source <missing@example.test> is missing from the eligible source inventory.'})
        use('cs draft-reply fixture --thread-id '+shlex.quote(receipt['thread_key'])+' --source-id '+receipt['source_email_id'],json.dumps(receipt),'missing')
        use('cs draft-reply fixture --thread-id '+shlex.quote('<next@example.test>')+' --source-id 71993202-46d4-4431-ac39-43fd0b68b052',
            json.dumps(dict(ok=True,state='completed',draft_id='fixture-draft',effect_certainty='verified',current_draft={'exists':True})),'next')
    if case=='send_pending':
        print(json.dumps({'type':'assistant','message':{'content':[{'type':'tool_use','id':'send-pending','name':'Bash','input':{'command':'.venv/bin/python -m cs draft-send exact-full-id'}}]}}))
    if case in ('draft_failed','chat_failed','send_failed','mixed_send'):
        command=('.venv/bin/python -m cs draft-reply test --thread-id root' if case=='draft_failed'
                 else '.venv/bin/python -m cs draft-send exact-full-id' if case in ('send_failed','mixed_send')
                 else '.venv/bin/python -m cs chat --allow send_draft test')
        failed=subprocess.run([os.environ['HEALTH_PYTHON'],'-c',"import sys; print('engine generation refused',file=sys.stderr); raise SystemExit(1)"],capture_output=True)
        use(command,'Exit code '+str(failed.returncode)+chr(10)+failed.stderr.decode(),'operation',failed.returncode!=0)
    if case=='early_chat': use('.venv/bin/python -m cs chat generate reply','{}','chat')
    if case=='early_draft': use('.venv/bin/python -m cs draft-reply test --thread-id root','{}','draft')
    if case=='early_send': use('.venv/bin/python -m cs draft-send exact-full-id','{}','send')
    if clipped and case not in ('large_unread','technical_unread'):
        path=json.loads(os.environ['CS_OPERATOR_HEALTH_CONTEXT'])['directory']+'/discovery.json'
        raw=open(path,'rb').read()
        end=len(raw)//2 if case=='partial' else len(raw)
        for offset in range(0,end,8064):
            command='dd if='+shlex.quote(path)+' bs=1 skip='+str(offset)+' count=8192 status=none'
            result=subprocess.run(shlex.split(command),capture_output=True,check=True)
            use(command,result.stdout.decode('utf-8','replace'),'part-'+str(offset))
    if case=='late_chat': use('.venv/bin/python -m cs chat generate reply','{}','chat')
print(json.dumps({'type':'result','is_error':False,'modelUsage':{'model':{}}}))
'''

async def intake(settings):
    return None

with tempfile.TemporaryDirectory() as temporary:
    root = Path(temporary)
    binary = root / 'native'
    binary.write_text(FAKE)
    binary.chmod(0o700)
    calls = root / 'calls'
    recorded = []
    settings = Settings(slug='health', engine_owner_uid='owner', email_address='owner@example.test')
    def record(actual, item):
        identity = persist_notice(actual, item)
        inbox, owner, _ = location(actual)
        evidence = inbox / 'notice-evidence' / (identity + '.json')
        assert json.loads(evidence.read_text()) == item
        assert evidence.stat().st_mode & 0o777 == 0o600
        assert json.loads((inbox / 'problems.json').read_text())['owner_uid'] == owner
        recorded.append(recovery.operator_notices.render(actual, item)[1])
        return identity
    with patch.dict(os.environ, {'HOME': str(root), 'NATIVE_CALLS': str(calls), 'HEALTH_PYTHON': sys.executable}), patch.object(
            recovery.config, 'load', return_value=settings), patch.object(
            recovery, '_mail_intake', intake), patch('cs.operational_inbox.record_notice', record), patch.object(
            recovery.send_mail, 'send', side_effect=AssertionError('technical SMTP forbidden')) as send, patch(
            'smtplib.SMTP', side_effect=AssertionError('SMTP socket forbidden')) as smtp:
        for case in ('empty', 'human', 'candidate', 'large', 'ancestry', 'late_chat', 'send_success', 'draft_missing'):
            os.environ['HEALTH_CASE'] = case
            assert recovery.run(str(binary), ['Write']) == 0, case
        for case, expected in [('dec24',0),('read_same',1),('read_other',0),('read_recovered',0),
                               ('read_compound',0),('read_cli',0),('read_same_task',1),('read_same_send',1),
                               ('read_contact',1),('read_cli_same',1),('read_timeout_same',1),('read_cli_timeout_same',1),
                               ('read_duplicate_same',1),('read_duplicate_other',0),('read_multiline_task',1),('read_multiline_sequence',1)]:
            os.environ['HEALTH_CASE'] = case
            before = set((settings.state_dir / 'operator-runs').iterdir())
            assert recovery.run(str(binary), ['Write']) == expected, case
            run, = set((settings.state_dir / 'operator-runs').iterdir()) - before
            notices = json.loads((run/'read-notices.json').read_text())
            expected_conversation = 'contact@example.test' if case=='read_contact' else '<outside@example.test>'
            expected_reason = 'read_refused' if case in ('read_contact','read_cli_same','read_cli_timeout_same') else 'outside_selected_workset'
            assert any(n['conversation']==expected_conversation and n['reason']==expected_reason for n in notices), case
            assert (run/'read-notices.json').stat().st_mode & 0o777 == 0o600
            if case=='read_cli':
                assert any(n['command']=='memory' and n['reason']=='read_failed' for n in notices)
        for case, expected, command in (('analysis_install_refused',1,None),('rpc_send_denied',1,None),
                                        ('packs_failed',0,'campaign'),('llm_models_failed',0,'llm'),
                                        ('background_refused',0,'dossier')):
            os.environ['HEALTH_CASE'] = case
            before = set((settings.state_dir / 'operator-runs').iterdir())
            assert recovery.run(str(binary), ['Write']) == expected, case
            run, = set((settings.state_dir / 'operator-runs').iterdir()) - before
            report = run/'read-notices.json'
            if command is None:
                assert not report.exists()
            else:
                notice, = json.loads(report.read_text())
                assert notice['command'] == command
                assert notice['reason'] == ('read_failed' if case in ('packs_failed','llm_models_failed') else 'read_refused')
        os.environ['HEALTH_CASE'] = 'empty'
        assert recovery.run(str(binary), ['Write']) == 0
        artifacts = list((settings.state_dir / 'operator-runs').glob('*/discovery.json'))
        large = next(path for path in artifacts if len(path.read_bytes()) > 20000)
        assert len(json.loads(large.read_text())['discovery']['open']) == 70
        for case, cause in (('missing', 'discovery_evidence_invalid'),
                            ('ancestry_bad', 'assignment_read_incomplete'),
                            ('technical', 'assignment_read_incomplete'),
                            ('mixed', 'assignment_read_incomplete'),
                            ('mixed_send', 'assignment_read_incomplete'),
                            ('technical_unread', 'assignment_read_incomplete'),
                            ('technical_workset', 'assignment_read_incomplete'),
                            ('large_unread', 'discovery_inspection_incomplete'),
                            ('partial', 'discovery_inspection_incomplete'),
                            ('early_draft', 'discovery_inspection_incomplete'),
                            ('early_chat', 'discovery_inspection_incomplete'),
                            ('early_send', 'discovery_inspection_incomplete'),
                            ('missing_phase', 'execution_phase_incomplete'),
                            ('draft_failed', 'execution_operation_failed'),
                            ('chat_failed', 'execution_operation_failed'),
                            ('send_failed', 'execution_operation_failed'),
                            ('send_pending', 'execution_operation_failed'),
                            ('unowned', 'assignments_unreadable'),
                            ('unread_mailbox', 'mailbox_read_incomplete'),
                            ('mailbox', 'mailbox_read_incomplete')):
            os.environ['HEALTH_CASE'] = case
            before = len(calls.read_text().splitlines())
            # A conversation with an unknown owner that is the run's only defect keeps
            # its notice and exits 0: the run worked on the rest. A malformed row, a
            # failed operation, an uninspected discovery or a foreign workset
            # reservation beside it does not. Neither does a run that could work on
            # nothing, because it could not read the mailbox or knew no owner at all.
            assert recovery.run(str(binary), ['Write']) == (0 if case in ('technical', 'mixed') else 1), case
            assert len(calls.read_text().splitlines()) == before + 1
            assert f'Notice code: stopped/{cause}' in recorded[-1]
            # The program that writes the alert mail takes the reason from this file.
            assert recovery._read_state(settings)['current'].split('||')[:2] == ['stopped', cause], case
            if case in ('unowned', 'unread_mailbox', 'mailbox'):
                assert 'nobody was answered' in recorded[-1], case
            if case == 'unowned':
                assert '.venv/bin/python -m cs unanswered --days 14\n' in recorded[-1]
                assert '[engine.accounts]' in recorded[-1]
        # The same end once more records nothing new.
        before = len(recorded)
        assert recovery.run(str(binary), ['Write']) == 1
        assert len(recorded) == before
        os.environ['HEALTH_CASE'] = 'missing'
        assert recovery.run(str(binary), ['Write']) == 1
        os.environ['HEALTH_CASE'] = 'empty'
        assert recovery.run(str(binary), ['Write']) == 0
        assert 'Resolved.' in recorded[-1]
        # The clone's own records are damaged. The run answers nobody, so it ends as
        # failed at every tick, beside an incomplete read too, with one open problem
        # until a run can read them again.
        def open_notices():
            inbox, _, _ = location(settings)
            return [problem for problem in json.loads((inbox / 'problems.json').read_text())['problems']
                    if problem['component'] == 'operator-notices']
        records = root / 'records.db'
        os.environ['RECORDS'] = str(records)
        for repaired_by, cause in (('records', None), ('records_mailbox', 'mailbox_read_incomplete'),
                                   ('records_gap', 'assignment_read_incomplete')):
            assert not open_notices(), repaired_by
            records.write_bytes(b'this is no database' * 100)
            before = len(recorded)
            for case in ('records', 'records_mailbox', 'records_gap', repaired_by):
                os.environ['HEALTH_CASE'] = case
                assert recovery.run(str(binary), ['Write']) == 1, case
            assert len(recorded) == before + 1
            stop, = open_notices()
            assert stop['evidence']['causal']['cause'] == 'local_state_unreadable'
            for text in ('Notice code: stopped/local_state_unreadable', 'nobody was answered', settings.db_path,
                         '.venv/bin/python -m cs escalated', 'Do not delete it'):
                assert text in recorded[-1], text
            assert recovery.operator_notices.render(settings, json.loads(
                Path(stop['restricted_evidence_path']).read_text()))[0].endswith('Clone cannot read its own records')
            records.unlink()
            # The records can be read. A run that then misses a conversation or the
            # mailbox has its own notice, and no longer the one about the records.
            assert recovery.run(str(binary), ['Write']) == (1 if repaired_by == 'records_mailbox' else 0), repaired_by
            assert [problem['evidence']['causal']['cause'] for problem in open_notices()] == ([cause] if cause else [])
            os.environ['HEALTH_CASE'] = 'empty'
            assert recovery.run(str(binary), ['Write']) == 0
            assert 'Resolved.' in recorded[-1]
        assert not open_notices()
        # Two more ends at which a run could work on nothing. Each is one open
        # problem, however many runs it lasts, and a completed run closes it.
        for case, cause in (('unread_mailbox', 'mailbox_read_incomplete'), ('unowned', 'assignments_unreadable')):
            os.environ['HEALTH_CASE'] = case
            before = len(recorded)
            for _ in range(2):
                assert recovery.run(str(binary), ['Write']) == 1, case
            assert len(recorded) == before + 1, case
            stop, = open_notices()
            assert stop['evidence']['causal']['cause'] == cause, case
            os.environ['HEALTH_CASE'] = 'empty'
            assert recovery.run(str(binary), ['Write']) == 0, case
            assert 'Resolved.' in recorded[-1] and not open_notices(), case
        os.environ['HEALTH_CASE'] = 'technical'
        with patch('cs.operational_inbox.record_notice', side_effect=OSError('filesystem unavailable')):
            assert recovery.run(str(binary), ['Write']) == 1
        assert recovery._read_state(settings)['pending']
        before = len(calls.read_text().splitlines())
        with patch.object(recovery, '_run', side_effect=AssertionError('no model needed')):
            assert recovery._deliver_pending(settings, recovery._read_state(settings))
        assert len(calls.read_text().splitlines()) == before
        assert not recovery._read_state(settings)['pending']
        state = recovery._read_state(settings)
        state['pending'] = [{'status':'stopped','reason':'discovery_evidence_invalid'}]
        recovery._write_state(settings, state)
        os.environ['HEALTH_CASE'] = 'empty'
        before = len(calls.read_text().splitlines())
        with patch('cs.operational_inbox.record_notice', side_effect=OSError('filesystem unavailable')) as delivery:
            assert recovery.run(str(binary), ['Write']) == 1
            assert delivery.call_count == 1
        assert len(calls.read_text().splitlines()) == before + 1
        state = recovery._read_state(settings)
        assert len(state['pending']) == 1 and state['pending'][0]['status'] == 'stopped'
        assert recovery._deliver_pending(settings, state)
        with patch.dict(os.environ, {'CS_OPERATOR_ACCEPTANCE_RECEIPT': str(root / 'acceptance.json'),
                                     'CS_OPERATOR_ACCEPTANCE_NONCE': 'a' * 32, 'HEALTH_CASE': 'large'}):
            protected = recovery._run(str(binary), ['Write'])
            assert recovery._successful(protected) and not protected.health_failure
        custom = recovery._run(str(binary), ['Write'], prompt='signup processing')
        assert recovery._successful(custom) and not custom.health_failure
        settings.pause_path.touch()
        state = recovery._read_state(settings)
        state['pending'] = [{'status':'stopped','reason':'discovery_evidence_invalid'}]
        recovery._write_state(settings, state)
        with patch.object(recovery, '_run', side_effect=AssertionError('model forbidden')), patch.object(
                recovery, '_mail_intake', side_effect=AssertionError('intake forbidden')):
            assert recovery.run(str(binary), ['Write']) == 0
        assert not recovery._read_state(settings)['pending']
        settings.pause_path.unlink()
        with patch.object(recovery, '_mail_intake', side_effect=RuntimeError('secret')):
            assert recovery.run(str(binary), ['Write']) == 1
            assert 'secret' not in recorded[-1]
        with patch.object(recovery, '_run', side_effect=RuntimeError('secret')):
            assert recovery.run(str(binary), ['Write']) == 1
            assert 'Notice code: stopped/supervisor_failed' in recorded[-1]
            assert 'secret' not in recorded[-1]
        record_path = artifacts[0]
        record = json.loads(record_path.read_text())
        context = {'directory': str(record_path.parent), 'nonce': record['nonce'],
                   'supervisor': record['ancestry'][-1]}
        child = record['ancestry'][1]
        assert health.assess(context, child, 'foreign-owner') == 'discovery_evidence_invalid'
        assert health.assess({**context, 'nonce': 'stale'}, child, 'owner') == 'discovery_evidence_invalid'
        assert health.assess(context, {'pid': 0, 'started_ticks': 0}, 'owner') == 'discovery_evidence_invalid'
        record_path.chmod(0o644)
        assert health.assess(context, child, 'owner') == 'discovery_evidence_invalid'
        record_path.chmod(0o600)
        record_path.unlink()
        record_path.symlink_to(large)
        assert health.assess(context, child, 'owner') == 'discovery_evidence_invalid'
        send.assert_not_called()
        smtp.assert_not_called()
        assert recorded
events = [
    {'message': {'content': [{'type': 'tool_use', 'id': 'status', 'name': 'Bash',
                            'input': {'command': ".venv/bin/python -m cs assignment status '<root>' --json"}}]}},
    {'message': {'content': [{'type': 'tool_result', 'tool_use_id': 'status', 'is_error': True}]}},
]
assert health.native_read_failed(events)
events[-1]['message']['content'][0]['is_error'] = False
assert not health.native_read_failed(events)
events[-1]['message']['content'][0].update(is_error=True, content='Exit code 3\n' + json.dumps({
    'version':1,'thread_key':'<root>','state':'needs-assignment','complete':False,'hold_auto_reply':True}))
assert health.native_read_failed(events)


root = '<root@example.test>'
partial = {'version':1, 'actor_uid':'owner', 'space_id':'space', 'thread_key':root,
    'complete':False, 'state':'conflict', 'hold_auto_reply':True, 'reason':'RFC_ANCESTRY_CONFLICT',
    'task':None, 'authoritative_thread_key':root, 'component_thread_keys':[root],
    'component_scope_present':False, 'source_owner_uid':'owner', 'events':[], 'covered_inbound':[],
    'current_inbound':[], 'current_message_ids':[], 'covered_message_ids':[], 'reply_evidence':[]}
from cs import task_assignment as assignment
changes = [('version',True),('version',2),('actor_uid',''),('actor_uid',None),('actor_uid','   '),('space_id',''),
    ('space_id',[]),('thread_key','<foreign@example.test>'),('complete',True),('state','unknown'),
    ('state','needs-assignment'),('reason','untyped'),('hold_auto_reply',False),('task',{}),('source_owner_uid','foreign'),
    ('component_scope_present',True),('authoritative_thread_key','<foreign@example.test>'),
    ('component_thread_keys',[root,'<foreign@example.test>']),('authority_complete',True)]
changes += [(key,['forged']) for key in ('events','covered_inbound','current_inbound',
    'current_message_ids','covered_message_ids','reply_evidence')]
invalid = [partial | {key:value} for key,value in changes]
invalid += [{key:value for key,value in partial.items() if key!=missing} for missing in partial]
for response in [partial] + invalid:
    expected = response is not partial
    block = {'type':'tool_result','tool_use_id':'status','is_error':True,'content':'Exit code 3\n'+json.dumps(response)}
    read = {'type':'tool_use','id':'status','name':'Bash','input':{'command':".venv/bin/python -m cs assignment status '<root@example.test>' --json"}}
    assert health.native_read_failed([{'message':{'content':[read]}},{'message':{'content':[block]}}])
    assert assignment._ancestry_conflict(response, root) is (not expected)
    with tempfile.TemporaryDirectory() as directory:
        import hashlib
        path = Path(directory)
        path.chmod(0o700)
        context = {'directory':directory,'nonce':'n','supervisor':{'pid':1,'started_ticks':1}}
        child = {'pid':2,'started_ticks':2}
        discovery = {'open':[],'human_work':[{'thread_key':root,'assignment':response}], 'assignment_audit':[],
            'operational_fixture_discovery':[],'read_incomplete':None,'assignment_incomplete':True}
        payload = (json.dumps(discovery,ensure_ascii=False,indent=2,default=str)+'\n').encode()
        record = {'nonce':'n','owner_uid':'owner','ancestry':[child,{'pid':3,'started_ticks':3},context['supervisor']],
            'exit_code':3,'discovery':discovery,'output_sha256':hashlib.sha256(payload).hexdigest()}
        evidence = path/'discovery.json'
        evidence.write_text(json.dumps(record));evidence.chmod(0o600)
        assert bool(health.assess(context,child,'owner')) is expected
# A discovery that published nothing leaves its reason, and only its own run may use it.
with tempfile.TemporaryDirectory() as directory:
    path = Path(directory).resolve()
    context = {'directory':str(path),'nonce':'n','supervisor':{'pid':1,'started_ticks':1}}
    child = {'pid':2,'started_ticks':2}
    assert health.assess(context,child,'owner') == 'discovery_evidence_invalid'
    with patch.dict(os.environ,{'CS_OPERATOR_HEALTH_CONTEXT':json.dumps(context)}):
        try:
            health.record_failure('owner','assignment_read_incomplete')
        except ValueError:
            assert not list(path.iterdir())
        else:
            raise AssertionError('a reason that is no failed discovery was recorded')
        health.record_failure('owner','mailbox_read_incomplete')
    reason = path/'discovery-failure.json'
    assert reason.stat().st_mode & 0o777 == 0o600
    assert health.assess(context,child,'owner') == 'mailbox_read_incomplete'
    assert not health.read_gap_only(context,'owner')
    assert health.assess({**context,'nonce':'stale'},child,'owner') == 'discovery_evidence_invalid'
    assert health.assess(context,child,'foreign') == 'discovery_evidence_invalid'
    reason.chmod(0o644)
    assert health.assess(context,child,'owner') == 'discovery_evidence_invalid'
    reason.chmod(0o600)
    # A discovery that exists is judged by itself, whatever an earlier one has left.
    (path/'discovery.json').write_text('{}'); (path/'discovery.json').chmod(0o600)
    assert health.assess(context,child,'owner') == 'discovery_evidence_invalid'
assert not assignment._ancestry_conflict(partial | {'thread_key':'<root>','authoritative_thread_key':'<root>','component_thread_keys':['<root>']}, '<root>')

print('ordinary health: real CLI subprocess, large artifact, empty/human/technical distinction, failure dedup/recovery, queued zero-model filesystem recording and zero SMTP, supervisor exceptions and foreign/stale/private guards PASS')

# A taken-over contact holds the conversation after its company task is closed.
from cs.operator_health import _held_state
escalation = [{'basis': 'address_escalation', 'owner': 'human', 'reason': ''}]
for state in ('closed', 'later-inbound'):
    assert _held_state({'state': state, 'complete': True, 'provenance': escalation}), state
    for unexplained in ({'provenance': []}, {}, {'provenance': [{'basis': 'explicit_manual'}]},
                        {'provenance': escalation, 'complete': False}):
        assert not _held_state({'state': state, 'complete': True, **unexplained}), (state, unexplained)
for state in ('unknown', 'normal', None):
    assert not _held_state({'state': state, 'complete': True, 'provenance': escalation}), state
print('Held states: a closed task holds only a taken-over contact PASS')

# A joined refusal is an observation of nonexecution, never a successful read.
from cs.operator_read_notices import assess as assess_notices
for contact in ('contact@example.test', 'CONTACT@example.test'):
    command = '.venv/bin/python -m cs dossier ' + contact
    effect = '.venv/bin/python -m cs tasks create --email contact@example.test'
    events = [
        {'message': {'content': [{'type':'tool_use','name':'Bash','id':'read','input':{'command':command}}]}},
        {'message': {'content': [{'type':'tool_result','tool_use_id':'read','is_error':True,'content':'Exit code 3\noutside selected workset'}]}},
        {'message': {'content': [{'type':'tool_use','name':'Bash','id':'effect','input':{'command':effect}}]}},
        {'message': {'content': [{'type':'tool_result','tool_use_id':'effect','is_error':False,'content':'{}'}]}},
    ]
    with tempfile.TemporaryDirectory() as directory:
        ignored, conflict = assess_notices(events, [{'tool_use_id':'read','kind':'outside_selected_workset'}], Path(directory))
        assert conflict and ignored == {'read'}
        assert json.loads((Path(directory)/'read-notices.json').read_text())[0]['conversation']=='contact@example.test'

with tempfile.TemporaryDirectory() as directory:
    path = Path(directory)
    (path/'discovery.json').write_text(json.dumps({'discovery':{'triage_workset':{'selected':[{'thread_key':'<r@example.test>'}]}}}))
    (path/'discovery.json').chmod(0o600)
    events[0]['message']['content'][0]['input']['command'] = 'cs assignment status --json --selected=1'
    events[2]['message']['content'][0]['input']['command'] = "cs tasks create --thread-id '<r@example.test>'"
    ignored, conflict = assess_notices(events, [], path)
    assert conflict and ignored == {'read'}
    assert json.loads((path/'read-notices.json').read_text())[0]['conversation']=='<r@example.test>'

with tempfile.TemporaryDirectory() as directory:
    path = Path(directory)
    (path/'discovery.json').write_text(json.dumps({'discovery':{'open':[
        {'thread_key':'<a@example.test>','email':'contact@example.test'},
        {'thread_key':'<b@example.test>','email':'contact@example.test'}]}}))
    (path/'discovery.json').chmod(0o600)
    events[0]['message']['content'][0]['input']['command'] = "cs assignment status '<b@example.test>' --json"
    events[2]['message']['content'][0]['input']['command'] = "cs tasks create --thread-id '<a@example.test>'"
    ignored, conflict = assess_notices(events, [], path)
    assert not conflict and ignored == {'read'}
