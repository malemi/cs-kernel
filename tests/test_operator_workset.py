"""Exercise real private workset persistence without provider calls."""
import copy
import json
import os
from pathlib import Path
import tempfile
import subprocess
import sys
import unittest
from unittest.mock import patch

from cs.config import Settings
from cs.operator_health import identity
from cs.operator_workset import WorksetError, observe, reserve, require_root, require_contact, _inventory, _timestamp, _stable, _hash


class WorksetTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.home = Path(self.temporary.name)
        self.environment = patch.dict(os.environ, {'HOME': str(self.home)}, clear=False)
        self.environment.start()
        self.settings = Settings(_env_file=None, slug='workset-test', engine_owner_uid='owner')
        self.number = 0
        self.new_run()

    def tearDown(self):
        self.environment.stop()
        self.temporary.cleanup()

    def new_run(self):
        self.number += 1
        directory = self.home / ('run-' + str(self.number))
        directory.mkdir(mode=0o700)
        os.environ['CS_OPERATOR_HEALTH_CONTEXT'] = json.dumps({'directory': str(directory),
            'nonce': 'run-' + str(self.number), 'supervisor': identity(os.getpid())[0],
            'workset_enabled': True, 'owner_uid': 'owner'})
        self.directory = directory

    def discovery(self, *names):
        return {'open': [{'thread_key': '<' + name + '@example.test>', '_workset_revision': name[0] * 64,
                          'last_inbound_date': '2026-10-' + str(index + 10)} for index, name in enumerate(names)],
                'resumed': [], 'human_work': [], 'assignment_audit': [], 'escalated': [],
                'read_incomplete': None, 'assignment_incomplete': False}

    def observe(self, tasks=None, drafts=None):
        observe(self.settings, 'tasks', tasks or [])
        observe(self.settings, 'review', {'drafts': drafts or [], 'drafts_notes': []})

    def selected(self, value):
        return [row['thread_key'] for row in value['selected']]

    def test_default_four_and_configured_bounds(self):
        self.observe()
        result = reserve(self.settings, self.discovery('a', 'b', 'c', 'd', 'e'))
        self.assertEqual(result['limit'], 4)
        self.assertEqual(len(result['selected']), 4)

    def test_contact_reads_leave_unattempted_siblings_in_front(self):
        roots = self.discovery('a', 'b', 'c')
        for row in roots['open']:
            row['email'] = 'same@example.test'
        self.settings = self.settings.model_copy(update={'operator_workset_limit': 2})
        first = []
        for _ in range(3):
            self.observe()
            rows = self.selected(reserve(self.settings, roots))
            first.append(rows[0])
            require_root(self.settings, rows[0])
            require_contact(self.settings, 'same@example.test')
            cursor = json.loads((self.settings.state_dir / 'operator-workset/cursor-v2.json').read_text())
            self.assertTrue(cursor['roots'][_hash(rows[1])]['pending'])
            require_root(self.settings, rows[0], effect=True)
            self.new_run()
        self.assertEqual(len(set(first)), 3, first)

    def test_failed_effect_rotates_even_after_batched_assignment_reads(self):
        from cs import cli, operator_dossier
        roots = self.discovery('a', 'b', 'c', 'd')
        first_roots = []
        for _ in range(4):
            self.observe()
            selected = self.selected(reserve(self.settings, roots))
            first_roots.append(selected[0])
            for root in selected:
                require_root(self.settings, root)
            with patch.object(operator_dossier, 'require_effect_allowed'):
                self.assertTrue(cli._scheduled_workset_scope(self.settings, root=selected[0], effect=True))
            # Run stops during its first composition. No outcome is recorded.
            self.new_run()
        self.assertEqual(len(set(first_roots)), 4, first_roots)

    def test_partial_root_evidence_persisted_before_retention(self):
        self.settings = self.settings.model_copy(update={'operator_workset_limit': 2})
        self.observe()
        discovery = self.discovery('a', 'b', 'c')
        for row in discovery['open']:
            row['email'] = row['thread_key'][1:-1]
        result = reserve(self.settings, discovery)
        first = self.selected(result)
        require_root(self.settings, first[0])
        native = r"""
import json, subprocess, sys
from types import SimpleNamespace
from unittest.mock import patch
from cs import interactive_draft, task_assignment
from cs.config import Settings

settings = Settings(_env_file=None, slug='workset-test', engine_owner_uid='owner', operator_workset_limit=2)
discovery = json.load(sys.stdin)
root = discovery['triage_workset']['selected'][0]['thread_key']
code = "import json,sys;from cs.operator_health import ARGV,capture;sys.argv=['fixture']+ARGV;d=json.load(sys.stdin);capture((json.dumps(d,ensure_ascii=False,indent=2)+'\\n').encode(),d,0,'owner')"
subprocess.run([sys.executable,'-B','-c',code],input=json.dumps(discovery),text=True,check=True)
args = SimpleNamespace(thread_id=root, source_id='00000000-0000-4000-8000-000000000001', timeout=10, message=None)
def engine(settings, method, params, timeout):
    if method == 'system.capabilities':
        return {'mailbox_reply': 1}
    if method == 'emails.list_by_thread':
        assert params == {'thread_id': root}
        return {'emails': [{'id': args.source_id, 'from_email': root[1:-1], 'date': '2026-10-12'}]}
    assert method == 'drafts.compose_reply'
    return {'ok': True, 'request_key': params['request_key'], 'state': 'completed',
            'draft_id': 'draft-proof', 'current_draft': {'exists': True}}
with patch.object(task_assignment, 'guard'), patch.object(interactive_draft.rpc, 'call_sync', side_effect=engine):
    assert interactive_draft._scheduled_reply(settings, args, 'draft') == 0
"""
        child = subprocess.run([sys.executable, '-B', '-c', native], input=json.dumps({**discovery, 'triage_workset': result}),
                               capture_output=True, text=True, timeout=10)
        self.assertEqual(child.returncode, 0, child.stderr + child.stdout)
        cursor_path = self.settings.state_dir / 'operator-workset' / 'cursor-v2.json'
        cursor = json.loads(cursor_path.read_text())
        self.assertEqual(cursor['runs'][_hash('run-1')]['completed'], {_hash(first[0]): 'draft_prepared'})
        self.assertEqual(cursor['roots'][_hash(first[0])]['age'], 0)
        self.assertTrue(cursor['roots'][_hash(first[1])]['pending'])
        self.new_run()
        self.observe()
        self.assertEqual(self.selected(reserve(self.settings, discovery))[0], first[1])

    def test_bound_limit_cannot_be_removed_from_context(self):
        context = json.loads(os.environ['CS_OPERATOR_HEALTH_CONTEXT'])
        context['workset_limit'] = 4
        os.environ['CS_OPERATOR_HEALTH_CONTEXT'] = json.dumps(context)
        self.observe()
        selected = self.selected(reserve(self.settings, self.discovery('a')))
        del context['workset_limit']
        os.environ['CS_OPERATOR_HEALTH_CONTEXT'] = json.dumps(context)
        with self.assertRaises(WorksetError):
            require_root(self.settings, selected[0])

    def test_kill_after_attempt_start_rotates_only_started_root(self):
        self.settings = self.settings.model_copy(update={'operator_workset_limit': 2})
        discovery = self.discovery('a', 'b', 'c', 'd')
        self.observe()
        first = self.selected(reserve(self.settings, discovery))
        require_root(self.settings, first[0])
        self.new_run()
        self.observe()
        second = self.selected(reserve(self.settings, discovery))
        self.assertEqual(second[0], first[1])
        self.assertNotIn(first[0], second)

    def test_failed_roots_rotate_past_third_at_limit_one(self):
        self.settings = self.settings.model_copy(update={'operator_workset_limit': 1})
        selected = []
        for _ in range(3):
            self.observe()
            rows = self.selected(reserve(self.settings, self.discovery('a', 'b', 'c')))
            self.assertEqual(len(rows), 1)
            selected.extend(rows)
            require_root(self.settings, rows[0])
            self.new_run()
        self.assertEqual(len(set(selected)), 3)

    def test_metadata_and_new_inbound_preserve_wait_age(self):
        self.settings = self.settings.model_copy(update={'operator_workset_limit': 2})
        discovery = self.discovery('a', 'b', 'c', 'd')
        self.observe()
        first = self.selected(reserve(self.settings, discovery))
        require_root(self.settings, first[0])
        for row in discovery['open']:
            if row['thread_key'] == first[1]:
                row['_workset_revision'] = 'f' * 64
                row['last_inbound_date'] = '2099-12-01'
        self.new_run()
        self.observe()
        second = self.selected(reserve(self.settings, discovery))
        self.assertEqual(second[0], first[1])

    def test_cursor_upgrade_and_limit_reduction(self):
        from cs.operator_workset import _encode
        cursor_dir = self.settings.state_dir / 'operator-workset'
        self.settings.state_dir.mkdir(mode=0o700)
        cursor_dir.mkdir(mode=0o700)
        legacy = cursor_dir / 'cursor.json'
        legacy.write_bytes(_encode(dict(version=1, owner=_hash('owner'), order=2,
            roots={_hash('<a@example.test>'): dict(revision='a'*64, order=1)}, runs={})))
        legacy.chmod(0o600)
        before = legacy.read_bytes()
        discovery = self.discovery('a', 'b', 'c', 'd', 'e')
        self.observe()
        self.assertEqual(len(reserve(self.settings, discovery)['selected']), 4)
        self.settings = self.settings.model_copy(update={'operator_workset_limit': 1})
        self.new_run()
        self.observe()
        self.assertEqual(len(reserve(self.settings, discovery)['selected']), 1)
        self.assertEqual(legacy.read_bytes(), before)

    def test_shared_cap_dedup_idempotence_and_no_payload_cursor(self):
        self.settings = self.settings.model_copy(update={'operator_workset_limit': 2})
        self.observe([{'id': 't', 'sources': {'thread_id': '<b@example.test>'}, 'updated_at': '2026-10-20'}],
                     [{'id': 'd', 'thread_id': '<c@example.test>', 'verdict': 'replace', 'composed_at': '2026-10-21'},
                      {'id': 'duplicate', 'thread_id': '<a@example.test>', 'verdict': 'replace'}])
        discovery = self.discovery('a')
        result = reserve(self.settings, discovery)
        self.assertEqual(len(result['selected']), 2)
        self.assertEqual(self.selected(result), ['<a@example.test>', '<c@example.test>'])
        self.assertEqual(len(result['deferred']), 1)
        self.assertEqual(result, reserve(self.settings, discovery))
        observe(self.settings, 'tasks', [], complete=False)
        self.assertEqual(result, reserve(self.settings, discovery))
        self.assertEqual(len(discovery['open']), 1)
        cursor = self.settings.state_dir / 'operator-workset' / 'cursor-v2.json'
        self.assertNotIn('example.test', cursor.read_text())
        self.assertEqual(cursor.stat().st_mode & 0o777, 0o600)
        self.assertFalse((self.settings.state_dir / 'cs.db').exists())
        discovery['open'][0]['last_inbound_date'] = 'changed'
        with self.assertRaises(WorksetError):
            reserve(self.settings, discovery)

    def test_rotation_and_new_revision(self):
        self.settings = self.settings.model_copy(update={'operator_workset_limit': 2})
        discovery = self.discovery('a', 'b', 'c', 'd')
        self.observe()
        first = self.selected(reserve(self.settings, discovery))
        for root in first:
            require_root(self.settings, root)
        self.new_run()
        self.observe()
        second = self.selected(reserve(self.settings, discovery))
        for root in second:
            require_root(self.settings, root)
        self.assertEqual(set(first + second), {'<' + name + '@example.test>' for name in 'abcd'})
        self.new_run()
        self.observe()
        discovery['open'][0]['_workset_revision'] = 'e' * 64
        discovery['open'][0]['last_inbound_date'] = '2026-12-01'
        self.assertIn('<a@example.test>', self.selected(reserve(self.settings, discovery)))

    def test_new_ready_mailbox_draft_reserves_same_inbound_on_next_tick(self):
        self.settings = self.settings.model_copy(update={'operator_workset_limit': 2})
        discovery = self.discovery('a', 'b', 'c', 'd')
        self.observe()
        first = self.selected(reserve(self.settings, discovery))
        root = first[0]
        for key in first:
            require_root(self.settings, key)
        self.new_run()
        self.observe(drafts=[dict(draft_id='native-handle', mailbox_id='box', thread_key=root,
                                  verdict='ready', composed_at='2026-11-23T00:00:00Z')])
        second = self.selected(reserve(self.settings, discovery))
        self.assertIn(root, second)
        self.assertEqual(len(set(first) | set(second)), 3)

    def test_held_roots_and_address_takeover(self):
        self.observe([{'id': 't', 'thread_id': '<b@example.test>', 'contact_email': 'taken@example.test'},
                      {'id': 'missing'}], [{'id': 'd', 'thread_id': '<a@example.test>', 'verdict': 'replace'}])
        discovery = self.discovery('a')
        discovery['human_work'] = [{'thread_key': '<a@example.test>'}]
        discovery['escalated'] = [{'email': 'taken@example.test'}]
        result = reserve(self.settings, discovery)
        self.assertEqual(result['selected'], [])
        self.assertEqual(len(result['held']), 6)
        self.assertTrue(any(row.get('identity') == 'missing' for row in result['held']))

    def test_context_owner_privacy_corruption_and_incomplete(self):
        with self.assertRaises(WorksetError):
            reserve(self.settings, self.discovery('a'))
        with self.assertRaises(WorksetError):
            observe(self.settings, 'tasks', [], complete=False)
        with self.assertRaises(WorksetError):
            observe(self.settings, 'review', {'drafts': [], 'drafts_notes': ['unreadable']})
        self.observe()
        reserve(self.settings, self.discovery('a'))
        self.new_run()
        self.observe()
        foreign = Settings(_env_file=None, slug='workset-test', engine_owner_uid='foreign')
        with self.assertRaises(WorksetError):
            reserve(foreign, self.discovery('a'))
        cursor = self.settings.state_dir / 'operator-workset' / 'cursor-v2.json'
        cursor.chmod(0o644)
        with self.assertRaises(WorksetError):
            reserve(self.settings, self.discovery('a'))
        cursor.chmod(0o600)
        cursor.write_text('{}')
        with self.assertRaises(WorksetError):
            reserve(self.settings, self.discovery('a'))
        context = json.loads(os.environ['CS_OPERATOR_HEALTH_CONTEXT'])
        context['supervisor']['started_ticks'] += 1
        os.environ['CS_OPERATOR_HEALTH_CONTEXT'] = json.dumps(context)
        with self.assertRaises(WorksetError):
            observe(self.settings, 'tasks', [])

    def test_independent_root_survives_same_contact_unknown_hold(self):
        self.observe()
        discovery = self.discovery('a', 'b')
        discovery['assignment_incomplete'] = True
        discovery['open'][0]['email'] = 'shared@example.test'
        discovery['open'][1]['email'] = 'shared@example.test'
        discovery['human_work'] = [{'thread_key': '<a@example.test>', 'email': 'shared@example.test',
            'assignment': {'actor_uid': 'owner', 'source_owner_uid': 'owner', 'complete': False}}]
        result = reserve(self.settings, discovery)
        self.assertEqual(self.selected(result), ['<b@example.test>'])
        self.new_run()
        self.observe()
        assignment = discovery['human_work'][0]['assignment']
        assignment['actor_uid'] = 'foreign'
        with self.assertRaises(WorksetError):
            reserve(self.settings, discovery)
        # A colleague's identity is accepted only from the company task that names it.
        for creator, accepted in (('another', False), (None, False), ('foreign', True)):
            with self.subTest(creator=creator):
                self.new_run()
                self.observe()
                assignment.update(source_owner_uid='foreign', task={'creator_uid': creator})
                if accepted:
                    self.assertEqual(self.selected(reserve(self.settings, discovery)), ['<b@example.test>'])
                else:
                    with self.assertRaises(WorksetError):
                        reserve(self.settings, discovery)

    def test_unreadable_local_records_hold_every_conversation(self):
        self.observe([{'id': 't', 'thread_id': '<c@example.test>'}])
        discovery = self.discovery('a', 'b')
        discovery['human_work'] = [{'thread_key': '<h@example.test>'}]
        discovery['local_state_error'] = 'contacts a person took over (OperationalError: database is locked)'
        result = reserve(self.settings, discovery)
        self.assertTrue(result['complete'])
        self.assertEqual((result['selected'], result['deferred']), ([], []))
        self.assertEqual([(row['thread_key'], row['reason']) for row in result['held']],
                         [('<h@example.test>', 'human_work')]
                         + [(f'<{name}@example.test>', 'local_state_unreadable') for name in 'abc'])
        self.new_run()
        self.observe()
        discovery['local_state_error'] = True
        with self.assertRaises(WorksetError):
            reserve(self.settings, discovery)
        self.new_run()
        self.observe()
        discovery['local_state_error'] = None
        self.assertEqual(len(self.selected(reserve(self.settings, discovery))), 2)

    def test_guards_and_real_subprocess(self):
        self.settings = self.settings.model_copy(update={'operator_workset_limit': 2})
        with self.assertRaises(WorksetError):
            require_root(self.settings, '<a@example.test>')
        self.observe()
        discovery = self.discovery('a', 'b', 'c')
        for row in discovery['open']:
            row['email'] = row['thread_key'][1:-1]
        result = reserve(self.settings, discovery)
        for row in result['selected']:
            require_root(self.settings, row['thread_key'])
            require_contact(self.settings, row['thread_key'][1:-1].upper())
        deferred = result['deferred'][0]['thread_key']
        with self.assertRaises(WorksetError):
            require_root(self.settings, deferred)
        with self.assertRaises(WorksetError):
            require_contact(self.settings, deferred[1:-1])
        foreign = Settings(_env_file=None, slug='workset-test', engine_owner_uid='foreign')
        with self.assertRaises(WorksetError):
            require_root(foreign, result['selected'][0]['thread_key'])
        code = "from cs.config import Settings; from cs.operator_workset import require_root; import sys; require_root(Settings(_env_file=None, slug='workset-test', engine_owner_uid='owner'),sys.argv[1])"
        child = subprocess.run([sys.executable, '-c', code, result['selected'][0]['thread_key']], capture_output=True, text=True)
        self.assertEqual(child.returncode, 0, child.stderr)
        child = subprocess.run([sys.executable, '-c', code, deferred], capture_output=True, text=True)
        self.assertNotEqual(child.returncode, 0)
        self.assertIn('outside the scheduled workset', child.stderr)
        receipt = self.directory / 'workset-reserved.json'
        receipt.unlink()
        with self.assertRaises(WorksetError):
            require_contact(self.settings, result['selected'][0]['thread_key'][1:-1])

    def task_row(self, name, signal=None, created='2026-01-01'):
        return {'id': name, 'event_type': 'email', 'event_id': name,
                'sources': {'emails': [name], 'blobs': [], 'calendar_events': []},
                'status': 'pending', 'thread_key': '<' + name + '@example.test>',
                'last_signal_at': signal, 'created_at': created}

    def task_inventory(self, rows, discovery=None, drafts=None):
        return _inventory(discovery or self.discovery(),
            {'tasks': rows, 'review': {'drafts': drafts or [], 'drafts_notes': []}}, 'owner')

    def test_machine_tasks_without_roots_are_not_held(self):
        rows = [dict(id=str(i), action_required=False, source_root_state='unresolved') for i in range(28)]
        rows += [dict(self.task_row('work'), action_required=0)]
        before = copy.deepcopy(rows)
        candidates, held = self.task_inventory(rows)
        self.assertEqual(set(candidates), {'<work@example.test>'})
        self.assertEqual(held, [])
        self.assertEqual(rows, before)

    def test_machine_tasks_do_not_hide_actionable_same_root(self):
        candidates, held = self.task_inventory([dict(self.task_row('a'), action_required=False)], self.discovery('a'))
        self.assertEqual(candidates['<a@example.test>']['sources'], ['discovery'])
        self.assertEqual(held, [])

    def human_inventory(self, discovery, tasks, **review):
        return _inventory(discovery, {'tasks': tasks, 'review': {'drafts': [], **review}}, 'owner')

    def test_fresh_open_decision_expires_an_older_review_handled_record(self):
        discovery = self.discovery('a')
        discovery['open'][0]['email'] = 'person@example.test'
        task = dict(self.task_row('a'), contact_email='person@example.test')
        stale = {'email':'person@example.test','handled_at':'2026-10-11'}
        self.assertIn(task['thread_key'], self.human_inventory(discovery, [task], handled_out_of_band=[stale])[0])

    def test_unknown_review_coverage_and_unnamed_takeover_hold_exact_candidates(self):
        unknown = self.task_row('a')
        taken = dict(self.task_row('b'), contact_email='mine@example.test')
        from cs.task_assignment import _unknown
        coverage = {'requested_order':[unknown['thread_key']], 'roots':[{
            'thread_key':unknown['thread_key'], 'sources':['task'],
            'projection':_unknown(unknown['thread_key'], 'unavailable', owner_uid='owner')}]}
        candidates, held = self.human_inventory(self.discovery('c'), [unknown, taken],
            assignment_coverage=coverage, escalated=[dict(email='mine@example.test', owner='', escalated_at='2026-10-10')])
        self.assertEqual(set(candidates), {'<c@example.test>'})
        self.assertIn(unknown['thread_key'], {row['thread_key'] for row in held})
        self.assertIn(taken['thread_key'], {row['thread_key'] for row in held})

    def test_machine_only_assignment_coverage_never_counts_as_held(self):
        from cs.task_assignment import _unknown
        machine = dict(self.task_row('a'), action_required=False)
        root = machine['thread_key']
        coverage = {'requested_order':[root], 'roots':[{'thread_key':root, 'sources':['task'],
                     'projection':_unknown(root, 'unavailable', owner_uid='owner')}]}
        self.assertEqual(self.human_inventory(self.discovery(), [machine], assignment_coverage=coverage), ({}, []))

    def test_configured_peer_ancestry_hold_does_not_stop_independent_root(self):
        self.settings = self.settings.model_copy(update={'accounts':'peer:peer-owner'})
        self.observe()
        discovery = self.discovery('b')
        root = '<a@example.test>'
        peer = dict(version=1, actor_uid='peer-owner', source_owner_uid='peer-owner', space_id='company',
                    thread_key=root, reason='RFC_ANCESTRY_CONFLICT', complete=False, state='conflict', hold_auto_reply=True,
                    task=None, component_scope_present=False, authoritative_thread_key=root, component_thread_keys=[root])
        peer.update({key:[] for key in ('events','covered_inbound','current_inbound','covered_message_ids','current_message_ids','reply_evidence')})
        from cs.operator_health import _ancestry_conflict
        self.assertTrue(_ancestry_conflict(peer, root))
        discovery['human_work'] = [{'thread_key':root, 'assignment':peer}]
        discovery['assignment_incomplete'] = True
        result = reserve(self.settings, discovery)
        self.assertEqual(self.selected(result), ['<b@example.test>'])
        self.assertIn(root, {row['thread_key'] for row in result['held']})

    def test_review_human_hold_covers_task_and_draft_without_slot(self):
        task = dict(self.task_row('task'), contact_email='human@example.test')
        draft = dict(thread_key='<draft@example.test>', verdict='overtaken', to='human@example.test')
        candidates, held = self.human_inventory(self.discovery(), [task], drafts=[draft],
            escalated=[dict(email='human@example.test', owner='Human', escalated_at='2026-09-10')])
        self.assertEqual(candidates, {})
        self.assertEqual({row['thread_key'] for row in held}, {None, task['thread_key'], draft['thread_key']})

    def test_new_inbound_reopens_dated_human_hold(self):
        discovery = self.discovery('a'); discovery['open'][0]['email'] = 'person@example.test'
        task = dict(self.task_row('a'), contact_email='person@example.test')
        old = {'email':'person@example.test','handled_at':'2026-10-09'}
        new = {**old, 'handled_at':'2026-10-11'}
        self.assertIn(task['thread_key'], self.human_inventory(discovery, [task], handled_out_of_band=[old])[0])
        held = self.discovery()
        held['handled'] = [dict(discovery['open'][0], handled_at=new['handled_at'])]
        self.assertNotIn(task['thread_key'], self.human_inventory(held, [task], handled_out_of_band=[new])[0])
        self.assertIn(task['thread_key'], self.human_inventory(discovery, [task], handled_out_of_band=[new])[0])
        self.assertIn(task['thread_key'], self.human_inventory(self.discovery(), [task], handled_out_of_band=[new])[0])
        draft = dict(thread_key=task['thread_key'], to='person@example.test', verdict='overtaken', signal_at='2026-10-10')
        self.assertNotIn(task['thread_key'], self.human_inventory(self.discovery(), [task], drafts=[draft], handled_out_of_band=[new])[0])

    def test_active_takeover_holds_new_inbound_until_release(self):
        discovery = self.discovery('a'); discovery['open'][0]['email'] = 'person@example.test'
        takeover = {'email':'person@example.test','owner':'Human','escalated_at':'2026-10-01'}
        self.assertEqual(self.human_inventory(discovery, [], escalated=[takeover])[0], {})
        self.assertIn('<a@example.test>', self.human_inventory(discovery, [])[0])

    def test_unverified_human_record_neither_suppresses_nor_authorizes(self):
        discovery = self.discovery('a'); discovery['open'][0]['email'] = 'person@example.test'
        task = dict(self.task_row('a'), contact_email='person@example.test')
        self.assertIn(task['thread_key'], self.human_inventory(discovery, [task],
            escalated=[dict(email='person@example.test', owner='', escalated_at=None)])[0])
        with self.assertRaises(ValueError):
            self.human_inventory(self.discovery(), [task], human_work=[{'thread_key': task['thread_key'],
                'assignment': {'actor_uid':'foreign', 'source_owner_uid':'foreign', 'hold_auto_reply':True}}])
        covered = dict(thread_key=task['thread_key'], assignment={'actor_uid':'owner', 'source_owner_uid':'owner', 'hold_auto_reply':True})
        self.assertEqual(self.human_inventory(self.discovery(), [task], human_work=[covered])[0], {})
        self.assertIn(task['thread_key'], self.human_inventory(discovery, [task], human_work=[covered])[0])

    def test_report_keeps_covered_human_roots_and_reopens_new_revision(self):
        from cs.operator_inventory_view import check
        root = '<a@example.test>'
        discovery = self.discovery()
        discovery['handled'] = [{'thread_key':root, 'last_inbound_date':'2026-10-10',
                                  'handled_at':'2026-10-11', 'handled_reason':'Human answered', 'email':'person@example.test'}]
        task = self.task_row('a')  # exact root, no contact alias
        candidates, held = self.human_inventory(discovery, [task])
        self.assertEqual(candidates, {})
        self.assertIn({'thread_key':root,'reason':'handled','source':'discovery'}, held)
        discovery['triage_workset'] = dict(complete=True,limit=4,selected=[],deferred=[],held=held)
        check(dict(nonce='test', owner_uid='owner', ancestry=[], exit_code=0, output_sha256='a'*64, discovery=discovery))
        discovery['open'] = [dict(self.discovery('a')['open'][0], email='person@example.test', last_inbound_date='2026-10-12')]
        self.assertIn(root, self.human_inventory(discovery, [task])[0])

    def test_task_source_state_holds_preserve_observation(self):
        from cs.operator_inventory_view import check
        for state in ['unresolved', 'unknown', 'Resolved', '', True, False, None, 1, [], {}, ['resolved']]:
            with self.subTest(state=state):
                row = dict(self.task_row('a', '2099-01-01'), source_root_state=state)
                before = copy.deepcopy(row)
                candidates, held = self.task_inventory([row])
                self.assertEqual(candidates, {})
                self.assertEqual(held, [{'thread_key': row['thread_key'],
                    'reason': 'unresolved_task_source_root', 'source': 'tasks', 'identity': 'a'}])
                self.assertEqual(row, before)
                discovery = self.discovery()
                discovery['triage_workset'] = dict(complete=True, limit=2, selected=[], deferred=[], held=held)
                check(dict(nonce='test', owner_uid='owner', ancestry=[], exit_code=0,
                           output_sha256='a' * 64, discovery=discovery))
        row = dict(self.task_row('a'), source_root_state='unresolved', thread_key='malformed')
        candidates, held = self.task_inventory([row])
        self.assertEqual(candidates, {})
        self.assertEqual(held[0]['reason'], 'unresolved_task_source_root')

    def test_task_source_state_legacy_resolved_and_revision(self):
        row = self.task_row('a', '2026-10-19')
        legacy, held = self.task_inventory([row])
        resolved = dict(row, source_root_state='resolved')
        admitted, resolved_held = self.task_inventory([resolved])
        self.assertEqual(held, [])
        self.assertEqual(resolved_held, [])
        self.assertEqual(set(legacy), set(admitted))
        self.assertEqual(legacy[row['thread_key']]['date'], admitted[row['thread_key']]['date'])
        states = [dict(row), resolved, dict(row, source_root_state='unresolved'),
                  dict(row, source_root_state=None), dict(row, source_root_state=False)]
        self.assertEqual(len({_hash(_stable(item, 'tasks')) for item in states}), len(states))
        self.assertEqual(_stable(row, 'review'), _stable(resolved, 'review'))
        for fields in [{'thread_key': None}, {'thread_id': '<other@example.test>'}]:
            candidates, held = self.task_inventory([dict(resolved, **fields)])
            self.assertEqual(candidates, {})
            self.assertEqual(held[0]['reason'], 'missing_exact_root')

    def test_unresolved_task_does_not_block_independent_discovery(self):
        row = dict(self.task_row('a', '2099-01-01'), source_root_state='unresolved')
        discovery = self.discovery('a', 'b')
        expected, _ = self.task_inventory([], discovery)
        actual, held = self.task_inventory([row], discovery)
        self.assertEqual(actual, expected)
        self.assertEqual(held[0]['reason'], 'unresolved_task_source_root')
        self.observe([row])
        result = reserve(self.settings, discovery)
        self.assertEqual(set(self.selected(result)), set(expected))
        self.assertTrue(all(item['sources'] == ['discovery'] for item in result['selected']))

    def test_task_signal_fresh_slot_and_old_round_robin(self):
        self.settings = self.settings.model_copy(update={'operator_workset_limit': 2})
        rows = [self.task_row(name, '2026-01-0' + str(index + 1))
                for index, name in enumerate('abc')]
        self.observe(rows)
        first = self.selected(reserve(self.settings, self.discovery()))
        self.assertEqual(first, ['<a@example.test>', '<c@example.test>'])
        for root in first:
            require_root(self.settings, root)
        self.new_run()
        rows.append(self.task_row('new', '2026-10-19'))
        self.observe(rows)
        second = self.selected(reserve(self.settings, self.discovery()))
        self.assertEqual(second, ['<b@example.test>', '<new@example.test>'])
        for root in second:
            require_root(self.settings, root)
        self.new_run()
        self.observe(rows)
        third = self.selected(reserve(self.settings, self.discovery()))
        self.assertEqual(third, ['<a@example.test>', '<c@example.test>'])
        with self.assertRaises(WorksetError):
            require_root(self.settings, '<new@example.test>')

    def test_task_same_root_new_signal_changes_revision(self):
        rows = [self.task_row('a', '2026-01-01'), self.task_row('b', '2026-02-01')]
        before, _ = self.task_inventory(rows)
        self.observe(rows)
        reserve(self.settings, self.discovery())
        self.new_run()
        rows[0]['last_signal_at'] = '2026-10-19'
        after, _ = self.task_inventory(rows)
        self.assertNotEqual(before['<a@example.test>']['revision'], after['<a@example.test>']['revision'])
        self.assertEqual(before['<b@example.test>']['revision'], after['<b@example.test>']['revision'])
        self.observe(rows)
        self.assertEqual(self.selected(reserve(self.settings, self.discovery()))[0], '<a@example.test>')
        rows[0]['created_at'] = '2025-01-01'
        changed, _ = self.task_inventory(rows)
        self.assertNotEqual(after['<a@example.test>']['revision'], changed['<a@example.test>']['revision'])

    def test_task_date_precedence_invalid_and_other_sources(self):
        row = self.task_row('a', '2026-10-19', '2026-11-01')
        for fields, expected in [({}, '2026-10-19'),
                ({'last_signal_at': None}, '2026-11-01'),
                ({'last_signal_at': None, 'created_at': None}, None),
                ({'last_signal_at': 'malformed'}, None),
                ({'last_signal_at': None, 'created_at': 'malformed'}, None),
                ({'composed_at': '2026-02-01'}, '2026-02-01'),
                ({'updated_at': '2026-03-01', 'composed_at': '2026-02-01'}, '2026-03-01'),
                ({'last_inbound_date': '2026-04-01', 'updated_at': '2026-03-01'}, '2026-04-01'),
                ({'updated_at': 'malformed'}, None)]:
            with self.subTest(fields=fields):
                candidates, _ = self.task_inventory([dict(row, **fields)])
                self.assertEqual(candidates[row['thread_key']]['date'], _timestamp(expected))
        missing = dict(row)
        missing.pop('last_signal_at')
        candidates, _ = self.task_inventory([missing])
        self.assertEqual(candidates[row['thread_key']]['date'], _timestamp(row['created_at']))
        missing.pop('created_at')
        candidates, _ = self.task_inventory([missing])
        self.assertEqual(candidates[row['thread_key']]['date'], 0)
        draft = dict(row, verdict='replace')
        before, _ = self.task_inventory([], drafts=[draft])
        draft['last_signal_at'] = '2027-01-01'
        draft['created_at'] = '2028-01-01'
        after, _ = self.task_inventory([], drafts=[draft])
        self.assertEqual(before, after)
        self.assertEqual(after[row['thread_key']]['date'], 0)

    def test_task_dates_do_not_bypass_holds_or_completion(self):
        rows = [self.task_row('a', '2099-01-01'), self.task_row('b', '2099-01-01'),
                dict(self.task_row('c', '2099-01-01'), status='completed'),
                {'id': 'missing', 'last_signal_at': '2099-01-01'}]
        discovery = self.discovery()
        discovery['human_work'] = [{'thread_key': '<a@example.test>',
            'assignment': {'actor_uid': 'owner', 'source_owner_uid': 'owner', 'complete': False}}]
        candidates, held = self.task_inventory(rows, discovery)
        self.assertEqual(set(candidates), {'<b@example.test>'})
        self.assertEqual({row['reason'] for row in held},
                         {'human_work', 'fresh_discovery_hold', 'missing_exact_root'})
        discovery['read_incomplete'] = 'missing'
        with self.assertRaises(ValueError):
            self.task_inventory(rows, discovery)

    def test_interactive_and_symlink_source(self):
        os.environ.pop('CS_OPERATOR_HEALTH_CONTEXT')
        self.assertIsNone(reserve(self.settings, {}))
        self.assertIsNone(observe(self.settings, 'tasks', []))
        self.new_run()
        target = self.home / 'other'
        target.write_text('{}')
        target.chmod(0o600)
        (self.directory / 'workset-tasks.json').symlink_to(target)
        with self.assertRaises(WorksetError):
            observe(self.settings, 'tasks', [])


if __name__ == '__main__':
    unittest.main()
