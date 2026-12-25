"""Synthetic provider rows through discovery, draft review and workset admission."""
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
from unittest.mock import patch
import unittest

from cs import draft_state, engine_view, gmail_archive, operator_workset, task_assignment, unanswered

NOW = datetime.now(timezone.utc)
CUSTOMER = 'buyer@example.test'
COLLEAGUE = 'helper@example.test'
A, B = '<a@example.test>', '<b@example.test>'


def mail(sender, root, minute, **fields):
    return dict(email=sender, thread_key=root, message_id=f'<m{minute}@example.test>',
                date=NOW + timedelta(minutes=minute), **({'references': root} | fields))


def answer(root, minute, source_minute):
    source_id = f'<m{source_minute}@example.test>'
    return mail(COLLEAGUE, root, minute, to=[CUSTOMER], is_colleague=True,
                in_reply_to=source_id, references=f'{root} {source_id}')


def sweep(rows, *, sent_error=None, views=None, **kwargs):
    settings = SimpleNamespace(email_address='desk@example.test', self_email_set=set(),
                               colleague_address_set={COLLEAGUE}, system_sender_set=set(),
                               engine_owner_uid='owner')
    def projection(settings, roots, **kwargs):
        return {key: dict(thread_key=key, state='normal', complete=True, hold_auto_reply=False,
                          task=None, actor_uid='owner', source_owner_uid='owner') for key in roots}
    with patch.object(gmail_archive, 'inbound_recent', return_value=rows), \
         patch.object(gmail_archive, 'sent_recent', return_value=[], side_effect=sent_error), \
         patch.object(engine_view, 'classify', return_value=(views or {}, None)), \
         patch.object(engine_view, 'settled', return_value=({}, None)), \
         patch.object(task_assignment, 'projections', side_effect=projection), \
         patch('cs.operational_fixture.admit_originals', side_effect=lambda s, i, a, **kw: (i, a)), \
         patch.object(unanswered, '_local_records', return_value=(set(), {}, {}, None)):
        return unanswered.sweep(settings, 14, **kwargs)


class ColleagueAnswers(unittest.TestCase):
    def test_exact_recipient_root_and_later_mail(self):
        rows = [mail(CUSTOMER, A, -8), mail('other@example.test', A, -7), mail(CUSTOMER, B, -6),
                answer(A, -5, -8),
                mail(COLLEAGUE, B, -4)]
        result = sweep(rows, all_roots=True)
        self.assertEqual([(r['email'], r['thread_key']) for r in result['courtesy']], [(CUSTOMER, A)])
        self.assertEqual(result['courtesy'][0]['state'], 'answered')
        self.assertEqual({(r['email'],r['thread_key']) for r in result['open']},
                         {('other@example.test', A), (CUSTOMER, B)})
        later = sweep(rows + [mail(CUSTOMER, A, -2)], all_roots=True)
        self.assertFalse(later['courtesy'])
        self.assertIn((CUSTOMER, A), {(r['email'],r['thread_key']) for r in later['open']+later['resumed']})

    def test_incomplete_or_classified_automatic_copy_cannot_settle(self):
        source = mail(CUSTOMER, A, -8)
        reply = answer(A, -5, -8)
        result = sweep([source, reply], sent_error=gmail_archive.ChunkFetchFailed('partial'))
        self.assertTrue(result['read_incomplete'])
        self.assertFalse(result['courtesy'])
        view = engine_view.ThreadView(A, {int(reply['date'].timestamp())}, 2)
        result = sweep([source, reply], views={A: view})
        self.assertEqual([r['email'] for r in result['open']], [CUSTOMER])
        self.assertFalse(result['courtesy'])

    def test_contact_rollup_keeps_unanswered_sibling_and_deduplicates(self):
        source_a, source_b = mail(CUSTOMER, A, -8), mail(CUSTOMER, B, -7)
        reply = answer(A, -5, -8)
        result = sweep([source_a, source_b, reply, reply])
        self.assertEqual([r['thread_key'] for r in result['open']], [B])
        self.assertEqual([r['thread_key'] for r in result['courtesy']], [A])

    def test_older_direct_reply_cannot_cover_newer_request(self):
        source = mail(CUSTOMER, A, -8)
        latest = mail(CUSTOMER, A, -6)
        result = sweep([source, latest, answer(A, -5, -8)])
        self.assertFalse(result['courtesy'])
        self.assertEqual(result['open'][0]['last_inbound_date'], latest['date'])
        result = sweep([source, latest, answer(A, -5, -6)])
        self.assertEqual(result['courtesy'][0]['last_inbound_date'], latest['date'])

    def test_forward_preserved_without_candidate(self):
        forward = mail(COLLEAGUE, A, -5, subject='Forwarded request')
        result = sweep([forward], all_roots=True)
        self.assertFalse(result['open'])
        self.assertEqual(result['colleague_review'][0]['subject'], 'Forwarded request')
        candidates, held = operator_workset._inventory(result, {'tasks':[dict(id='forward', thread_key=A, contact_email=COLLEAGUE)], 'review':{'drafts':[]}}, 'owner', colleagues={COLLEAGUE})
        self.assertFalse(candidates)
        self.assertEqual(held[0]['reason'], 'colleague_contact')

    def test_exact_covered_task_uses_no_place(self):
        discovery = dict(open=[], resumed=[], human_work=[], assignment_audit=[], read_incomplete=None,
                         assignment_incomplete=False, courtesy=[dict(state='answered', email=CUSTOMER, thread_key=A)])
        tasks = [dict(id='a', thread_key=A, contact_email=CUSTOMER),
                 dict(id='b', thread_key=B, contact_email=CUSTOMER)]
        candidates, _ = operator_workset._inventory(discovery, {'tasks':tasks,'review':{'drafts':[]}}, 'owner')
        self.assertEqual(set(candidates), {B})
        tasks.append(dict(id='other', thread_key=A, contact_email='other@example.test'))
        candidates, _ = operator_workset._inventory(discovery, {'tasks':tasks,'review':{'drafts':[]}}, 'owner')
        self.assertEqual(set(candidates), {A,B})
        self.assertEqual(candidates[A]['contacts'], [operator_workset._hash('other@example.test')])

    def test_uncovered_bcc_keeps_draft_redecision_in_workset(self):
        discovery = dict(open=[], resumed=[], human_work=[], assignment_audit=[], read_incomplete=None,
                         assignment_incomplete=False, courtesy=[dict(state='answered', email=CUSTOMER, thread_key=A)])
        original = dict(id='a', mailbox_id='box', to_addresses=[CUSTOMER], bcc_addresses=['other@example.test'])
        draft = dict(draft_id='a', mailbox_id='box', thread_key=A, to=CUSTOMER, recipients=(CUSTOMER,), verdict='superseded')
        candidates, _ = operator_workset._inventory(discovery, {'tasks':[], 'review':{'drafts':[draft], 'mailbox_drafts':[original]}}, 'owner')
        self.assertEqual(set(candidates), {A})

    def test_review_requires_coverage_for_every_noncolleague_recipient(self):
        second = 'second@example.test'
        staff = 'staff@example.test'
        source = mail(CUSTOMER, A, -8)
        other = mail(second, A, -7)
        replies = [answer(A, -5, -8), {**answer(A, -4, -7), 'to': [second]}]
        for field in ('cc_addresses', 'bcc_addresses'):
            with self.subTest(field=field):
                original = dict(id='a', mailbox_id='box', thread_id=A, in_reply_to=source['message_id'],
                                to_addresses=[CUSTOMER], **{field: [second, staff]})
                row = draft_state.mailbox_row(original) | {'verdict': 'ready'}
                def qualify(inbound, replies, views):
                    draft_state.qualify_colleague_answers([original], [row], inbound, replies, views, {COLLEAGUE, staff})
                sweep([source, other, replies[0]], colleague_observer=qualify)
                self.assertEqual(row['verdict'], 'ready')
                sweep([source, other, *replies], colleague_observer=qualify)
                self.assertEqual(row['verdict'], 'superseded')
                self.assertIn(second, row['signal'])
                self.assertEqual(row['signal_at'], replies[-1]['date'].isoformat())
                row['verdict'] = 'ready'
                sweep([source, other, *replies, mail(second, A, -2)], colleague_observer=qualify)
                self.assertEqual(row['verdict'], 'ready')

    def test_review_uses_exact_source_before_rollup(self):
        source = mail(CUSTOMER, A, -8)
        other = mail(CUSTOMER, B, -7)
        reply = answer(A, -5, -8)
        originals = [dict(id='a', mailbox_id='box', in_reply_to=source['message_id']),
                     dict(id='b', mailbox_id='box', in_reply_to=other['message_id'])]
        drafts = [dict(draft_id='a', mailbox_id='box', thread_key=A, to=CUSTOMER, recipients=(CUSTOMER,), verdict='ready'),
                  dict(draft_id='b', mailbox_id='box', thread_key=B, to=CUSTOMER, recipients=(CUSTOMER,), verdict='ready')]
        sweep([source, other, reply], colleague_observer=lambda inbound, replies, views:
              draft_state.qualify_colleague_answers(originals, drafts, inbound, replies, views))
        self.assertEqual([r['verdict'] for r in drafts], ['superseded','ready'])
        self.assertIn(COLLEAGUE, drafts[0]['signal'])
        self.assertEqual(drafts[0]['signal_at'], reply['date'].isoformat())
        drafts[0]['verdict'] = 'ready'
        sweep([source, other, reply, mail(CUSTOMER, A, -2)], colleague_observer=lambda inbound, replies, views:
              draft_state.qualify_colleague_answers(originals, drafts, inbound, replies, views))
        self.assertEqual(drafts[0]['verdict'], 'ready')
        drafts[0]['verdict'] = 'overtaken'
        sweep([source, other, reply, mail(CUSTOMER, A, -2), answer(A, -1, -2)], colleague_observer=lambda inbound, replies, views:
              draft_state.qualify_colleague_answers(originals, drafts, inbound, replies, views))
        self.assertEqual(drafts[0]['verdict'], 'superseded')
        self.assertIn(COLLEAGUE, drafts[0]['signal'])
        drafts[0]['verdict'] = 'ready'
        drafts[0]['cc_recipients'] = ('other@example.test',)
        sweep([source, other, reply], colleague_observer=lambda inbound, replies, views:
              draft_state.qualify_colleague_answers(originals, drafts, inbound, replies, views))
        self.assertEqual(drafts[0]['verdict'], 'ready')
        drafts[0]['cc_recipients'] = ()
        originals[0]['bcc_addresses'] = ['other@example.test']
        sweep([source, other, reply], colleague_observer=lambda inbound, replies, views:
              draft_state.qualify_colleague_answers(originals, drafts, inbound, replies, views))
        self.assertEqual(drafts[0]['verdict'], 'ready')


if __name__ == '__main__':
    unittest.main()
