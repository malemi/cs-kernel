import copy
import hashlib
import json
import unittest
from cs import operator_inventory_material as material


class MaterialTests(unittest.TestCase):
    def test_every_list_path_declares_its_element_shape(self):
        undeclared = {path for path, (types, _) in material.SCHEMA.items()
                      if 'list' in types and path + '/*' not in material.SCHEMA}
        self.assertEqual(undeclared, set())

    def test_unreadable_mailbox_gaps_on_ready_drafts_are_valid_review_material(self):
        # The real producer: one declared mailbox fails authentication, so
        # draft_state.reconcile qualifies every `ready` row with that mailbox's
        # description, and the review material carries those strings.
        from datetime import datetime, timedelta, timezone
        from email.utils import format_datetime
        from unittest.mock import patch
        from cs import draft_state, mailboxes
        from cs.config import Settings
        gap = mailboxes.Unreadable(account='declared', address='colleague@example.com',
                                   reason="IMAP: b'[AUTHENTICATIONFAILED] Invalid credentials (Failure)'")
        def bulk(unreadable, skipped, notes):
            def read(settings, addrs, since):
                unreadable.setdefault(gap.address, gap.describe())
                return {}, {}
            return read
        selected = Settings(_env_file=None)
        selected.email_address = 'support@example.com'
        selected.email_password = 'pw'
        now = datetime.now(timezone.utc)
        drafts = [{'id': '9', 'mailbox_id':'box', 'to_addresses':['customer@example.com'], 'subject': 're: your request',
                   'created_at': format_datetime(now - timedelta(days=1)), 'body': 'short',
                   'thread_key': '', 'message_id': '<m@example.com>'}]
        with patch.object(draft_state, '_bulk_across', bulk):
            rows, _ = draft_state.reconcile(selected, drafts,
                                            settled=lambda settings, keys: ({}, None),
                                            delivered=lambda settings, addr, body: (None, None), now=now)
        self.assertEqual([row['verdict'] for row in rows], ['ready'])
        self.assertEqual(rows[0]['evidence_incomplete'], [gap.describe()])
        # `cs review --json` serializes with default=str (cs.cli._print_json).
        rows = json.loads(json.dumps(rows, ensure_ascii=False, default=str))
        value = {'digest': 'x', 'nonce': 'n', 'owner_uid': 'o', 'source': 'review',
                 'payload': {'drafts': rows}}
        material.validate(value, 'workset-review.json:')
        material.validate({**value, 'payload': {'drafts': [{**rows[0], 'evidence_incomplete': []}]}},
                          'workset-review.json:')
        for bad in ([None], [1], [{'mailbox': gap.address}], [[gap.describe()]]):
            with self.subTest(bad=bad), self.assertRaises(material.MaterialValidationError) as failure:
                material.validate({**value, 'payload': {'drafts': [{**rows[0], 'evidence_incomplete': bad}]}},
                                  'workset-review.json:')
            self.assertEqual(failure.exception.cause, 'material_type_invalid')

    def test_strict_json(self):
        for raw in ('{"x":1,"x":2}', '[NaN]', '[Infinity]'):
            with self.assertRaises(ValueError):material.parse(raw)

    def test_native_mailbox_material(self):
        path = 'workset-review.json:/payload/mailbox_drafts/*'
        material.validate({'id':'native','mailbox_id':'box','attachments':[{'name':'a','content_type':'text/plain'}],
            'bcc_addresses':['person@example.test'],'source_id':None,'body_editable':False},path)
        for invalid in ({'bcc_addresses':42},{'attachments':[{'foreign':True}]},{'body_editable':1}):
            with self.assertRaises(material.MaterialValidationError):
                material.validate(invalid,path)

    def test_exact_types_unknown_fields(self):
        value={'digest':'x','nonce':'n','owner_uid':'o','source':'tasks','payload':[]}
        material.validate(value,'workset-tasks.json:')
        for bad in ({**value,'foreign':True},{**value,'payload':[{'pinned':0}]},{**value,'payload':[{'sources':{'body':'not approved'}}]}):
            with self.assertRaises(ValueError):material.validate(bad,'workset-tasks.json:')
        for field in ('close_actor','close_note','completed_at'):
            material.validate({**value,'payload':[{field:'neutral'}]},'workset-tasks.json:')
            material.validate({**value,'payload':[{field:None}]},'workset-tasks.json:')

    def test_invalid_action_flag_keeps_inventory_deliverable(self):
        for flag in (None, 0, 'false', {'unexpected': [1, False]}):
            payload = [{'id':'uncertain','action_required':flag}, {'id':'work','action_required':True}]
            material.validate({'digest':'x','nonce':'n','owner_uid':'o','source':'tasks','payload':payload}, 'workset-tasks.json:')
            projected = material.project({'workset-tasks.json': {'payload':payload}, 'workset-review.json': {'payload':{}}})
            self.assertEqual(projected[1], ['uncertain', {'RAW REF':True}])
            self.assertEqual(projected[2], ['work', True])

    def test_material_definitions_are_visible_and_typed(self):
        rows=[{'table':'neutral','columns':['value']},[{'thread_key':'<neutral@example.test>','hold_auto_reply':False}]]*5
        result=material.pack(rows)
        self.assertEqual(result[0]['columns'],['typed_values','object_columns'])
        self.assertIn('neutral',json.dumps(result))

    def test_raw_boundary(self):
        self.assertTrue(material.raw_detail('payload/drafts/0/body'))
        self.assertFalse(material.raw_detail('payload/tasks/0/sources/body'))
        self.assertTrue(material.raw_detail('payload/human_work/0/assignment/current_message_ids'))
        self.assertFalse(material.raw_detail('payload/human_work/0/assignment/reason'))

    def test_scheduled_sources_binding_and_no_missing_input_fallback(self):
        import tempfile
        from pathlib import Path
        from cs import operator_inventory_view as view
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)
            context={'directory':temp,'owner_uid':'neutral','nonce':'a'*32,'supervisor':{'pid':1,'started_ticks':10},'workset_enabled':True}
            discovery={'triage_workset':{'complete':True,'limit':2,'selected':[],'deferred':[],'held':[]}}
            record={'nonce':context['nonce'],'owner_uid':'neutral','ancestry':[{'pid':3,'started_ticks':30},{'pid':2,'started_ticks':20},context['supervisor']],'exit_code':0,'output_sha256':'neutral','discovery':discovery}
            view.exclusive(path/'discovery.json',json.dumps(record).encode())
            with self.assertRaises(OSError):view.capture(context)
            review={'mailbox_drafts':[],'drafts':[],
                    'drafts_inventory':{'version':2,'complete':True,'mailbox_count':0,'row_count':0,'identity_sha256':hashlib.sha256(b'[]').hexdigest()}}
            observations={'tasks':[],'review':review}
            for source,payload in observations.items():
                value={'digest':material.commitment(payload),'nonce':context['nonce'],'owner_uid':'neutral','source':source,'payload':payload}
                view.exclusive(path/('workset-'+source+'.json'),json.dumps(value).encode())
            reservation={'nonce':context['nonce'],'owner_uid':'neutral','digest':material.commitment([{},observations]),'selected':[],'contacts':[]}
            view.exclusive(path/'workset-reserved.json',json.dumps(reservation).encode())
            view.capture(context)
            _,data,envelope=view.load(context)
            self.assertEqual(envelope['schema'],'cs.semantic_inventory.envelope.v2')
            self.assertEqual(len(envelope['workset_sources']),2)
            original=(path/'workset-tasks.json').read_bytes()
            for field,value in [('nonce','foreign'),('owner_uid','foreign'),('source','review'),('digest','0'*64)]:
                changed=json.loads(original);changed[field]=value;(path/'workset-tasks.json').write_text(json.dumps(changed))
                with self.assertRaises(ValueError):view.load(context)
            (path/'workset-tasks.json').write_bytes(original)
            (path/'workset-tasks.json').chmod(0o644)
            with self.assertRaises(ValueError):view.load(context)
            (path/'workset-tasks.json').chmod(0o600)
            view.load(context)

    def test_task_container_scalar_empty_lists(self):
        for payload in ({'tasks':[],'complete':True},{'tasks':[{'id':'neutral'}],'errors':[]}):
            records={material.NAMES[0]:{'payload':payload},material.NAMES[1]:{'payload':{}}}
            rows=material.project(records)
            name='tasks' if not payload.get('errors') and 'errors' not in payload else 'errors'
            index=next(i for i,row in enumerate(rows)if type(row)is dict and row.get('table')==material.NAMES[0]+':'+name)
            if not payload.get(name):self.assertEqual(rows[index]['columns'],['value'])
            self.assertEqual(rows[index+1],[payload[name]])

    def test_task_completeness_before_compact_coverage(self):
        from pathlib import Path
        review={'mailbox_drafts':[],'drafts':[],
                'drafts_inventory':{'version':2,'complete':True,'mailbox_count':0,'row_count':0,'identity_sha256':hashlib.sha256(b'[]').hexdigest()}}
        good={'tasks':[{'id':'neutral'}]}
        variants=[{'tasks':[],'complete':True},{'tasks':[{'id':'neutral'}],'errors':[]}]
        invalid=[{**good,'complete':False},{**good,'total':2},{**good,'error':'unavailable'},
                 {**good,'errors':['unavailable']},{**good,'truncated':True},{**good,'has_more':True},
                 {**good,'next_cursor':'more'},{**good,'next_page':1},{**good,'next_page_token':'more'},
                 {'complete':True},{'tasks':{}},{'tasks':['wrong']}]
        for payload in variants+invalid:
            observations={'tasks':payload,'review':review};context={'nonce':'n','owner_uid':'neutral'}
            files={}
            for source,value in observations.items():files['workset-'+source+'.json']=json.dumps({**context,'source':source,'payload':value,'digest':material.commitment(value)}).encode()
            files['workset-reserved.json']=json.dumps({**context,'digest':material.commitment([{},observations]),'selected':[],'contacts':[]}).encode()
            if payload in invalid:
                with self.assertRaises(ValueError):material.load_sources(Path('.'),context,{'triage_workset':{}},lambda path:files[path.name])
            else:material.load_sources(Path('.'),context,{'triage_workset':{}},lambda path:files[path.name])


def review_fields():
    """The public fields of `cs review --json`, taken from the code that fills them:
    every key stored on `out` or `public` anywhere in `cs/review.py`, except in
    `engine_freshness`, whose `out` is the answer of another command."""
    import ast
    from pathlib import Path
    from cs import review
    names = {'out', 'public'}
    fields = set()
    def constant(node):
        return node.value if isinstance(node, ast.Constant) and isinstance(node.value, str) else None
    module = ast.parse(Path(review.__file__).read_text())
    module.body = [node for node in module.body if getattr(node, 'name', None) != 'engine_freshness']
    for node in ast.walk(module):
        if (isinstance(node, ast.Subscript) and isinstance(node.ctx, ast.Store)
                and isinstance(node.value, ast.Name) and node.value.id in names):
            fields.add(constant(node.slice) or f'computed key at line {node.lineno}')
        elif (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name) and node.func.value.id in names):
            if node.func.attr == 'setdefault':
                fields.add(constant(node.args[0]) or f'computed key at line {node.lineno}')
            elif node.func.attr == 'update':
                fields.update(keyword.arg or f'computed key at line {node.lineno}' for keyword in node.keywords)
                fields.update(f'computed key at line {node.lineno}' for _ in node.args)
        elif isinstance(node, (ast.Assign, ast.AnnAssign)) and isinstance(node.value, ast.Dict):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            if any(isinstance(target, ast.Name) and target.id in names for target in targets):
                fields.update(constant(key) or f'computed key at line {node.lineno}' for key in node.value.keys)
    return {field for field in fields if not field.startswith('_')}


# A run with an incomplete draft list could write a second answer to a customer
# who has a draft waiting, so the review with one of these is refused before the
# discovery starts.
REFUSED_WITH_THE_DRAFT_LIST = {'drafts_error', 'drafts_reconcile_error'}

TAKEN, WAITING, OWN, COLLEAGUE, CLOSED, TAKEN_CLOSED = (
    f'<{name}@example.test>' for name in ('taken', 'waiting', 'own', 'colleague', 'closed', 'taken-closed'))


def company_projection(account, root):
    """What the engine of `account` answers about one conversation: an open company
    task of this mailbox, an open one of a colleague, a closed one of a colleague."""
    from assignment_fixture import normal_projection
    value = normal_projection(account, {'thread_key': root}) | {
        'authoritative_thread_key': root, 'component_thread_keys': [root], 'component_scope_present': False,
        'source_owner_uid': account.engine_owner_uid, 'current_inbound': ['d'*64+':'+root], 'current_message_ids': [root]}
    if root not in (OWN, COLLEAGUE, CLOSED, TAKEN_CLOSED):
        return value
    creator = 'owner' if root == OWN else 'colleague'
    closed = root in (CLOSED, TAKEN_CLOSED)
    task = {'id': 'company-'+root.strip('<>'), 'space_id': 'fixture-space', 'thread_key': root,
            'revision': 2 if closed else 1, 'state': 'closed' if closed else 'assigned',
            'assignee_uid': creator, 'creator_uid': creator, 'covered_inbound': ['d'*64+':'+root],
            'source_confirmation': None, 'closed_at': 1790000100 if closed else None,
            'close_reason': 'answered by telephone' if closed else None,
            'handled_ref': 'call-1' if closed else None, 'updated_at': 1790000100}
    intent = {'version': 1, 'operation': 'create', 'operation_id': 'e'*32, 'actor_uid': creator,
              'space_id': 'fixture-space', 'thread_key': root, 'task_id': task['id'], 'expected_revision': 0,
              'assignee_uid': creator, 'reason': 'I answer this one', 'handled_ref': None,
              'covered_inbound': task['covered_inbound'], 'source_confirmation': None,
              'source_snapshot': {'digest': 'f'*64, 'observed_at': 1790000000},
              'created_at': 1790000000, 'expires_at': 1790000600}
    event = {'operation_id': 'e'*32, 'task_id': task['id'], 'space_id': 'fixture-space', 'revision': 1,
             'actor_uid': creator, 'approval_issuer': 'fixture', 'approver_os_uid': 1000,
             'operation': 'create', 'intent': intent, 'created_at': 1790000000}
    value.update(task=task, events=[event], covered_inbound=task['covered_inbound'], source_owner_uid=creator,
                 hold_auto_reply=True)
    if not closed:
        return value | {'state': 'assigned', 'reason': 'HUMAN_ASSIGNMENT_ACTIVE'}
    if account.engine_owner_uid != creator:
        return value | {'state': 'unknown', 'complete': False, 'reason': 'SOURCE_OWNER_REQUIRED'}
    return value | {'state': 'closed', 'reason': 'HUMAN_ASSIGNMENT_CLOSED', 'covered_message_ids': [root]}


class ProducerTests(unittest.TestCase):
    """The scheduled run stops when a real command writes a field that the material
    does not declare, so these tests take every payload from the command itself and
    publish it with the discovery's own code."""

    def scheduled(self, fault=None, collector=False, machine_case=False, plain_draft=True, colleague_case=None):
        """`cs tasks --json`, `cs review --json` and the published discovery, with one
        part of the review failing. Returns the review, the published view and the
        discovery that the run reads."""
        import argparse, contextlib, io, os, sys, tempfile, time
        from datetime import datetime, timedelta, timezone
        from email.utils import format_datetime
        from pathlib import Path
        from unittest.mock import patch
        from cs import cli, draft_state, engine_view, gmail_archive, operator_health, operator_inventory_view as view, review, task_assignment, unanswered
        from cs.config import Settings
        from cs.monitor_config import Component, MonitorConfig
        from cs.operator_health import identity
        from cs.state import State
        now = datetime.now(timezone.utc)
        draft = {'id': 'draft-a', 'mailbox_id': 'box', 'owner_id': 'owner@example.test', 'status': 'draft',
                 'to_addresses': ['waiting@example.test'], 'subject': 're: a request', 'body': 'Short reply',
                 'created_at': format_datetime(now - timedelta(hours=1)), 'thread_id': WAITING}
        if plain_draft:
            draft.update(body_format='plain', body_editable=True)
        task = {'id': 'task-a', 'contact_email': 'waiting@example.test',
                'title': 'A request', 'sources': {'thread_id': WAITING}}
        machine = '<machine@example.test>'
        tasks = [task] + ([dict(id='program-'+str(i), action_required=False,
                                sources={'thread_id': machine} if i == 0 else {}) for i in range(28)] if machine_case else [])
        inbound = [{'thread_key': root, 'email': root.strip('<>'), 'date': now - timedelta(hours=2),
                    'subject': 'A request', 'message_id': root}
                   for root in (TAKEN, WAITING, OWN, COLLEAGUE, CLOSED, TAKEN_CLOSED)]
        if colleague_case == 'covered':
            second = '<copy-customer@example.test>'
            draft.update(in_reply_to=WAITING, cc_addresses=['copy-customer@example.test', 'helper@example.test'])
            inbound.append(dict(thread_key=WAITING, email='copy-customer@example.test', date=now-timedelta(hours=2),
                                subject='A request', message_id=second, references=WAITING))
            for index, (customer, source) in enumerate((('waiting@example.test', WAITING), ('copy-customer@example.test', second))):
                inbound.append(dict(thread_key=WAITING, email='helper@example.test', date=now-timedelta(minutes=30-index),
                                    subject='An answer', message_id=f'<answer-{index}@example.test>', is_colleague=True,
                                    to=[customer], in_reply_to=source, references=WAITING if source == WAITING else f'{WAITING} {source}'))
        elif colleague_case:
            inbound.append({'thread_key':'<forward@example.test>', 'email':'helper@example.test',
                            'date':now, 'subject':'Forwarded request', 'message_id':'<forward@example.test>'})
        campaigns = [{'id': 'one', 'name': 'first', 'contacts_by_state': {'approved': 1, 'a new state': 2}},
                     {'id': 'two', 'name': 'second', 'contacts_by_state': None}]
        contacts = [{'email': 'flagged@example.test', 'state': 'sent',
                     'dossier': {'escalated': True, 'escalate_reason': 'asks for a person'}},
                    {'email': 'engaged@example.test', 'state': 'sent', 'dossier': {'outcome': 'a new outcome'}}]
        reviewing = []
        def fails(part):
            if fault == part and reviewing:
                raise RuntimeError(f'the engine did not answer: {part}')
        def call(settings, method, params=None, **kwargs):
            fails(method)
            if method == 'drafts.list':return [draft]
            if method == 'tasks.list':return tasks
            if method == 'campaign.list':return campaigns
            if method == 'campaign.contacts':
                if params['campaign_id'] == 'two':fails('second campaign')
                return contacts
            if method == 'tasks.assignment.list':
                items = [company_projection(settings, root)['task'] for root in (OWN, COLLEAGUE)]
                return {'version': 1, 'actor_uid': 'owner', 'space_id': 'fixture-space', 'complete': True, 'items': items}
            raise AssertionError(method)
        def many(account, method, requests, **kwargs):
            if fault == 'every owner' and account.engine_owner_uid == 'colleague':
                return {key: task_assignment.rpc_reads.ReadOutcome(error=ConnectionError('the engine of this account is down')) for key in requests}
            return {key: task_assignment.rpc_reads.ReadOutcome(value=company_projection(account, params['thread_key']))
                    for key, params in requests.items()}
        sweep = unanswered.sweep
        def swept(*args, **kwargs):
            fails('mail')
            if machine_case and reviewing:
                self.assertNotIn(machine, kwargs['listed_roots'])
            return sweep(*args, **kwargs)
        reconcile = draft_state.reconcile
        def reconciled(*args, **kwargs):
            fails('draft check')
            return reconcile(*args, **kwargs)
        def sent(*args, **kwargs):
            if colleague_case == 'partial' and reviewing:
                raise gmail_archive.ChunkFetchFailed('partial colleague sweep')
            return []
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp).resolve();directory = home/'run';directory.mkdir(mode=0o700)
            child, parent = identity(os.getpid())
            context = {'directory': str(directory), 'nonce': 'a'*32, 'workset_enabled': True, 'owner_uid': 'owner',
                       'supervisor': identity(identity(parent)[1])[0]}
            with patch.dict(os.environ, {'HOME': temp, 'CS_OPERATOR_HEALTH_CONTEXT': json.dumps(context),
                                         'CS_OPERATOR_ACCEPTANCE_RECEIPT': ''}):
                settings = Settings(_env_file=(), slug='example', engine_owner_uid='owner',
                                    accounts='' if fault == 'colleague' else 'second:colleague',
                                    email_address='owner@example.test', db_path=str(home/'state.db'))
                if colleague_case:
                    settings.colleague_addresses = 'helper@example.test'
                for email in ('taken@example.test', 'taken-closed@example.test'):
                    State(settings.db_path).mark_escalated(email, owner='human', reason='answers in person')
                State(settings.db_path).mark_handled('called@example.test', reason='solved by telephone')
                if fault == 'local records':
                    Path(settings.db_path).write_bytes(b'this is no database'*100)
                if collector:
                    deployment = settings.state_dir/'observability'/'deployment'
                    deployment.mkdir(mode=0o700, parents=True)
                    config = MonitorConfig(mode='filesystem', monitor_id='a'*32, owner_uid='owner', scan_seconds=600,
                        state_dir=str(home/'monitor'), expected_start_utc=int(time.time()),
                        components=[Component(id='operator', kind='kernel', local_root=str(home/'source'))])
                    (deployment/'monitor.json').touch(0o600)
                    (deployment/'monitor.json').write_text(config.model_dump_json())
                def gather(selected):
                    return review._public(review._aggregate(selected), owner_uid=selected.engine_owner_uid)
                with patch.object(cli.config, 'load', side_effect=lambda **kw: settings.model_copy(update=kw)), \
                     patch.object(sys, 'argv', ['cs', *operator_health.ARGV]), \
                     patch.object(review, 'gather', gather), \
                     patch.object(review.rpc, 'call_sync', side_effect=call), \
                     patch.object(unanswered, 'sweep', side_effect=swept), \
                     patch.object(gmail_archive, 'inbound_recent', return_value=inbound), \
                     patch.object(gmail_archive, 'sent_recent', side_effect=sent), \
                     patch.object(gmail_archive, 'sent_body_match', return_value=(None, None)), \
                     patch.object(draft_state, '_bulk_across', lambda *args: lambda settings, addrs, since: ({}, {})), \
                     patch.object(draft_state, 'reconcile', side_effect=reconciled), \
                     patch.object(engine_view, 'classify', return_value=({}, None)), \
                     patch.object(engine_view, 'settled', return_value=({}, None)), \
                     patch.object(task_assignment.rpc_reads, 'read_many', side_effect=many), \
                     contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as spoken:
                    self.assertEqual(cli.cmd_tasks(argparse.Namespace(json=True, all=False, limit=200)), 0, spoken.getvalue())
                    reviewing.append(True)
                    code = cli.cmd_review(argparse.Namespace(json=True))
                    reviewing.clear()
                    if code:
                        return spoken.getvalue(), None, None
                    value = sweep(settings, days=14) | {'crm_note': None}
                    unanswered._publish_discovery({'normal': True, 'cleanup_complete': True, 'value': value,
                        'configuration': unanswered._discovery_configuration(settings),
                        'code': operator_health.discovery_exit(value),
                        'publication_deadline': time.monotonic()+60, 'final_deadline': time.monotonic()+61})
                    self.assertEqual(operator_health.assess(context, child, 'owner'),
                                     {'colleague': 'assignment_read_incomplete',
                                      'every owner': 'assignments_unreadable',
                                      'local records': 'local_state_unreadable'}.get(fault, ''), spoken.getvalue())
                    # Without its records, or without any owner, the run answers nobody: it
                    # may not end as a completed one.
                    self.assertEqual(operator_health.read_gap_only(context, 'owner'),
                                     fault not in ('local records', 'every owner'))
                payload = json.loads((directory/'workset-review.json').read_text())['payload']
                discovery = json.loads((directory/'discovery.json').read_text())['discovery']
                return payload, (directory/'inventory-view.jsonl').read_text(), discovery

    def test_machine_task_root_does_not_expand_assignment_coverage(self):
        payload, _, discovery = self.scheduled(machine_case=True)
        self.assertNotIn('assignments_error', payload)
        self.assertEqual(len(payload['tasks']), 29)
        held = discovery['triage_workset']['held']
        self.assertFalse(any(row.get('identity', '').startswith('program-') for row in held))
        self.assertNotIn('<machine@example.test>', [row['thread_key'] for row in discovery['triage_workset']['selected']])

    def held(self, discovery, root):
        return sorted({row['reason'] for row in discovery['triage_workset']['held'] if row['thread_key'] == root})

    def shown(self, text, field, payload):
        """The published view names the field and carries its text."""
        rows = [json.loads(line) for line in text.splitlines()]
        def table(name):
            return rows[next(i for i, row in enumerate(rows) if isinstance(row, dict) and row.get('table') == name)+1]
        value = table(f'workset-review.json:{field}')[0]
        if isinstance(value, dict):value = table('recurring_visible_definitions')[0][value['VALUE']][1]
        self.assertEqual(value, payload[field])

    def test_every_review_field_reaches_the_run_and_only_the_missing_part_is_left_out(self):
        seen = set()
        # The part of the review that fails, and the fields that then name it.
        faults = {None: (), 'tasks.list': ('tasks_error',), 'campaign.list': ('campaigns_error',),
                  'second campaign': ('campaigns_error',), 'tasks.assignment.list': ('assignments_error',),
                  'mail': ('assignments_error', 'review_incomplete'),
                  'local records': ('escalated_error', 'handled_out_of_band_error')}
        for fault, fields in faults.items():
            with self.subTest(fault=fault):
                payload, text, discovery = self.scheduled(fault)
                seen |= set(payload)
                self.assertEqual({field for field in payload if payload[field] and (
                    field.endswith('_error') or field == 'review_incomplete')}, set(fields))
                for field in fields:
                    self.shown(text, field, payload)
                self.assertTrue(payload['drafts'])
                workset = discovery['triage_workset']
                self.assertTrue(workset['complete'])
                self.assertEqual(self.held(discovery, OWN), ['human_work'])
                self.assertEqual(self.held(discovery, COLLEAGUE), ['human_work'])
                self.assertEqual(self.held(discovery, CLOSED), ['assignment_audit'])
                if fault == 'local records':
                    self.assertEqual(workset['selected'], [])
                    self.assertEqual(self.held(discovery, WAITING), ['local_state_unreadable'])
                    self.assertEqual(self.held(discovery, TAKEN), ['local_state_unreadable'])
                    self.assertIn('file is not a database', discovery['local_state_error'])
                    continue
                self.assertIsNone(discovery['local_state_error'])
                self.assertEqual([row['thread_key'] for row in workset['selected']], [WAITING])
                self.assertIn('escalated', self.held(discovery, TAKEN))
                self.assertEqual(self.held(discovery, TAKEN_CLOSED), ['human_work'])
                for field in ('escalated', 'handled_out_of_band', 'mailbox_drafts'):
                    self.assertTrue(payload[field], field)
                if fault != 'tasks.list':self.assertTrue(payload['tasks'])
                if fault != 'mail':self.assertTrue(payload['human_work'] and payload['assignment_audit'])
                if fault not in ('tasks.assignment.list', 'mail'):self.assertTrue(payload['assignments'])
                rows = {'campaign.list': 0, 'second campaign': 1}.get(fault, 2)
                self.assertEqual(len(payload['campaigns']), rows)
                for row in payload['campaigns']:self.assertTrue(row['flagged'] and row['outcomes'])
        for fault in ('drafts.list', 'draft check'):
            with self.subTest(fault=fault):
                spoken, text, discovery = self.scheduled(fault)
                self.assertIsNone(discovery)
                self.assertIn('review_inventory_incomplete', spoken)
        payload, text, discovery = self.scheduled(colleague_case='forward')
        seen |= set(payload)
        self.assertEqual(payload['colleague_review'][0]['subject'], 'Forwarded request')
        self.assertEqual(discovery['colleague_review'][0]['email'], 'helper@example.test')
        self.assertIn('workset-review.json:colleague_review', text)
        self.assertIn('inventory:colleague_review', text)
        self.assertNotIn('<forward@example.test>', [r['thread_key'] for r in discovery['triage_workset']['selected']])
        self.assertEqual(seen | REFUSED_WITH_THE_DRAFT_LIST, review_fields(),
                         'a review field needs a failing part above that produces it')

    def test_partial_colleague_sweep_qualifies_ready_draft_and_holds_work(self):
        from cs import review
        payload, _, discovery = self.scheduled(colleague_case='partial')
        self.assertIn('Colleague reply evidence is incomplete', payload['drafts'][0]['evidence_incomplete'])
        self.assertIn('Colleague reply evidence is incomplete', review.render(payload))
        self.assertIn('review_evidence_incomplete', self.held(discovery, WAITING))

    def test_colleague_replies_cover_all_customer_recipients_in_review(self):
        from cs import review
        payload, _, discovery = self.scheduled(colleague_case='covered')
        self.assertEqual(payload['drafts'][0]['verdict'], 'superseded')
        self.assertIn('Drafts ready to send (0)', review.render(payload))
        self.assertEqual({row['email'] for row in discovery['courtesy'] if row['state'] == 'answered'},
                         {'waiting@example.test', 'copy-customer@example.test'})
        self.assertEqual(discovery['triage_workset']['selected'], [])

    def test_unverified_authored_draft_is_published_as_a_named_hold(self):
        payload, _, discovery = self.scheduled(plain_draft=False)
        self.assertIn('authored_text_unverified', payload['drafts'][0]['workset_hold_reasons'])
        self.assertIn('review_evidence_incomplete', self.held(discovery, WAITING))
        self.assertTrue(discovery['triage_workset']['complete'])
        self.assertEqual(discovery['triage_workset']['selected'], [])

    def test_a_colleague_that_cannot_be_read_holds_only_that_conversation(self):
        # Who owns the closed conversations is unknown. The gap is reported, and it
        # is the run's only defect, so a native run counts as completed.
        _, _, discovery = self.scheduled('colleague')
        self.assertIs(discovery['assignments_unreadable'], False)
        for root in (CLOSED, TAKEN_CLOSED):
            self.assertEqual(self.held(discovery, root), ['human_work'])
        self.assertEqual([row['thread_key'] for row in discovery['triage_workset']['selected']], [WAITING])

    def test_an_engine_that_cannot_tell_any_owner_leaves_nothing_to_work_on(self):
        # One account of the company cannot be asked, so nobody knows whether a person
        # has taken a conversation over. Every one of them is held, and the run says it.
        _, _, discovery = self.scheduled('every owner')
        self.assertIs(discovery['assignments_unreadable'], True)
        self.assertTrue(discovery['triage_workset']['complete'])
        self.assertEqual(discovery['triage_workset']['selected'], [])
        for root in (TAKEN, WAITING, OWN, COLLEAGUE, CLOSED, TAKEN_CLOSED):
            with self.subTest(root=root):
                self.assertIn('human_work', self.held(discovery, root))
        self.assertEqual({row['assignment']['state'] for row in discovery['human_work']}, {'unknown'})

    def test_the_material_declares_exactly_the_fields_of_the_review(self):
        declared = material.SCHEMA['workset-review.json:/payload'][1]
        self.assertEqual(set(declared), review_fields())

    def test_the_collector_line_reaches_the_published_view(self):
        for collector in (False, True):
            with self.subTest(collector=collector):
                payload, text, _ = self.scheduled(collector=collector)
                line = payload['problem_collection']
                if collector:self.assertIn('No complete collection of the problem inbox is recorded.', line)
                else:self.assertIsNone(line)
                self.shown(text, 'problem_collection', payload)
