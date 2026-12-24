"""The four refused replies of the incident, and the Gmail reader they no longer use.

Each case is synthetic mail with the shape of the real one. The command must
reach the engine exactly once and produce one draft addressed to the chosen
sender. On v0.76.1 every case exits 3 with the cause named beside it.

The reader tests below prove that `gmail_archive.thread_with` reports incomplete
evidence for its other callers. None of them gates a reply a person asks for.
"""
from datetime import datetime, timezone
from email.message import EmailMessage
import os
import unittest
from unittest.mock import patch

from cs import authored_mail, gmail_archive
from person_reply_fixture import (COLLEAGUE, CUSTOMER, HANDLE, OTHER_ID, OWN, ROOT, SOURCE_ID, TARGET, Engine, gmail,
                                  mail, run, settings)

ENGLISH_OUTLOOK = ('Please answer.\n\nFrom: Support <' + OWN + '>\nSent: Tuesday, 20 October 2026 10:00\n'
                   'To: Customer <' + CUSTOMER + '>\nSubject: Question\n\nEarlier answer.')
ITALIAN_OUTLOOK = ('Please answer.\n\nDa: Support <' + OWN + '>\nInviato: martedì 20 ottobre 2026 10:00\n'
                   'A: Customer <' + CUSTOMER + '>\nOggetto: Question\n\nEarlier answer.')
FORWARD = ('---------- Forwarded message ---------\nFrom: Someone <someone@example.test>\n'
           'Date: Tue, 20 Oct 2026 at 10:00\nSubject: Question\nTo: Customer <' + CUSTOMER + '>\n\nForwarded text.')


class Incidents(unittest.TestCase):
    def drafted(self, rows, messages, *arguments, recipient=CUSTOMER, source=SOURCE_ID):
        engine = Engine(rows)
        reply = run(engine, 'Answer', '--thread-id', ROOT, *arguments, messages=messages)
        cause = (reply.value or {}).get('cause')
        self.assertEqual((reply.code, cause), (0, None), 'refused with: ' + str(cause))
        self.assertEqual(len(engine.composed()), 1)
        self.assertEqual(reply.value['to'], [recipient])
        self.assertEqual(reply.value['source']['id'], source)
        self.assertEqual(reply.value['draft_id'], HANDLE)
        return engine

    def test_unquoted_text_under_the_quote_delimiter(self):
        """24 October. v0.76.1: latest inbound source body is incomplete."""
        row = mail(body_plain='Please answer.\n\nOn Tuesday someone wrote:\nEarlier answer without quote marks.')
        self.drafted([row], [gmail(row)])

    def test_unquoted_text_in_the_mailbox_copy_only(self):
        """24 October. v0.76.1: Gmail and engine source do not identify the same latest inbound."""
        row = mail()
        self.drafted([row], [gmail(row, body='Please answer.\n\nOn Tuesday someone wrote:\nEarlier answer.')])

    def test_english_outlook_reply(self):
        """20 November. v0.76.1: latest inbound source body is incomplete."""
        row = mail(body_plain=ENGLISH_OUTLOOK)
        self.drafted([row], [gmail(row)])

    def test_folded_subject(self):
        """20 November. v0.76.1: Gmail and engine source do not identify the same latest inbound."""
        row = mail(subject='Question about the order')
        self.drafted([row], [gmail(row, subject='Question about\r\n the order')])

    def test_italian_outlook_reply(self):
        """23 December. v0.76.1: latest inbound source body is incomplete."""
        row = mail(body_plain=ITALIAN_OUTLOOK)
        self.drafted([row], [gmail(row)])

    def test_named_participant_whose_last_mail_is_a_bare_forward(self):
        """23 December. v0.76.1: requested source is not the latest inbound."""
        row = mail(body_plain=FORWARD)
        later = mail(id=OTHER_ID, from_email=COLLEAGUE, date='2026-10-22T09:36:44',
                     message_id_header='<later@example.test>')
        engine = self.drafted([row, later], [gmail(row), gmail(later, uid='2')], '--source-id', SOURCE_ID)
        self.assertEqual(engine.composed()[0]['source_email_id'], SOURCE_ID)


class NoComparison(unittest.TestCase):
    def test_a_person_request_opens_no_mailbox_and_reads_no_quoted_text(self):
        """Holds for quote formats nobody has listed yet: nothing on this path reads one."""
        def forbidden(*_, **__):
            raise AssertionError('a person request compared the source')

        engine = Engine([mail(body_plain='|| a quote format || nobody has listed')])
        with patch.object(gmail_archive, '_imap', side_effect=forbidden), \
             patch.object(authored_mail, 'authored_plain', side_effect=forbidden), \
             patch('cs.interactive_draft.authored_plain', forbidden, create=True):
            for arguments in ((), ('--source-id', SOURCE_ID)):
                with self.subTest(arguments=arguments):
                    engine.calls.clear()
                    reply = run(engine, 'Answer', '--thread-id', ROOT, *arguments, gmail_reader=forbidden)
                    self.assertEqual(reply.code, 0, reply.value)
                    self.assertEqual(engine.methods(), ['system.capabilities', 'drafts.compose_reply'])


def header_batches(cls):
    """Adapt older focused message fakes to the newly explicit UID/header wire."""
    original = cls.uid
    def uid(self,command,*args):
        if command=='FETCH' and 'HEADER.FIELDS' in str(args[-1]):
            combined=[]
            for value in args[0].split(b','):
                typ,items=uid(self,'FETCH',value,'(UID X-GM-LABELS BODY.PEEK[])')
                if typ!='OK':
                    return typ,items
                combined.extend(items)
            return 'OK',combined
        typ,items=original(self,command,*args)
        if command=='FETCH' and typ=='OK':
            items=[(metadata+b' UID '+args[0],raw) if isinstance(item,tuple)
                   else item for item in items for metadata,raw in ([item] if isinstance(item,tuple) else [(b'',b'')])]
        return typ,items
    cls.uid=uid
    return cls


class WindowIMAP:
    """Literal SINCE and UID batch transport; intentionally broken References index."""
    def __init__(self,mode='ordinary'):
        self.mode=mode
        self.body_uids=[]
        self.searches=[]
        self.messages={}
        for uid,root,sender,when,body in (
                (b'1',ROOT,'customer@example.test','08:36:44','Please answer.'),
                (b'2','<unrelated@example.test>','unrelated@example.test','09:00:00','Unrelated history.')):
            self.messages[uid]=self.message(uid,root,sender,when,body)
        if mode in ('participant','older-date'):
            self.messages[b'3']=self.message(b'3',ROOT,'colleague@example.test',
                '08:30:00' if mode=='older-date' else '09:36:44','Cancel prior request.')
        if mode=='html':
            self.messages[b'1'].add_alternative('<p>Please answer.</p><p>Additional HTML request.</p>'
                '<a href="https://example.test/account">Account</a>',subtype='html')
    @staticmethod
    def message(uid,root,sender,when,body):
        msg=EmailMessage()
        msg['From']=sender
        msg['To']='support@fixture.example'
        msg['Subject']='Question'
        msg['Message-ID']=TARGET if uid==b'1' else '<'+uid.decode()+'@example.test>'
        msg['References']=root+' <long-other-ancestor@example.test>'
        msg['Date']='Thu, 22 Oct 2026 '+when+' +0000'
        msg.set_content(body)
        return msg
    def select(self,*args,**kw):
        return 'OK',[str(len(self.messages)).encode()]
    def uid(self,command,*args):
        if command=='SEARCH':
            self.searches.append(args)
            return 'OK',[b' '.join(self.messages) if 'SINCE' in args else b'']
        is_header='HEADER.FIELDS' in args[-1]
        ids=args[0].split(b',')
        if is_header and self.mode=='uidgap':
            ids=ids[:-1]
        result=[]
        for uid in ids:
            if not is_header:
                self.body_uids.append(uid)
            metadata=b'1 (UID '+uid+(b' BODY[HEADER.FIELDS] {99}' if is_header else b' X-GM-LABELS () BODY[] {99}')
            result.append((metadata,self.messages[uid].as_bytes()))
        return 'OK',result
    def logout(self):
        pass


class ReaderEvidence(unittest.TestCase):
    def test_real_reader_default_body_and_rows_remain_unchanged(self):
        msg=EmailMessage()
        msg.set_content('a'*5000)
        default,_=gmail_archive._body_and_attachments(msg)
        observed={}
        full,_=gmail_archive._body_and_attachments(msg,limit=65536,observation=observed)
        self.assertEqual(default,'a'*4000)
        self.assertEqual(full,'a'*5000)
        self.assertTrue(observed['body_complete'])

    def test_equivalent_mime_alternatives_and_html_only_are_complete(self):
        for plain,html in (('Please answer.\nSecond question.',
                            '<p>Please answer.</p> <p>Second question.</p>'),
                           (None,'<p>HTML only request.</p>')):
            msg=EmailMessage()
            if plain is None:
                msg.set_content(html,subtype='html')
            else:
                msg.set_content(plain)
                msg.add_alternative(html,subtype='html')
            observed={}
            body,_=gmail_archive._body_and_attachments(msg,limit=65536,observation=observed)
            self.assertTrue(observed['body_complete'])
            self.assertTrue(body)

    def test_real_reader_returns_a_newer_reply_with_only_in_reply_to(self):
        @header_batches
        class IMAP:
            def select(self,*a,**kw):
                return 'OK',[b'2']
            def uid(self,command,*args):
                if command=='SEARCH':
                    return 'OK',[b'1 2']
                newer=args[0]==b'2'
                msg=EmailMessage()
                msg['From']='customer@example.test'
                msg['To']='support@fixture.example'
                msg['Subject']='Question'
                msg['Message-ID']='<newest@example.test>' if newer else TARGET
                msg['In-Reply-To']=ROOT
                msg['Date']='Thu, 22 Oct 2026 09:36:44 +0000' if newer else 'Thu, 22 Oct 2026 08:36:44 +0000'
                msg.set_content('New request.' if newer else 'Please answer.')
                return 'OK',[(b'1 (X-GM-LABELS () BODY[] {99}',msg.as_bytes()),b')']
            def logout(self):
                pass
        with patch.object(gmail_archive,'_imap',side_effect=lambda s:IMAP()), \
             patch.object(gmail_archive,'_find_folder',return_value='All Mail'):
            observed={}
            rows=gmail_archive.thread_with(settings(),'customer@example.test',observation=observed)
            self.assertTrue(observed['complete'])
            self.assertEqual(rows[0]['in_reply_to'],ROOT)
            default=gmail_archive.thread_with(settings(),'customer@example.test')
            self.assertNotIn('in_reply_to',default[0])

    def test_real_root_inventory_covers_other_participants_and_ignores_unrelated_body_defects(self):
        test=self
        @header_batches
        class IMAP:
            def __init__(self,historical):
                self.historical=historical
            def select(self,*a,**kw):
                return 'OK',[b'2']
            def uid(self,command,*args):
                if command=='SEARCH':
                    # Address search alone cannot discover a reply to support
                    # from another participant who omitted the initial sender.
                    test.assertTrue('HEADER' in args or 'SINCE' in args)
                    test.assertNotIn('FROM',args)
                    if 'HEADER' in args:
                        test.assertIn('IN-REPLY-TO',args)
                    return 'OK',[b'1 2']
                second=args[0]==b'2'
                msg=EmailMessage()
                msg['From']='colleague@example.test' if second and not self.historical else 'customer@example.test'
                msg['To']='support@fixture.example'
                msg['Subject']='Question'
                msg['Message-ID']='<other@example.test>' if second else TARGET
                msg['References']=('<unrelated@example.test> '+ROOT) if second and self.historical else ROOT
                msg['Date']=('Wed, 21 Oct 2026 08:36:44 +0000' if self.historical else 'Thu, 22 Oct 2026 09:36:44 +0000') if second else 'Thu, 22 Oct 2026 08:36:44 +0000'
                msg.set_content('Historical response.' if second and self.historical else ('Cancel request.' if second else 'Please answer.'))
                if second and self.historical:
                    msg.add_alternative('<p>Divergent old HTML body.</p>',subtype='html')
                return 'OK',[(b'1 (X-GM-LABELS () BODY[] {99}',msg.as_bytes()),b')']
            def logout(self):
                pass
        for historical in (False,True):
            with patch.object(gmail_archive,'_imap',side_effect=lambda s:IMAP(historical)), \
                 patch.object(gmail_archive,'_find_folder',return_value='All Mail'):
                observed={}
                rows=gmail_archive.thread_with(settings(),'customer@example.test',thread_root=ROOT,
                                               observation=observed,body_limit=65536)
                self.assertTrue(observed['inventory_complete'])
                self.assertTrue(observed['complete'])
                self.assertEqual(len(rows),2)

    def test_real_literal_header_search_finds_escaped_newer_reply(self):
        from html import escape
        from cs.thread_key import thread_key
        test=self
        @header_batches
        class IMAP:
            def __init__(self,root):
                self.messages={}
                for uid,newer in ((b'1',False),(b'2',True)):
                    msg=EmailMessage()
                    msg['From']='customer@example.test'
                    msg['To']='support@fixture.example'
                    msg['Subject']='Question'
                    msg['Message-ID']='<newest@example.test>' if newer else TARGET
                    msg['References']=escape(root,quote=True) if newer else root
                    msg['Date']='Thu, 22 Oct 2026 09:36:44 +0000' if newer else 'Thu, 22 Oct 2026 08:36:44 +0000'
                    msg.set_content('Changed request.' if newer else 'Please answer.')
                    self.messages[uid]=msg
            def select(self,*a,**kw):
                return 'OK',[b'2']
            def uid(self,command,*args):
                if command=='SEARCH':
                    if 'SINCE' in args:
                        return 'OK',[b' '.join(self.messages)]
                    tokens=[arg[1:-1] for arg in args if isinstance(arg,str) and arg.startswith('"')]
                    test.assertTrue(tokens)
                    matches=[uid for uid,msg in self.messages.items() if any(
                        token.lower() in str(msg.get(header) or '').lower()
                        for token in tokens for header in ('Message-ID','References','In-Reply-To'))]
                    return 'OK',[b' '.join(matches)]
                return 'OK',[(b'1 (X-GM-LABELS () BODY[] {99}',self.messages[args[0]].as_bytes()),b')']
            def logout(self):
                pass
        for root in (ROOT,'<a&b\'"@example.test>'):
            with patch.object(gmail_archive,'_imap',side_effect=lambda s:IMAP(root)), \
                 patch.object(gmail_archive,'_find_folder',return_value='All Mail'):
                observed={}
                rows=gmail_archive.thread_with(settings(),'customer@example.test',thread_root=root,
                                               observation=observed,body_limit=65536)
                self.assertEqual(len(rows),2)
                self.assertEqual(thread_key(rows[0]['message_id'],rows[0]['references']),root)

    def test_real_reader_reports_ambiguous_identity_headers_as_incomplete(self):
        @header_batches
        class IMAP:
            def __init__(self,ambiguous):
                self.ambiguous=ambiguous
            def select(self,*a,**kw):
                return 'OK',[b'2']
            def uid(self,command,*args):
                if command=='SEARCH':
                    # Header search sees every field occurrence, unlike get().
                    return 'OK',[b'1 2']
                newer=args[0]==b'2'
                msg=EmailMessage()
                msg['From']='customer@example.test'
                msg['To']='support@fixture.example'
                msg['Subject']='Question'
                msg['Message-ID']='<newest@example.test>' if newer else TARGET
                msg['References']=ROOT
                msg['Date']='Thu, 22 Oct 2026 09:36:44 +0000' if newer else 'Thu, 22 Oct 2026 08:36:44 +0000'
                msg.set_content('Changed request.' if newer else 'Please answer.')
                raw=msg.as_bytes()
                if newer:
                    if self.ambiguous=='multiple-from':
                        raw=raw.replace(b'From: customer@example.test',b'From: customer@example.test, other@example.test',1)
                    else:
                        values={'References':'<unrelated@example.test>',
                                'Message-ID':'<different@example.test>',
                                'In-Reply-To':'<other@example.test>',
                                'From':'other@example.test','Date':'Wed, 21 Oct 2026 08:36:44 +0000',
                                'Subject':'Other subject'}
                        header=self.ambiguous.encode()+b': '
                        extra=header+values[self.ambiguous].encode()+b'\n'
                        if self.ambiguous=='In-Reply-To':
                            raw=b'In-Reply-To: '+ROOT.encode()+b'\n'+raw
                        raw=extra+raw
                return 'OK',[(b'1 (X-GM-LABELS () BODY[] {99}',raw),b')']
            def logout(self):
                pass
        for header in ('References','Message-ID','In-Reply-To','From','Date','Subject','multiple-from'):
            with patch.object(gmail_archive,'_imap',side_effect=lambda s:IMAP(header)), \
                 patch.object(gmail_archive,'_find_folder',return_value='All Mail'):
                observed={}
                gmail_archive.thread_with(settings(),'customer@example.test',thread_root=ROOT,
                                          observation=observed,body_limit=65536)
                self.assertFalse(observed['inventory_complete'],header)

    def window(self,mode):
        imap=WindowIMAP(mode)
        observed={}
        with patch.object(gmail_archive,'_imap',return_value=imap), \
             patch.object(gmail_archive,'_find_folder',return_value='All Mail'):
            rows=gmail_archive.thread_with(settings(),'customer@example.test',limit=100,observation=observed,
                body_limit=65536,thread_root=ROOT,thread_since=datetime(2026,10,21,8,36,44,tzinfo=timezone.utc))
        return rows,observed,imap

    def test_real_date_window_reads_the_thread_and_requires_every_uid(self):
        rows,observed,imap=self.window('ordinary')
        self.assertTrue(observed['inventory_complete'])
        self.assertTrue(imap.searches)
        self.assertTrue(all('SINCE' in query and query[-1]=='21-Oct-2026' for query in imap.searches))
        self.assertEqual((len(rows),imap.body_uids),(1,[b'1']))
        for mode in ('participant','older-date'):
            rows,_,imap=self.window(mode)
            self.assertEqual({row['from_addr'] for row in rows},{'customer@example.test','colleague@example.test'})
            self.assertEqual(set(imap.body_uids),{b'1',b'3'})
        with self.assertRaisesRegex(ValueError,'UID coverage'):
            self.window('uidgap')
        rows,_,_=self.window('html')
        self.assertIn('Additional HTML request.',''.join(value['body'] for value in rows[0]['body_alternatives']))


if __name__ == '__main__':
    os.environ.pop('CS_OPERATOR_EXECUTOR_CODEC', None)
    unittest.main()
