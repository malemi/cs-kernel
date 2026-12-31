#!/usr/bin/env python3
"""Contact history across every mailbox — and the mailboxes it could not read.

A company answers customers from several mailboxes; the operator's evidence is
scoped to one. `cs thread`, `cs ask` and `cs contacted` share that one bound, so
when they agree the agreement reads as three sources corroborating each other
while it is one absence reported three times. A colleague's reply, sent from his
own mailbox, is invisible to all three — and an operator concluded from them
that a prospect had waited two months unanswered, and drafted an apology for
silence that had not happened.

What these gates hold, in the order the work builds it:

  1. `imap_connection._imap` takes an EXPLICIT (address, password) and logs in with
     it; omitted, it is byte-for-byte today's behaviour, so no existing caller
     changes and none can be silently redirected to another mailbox.
  2. Another account's credential comes from ITS engine profile — owner-
     authenticated `settings.get`/`settings.get_secret` under that account's own
     uid and session files, the handover `cs init` already performs. Never from
     the environment: the operator's own Settings password is a different value
     and is never what opens the second mailbox. Cached per process (one round
     trip, not one per candidate contact).
  3. The credential cannot leak through `cs config`: it is in no `Settings`
     field, so it appears in neither the rendered report nor `--json`. Nor
     through an error message that happens to echo it back — reasons are
     redacted.
  4. ONE IMAP session per mailbox per process, reused across calls (two
     fan-outs over two mailboxes = two logins, not four), and a session that has
     since died is replaced rather than raised.
  5. A mailbox that cannot be read is `unreadable`, NEVER an empty result: the
     rows of the mailboxes that COULD be read are still returned, the failure
     names the mailbox, and the scope line says how many of how many were read.
  6. `unreadable` survives into every shape the CLI has. `cs contacted` grows a
     third outcome (exit 3) because its "no" is exit 1 and a failed login
     answering with it is the exact inversion this work exists to prevent;
     `cs history --json` carries the degraded-source note; a found message still
     answers YES even when the scope is incomplete, because a positive does not
     depend on what could not be read.
  7. No IMAP failure reaches `cli.main`'s connection handler, which would report
     it as "cannot reach the engine at wss://…" — a confidently wrong diagnosis
     — and none surfaces as a traceback.
  8. Only the two readers that decide nothing from "is this us" are fanned out.
     `thread_with` and `inbound_recent` derive direction from
     `settings.email_address` and would misattribute every message in somebody
     else's mailbox.
  9. The `--account` refusal no longer rests on "there is one mail credential,
     not one per account" — untrue the moment the kernel retrieves a second
     profile's password — and `history`, which reads every account already,
     refuses the flag on its own ground.
 10. A mailbox with NO engine profile — declared by address in the manifest,
     opened with a password from the clone's env — is read beside the profile
     accounts, session-cached like them, counted in the denominator and, when
     it has no credential, reported as `unreadable` with the fix in the
     message. That is the shape of the mailbox that answered the customer in
     the incident, and of every mailbox whose owner contributes nothing.

No network: `imaplib.IMAP4_SSL` and the engine RPC transport are replaced by
in-process doubles that implement the real protocol shapes (LIST special-use
flags, UID SEARCH/FETCH, the engine's `{values}` / `{key,value}` responses) and
raise the REAL exception types.
"""
from __future__ import annotations

import contextlib
import hashlib
import imaplib
import io
import json
import os
import tempfile
import unittest
from email.utils import format_datetime
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

from cs import cli
from cs import config as config_mod
from cs import config_report
from cs import gmail_archive, imap_connection, mailboxes
from cs import rpc as rpc_mod
from cs.config import Settings

OPERATOR = "support@acme.example"
OPERATOR_PW = "operator-app-pw-1111"
FOUNDER = "founder@acme.example"
FOUNDER_PW = "founder-app-pw-2222"
# The profile-less mailbox: declared in the manifest, opened with a password
# from the clone's env. Its owner is asked for nothing, which is the constraint
# the whole declared-mailbox surface exists to satisfy.
COLLEAGUE = "colleague@acme.example"
COLLEAGUE_PW = "colleague-app-pw-3333"
UNCREDENTIALED = "silent@acme.example"
UID_OPS = "uid-ops-acme"
UID_FOUNDER = "uid-founder-acme"

CONTACT = "prospect@customer.example"
STRANGER = "nobody@customer.example"

NOW = datetime.now(timezone.utc)


# --------------------------------------------------------------- the doubles


class FakeIMAP:
    """An IMAP server double: special-use LIST, UID SEARCH by TO/FROM, header
    FETCH. It speaks the same shapes `cs/gmail_archive.py` parses and raises
    `imaplib.IMAP4.error` — the real type — when a login is refused."""

    opened: list["FakeIMAP"] = []

    def __init__(self, host, port):
        self.host, self.port = host, port
        self.address = None
        self.folder = None
        self.dead = False
        self.commands = []
        self.logged_out = False
        FakeIMAP.opened.append(self)

    # -- protocol ---------------------------------------------------------
    def login(self, address, password):
        want = MAILBOXES.get(address)
        if want is None or want["password"] != password:
            raise imaplib.IMAP4.error(
                f"b'[AUTHENTICATIONFAILED] Invalid credentials for {address} "
                f"(tried {password})'"
            )
        self.address = address
        return "OK", [b"authenticated"]

    def noop(self):
        if self.dead:
            raise imaplib.IMAP4.abort("socket error: EOF")
        return "OK", [b""]

    def list(self):
        return "OK", [
            b'(\\HasNoChildren \\Sent) "/" "[Gmail]/Sent Mail"',
            b'(\\HasNoChildren \\All) "/" "[Gmail]/All Mail"',
        ]

    def select(self, folder, readonly=True):
        assert readonly, "the fan-out must never select a mailbox writable"
        self.folder = folder.strip('"')
        # A mailbox can fail the two fan-outs in two DIFFERENT places: they read
        # different folders, so a broken Sent folder is a SELECT failure on one
        # pass and nothing at all on the other.
        if "Sent" in self.folder and MAILBOXES[self.address].get("fail_select_sent"):
            raise imaplib.IMAP4.error(f"SELECT {self.folder} failed")
        return "OK", [b"1"]

    def _messages(self):
        box = MAILBOXES[self.address]
        return box["sent"] if "Sent" in (self.folder or "") else box["in"]

    def uid(self, command, *args):
        self.commands.append((command, self.folder, args))
        if command == "SEARCH":
            if "All" in (self.folder or "") and MAILBOXES[self.address].get(
                "fail_search_all"
            ):
                raise imaplib.IMAP4.error("SEARCH FROM failed")
            _none, key, value = args
            hits = [
                str(i + 1).encode()
                for i, m in enumerate(self._messages())
                if m["peer"] == value and key in ("TO", "FROM")
            ]
            return "OK", [b" ".join(hits)]
        if command == "FETCH":
            parts = []
            for uid in args[0].split(b","):
                msg = self._messages()[int(uid) - 1]
                raw = (
                    f"Date: {format_datetime(msg['date'])}\r\n"
                    f"From: {self.address if 'Sent' in self.folder else msg['peer']}\r\n"
                    f"To: {msg.get('to', msg['peer'] if 'Sent' in self.folder else self.address)}\r\n"
                    f"Subject: {msg['subject']}\r\n"
                    f"Message-ID: <{uid.decode()}@acme.example>\r\n\r\n"
                ).encode()
                parts.append((b"1 (BODY[HEADER])", raw))
            return "OK", parts
        raise AssertionError(f"unexpected UID command {command}")

    def logout(self):
        self.logged_out = True
        return "BYE", [b""]


def _msg(peer: str, subject: str, days_ago: int) -> dict:
    return {"peer": peer, "subject": subject, "date": NOW - timedelta(days=days_ago)}


MAILBOXES: dict[str, dict] = {}


def _reset_world(founder_password: str = FOUNDER_PW) -> None:
    """One operator mailbox that never wrote to the contact, one founder mailbox
    that answered them 61 days ago — the shape of the incident. Plus a
    profile-less colleague mailbox, which is the shape of the mailbox that
    actually answered: no engine profile, no daemon, nothing asked of its owner
    ever, reached with a declared address and a password from the clone's env."""
    MAILBOXES.clear()
    MAILBOXES.update(
        {
            OPERATOR: {"password": OPERATOR_PW, "sent": [], "in": []},
            FOUNDER: {
                "password": founder_password,
                "engine_password": founder_password,
                "sent": [_msg(CONTACT, "Re: your request", 61)],
                "in": [_msg(CONTACT, "private-label request", 62)],
            },
            COLLEAGUE: {
                "password": COLLEAGUE_PW,
                "sent": [_msg(CONTACT, "Re: private-label — happy to help", 60)],
                "in": [],
            },
        }
    )
    FakeIMAP.opened.clear()
    mailboxes._CREDENTIALS.clear()
    mailboxes._SESSIONS.clear()
    RPC_CALLS.clear()


RPC_CALLS: list[tuple[str, str]] = []


def _fake_rpc(settings, method, params=None, timeout=60, id_token=None):
    """The engine's own two answers, per PROFILE. The uid on the Settings is
    what decides whose mailbox is described — that is the owner-authentication
    this path rests on, so it is asserted rather than ignored."""
    uid = settings.engine_owner_uid
    RPC_CALLS.append((uid, method))
    assert uid, "an engine call with no owner uid cannot be owner-authenticated"
    assert settings.refresh_token_path.endswith(f"refresh_token-{uid}.json"), (
        "the per-account Settings must derive THAT uid's own session files, or "
        f"the call authenticates as somebody else: {settings.refresh_token_path}"
    )
    known = {UID_FOUNDER: FOUNDER, UID_OPS: OPERATOR}
    address = known.get(uid)
    if address is None:
        raise ConnectionRefusedError("no daemon for that profile")
    if method == "settings.get":
        return {"values": {"EMAIL_ADDRESS": address, "EMAIL_PASSWORD": "<set>"}}
    if method == "settings.get_secret":
        assert params == {"key": "EMAIL_PASSWORD"}, "one key per call, always"
        box = MAILBOXES[address]
        # What the PROFILE holds, which is not always what the server still
        # accepts — a rotated app password is the ordinary way a mailbox goes
        # unreadable, and it must not be simulated as an empty mailbox.
        return {"key": "EMAIL_PASSWORD", "value": box.get("engine_password", box["password"])}
    raise AssertionError(f"unexpected engine method {method}")


def _settings(**over) -> Settings:
    base = dict(
        _env_file=(),
        email_address=OPERATOR,
        email_password=OPERATOR_PW,
        engine_owner_uid=UID_OPS,
        accounts=f"ops:{UID_OPS},founder:{UID_FOUNDER}",
        accounts_default="ops",
        engine_ws_url="wss://engine.example.com",
        imap_host="imap.example.com",
        prog_name="acme-cs",
        slug="acme",
    )
    base.update(over)
    return Settings(**base)


@contextlib.contextmanager
def _world(settings: Settings, founder_password: str = FOUNDER_PW):
    """The doubles installed at the two real seams: the IMAP socket and the
    engine transport. Everything between them is the kernel's own code."""
    _reset_world(founder_password)
    orig_ssl = imaplib.IMAP4_SSL
    orig_rpc = rpc_mod.call_sync
    orig_mailboxes_rpc = mailboxes.rpc.call_sync
    orig_load = config_mod.load
    imaplib.IMAP4_SSL = FakeIMAP
    rpc_mod.call_sync = _fake_rpc
    mailboxes.rpc.call_sync = _fake_rpc

    def _load(engine_owner_uid=None):
        return settings if not engine_owner_uid else _settings(
            engine_owner_uid=engine_owner_uid
        )

    config_mod.load = _load
    mailboxes.config_mod.load = _load
    try:
        yield
    finally:
        imaplib.IMAP4_SSL = orig_ssl
        rpc_mod.call_sync = orig_rpc
        mailboxes.rpc.call_sync = orig_mailboxes_rpc
        config_mod.load = orig_load
        mailboxes.config_mod.load = orig_load
        mailboxes._SESSIONS.clear()
        mailboxes._CREDENTIALS.clear()


def _run(argv: list[str]) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = cli.main(argv)
    return code, out.getvalue(), err.getvalue()


# ------------------------------------------------------------------- gates


def _test_imap_credential_argument() -> None:
    """(1) The default is today's behaviour; an explicit pair is honoured."""
    settings = _settings()
    with _world(settings):
        M = imap_connection._imap(settings)
        assert M.address == OPERATOR, "no credential must mean the operator's own"
        M2 = imap_connection._imap(settings, (FOUNDER, FOUNDER_PW))
        assert M2.address == FOUNDER, "an explicit credential must be the one used"
        # the spaced app-password paste is still tolerated on both paths
        M3 = imap_connection._imap(settings, (FOUNDER, "foun der-app-pw-2222"))
        assert M3.address == FOUNDER, "spaced app password must still log in"
        refused = False
        try:
            imap_connection._imap(settings, (FOUNDER, "wrong-password"))
        except imaplib.IMAP4.error:
            refused = True
        assert refused, "a wrong password must raise, never open a session"


def _test_credential_comes_from_the_engine() -> None:
    """(2) Another mailbox's password is the ENGINE's, not the environment's,
    and it is fetched once per process."""
    settings = _settings()
    with _world(settings):
        mb = mailboxes.credential(settings, "founder", UID_FOUNDER)
        assert (mb.address, mb.password) == (FOUNDER, FOUNDER_PW)
        assert mb.password != settings.email_password, (
            "the second mailbox must NOT be opened with the operator's own "
            "credential — that would answer about the wrong mailbox"
        )
        assert [m for _u, m in RPC_CALLS] == ["settings.get", "settings.get_secret"]
        before = len(RPC_CALLS)
        for _ in range(5):
            mailboxes.credential(settings, "founder", UID_FOUNDER)
        assert len(RPC_CALLS) == before, (
            "the credential must be cached per process: a send gate asks once "
            f"per candidate contact, and {len(RPC_CALLS) - before} extra engine "
            "round trips per contact is not a cost a tick can carry"
        )
        # every call went out under the FOUNDER's uid, never the operator's
        assert {u for u, _m in RPC_CALLS} == {UID_FOUNDER}

    # An account whose profile has no password is unreadable, not empty.
    with _world(settings, founder_password=""):
        MAILBOXES[FOUNDER]["password"] = ""
        raised = ""
        try:
            mailboxes.credential(settings, "founder", UID_FOUNDER)
        except mailboxes.MailboxUnreadable as e:
            raised = str(e)
        assert "EMAIL_PASSWORD" in raised and FOUNDER in raised, (
            f"a profile with no stored password must name itself: {raised!r}"
        )


def _test_credential_cannot_leak_through_cs_config() -> None:
    """(3) No Settings field carries it, so `cs config` cannot print it — and
    an error message that echoes it back is redacted."""
    settings = _settings()
    with _world(settings):
        mailboxes.credential(settings, "founder", UID_FOUNDER)
        for name in type(settings).model_fields:
            assert getattr(settings, name, None) != FOUNDER_PW, (
                f"another mailbox's password reached Settings.{name} — from "
                "there `cs config` prints it unless someone remembers to add "
                "the field to SECRET_FIELDS"
            )
        rep = config_report.build(settings)
        rendered = config_report.render(rep) + json.dumps(rep, default=str)
        assert FOUNDER_PW not in rendered, "cs config printed another mailbox's password"
        assert OPERATOR_PW not in rendered, "cs config printed the operator's password"
        assert "email_password" in config_report.SECRET_FIELDS

    # The IMAP double echoes the attempted password in its refusal, exactly as
    # a chatty server could. The reason line must not carry it.
    with _world(settings):
        MAILBOXES[FOUNDER]["password"] = "rotated-yesterday"  # the profile still hands the old one
        fan = mailboxes.sent_to_across(settings, CONTACT)
        reasons = " ".join(u.reason for u in fan.unreadable)
        assert reasons, "a refused login must produce a reason"
        assert FOUNDER_PW not in reasons, f"the reason leaked the password: {reasons}"
        assert "<redacted>" in reasons, (
            f"a secret echoed back by the server must be redacted: {reasons}"
        )


def _test_one_session_per_mailbox_per_process() -> None:
    """(4) Reuse, not reconnect — and a dead session is replaced."""
    settings = _settings()
    with _world(settings):
        mailboxes.sent_to_across(settings, CONTACT)
        mailboxes.inbound_since_across(settings, CONTACT)
        assert len(FakeIMAP.opened) == 2, (
            "two fan-outs over two mailboxes opened "
            f"{len(FakeIMAP.opened)} sessions — the per-call TLS+LOGIN+LIST+"
            "SELECT is the entire cost of reading N mailboxes, so sessions are "
            "held per mailbox for the process"
        )
        assert {m.address for m in FakeIMAP.opened} == {OPERATOR, FOUNDER}

        # a session that died between calls: replaced, and the answer still comes
        for m in FakeIMAP.opened:
            m.dead = True
        fan = mailboxes.sent_to_across(settings, CONTACT)
        assert len(FakeIMAP.opened) == 4, "a dead session must be reopened"
        assert fan.complete, "a reopened session must not report the mailbox unreadable"
        assert len(fan.rows) == 1

        mailboxes.close_sessions()
        assert not mailboxes._SESSIONS, "close_sessions must leave nothing open"


def _test_fanout_tags_rows_and_names_what_it_could_not_read() -> None:
    """(5) Rows carry their mailbox; a bad credential is `unreadable`, never an
    empty result; and only the self-free readers are fanned out."""
    settings = _settings()
    with _world(settings):
        fan = mailboxes.sent_to_across(settings, CONTACT)
        assert [r["mailbox"] for r in fan.rows] == [FOUNDER], (
            "the answer must say WHICH mailbox wrote — the operator's did not"
        )
        assert fan.complete and set(fan.read) == {OPERATOR, FOUNDER}
        assert fan.note() is None, "a complete scope must carry no degraded note"

        inb = mailboxes.inbound_since_across(settings, CONTACT)
        assert [r["mailbox"] for r in inb.rows] == [FOUNDER], (
            "inbound must fan out too, or the reply gate stays single-mailbox"
        )

    with _world(settings):
        MAILBOXES[FOUNDER]["password"] = "rotated-yesterday"
        fan = mailboxes.sent_to_across(settings, CONTACT)
        assert fan.read == [OPERATOR], f"the readable mailbox must still be read: {fan.read}"
        assert not fan.complete and len(fan.unreadable) == 1
        u = fan.unreadable[0]
        assert u.account == "founder" and u.address == FOUNDER, (
            "the failure must NAME the mailbox to fix, or the operator cannot act"
        )
        assert "1 of 2 mailbox(es) read" in fan.scope_line()
        assert FOUNDER in fan.scope_line() and "UNREADABLE" in fan.scope_line()
        assert "not proof that none exists" in (fan.note() or ""), fan.note()

    # An account whose engine cannot be reached at all: unreadable, and the
    # failure is per mailbox — the operator's own answer still comes back.
    with _world(settings):
        s = _settings(accounts=f"ops:{UID_OPS},ghost:uid-no-such-profile")
        fan = mailboxes.sent_to_across(s, CONTACT)
        assert fan.read == [OPERATOR] and len(fan.unreadable) == 1
        assert fan.unreadable[0].account == "ghost"

    # (8) exactly two readers are fanned out, and they are the two that decide
    # nothing from "is this us".
    fanned = {n for n in dir(mailboxes) if n.endswith("_across")}
    assert fanned == {"sent_to_across", "inbound_since_across",
                      "headers_since_across"}, fanned
    doc = " ".join((mailboxes.headers_since_across.__doc__ or "").split())
    assert "operator decision of 2026-10-06" in doc, doc
    assert "self-owner skip" in doc and "Unreadable evidence still refuses" in doc, doc

    for reader in ("thread_with", "inbound_recent"):
        src = gmail_archive.__dict__[reader].__doc__ or ""
        assert "SINGLE-MAILBOX" in src, (
            f"{reader} stays single-mailbox and must SAY so in its docstring"
        )


def _test_contacted_has_a_third_outcome() -> None:
    """(6)(7) `contacted` cannot render an unreadable mailbox as 'never'."""
    settings = _settings()
    with _world(settings):
        code, out, err = _run(["contacted", CONTACT])
        assert code == 1, f"a real, read absence stays exit 1: {code} {out}"
        assert out.startswith("no — "), out
        assert "scope:" in out and "1 of 1 mailbox(es) read" in out, (
            f"every answer must print the scope it read: {out}"
        )
        assert "ONE mailbox" in out and "history" in out, (
            "the line must say it is one mailbox and where the wider question "
            f"lives, instead of ending on an unqualified verdict: {out}"
        )
        assert "ground truth" not in out, (
            f"'ground truth' at the end of a one-mailbox line reads as a verdict "
            f"on the company, and was read as one: {out}"
        )

    with _world(settings):
        MAILBOXES[OPERATOR]["password"] = "rotated-yesterday"
        code, out, err = _run(["contacted", CONTACT])
        assert code == 3, (
            f"a mailbox that could not be read must NOT exit 1 ('no'): rc={code}\n{out}{err}"
        )
        assert "UNKNOWN" in out and "not a 'no'" in out, out
        assert OPERATOR in out, "the unreadable mailbox must be named"
        assert "Traceback" not in out + err, (
            f"a refused IMAP login used to surface as a traceback: {err}"
        )
        assert "cannot reach the engine" not in out + err, (
            "an IMAP failure reported as an engine failure is a confidently "
            f"wrong diagnosis: {out}{err}"
        )

    # a connection-level IMAP failure: same three-way outcome, still not
    # reported as an unreachable engine.
    settings2 = _settings()
    with _world(settings2):
        def _refuse(host, port):
            raise ConnectionRefusedError(f"[Errno 111] connect to {host}:{port}")

        imaplib.IMAP4_SSL = _refuse
        code, out, err = _run(["contacted", CONTACT])
        assert code == 3, f"rc={code}: {out}{err}"
        assert "cannot reach the engine" not in out + err, out + err
        assert "Traceback" not in out + err


def _test_history_verb() -> None:
    """(6) The verb: per mailbox, both directions, unreadable named, and a
    positive answer that survives an incomplete scope."""
    settings = _settings()
    with _world(settings):
        code, out, err = _run(["history", CONTACT])
        assert code == 0, f"a found history is exit 0: {code}\n{out}{err}"
        assert "YES" in out and FOUNDER in out, out
        assert "1 message(s) sent to them, 1 received" in out, out
        assert "scope: 2 of 2 mailbox(es) read" in out, out
        assert OPERATOR in out, "the mailbox that found nothing is still in scope"

    with _world(settings):
        code, out, err = _run(["history", STRANGER])
        assert code == 1, f"a complete scope with no history is a real 'never': {code}"
        assert "no —" in out and "scope: 2 of 2" in out, out

    with _world(settings):
        MAILBOXES[FOUNDER]["password"] = "rotated-yesterday"
        code, out, err = _run(["history", STRANGER])
        assert code == 3, f"nothing found + an unreadable mailbox is not 'never': {code}"
        assert "UNKNOWN" in out and "not a 'no'" in out, out
        assert "1 of 2 mailbox(es) read" in out, out

        # --json carries the same three facts a machine reader needs
        code, out, err = _run(["history", STRANGER, "--json"])
        payload = json.loads(out)
        assert code == 3
        assert payload["found"] is False
        assert payload["scope"]["complete"] is False
        assert payload["scope"]["read"] == [OPERATOR]
        assert payload["scope"]["unreadable"][0]["account"] == "founder"
        assert payload["note"] and "INCOMPLETE" in payload["note"]
        assert FOUNDER_PW not in out, "the JSON shape leaked a mailbox password"

    with _world(settings):
        MAILBOXES[OPERATOR]["sent"] = [_msg(CONTACT, "our own reply", 3)]
        MAILBOXES[FOUNDER]["password"] = "rotated-yesterday"
        code, out, err = _run(["history", CONTACT, "--json"])
        payload = json.loads(out)
        assert code == 3, "a positive finding stays visible, but unreadable evidence exits 3"
        assert payload["found"] is True and payload["scope"]["complete"] is False
        assert payload["note"], "the degraded source must travel with the data"


def _test_one_mailbox_is_counted_once() -> None:
    """(5) The scope DENOMINATOR is mailboxes, not failures.

    The two fan-outs read different folders, so one dead mailbox fails them in
    two different places — a SELECT on the Sent pass, a SEARCH on the All Mail
    pass. Deduping whole records let that mailbox be counted twice and printed
    twice: `scope: 1 of 3 mailbox(es) read` out of two mailboxes. A scope line
    that overstates its own denominator is the same class of wrong evidence as
    the absence this work exists to stop, so it is held by its own gate."""
    settings = _settings()
    with _world(settings):
        MAILBOXES[FOUNDER]["fail_select_sent"] = True
        MAILBOXES[FOUNDER]["fail_search_all"] = True

        one_way = mailboxes.sent_to_across(settings, CONTACT)
        other_way = mailboxes.inbound_since_across(settings, CONTACT)
        assert one_way.unreadable[0].reason != other_way.unreadable[0].reason, (
            "this gate is only meaningful while the two passes fail DIFFERENTLY"
        )

        fan = mailboxes.merge_directions(one_way, other_way)
        assert len(fan.unreadable) == 1, (
            f"one mailbox, one record — got {len(fan.unreadable)}: "
            f"{[u.describe() for u in fan.unreadable]}"
        )
        assert fan.read == [OPERATOR]
        assert "1 of 2 mailbox(es) read" in fan.scope_line(), fan.scope_line()
        assert fan.scope_line().count(FOUNDER) == 1, (
            f"the mailbox is named once, not once per failure: {fan.scope_line()}"
        )
        reason = fan.unreadable[0].reason
        assert "SELECT" in reason and "SEARCH" in reason, (
            f"two different diagnoses of one mailbox are both kept — the "
            f"operator needs both to know what to fix: {reason}"
        )

    with _world(settings):
        # The ordinary case — a refused login fails both passes the SAME way —
        # collapses to one reason, never a doubled one.
        MAILBOXES[FOUNDER]["password"] = "rotated-yesterday"
        fan = mailboxes.merge_directions(
            mailboxes.sent_to_across(settings, CONTACT),
            mailboxes.inbound_since_across(settings, CONTACT),
        )
        assert len(fan.unreadable) == 1
        assert " / " not in fan.unreadable[0].reason, (
            f"an identical reason must not be repeated: {fan.unreadable[0].reason}"
        )

    with _world(settings):
        # …and through the CLI, where the operator actually reads it.
        MAILBOXES[FOUNDER]["fail_select_sent"] = True
        MAILBOXES[FOUNDER]["fail_search_all"] = True
        code, out, err = _run(["history", CONTACT])
        assert code == 3, f"rc={code}: {out}{err}"
        assert "1 of 2 mailbox(es) read" in out, out
        scope = [ln for ln in out.splitlines() if ln.startswith("scope:")][0]
        assert scope.count(FOUNDER) == 1, scope
        code, out, err = _run(["history", CONTACT, "--json"])
        payload = json.loads(out)
        assert len(payload["scope"]["unreadable"]) == 1, payload["scope"]
        assert len(payload["scope"]["read"]) == 1


def _test_declared_mailboxes_join_the_fanout() -> None:
    """(10) A mailbox with NO engine profile is read, counted and named.

    The mailbox that answered the customer in the incident has no profile and
    never will — its owner contributes nothing, ever, which is the binding
    constraint. It is declared by address in `manifest.toml
    [operator].read_mailboxes` and opened with an ordinary IMAP password from
    the clone's env, beside the profile accounts, in the same fan-out."""
    settings = _settings(
        read_mailboxes=f"{COLLEAGUE},{UNCREDENTIALED}",
        read_mailbox_passwords=f"{COLLEAGUE}:{COLLEAGUE_PW}",
    )
    with _world(settings):
        fan = mailboxes.sent_to_across(settings, CONTACT)
        senders = {r["mailbox"] for r in fan.rows}
        assert COLLEAGUE in senders, (
            f"the profile-less mailbox that answered was not read: {fan.scope_line()}"
        )
        assert FOUNDER in senders, "the profile accounts must still be read"
        assert set(fan.read) == {OPERATOR, FOUNDER, COLLEAGUE}

        # The declared mailbox with no credential: UNREADABLE, named, with the
        # fix in the message — never an absence, and never a load failure.
        assert [u.address for u in fan.unreadable] == [UNCREDENTIALED]
        u = fan.unreadable[0]
        assert u.account == mailboxes.DECLARED
        assert "no credential configured" in u.reason and UNCREDENTIALED in u.reason
        assert "CS_READ_MAILBOX_PASSWORDS" in u.reason, (
            f"the operator is the one person who can fix this — the line must "
            f"say where the credential goes: {u.reason}"
        )

        # The denominator counts profiles ∪ declared, all four of them.
        assert "3 of 4 mailbox(es) read" in fan.scope_line(), fan.scope_line()

    with _world(settings):
        # One session per mailbox per process, declared ones included: three
        # readable mailboxes, two fan-outs, three logins.
        mailboxes.sent_to_across(settings, CONTACT)
        mailboxes.inbound_since_across(settings, CONTACT)
        assert len(FakeIMAP.opened) == 3, (
            f"{len(FakeIMAP.opened)} logins for three readable mailboxes over two "
            "fan-outs — a declared mailbox must be session-cached like any other"
        )

    with _world(settings):
        # A refused declared credential is redacted like any other, and the
        # answer stays incomplete rather than empty.
        MAILBOXES[COLLEAGUE]["password"] = "rotated-yesterday"
        code, out, err = _run(["history", CONTACT, "--json"])
        payload = json.loads(out)
        assert code == 3, "the founder's message stays found, but unreadable evidence exits 3"
        assert payload["scope"]["complete"] is False
        addrs = {u["address"] for u in payload["scope"]["unreadable"]}
        assert addrs == {COLLEAGUE, UNCREDENTIALED}, payload["scope"]
        assert COLLEAGUE_PW not in out, "a declared credential leaked into --json"
        assert "<redacted>" in out, "the server echoed the password back unredacted"

    with _world(settings):
        # A mailbox an ENGINE PROFILE already covers, declared again: read once,
        # counted once. The declaration is a list a human maintains, so it will
        # eventually name a mailbox that is reachable both ways. (The operator's
        # OWN address is refused outright at config load — gate 45 — because
        # there the duplicate would carry a second credential for the identity
        # mailbox.)
        s = _settings(
            read_mailboxes=f"{FOUNDER},{COLLEAGUE}",
            read_mailbox_passwords=f"{FOUNDER}:{FOUNDER_PW},{COLLEAGUE}:{COLLEAGUE_PW}",
        )
        fan = mailboxes.sent_to_across(s, CONTACT)
        assert fan.read.count(FOUNDER) == 1 and fan.complete
        assert "3 of 3 mailbox(es) read" in fan.scope_line(), fan.scope_line()


def _test_account_refusal_message() -> None:
    """(9) The refusal that rested on a sentence step 2 makes false."""
    settings = _settings()
    with _world(settings):
        code, out, err = _run(["--account", "founder", "contacted", CONTACT])
        assert code == 2, f"the refusal must stand: {code}"
        assert "one mail credential" not in err, (
            "the kernel now retrieves a second profile's credential, so the "
            f"refusal may no longer rest on that ground: {err}"
        )
        assert "engine profile" in err, err
        assert "history" in err, (
            f"the refusal must point at the verb that CAN answer wider: {err}"
        )

    with _world(settings):
        code, out, err = _run(["--account", "founder", "history", CONTACT])
        assert code == 2, f"--account cannot select a scope history already reads: {code}"
        assert "configured mailbox scope" in err, err
        assert "fixed self-owner skip" in err, err
        assert "naming read, unreadable and skipped mailboxes" in err, err
        assert "switches only the engine profile" in err, err
        assert "cannot narrow or widen that scope" in err, err


def _test_load_targets_another_profiles_session() -> None:
    """(2, the load half, without doubles) `config.load(engine_owner_uid=…)`
    really does derive THAT uid's own session files — which is what makes the
    engine call authenticate as that profile's owner rather than the
    operator's."""
    with tempfile.TemporaryDirectory() as td:
        home, cwd = Path(td, "home"), Path(td, "cwd")
        home.mkdir(), cwd.mkdir()
        env_keep = {k: os.environ.get(k) for k in ("HOME", "CS_ENGINE_OWNER_UID")}
        old_cwd = os.getcwd()
        try:
            os.environ["HOME"] = str(home)
            os.environ["CS_ENGINE_OWNER_UID"] = UID_OPS
            os.chdir(cwd)
            default = config_mod.load()
            other = config_mod.load(engine_owner_uid=UID_FOUNDER)
            assert default.engine_owner_uid == UID_OPS
            assert other.engine_owner_uid == UID_FOUNDER, (
                "the explicit uid must beat the process environment, or a "
                "fan-out authenticates every account as the operator"
            )
            assert other.refresh_token_path.endswith(f"refresh_token-{UID_FOUNDER}.json")
            assert default.refresh_token_path.endswith(f"refresh_token-{UID_OPS}.json")
            assert other.slug == default.slug, (
                "a change of engine identity is never a change of company"
            )
        finally:
            os.chdir(old_cwd)
            for k, v in env_keep.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v


def _test_shared_single_address_owner_skip() -> None:
    settings = _settings(read_mailboxes=COLLEAGUE,
                         read_mailbox_passwords=f"{COLLEAGUE}:{COLLEAGUE_PW}")
    for reader in (mailboxes.sent_to_across, mailboxes.inbound_since_across):
        with _world(settings):
            fan = reader(settings, f"  {COLLEAGUE.upper()}  ")
            assert fan.complete and not fan.unreadable
            assert [k.address for k in fan.skipped] == [COLLEAGUE]
            assert COLLEAGUE not in {m.address for m in FakeIMAP.opened}
            assert set(fan.read) == {OPERATOR, FOUNDER}
            assert "2 of 3 mailbox(es) read" in fan.scope_line()
            assert "not asked about their own owner" in fan.scope_line()
    for key in ("TO", "FROM"):
        with _world(settings):
            fan = mailboxes.headers_since_across(settings, [COLLEAGUE], key)
            assert [k.address for k in fan.skipped] == [COLLEAGUE]
            assert COLLEAGUE not in {m.address for m in FakeIMAP.opened}
            assert fan.complete
    with _world(settings):
        sent = mailboxes.sent_to_across(settings, COLLEAGUE)
        inbound = mailboxes.inbound_since_across(settings, COLLEAGUE)
        fan = mailboxes.merge_directions(sent, inbound)
        assert len(fan.skipped) == 1 and fan.complete
        assert "2 of 3 mailbox(es) read" in fan.scope_line()
        assert fan.as_dict()["scope"]["skipped"][0]["address"] == COLLEAGUE


def _test_history_owner_flip_and_other_side() -> None:
    settings = _settings(read_mailboxes=COLLEAGUE,
                         read_mailbox_passwords=f"{COLLEAGUE}:{COLLEAGUE_PW}")
    for genuine in (False, True):
        with _world(settings):
            for box in MAILBOXES.values():
                box["sent"], box["in"] = [], []
            own_outbox = _msg(COLLEAGUE, "Sent only to a third party", 1)
            own_outbox["to"] = "third-party@elsewhere.example"
            MAILBOXES[COLLEAGUE]["in"] = [own_outbox]
            if genuine:
                MAILBOXES[OPERATOR]["in"] = [_msg(COLLEAGUE, "Actual answer to support", 1)]
            for json_mode in (False, True):
                argv = ["history", COLLEAGUE] + (["--json"] if json_mode else [])
                code, out, err = _run(argv)
                assert code == (0 if genuine else 1), (code, out, err)
                assert not err
                assert COLLEAGUE not in {m.address for m in FakeIMAP.opened}
                if json_mode:
                    data = json.loads(out)
                    assert data["found"] is genuine and data["scope"]["complete"]
                    assert data["scope"]["skipped"][0]["address"] == COLLEAGUE
                    assert len(data["scope"]["skipped"]) == 1
                    assert data["inbound"] == int(genuine)
                else:
                    assert "not asked about their own owner" in out
                    assert ("YES" if genuine else "Its own mailbox was deliberately not asked") in out
                    assert "no mailbox in scope has ever exchanged" not in out
    with _world(settings):
        MAILBOXES[FOUNDER]["password"] = "rotated-yesterday"
        for genuine in (False, True):
            MAILBOXES[OPERATOR]["in"] = [_msg(COLLEAGUE, "Actual answer", 1)] if genuine else []
            code, out, err = _run(["history", COLLEAGUE, "--json"])
            assert code == 3, (code, out, err)
            data = json.loads(out)
            assert data["found"] is genuine and not data["scope"]["complete"]
            assert data["scope"]["unreadable"] and data["scope"]["skipped"]


def _test_one_mailbox_owner_skip_and_unknown_credentials() -> None:
    settings = _settings(accounts="")
    for verb in ("history", "contacted"):
        with _world(settings):
            code, out, err = _run([verb, OPERATOR])
            assert code == 1 and not err, (code, out, err)
            assert "not asked about their own owner" in out
            assert "0 of 1 mailbox(es) read" in out
            assert not FakeIMAP.opened
    with _world(settings):
        fan = mailboxes.sent_to_here(settings, f"  {OPERATOR.upper()}  ")
        assert fan.complete and len(fan.skipped) == 1 and not fan.read
        assert not FakeIMAP.opened
    missing = _settings(accounts=f"ops:{UID_OPS},ghost:unknown-profile",
                        read_mailboxes=COLLEAGUE, read_mailbox_passwords="")
    with _world(missing):
        fan = mailboxes.inbound_since_across(missing, COLLEAGUE)
        assert not fan.complete and len(fan.unreadable) == 2
        assert not fan.skipped
        assert {u.account for u in fan.unreadable} == {"ghost", mailboxes.DECLARED}
        code, out, err = _run(["history", COLLEAGUE])
        assert code == 3 and "UNKNOWN" in out


def _test_merged_skip_union_and_distinct_denominator() -> None:
    skipped = mailboxes.Skipped("declared", COLLEAGUE, "first reason")
    other = mailboxes.Skipped("declared", f"  {COLLEAGUE.upper()}  ", "second reason")
    left = mailboxes.Fanout([], [OPERATOR, COLLEAGUE], [], [skipped])
    right = mailboxes.Fanout([], [OPERATOR.upper()], [], [other])
    fan = mailboxes.merge_directions(left, right)
    assert fan.read == [OPERATOR, COLLEAGUE]
    assert len(fan.skipped) == 1 and fan.complete
    assert "first reason" in fan.skipped[0].reason and "second reason" in fan.skipped[0].reason
    assert "2 of 2 mailbox(es) read" in fan.scope_line(), fan.scope_line()
    failed = mailboxes.Fanout([], [], [mailboxes.Unreadable("declared", f"  {COLLEAGUE.upper()}  ", "failed")], [skipped])
    fan = mailboxes.merge_directions(left, failed)
    assert fan.read == [OPERATOR] and not fan.complete
    assert len(fan.skipped) == 1 and len(fan.unreadable) == 1
    assert "1 of 2 mailbox(es) read" in fan.scope_line()


class SentInventoryIMAP(FakeIMAP):
    """Whole-folder protocol, with independently faultable selection, search and literals."""

    def __init__(self, host, port, records, fault):
        super().__init__(host, port)
        self.records = records
        self.positions = {uid: position for position, uid in enumerate(sorted(records, key=int), 1)}
        self.fault = fault
        self.selections = 0
        self.searches = 0
        self.pending_responses = {}

    def list(self):
        if self.fault == "list_failed":
            return "NO", [None]
        if self.fault == "ambiguous_folder":
            return "OK", [b'(\\Sent) "/" "Special/Outgoing"', b'(\\Sent) "/" "Other/Outgoing"']
        if self.fault == "malformed_folder":
            return "OK", [b'(\\Sent) "/" "Special/Outgoing']
        if self.fault == "malformed_additional_folder":
            return "OK", [b'(\\Sent) "/" "Special/Outgoing"', b'(\\Sent) "/" "Other/Outgoing']
        return "OK", [b'(\\HasNoChildren \\Sent) "/" "Special/Outgoing"']

    def select(self, folder, readonly=True):
        assert readonly and folder == '"Special/Outgoing"'
        self.selections += 1
        self.pending_responses.clear()
        if self.fault == "select_failed" or (self.fault == "reselect_failed" and self.selections == 2):
            return "NO", [None]
        count = [str(len(self.records)).encode()]
        self.pending_responses["EXISTS"] = count
        if self.fault == "invalid_validity":
            validity = [b"0"]
        elif self.fault == "ambiguous_validity":
            validity = [b"17", b"18"]
        elif self.fault == "missing_validity":
            validity = [None]
        else:
            validity = [b"18" if self.fault == "changed_validity" and self.selections == 2 else b"17"]
        self.pending_responses["UIDVALIDITY"] = validity
        self.pending_responses["UIDNEXT"] = [str(max(map(int, self.records), default=0) + 1).encode()]
        return "OK", count

    def response(self, code):
        return code, self.pending_responses.pop(code, [None])

    def uid(self, command, *args):
        self.commands.append((command, args))
        if command == "SEARCH":
            assert args == (None, "ALL"), args
            self.searches += 1
            if self.fault == "search_failed" or (self.fault == "research_failed" and self.searches == 2):
                return "NO", [None]
            if self.fault == "timeout":
                raise TimeoutError("fixture search deadline")
            ids = list(self.records)
            if self.fault == "duplicate_search":
                ids.append(ids[0])
            if self.fault == "partial_search":
                ids.pop()
            if self.fault == "invalid_search":
                ids.append(b"0")
            if self.fault == "changed_search" and self.searches == 2:
                ids[-1] = b"9999"
            if self.fault == "ambiguous_search":
                return "OK", [b" ".join(ids), b"9999"]
            if self.fault == "missing_search":
                return "OK", [None]
            # A different order still represents the same UID inventory.
            if self.searches == 2:
                ids.reverse()
            return "OK", [b" ".join(ids)]
        assert command == "FETCH" and "UID" in args[1] and "BODY.PEEK[HEADER.FIELDS" in args[1]
        ids = args[0].split(b",")
        assert 0 < len(ids) <= 200
        if self.fault == "fetch_failed":
            return "NO", [None]
        parts = []
        for uid in reversed(ids):
            raw = self.records[uid]
            meta = str(self.positions[uid]).encode() + b" (UID " + uid + b" BODY[HEADER.FIELDS (DATE FROM TO CC BCC SUBJECT MESSAGE-ID REFERENCES IN-REPLY-TO)] {" + str(len(raw)).encode() + b"}"
            parts.extend([(meta, raw), b")"])
        if self.fault == "missing_uid":
            parts = parts[2:]
        elif self.fault == "missing_uid_metadata":
            parts[0] = (parts[0][0].replace(b"UID " + ids[-1] + b" ", b""), parts[0][1])
        elif self.fault == "duplicate_uid":
            parts.extend(parts[:2])
        elif self.fault == "wrong_uid":
            parts[0] = (parts[0][0].replace(b"UID " + ids[-1], b"UID 9999"), parts[0][1])
        elif self.fault == "missing_literal":
            parts[0] = (parts[0][0], b"")
        elif self.fault == "ambiguous_uid":
            parts[0] = (parts[0][0].replace(b"UID ", b"UID 9999 UID "), parts[0][1])
        elif self.fault == "invalid_uid_token":
            parts[0] = (parts[0][0].replace(b"UID " + ids[-1], b"UID " + ids[-1] + b".0"), parts[0][1])
        elif self.fault == "uid_in_section":
            meta, raw = parts[0]
            parts[0] = (meta.replace(b"UID " + ids[-1] + b" ", b"").replace(b"(DATE", b"(UID " + ids[-1]), raw)
        elif self.fault == "wrong_literal_section":
            parts[0] = (b"1 (UID " + ids[-1] + b" BODY[TEXT] {" + str(len(parts[0][1])).encode() + b"}", parts[0][1])
        elif self.fault == "wrong_header_fields":
            parts[0] = (parts[0][0].replace(b"DATE FROM", b"DATE SENDER"), parts[0][1])
        elif self.fault == "wrong_literal_size":
            parts[0] = (parts[0][0].rsplit(b"{", 1)[0] + b"{1}", parts[0][1])
        elif self.fault in ("uid_after_literal", "duplicate_uid_trailer", "conflicting_uid_trailer", "unclosed_fetch"):
            if self.fault == "uid_after_literal":
                for index, uid in enumerate(reversed(ids)):
                    meta, raw = parts[index * 2]
                    parts[index * 2:index * 2 + 2] = [(meta.replace(b"UID " + uid + b" ", b""), raw), b" UID " + uid + b")"]
            elif self.fault == "duplicate_uid_trailer":
                parts[1] = b" UID " + ids[-1] + b")"
            elif self.fault == "conflicting_uid_trailer":
                parts[1] = b" UID 9999)"
            else:
                parts[1] = b""
        return "OK", parts


@contextlib.contextmanager
def _inventory_world(records, fault=None, settings=None):
    with _world(settings or _settings()), patch.object(
        imaplib, "IMAP4_SSL", side_effect=lambda host, port: SentInventoryIMAP(host, port, records, fault)
    ):
        yield


def _inventory_cli(argv):
    # argparse's usage failures exit directly; capture them like the console script.
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = cli.main(argv)
        except SystemExit as exc:
            code = exc.code
    return code, out.getvalue(), err.getvalue()


def _sent_header(uid, recipient="unlisted@fixture.invalid"):
    return (f"Date: Tue, 1 Dec 2026 10:00:00 +0000\r\nFrom: {OPERATOR}\r\n"
            f"To: {recipient}\r\nCc: copied@fixture.invalid\r\nBcc: blind@fixture.invalid\r\n"
            f"Message-ID: <{uid}@fixture.invalid>\r\nSubject: Synthetic inventory\r\n\r\n").encode()


class SentInventoryWire(imaplib.IMAP4):
    """Use the real IMAP parser and command lifecycle over an in-memory wire."""

    def __init__(self, host, port, literal, fault):
        self.header_literal = literal
        self.fault = fault
        self.searches = 0
        self.fetches = 0
        self.lists = 0
        self.selections = 0
        self.closed = False
        self.logout_started = False
        self.logout_lines = 0
        super().__init__(host, port)

    def open(self, host, port, timeout=None):
        self.host, self.port = host, port
        self.file = io.BytesIO(b"* OK fixture ready\r\n")

    def send(self, data):
        assert self.file.read() == b"", "previous response was not fully consumed"
        tag, command, *args = data.rstrip(b"\r\n").split(b" ")
        tagged = b" OK fixture completed\r\n"
        if command == b"CAPABILITY":
            response = b"* CAPABILITY IMAP4rev1 SPECIAL-USE\r\n"
        elif command == b"LOGIN":
            assert args[0] == OPERATOR.encode()
            response = b""
        elif command == b"LIST":
            self.lists += 1
            response = b'* LIST (\\Sent) "/" "Special/Outgoing"\r\n'
            if self.fetches and self.fault == "moved_sent":
                response = b'* LIST () "/" "Special/Outgoing"\r\n* LIST (\\Sent) "/" "Other/Outgoing"\r\n'
            if self.fetches and self.fault == "ambiguous_final_sent":
                response += b'* LIST (\\Sent) "/" "Other/Outgoing"\r\n'
            if self.fetches and self.fault == "contradictory_final_sent":
                response += b'* LIST () "/" "Special/Outgoing"\r\n'
            if self.fault == "unselectable_sent":
                response = b'* LIST (\\Sent \\Noselect) "/" "Special/Outgoing"\r\n'
            if self.fetches and self.fault == "expunge_during_final_list":
                response += b"* 1 EXPUNGE\r\n"
        elif command == b"EXAMINE":
            assert args == [b'"Special/Outgoing"']
            self.selections += 1
            response = b"* 1 EXISTS\r\n* 0 RECENT\r\n* OK [UIDVALIDITY 17] fixture validity\r\n"
            if self.fault != "missing_uidnext":
                next_uid = b"12"
                if self.fault == "uidnext_between_searches" and self.selections == 2:
                    next_uid = b"13"
                elif self.fault == "invalid_uidnext":
                    next_uid = b"0"
                elif self.fault == "uidnext_not_after_uid":
                    next_uid = b"11"
                response += b"* OK [UIDNEXT " + next_uid + b"] fixture next UID\r\n"
                if self.fault == "ambiguous_uidnext":
                    response += b"* OK [UIDNEXT 13] fixture conflicting next UID\r\n"
                if self.fault == "lowercase_uidnext_selection":
                    response = response.replace(b"[UIDNEXT ", b"[uidnext ")
            if self.fault == "uidnotsticky_selection":
                response += b"* OK [UIDNOTSTICKY] fixture nonpersistent UIDs\r\n"
            if self.fault == "read_write_selection":
                response += b"* OK [READ-WRITE] fixture writable selection\r\n"
        elif command == b"UID" and args == [b"SEARCH", b"ALL"]:
            self.searches += 1
            response = b"* SEARCH 11\r\n"
            if self.searches == 2 and self.fault == "final_search_expunge":
                response += b"* 1 EXPUNGE\r\n"
            if self.searches == 2 and self.fault == "final_search_validity":
                response += b"* OK [UIDVALIDITY 18] fixture validity changed\r\n"
            if self.searches == 1 and self.fault == "initial_search_expunge":
                response += b"* 1 EXPUNGE\r\n"
            if self.searches == 2 and self.fault == "final_search_exists":
                response += b"* 2 EXISTS\r\n"
            if self.searches == 2 and self.fault == "uidnext_final_search":
                response += b"* OK [UIDNEXT 13] fixture next UID changed\r\n"
            if self.searches == 2 and self.fault == "lowercase_final_uidnext":
                response += b"* OK [uidnext 13] fixture next UID changed\r\n"
            if self.searches == 2 and self.fault == "lowercase_tagged_uidnext":
                tagged = b" OK [uidnext 13] fixture next UID changed\r\n"
            if self.searches == 2 and self.fault == "malformed_uidnext_code":
                response += b"* OK [UIDNEXT 13 fixture malformed state\r\n"
            if self.searches == 2 and self.fault == "double_space_uidnext":
                response += b"* OK  [UIDNEXT 13] fixture next UID changed\r\n"
            if self.searches == 2 and self.fault == "tab_uidnext":
                response += b"* OK [UIDNEXT\t13] fixture next UID changed\r\n"
            if self.searches == 2 and self.fault == "space_before_uidnext":
                response += b"* OK [ UIDNEXT 13] fixture next UID changed\r\n"
            if self.searches == 2 and self.fault == "final_search_foreign_fetch":
                response += b"* 2 FETCH (UID 22 FLAGS ())\r\n"
            if self.searches == 2 and self.fault == "conflicting_esearch":
                response += b'* ESEARCH (TAG "' + tag + b'") UID ALL 11,22\r\n'
            if self.searches == 2 and self.fault == "contradictory_recent":
                response += b"* 2 RECENT\r\n"
            if self.fault == "unchanged_updates":
                response += b"* 1 RECENT\r\n"
            if self.fault == "unchanged_updates":
                response += b"* 1 EXISTS\r\n* OK [UIDVALIDITY 17] fixture validity\r\n* OK [UIDNEXT 12] fixture next UID\r\n"
            if self.fault == "unchanged_lowercase_updates":
                response += b"* OK [uidnext 12] fixture next UID\r\n"
        elif command == b"UID" and args[:2] == [b"FETCH", b"11"]:
            self.fetches += 1
            assert b"BODY.PEEK[HEADER.FIELDS" in data
            literal = self.header_literal
            response = (b"* 1 FETCH (UID 11 BODY[HEADER.FIELDS (DATE FROM TO CC BCC SUBJECT MESSAGE-ID REFERENCES IN-REPLY-TO)] {"
                        + str(len(literal)).encode() + b"}\r\n" + literal + b")\r\n")
            if self.fault == "wrong_fetch_sequence":
                response = response.replace(b"* 1 FETCH", b"* 2 FETCH", 1)
            if self.fault == "append_expunge_during_fetch":
                response += b"* 2 EXISTS\r\n* 2 EXPUNGE\r\n"
            if self.fault == "uidnext_during_fetch":
                response += b"* OK [UIDNEXT 13] fixture next UID changed\r\n"
            if self.fault == "unsolicited_status":
                response += b'* STATUS "Special/Outgoing" (UIDNEXT 13)\r\n'
            if self.fault == "unsolicited_list":
                response += b'* LIST () "/" "Special/Outgoing"\r\n'
            if self.fault == "selection_closed":
                response += b"* OK [CLOSED] fixture selection closed\r\n"
        elif command == b"LOGOUT":
            self.logout_started = True
            response = b""
            if self.fault == "logout_expunge":
                response = b"* 1 EXPUNGE\r\n"
            elif self.fault == "logout_validity":
                response = b"* OK [UIDVALIDITY 18] fixture validity changed\r\n"
            elif self.fault == "logout_exists":
                response = b"* 2 EXISTS\r\n"
            elif self.fault == "logout_uidnext":
                response = b"* OK [UIDNEXT 13] fixture next UID changed\r\n"
            if self.fault == "logout_bye_uidnext":
                response += b"* BYE [UIDNEXT 13] fixture closing\r\n"
            elif self.fault != "logout_no_bye":
                response += b"* BYE fixture closing\r\n"
            if self.fault == "logout_tagged_uidnext":
                tagged = b" OK [UIDNEXT 13] fixture next UID changed\r\n"
            elif self.fault == "logout_tagged_no":
                tagged = b" NO fixture logout refused\r\n"
            elif self.fault == "logout_missing_tag":
                self.file = io.BytesIO(response)
                return
            elif self.fault == "logout_late_expunge":
                response += b"* 1 EXPUNGE\r\n"
            elif self.fault == "logout_double_bye":
                response += b"* BYE fixture duplicate closure\r\n"
            elif self.fault == "logout_tagged_before_bye":
                self.file = io.BytesIO(tag + tagged + response)
                return
        else:
            raise AssertionError(f"unexpected fixture command: {command!r}")
        self.file = io.BytesIO(response + tag + tagged)

    def readline(self):
        if self.logout_started:
            if self.fault == "logout_timeout" or (self.fault == "logout_timeout_after_bye" and self.logout_lines):
                raise TimeoutError("fixture logout deadline")
            self.logout_lines += 1
        return super().readline()

    def shutdown(self):
        self.closed = True
        self.file.close()


class SentInventoryRevisionTests(unittest.TestCase):
    def read(self, literal, fault=None):
        sessions = []

        def connect(host, port):
            session = SentInventoryWire(host, port, literal, fault)
            sessions.append(session)
            return session

        with _world(_settings()), patch.object(
            imaplib, "IMAP4_SSL", side_effect=connect
        ) as transport:
            code, out, err = _inventory_cli(["history", "--sent-inventory", "--json"])
            self.assertEqual(transport.call_count, 1)
            self.assertFalse(RPC_CALLS)
            self.assertTrue(sessions[0].closed, (code, json.loads(out).get("complete")))
            if code == 0:
                self.assertEqual((sessions[0].lists, sessions[0].searches, sessions[0].fetches), (2, 2, 1))
        return code, json.loads(out)

    def test_wire_stability(self):
        for fault, reason in (("final_search_expunge", "EXPUNGE"), ("final_search_validity", "UIDVALIDITY"),
                              ("append_expunge_during_fetch", "EXPUNGE"), ("moved_sent", "special-use folder changed"),
                              ("ambiguous_final_sent", "special-use folder LIST failed or was ambiguous"),
                              ("expunge_during_final_list", "EXPUNGE"), ("initial_search_expunge", "EXPUNGE"),
                              ("final_search_exists", "EXISTS"), ("logout_expunge", "EXPUNGE"),
                              ("logout_validity", "UIDVALIDITY"), ("logout_exists", "EXISTS")):
            with self.subTest(fault=fault):
                code, data = self.read(_sent_header(11), fault)
                self.assertEqual((code, data["complete"]), (3, False))
                self.assertIn(reason, data["error"])

    def test_stable_wire(self):
        for fault in (None, "unchanged_updates"):
            with self.subTest(fault=fault):
                code, data = self.read(_sent_header(11), fault)
                self.assertEqual((code, data["complete"], data["identity_complete"]), (0, True, True))

    def test_malformed_date_keeps_identity_gap(self):
        for date in (b"Tue, 1 Dec 2026 10:00:00 +0000 garbage", b"1 Dec 0000 10:00:00 +0000",
                     b"Tue, 1 Dec 2026 10:00:00 +0160", b"Mon, 1 Dec 2026 10:00:00 +0000"):
            with self.subTest(date=date):
                literal = _sent_header(11).replace(b"Tue, 1 Dec 2026 10:00:00 +0000", date, 1)
                code, data = self.read(literal)
                self.assertEqual((code, data["complete"], data["identity_complete"]), (0, True, False))
                row, = data["rows"]
                self.assertEqual((row["uid"], row["header_sha256"]), ("11", hashlib.sha256(literal).hexdigest()))
                self.assertIn("date", row["identity_gaps"])

    def test_date_with_comments_and_folding(self):
        literal = _sent_header(11).replace(b"Tue, 1 Dec 2026 10:00:00 +0000",
                                          b"(prefix) Tue, 1 Dec 2026\r\n 10:00:00 +0000 (suffix (nested))", 1)
        code, data = self.read(literal)
        self.assertEqual((code, data["complete"], data["identity_complete"]), (0, True, True))
        self.assertEqual(data["rows"][0]["date"], "Tue, 01 Dec 2026 10:00:00 +0000")

    def test_message_id_comments(self):
        literal = _sent_header(11).replace(b"<11@fixture.invalid>", b"(outer (nested <decoy@fixture.invalid>)) <11@fixture.invalid> (tail)")
        code, data = self.read(literal)
        self.assertEqual((code, data["complete"], data["identity_complete"]), (0, True, True))
        row, = data["rows"]
        self.assertEqual(row["message_id"], "<11@fixture.invalid>")
        self.assertEqual(row["header_sha256"], hashlib.sha256(literal).hexdigest())

    def test_zero_length_literal(self):
        code, data = self.read(b"")
        self.assertEqual((code, data["complete"], data.get("identity_complete")), (0, True, False))
        row, = data["rows"]
        self.assertEqual((row["uid"], row["header_sha256"]), ("11", hashlib.sha256(b"").hexdigest()))
        self.assertIn("message_id", row["identity_gaps"])
        self.assertIsNone(row["message_id"])

    def test_uidnext_stability(self):
        for fault in ("uidnext_between_searches", "uidnext_final_search", "uidnext_during_fetch",
                      "logout_uidnext", "missing_uidnext", "invalid_uidnext", "ambiguous_uidnext",
                      "uidnext_not_after_uid"):
            with self.subTest(fault=fault):
                code, data = self.read(_sent_header(11), fault)
                self.assertEqual((code, data["complete"]), (3, False))
                self.assertIn("UIDNEXT", data["error"])
        code, data = self.read(_sent_header(11))
        self.assertEqual((code, data["complete"], data.get("uidnext")), (0, True, "12"))

    def test_uid_state_response_codes(self):
        for fault, reason in (("lowercase_final_uidnext", "UIDNEXT"), ("lowercase_tagged_uidnext", "UIDNEXT"),
                              ("logout_bye_uidnext", "UIDNEXT"), ("malformed_uidnext_code", "UIDNEXT"),
                              ("uidnotsticky_selection", "UIDNOTSTICKY"), ("double_space_uidnext", "UIDNEXT"),
                              ("tab_uidnext", "UIDNEXT"), ("space_before_uidnext", "UIDNEXT")):
            with self.subTest(fault=fault):
                code, data = self.read(_sent_header(11), fault)
                self.assertEqual((code, data["complete"]), (3, False))
                self.assertIn(reason, data["error"])
        for fault in ("lowercase_uidnext_selection", "unchanged_lowercase_updates"):
            with self.subTest(fault=fault):
                code, data = self.read(_sent_header(11), fault)
                self.assertEqual((code, data["complete"], data.get("uidnext")), (0, True, "12"))

    def test_strict_logout(self):
        for fault in ("logout_timeout", "logout_no_bye", "logout_missing_tag", "logout_tagged_no",
                      "logout_timeout_after_bye", "logout_double_bye", "logout_late_expunge", "logout_tagged_uidnext",
                      "logout_tagged_before_bye"):
            with self.subTest(fault=fault):
                code, data = self.read(_sent_header(11), fault)
                self.assertEqual((code, data["complete"]), (3, False))

    def test_address_token_identity(self):
        for value, readable in ((b"a@=?utf-8?q?fixture.invalid?=", False),
                                (b"=?utf-8?q?local?=@fixture.invalid", False),
                                (b"a@[x\\]y]", False), (b"a@[a\\b]", False),
                                (b"=?utf-8?q?Fixture?= <a@fixture.invalid>", True),
                                (b"a@fixture.invalid (=?utf-8?q?Fixture?=)", True),
                                (b"a@[127.0.0.1]", True), (b'"a\\\"b"@[127.0.0.1]', True),
                                (b"Group: =?utf-8?q?Fixture?= <a@fixture.invalid>;", True)):
            with self.subTest(value=value):
                literal = _sent_header(11).replace(b"To: unlisted@fixture.invalid\r\n", b"To: " + value + b"\r\n")
                code, data = self.read(literal)
                self.assertEqual((code, data["complete"], data["identity_complete"]), (0, True, readable))
                row, = data["rows"]
                self.assertEqual((row["uid"], row["header_sha256"]), ("11", hashlib.sha256(literal).hexdigest()))
                self.assertEqual("to" in row["identity_gaps"], not readable)

    def test_ordinary_cleanup_is_best_effort(self):
        with _world(_settings()):
            session = mailboxes.session(_settings(), mailboxes.operator_mailbox(_settings()))
            with patch.object(session, "logout", side_effect=TimeoutError("fixture cleanup deadline")):
                mailboxes.close_sessions()
            self.assertFalse(mailboxes._SESSIONS)

    def test_empty_recipient_fields(self):
        header_values = {b"To": b"unlisted@fixture.invalid", b"Cc": b"copied@fixture.invalid",
                         b"Bcc": b"blind@fixture.invalid"}
        for field, value in header_values.items():
            for replacement, readable in ((None, True), (b"", field == b"Bcc"),
                                          (b"Empty group:;", True), (b"(empty)", field == b"Bcc")):
                with self.subTest(field=field, replacement=replacement):
                    original = field + b": " + value + b"\r\n"
                    literal = _sent_header(11).replace(original, b"" if replacement is None else field + b": " + replacement + b"\r\n")
                    code, data = self.read(literal)
                    self.assertEqual((code, data["complete"], data["identity_complete"]), (0, True, readable))
                    row, = data["rows"]
                    self.assertEqual((row["uid"], row["header_sha256"]), ("11", hashlib.sha256(literal).hexdigest()))
                    self.assertEqual(field.decode().lower() in row["identity_gaps"], not readable)

    def test_additional_ambiguous_provider_responses(self):
        for fault, reason in (("wrong_fetch_sequence", "sequence"), ("contradictory_final_sent", "LIST"),
                              ("unselectable_sent", "folder"), ("unsolicited_status", "STATUS"),
                              ("unsolicited_list", "LIST"), ("selection_closed", "CLOSED"),
                              ("read_write_selection", "READ-WRITE"), ("final_search_foreign_fetch", "FETCH"),
                              ("conflicting_esearch", "ESEARCH"), ("contradictory_recent", "RECENT")):
            with self.subTest(fault=fault):
                code, data = self.read(_sent_header(11), fault)
                self.assertEqual((code, data["complete"]), (3, False))
                self.assertIn(reason, data["error"])

    def test_header_literal_shape_and_exact_identifier(self):
        for literal, gap in ((_sent_header(11)[:-2], "header_literal_shape"),
                             (_sent_header(11) + b"Fixture payload\r\n", "header_literal_shape"),
                             (b"X-Unrequested: fixture\r\n" + _sent_header(11), "header_literal_shape"),
                             (_sent_header(11).replace(b"<11@fixture.invalid>", b"<11@[a\\b]>"), "message_id")):
            with self.subTest(gap=gap, literal_length=len(literal)):
                code, data = self.read(literal)
                self.assertEqual((code, data["complete"], data["identity_complete"]), (0, True, False))
                row, = data["rows"]
                self.assertEqual((row["uid"], row["header_sha256"]), ("11", hashlib.sha256(literal).hexdigest()))
                self.assertIn(gap, row["identity_gaps"])


def _test_sent_inventory() -> None:
    argv = ["history", "--sent-inventory", "--json"]
    records = {str(uid).encode(): _sent_header(uid) for uid in range(10, 420, 2)}
    # A malformed historical identity keeps its UID and the hash of its exact literal.
    records[b"10"] = records[b"10"].replace(b"<10@fixture.invalid>", b"<>")
    with _inventory_world(records):
        code, out, err = _inventory_cli(argv)
        assert code == 0, f"whole Sent inventory must succeed, got {code}: {err}"
        data = json.loads(out)
        assert data["complete"] is True and data["identity_complete"] is False
        assert (data["owner"], data["folder"], data["uidvalidity"]) == (OPERATOR, "Special/Outgoing", "17")
        assert data["uidnext"] == "419"
        assert [row["uid"] for row in data["rows"]] == [uid.decode() for uid in records]
        for row in data["rows"]:
            assert row["header_sha256"] == hashlib.sha256(records[row["uid"].encode()]).hexdigest()
        bad, good = data["rows"][:2]
        assert bad["message_id"] is None and "message_id" in bad["identity_gaps"]
        assert good["message_id"] == "<12@fixture.invalid>" and not good["identity_gaps"]
        assert good["date"] == "Tue, 01 Dec 2026 10:00:00 +0000"
        assert good["from"] == OPERATOR and good["to"] == "unlisted@fixture.invalid"
        assert good["cc"] == "copied@fixture.invalid" and good["bcc"] == "blind@fixture.invalid"
        assert len(FakeIMAP.opened) == 1 and not RPC_CALLS
        session = FakeIMAP.opened[0]
        assert session.address == OPERATOR and session.logged_out
        assert session.selections == session.searches == 2
        assert [cmd for cmd, _ in session.commands] == ["SEARCH", "FETCH", "FETCH", "SEARCH"]

    with _inventory_world({}):
        code, out, err = _inventory_cli(argv)
        assert code == 0, (code, err)
        data = json.loads(out)
        assert data["complete"] is True and data["identity_complete"] is True and data["rows"] == []
        assert data["uidnext"] == "1"
        assert FakeIMAP.opened[0].logged_out and FakeIMAP.opened[0].searches == 2

    with _inventory_world({b"91": _sent_header(91)}, "uid_after_literal"):
        code, out, err = _inventory_cli(argv)
        assert code == 0, (code, err, out)
        data = json.loads(out)
        assert data["complete"] and data["rows"][0]["uid"] == "91"

    with _inventory_world({b"91": b"\r\n"}):
        code, out, err = _inventory_cli(argv)
        assert code == 0, (code, err)
        data = json.loads(out)
        assert data["complete"] and not data["identity_complete"]
        assert data["rows"][0]["uid"] == "91" and data["rows"][0]["message_id"] is None
        assert data["rows"][0]["header_sha256"] == hashlib.sha256(b"\r\n").hexdigest()

    with _inventory_world({b"91": b"Message-ID: <first@fixture.invalid>\r\nMessage-ID: <second@fixture.invalid>\r\n"
                                  b"Date: invalid\r\nFrom: \r\n\r\n"}):
        code, out, err = _inventory_cli(argv)
        assert code == 0, (code, err)
        row = json.loads(out)["rows"][0]
        assert row["message_id"] is None and {"message_id", "date", "from"} <= set(row["identity_gaps"])

    for fault in ("list_failed", "ambiguous_folder", "malformed_folder", "malformed_additional_folder", "select_failed", "reselect_failed",
                  "invalid_validity", "ambiguous_validity", "missing_validity", "changed_validity", "search_failed",
                  "research_failed", "duplicate_search", "partial_search", "invalid_search", "ambiguous_search",
                  "missing_search", "changed_search", "fetch_failed", "missing_uid", "missing_uid_metadata",
                  "duplicate_uid", "wrong_uid", "missing_literal", "ambiguous_uid", "invalid_uid_token",
                  "uid_in_section", "wrong_literal_section", "wrong_header_fields", "wrong_literal_size",
                  "duplicate_uid_trailer", "conflicting_uid_trailer", "unclosed_fetch", "timeout"):
        with _inventory_world({b"11": _sent_header(11), b"22": _sent_header(22)}, fault):
            code, out, err = _inventory_cli(argv)
            assert code == 3, (fault, code, out, err)
            assert json.loads(out)["complete"] is False, fault
            assert FakeIMAP.opened[0].logged_out, fault

    # A rejected login may echo the whitespace-normalized app password.
    spaced_password = "fixture separated credential"
    with _inventory_world({}, settings=_settings(email_password=spaced_password)):
        code, out, err = _inventory_cli(argv)
        assert code == 3 and not json.loads(out)["complete"]
        assert spaced_password.replace(" ", "") not in out + err

    for forbidden in (["history", "--sent-inventory"], ["history", CONTACT, "--sent-inventory", "--json"],
                      ["history", "--json"], ["history", "--sent-inv", "--json"],
                      ["history", "--sent-inventory", "--j"],
                      ["--account", "ops", *argv], ["--account", "founder", *argv], ["--account", "", *argv]):
        with _inventory_world({}):
            code, out, err = _inventory_cli(forbidden)
            assert code == 2 and not FakeIMAP.opened and not RPC_CALLS, (forbidden, code, err)
    with _world(_settings()):
        code, out, err = _inventory_cli(["history", CONTACT, "--j"])
        assert code == 0 and json.loads(out)["found"], (code, err)
    for marker in ("CS_OPERATOR_HEADLESS", "CS_HEADLESS_SEND", "CS_OPERATOR_HEALTH_CONTEXT"):
        with _inventory_world({}), patch.dict(os.environ, {marker: "1"}):
            code, out, err = _inventory_cli(argv)
            assert code == 3 and not FakeIMAP.opened and not RPC_CALLS, (marker, code, err)
    with _inventory_world({}), patch.dict(os.environ, {
        "CS_OPERATOR_HEADLESS": "1", "CS_OPERATOR_EXECUTOR_CODEC": "pydantic-executor-v1",
    }):
        code, out, err = _inventory_cli(argv)
        assert code == 3 and not FakeIMAP.opened and not RPC_CALLS


def main() -> int:
    _test_imap_credential_argument()
    _test_credential_comes_from_the_engine()
    _test_credential_cannot_leak_through_cs_config()
    _test_one_session_per_mailbox_per_process()
    _test_fanout_tags_rows_and_names_what_it_could_not_read()
    _test_contacted_has_a_third_outcome()
    _test_history_verb()
    _test_one_mailbox_is_counted_once()
    _test_declared_mailboxes_join_the_fanout()
    _test_account_refusal_message()
    _test_load_targets_another_profiles_session()
    _test_shared_single_address_owner_skip()
    _test_history_owner_flip_and_other_side()
    _test_one_mailbox_owner_skip_and_unknown_credentials()
    _test_merged_skip_union_and_distinct_denominator()
    _test_sent_inventory()
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(SentInventoryRevisionTests))
    if not result.wasSuccessful():
        return 1
    print("test_contact_history: all assertions passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
