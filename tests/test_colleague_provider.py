"""Provider header evidence for colleague replies, including incomplete reads."""
from datetime import datetime, timezone
from email.message import EmailMessage
from email.utils import format_datetime
from types import SimpleNamespace
from unittest.mock import patch

import unittest

from cs import gmail_archive


SENDER = "teammate@example.test"


def _header(uid, labels=b"()", auto=None, **headers):
    message = EmailMessage()
    message["From"] = SENDER
    message["To"] = "north@example.test"
    message["Cc"] = "south@example.test"
    message["Date"] = format_datetime(datetime.now(timezone.utc))
    message["Message-ID"] = f"<reply-{uid}@example.test>"
    message["References"] = "<root@example.test>"
    if auto is not None:
        message["Auto-Submitted"] = auto
    for name, value in headers.items():
        message[name] = value
    prefix = f"1 (UID {uid} ".encode()
    if labels is not None:
        prefix += b"X-GM-LABELS " + labels + b" "
    return prefix + b"BODY[HEADER.FIELDS])", message.as_bytes()


class Provider:
    def __init__(self, rows, select="OK", search=("OK", [b"1"])):
        self.rows = rows
        self.select_status = select
        self.search = search
        self.requests = []

    def list(self):
        return "OK", [b'(\\All) "/" "All"', b'(\\Sent) "/" "Sent"']

    def select(self, folder, readonly=True):
        assert readonly
        return self.select_status, []

    def response(self, key):
        return key, [b"1"]

    def uid(self, command, *args):
        self.requests.append((command, args))
        return self.search if command == "SEARCH" else ("OK", self.rows)

    def logout(self):
        return "BYE", []


def _read(provider, reader="inbound_recent", colleagues=True):
    settings = SimpleNamespace(email_address="desk@example.test", colleague_address_set={SENDER} if colleagues else set())
    with patch.object(gmail_archive, "_imap", return_value=provider):
        return getattr(gmail_archive, reader)(settings, 14)


class ColleagueProvider(unittest.TestCase):
    def test_provider_proves_colleague_and_exact_to_cc(self):
        provider = Provider([_header(1, b'("\\Inbox" "Project Notes")', **{"In-Reply-To": "<root@example.test>"})])
        row, = _read(provider)
        self.assertTrue(row["is_colleague"])
        self.assertEqual(row["to"], ["north@example.test", "south@example.test"])
        self.assertEqual(row["email"], SENDER)
        self.assertEqual(row["message_id"], "<reply-1@example.test>")
        self.assertEqual(row["thread_key"], "<root@example.test>")
        self.assertEqual(row["in_reply_to"], "<root@example.test>")
        self.assertEqual(row["references"], "<root@example.test>")
        self.assertEqual([request[0] for request in provider.requests], ["SEARCH", "FETCH"])
        fields = provider.requests[1][1][1]
        self.assertIn("X-GM-LABELS", fields)
        self.assertIn("AUTO-SUBMITTED", fields)

    def test_unproven_colleague_mail_cannot_count_as_answer(self):
        for labels, auto in [(b"(\\Draft)", None), (b'(\\Trash)', None), (None, None),
                             (b"(\\Spam)", None), (b"()", "auto-replied"), (b"()", "auto-generated")]:
            with self.subTest(labels=labels, auto=auto):
                rows = _read(Provider([_header(1, labels, auto)]))
                self.assertFalse(any(row.get("is_colleague") for row in rows))

    def test_other_automatic_headers_veto_provider_proof(self):
        for name, value in (("X-Autoreply", "yes"), ("Precedence", "bulk"), ("Return-Path", "<>")):
            with self.subTest(header=name):
                provider = Provider([_header(1, **{name: value})])
                self.assertFalse(any(row.get("is_colleague") for row in _read(provider)))
                self.assertIn(name.upper(), provider.requests[1][1][1])

    def test_colleague_sweep_requires_complete_read(self):
        for reader in ("inbound_recent", "sent_recent"):
            for failure in ("select", "search", "missing", "wrong", "duplicate", "label_uid"):
                with self.subTest(reader=reader, failure=failure):
                    rows = [_header(1)]
                    provider = Provider(rows, "NO" if failure == "select" else "OK",
                        ("NO", [b"1"]) if failure == "search" else ("OK", [b"1 2"] if failure == "missing" else [b"1"]))
                    if failure == "wrong":
                        provider.rows = [_header(2)]
                    elif failure == "duplicate":
                        provider.rows *= 2
                    elif failure == "label_uid":
                        prefix, header = _header(1, b'("UID 1")')
                        provider.rows = [(prefix.replace(b"UID 1 ", b"", 1), header)]
                    with self.assertRaises(gmail_archive.ChunkFetchFailed):
                        _read(provider, reader)

    def test_empty_roster_keeps_original_query_and_row_shape(self):
        provider = Provider([_header(1)])
        row, = _read(provider, colleagues=False)
        self.assertNotIn("is_colleague", row)
        self.assertNotIn("to", row)
        self.assertNotIn("X-GM-LABELS", provider.requests[1][1][1])

    def test_colleague_sent_copy_is_not_root_wide_evidence(self):
        self.assertEqual(_read(Provider([_header(1)]), "sent_recent"), [])


if __name__ == "__main__":
    unittest.main()
