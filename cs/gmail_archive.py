"""Read the operator mailbox's Gmail directly (IMAP) as the dedup GROUND TRUTH.

WHY THIS EXISTS: the engine's archive misses mail sent BY HAND from Gmail —
it only records sends made through its own send tool, and does NOT ingest the
Gmail `[Gmail]/Sent Mail` folder (verified 2026-06-24: a hand-sent reply to a
customer is in Gmail Sent but `emails.search folder:sent` returns 0). So the
engine's "Sent archive" is NOT the dedup truth the docs assume it is. Until the
engine is fixed, and as defence-in-depth after, dedup reads Gmail itself.

Read-only: SEARCH/FETCH headers only, never writes. Reuses the IMAP login from
`imap_connection` (same app-password, same mailbox).

ONE mailbox per call — the operator's. Two readers here (`sent_to`,
`inbound_since`) decide nothing from "is this us" and therefore also exist as
`*_on(M, …)` variants that run on a caller-owned connection: that is what
`cs/mailboxes.py` fans out over the configured scope with a fixed self-owner skip. The
rest (`thread_with`, `inbound_recent`, `sent_recent`, `correspondence`) derive
direction or self-ness from `settings.email_address` and would misattribute
every message in somebody else's mailbox, so they stay single-mailbox.
"""
from __future__ import annotations

import email
import hashlib
import imaplib
import re
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from email import _header_value_parser, policy
from email.utils import format_datetime, getaddresses, parseaddr, parsedate_to_datetime
from html.parser import HTMLParser

from .config import Settings
from .imap_connection import _imap
from .thread_key import normalize_key, thread_key


def _parse_date(raw):
    """Parse an RFC-2822 Date header to a tz-aware datetime (UTC if naive)."""
    if not raw:
        return None
    try:
        dt = parsedate_to_datetime(raw)
    except (TypeError, ValueError):
        return None
    if dt is not None and dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


def _imap_since(dt: datetime) -> str:
    """IMAP SEARCH SINCE token (DD-Mon-YYYY) for a datetime."""
    return dt.strftime("%d-%b-%Y")


class ChunkFetchFailed(Exception):
    """A batched header FETCH came back non-OK, so `chunk` messages are missing.

    Raised rather than swallowed. The old behaviour was `continue`, which
    discarded up to 200 messages per failure and returned a SHORT LIST that
    looks exactly like a complete one — and every caller here answers a question
    where a short list means "nothing found": has this contact written to us,
    who is still waiting. An absence nobody established is the failure mode
    `cs/mailboxes.py` exists to prevent, so it is never inferred from a read
    that did not happen.

    Callers catch this and report it. What they must NOT do is fold it into a
    channel that already means something else — see `cs/unanswered.py`'s
    `read_incomplete`, which is separate from `note` for exactly that reason."""


class SearchFailed(Exception):
    """A header SEARCH was refused, so matching messages could not be read."""


_HEADER_FIELDS = "DATE FROM TO CC BCC SUBJECT MESSAGE-ID REFERENCES IN-REPLY-TO"


def _strict_header_literals(data, batch):
    """Bind imaplib's literal tuple and separate FETCH response trailer."""
    if len(data) % 2:
        raise ChunkFetchFailed("incomplete header FETCH response")
    fields = sorted(_HEADER_FIELDS.encode().split())
    for part, trailer in zip(data[::2], data[1::2]):
        if (not isinstance(part, tuple) or len(part) != 2 or not isinstance(part[0], bytes)
                or not isinstance(part[1], bytes) or not isinstance(trailer, bytes)):
            raise ChunkFetchFailed("invalid header FETCH literal")
        prefix = re.fullmatch(
            rb"[1-9][0-9]*\s+\((?:UID\s+([1-9][0-9]*)\s+)?BODY\[HEADER\.FIELDS\s+\(([^()]*)\)\]\s+\{([0-9]+)\}",
            part[0], re.I,
        )
        suffix = re.fullmatch(rb"(?:\s+UID\s+([1-9][0-9]*))?\)", trailer, re.I)
        if (not prefix or not suffix or bool(prefix[1]) == bool(suffix[1])
                or (prefix[1] or suffix[1]) not in batch
                or sorted(prefix[2].upper().split()) != fields or int(prefix[3]) != len(part[1])):
            raise ChunkFetchFailed("header FETCH literal identity is invalid")
        yield part[0] + trailer, part[1]


def _fetch_headers(M, ids, chunk: int = 200, *, provider_identity: bool = False,
                   colleague_sweep=False, strict_provider_identity=False):
    """Batch BODY.PEEK header FETCH over a list of UID byte-strings, yielding
    parsed email.message objects. One FETCH per `chunk` UIDs (not one per UID) —
    the bulk path. Read-only (PEEK).

    Raises `ChunkFetchFailed` if any chunk comes back non-OK. Strict provider
    identity also requires one literal per requested UID and hashes that literal."""
    out = []
    provider_identity = provider_identity or strict_provider_identity
    require_coverage = colleague_sweep or strict_provider_identity
    if require_coverage and (len(set(ids)) != len(ids) or any(not uid.isdigit() for uid in ids)):
        raise ChunkFetchFailed("invalid sweep UID inventory" if colleague_sweep else "invalid header UID inventory")
    for i in range(0, len(ids), chunk):
        batch = ids[i : i + chunk]
        typ, data = M.uid(
            "FETCH",
            b",".join(batch),
            ("(UID X-GM-LABELS " if colleague_sweep else "(UID " if provider_identity else "(")
            + "BODY.PEEK[HEADER.FIELDS (" + _HEADER_FIELDS
            + (" AUTO-SUBMITTED X-AUTOREPLY X-AUTORESPOND X-AUTO-RESPONSE-SUPPRESS PRECEDENCE RETURN-PATH X-FAILED-RECIPIENTS CONTENT-TYPE X-MS-EXCHANGE-GENERATED-MESSAGE-SOURCE" if colleague_sweep else "") + ")])",
        )
        if typ != "OK" or not data:
            raise ChunkFetchFailed(
                f"a batched header FETCH over {len(batch)} message(s) returned "
                f"{typ!r} — those messages were not read"
            )
        parts = _strict_header_literals(data, batch) if strict_provider_identity else data
        for part in parts:
            if isinstance(part, tuple) and (part[1] or strict_provider_identity):
                header = email.message_from_bytes(part[1], policy=policy.default)
                metadata = part[0] or b""
                if colleague_sweep:
                    labels = re.search(rb'\bX-GM-LABELS\s+\((?:[^"()]|"[^"\\]*(?:\\.[^"\\]*)*")*\)\s', metadata, re.I)
                    header._delivered = bool(labels) and not re.search(rb"\\(?:Draft|Spam|Trash)\b", labels[0], re.I)
                    if labels:
                        metadata = metadata[:labels.start()] + b" " + metadata[labels.end():]
                if provider_identity or colleague_sweep:
                    uids = re.findall(rb"\bUID\s+(\d+)\b", metadata, re.I)
                    header._provider_uid = (uids[0].decode() if len(uids) == 1
                                            and uids[0] in batch else None)
                if strict_provider_identity:
                    header._header_sha256 = hashlib.sha256(part[1]).hexdigest()
                    header._provider_sequence = int(metadata.split(None, 1)[0])
                    header._header_literal_shape = (
                        (part[1] in (b"", b"\r\n", b"\n") or part[1].endswith((b"\r\n\r\n", b"\n\n")))
                        and not header.get_payload()
                        and all(name.upper() in _HEADER_FIELDS.split() for name in header.keys())
                    )
                out.append(header)
    if require_coverage and (len(out) != len(ids) or {h._provider_uid for h in out} != {uid.decode() for uid in ids}):
        raise ChunkFetchFailed("sweep header UID coverage is incomplete or ambiguous" if colleague_sweep
                               else "header UID coverage is incomplete or ambiguous")
    return out


def headers_for_addresses_on(M, addrs, key: str, flag: str, default: str,
                             since=None) -> list[dict]:
    """Every message in one folder involving ANY of `addrs`, in ONE search plus
    chunked header FETCHes — the bulk twin of `sent_to_on` / `inbound_since_on`.

    The single-address readers also batch headers through `_fetch_headers`.
    This bulk reader instead combines multiple addresses in one OR-composed
    SEARCH per folder, then buckets the batched headers by matching address.
    The fan-out applies the same fixed self-owner skip to both paths.

    `key` is "TO" (Sent) or "FROM" (All Mail). Rows carry `date`, `subject`,
    `message_id` and `matched` — the address this row is evidence about, which
    is what makes bucketing possible in the caller.

    **Matching is reproduced, not assumed.** Measured against Gmail: a `TO`
    search matches the Cc header too (37 To / 14 Cc / 0 Bcc over one Sent
    folder), so the To-side bucket reads To+Cc; a `FROM` search matched the
    From header and nothing else (133 of 133), so the From-side bucket reads
    From. Substring matching was refuted (0 hits over 25 contacts). `Bcc` is
    fetched but never bucketed on: whether the server matches it is unknown —
    no message in the sampled folder carries one — so a Bcc-only match is
    REPORTED rather than silently counted or silently dropped."""
    addrs = [a for a in addrs if a]
    if not addrs:
        return []
    folder = _find_folder(M, flag, default)
    M.select(f'"{folder}"', readonly=True)

    terms: list = []
    for a in addrs[:-1]:
        terms += ["OR", key, a]
    terms += [key, addrs[-1]]
    if since is not None:
        terms += ["SINCE", _imap_since(since)]
    typ, d = M.uid("SEARCH", None, *terms)
    ids = d[0].split() if (typ == "OK" and d and d[0]) else []
    if not ids:
        return []

    wanted = {a.lower() for a in addrs}
    fields = ("To", "Cc") if key == "TO" else ("From",)
    out = []
    for h in _fetch_headers(M, ids):
        hit = set()
        for f in fields:
            hit |= {e.lower() for _n, e in getaddresses([str(h.get(f) or "")])}
        matched = sorted(hit & wanted)
        row = {
            "date": h.get("Date"),
            "subject": h.get("Subject"),
            "message_id": str(h.get("Message-ID") or ""),
        }
        if matched:
            for a in matched:
                out.append({**row, "matched": a})
            continue
        # The server returned it and none of the bucketed headers explain why.
        # Measured cause when it happens: the address is in Bcc. Reported, not
        # counted — an unknown resolved silently in either direction is the
        # thing this module exists to stop.
        bcc = {e.lower() for _n, e in getaddresses([str(h.get("Bcc") or "")])}
        for a in sorted(bcc & wanted):
            out.append({**row, "matched": a, "bcc_only": True})
    return out


def _find_folder(M, flag: str, default: str, *, strict=False) -> str:
    """Folder carrying a given special-use flag (locale-proof), e.g. \\Sent, \\All."""
    typ, data = M.list()
    matches = []
    seen = set()
    if typ == "OK":
        for raw in data or []:
            line = raw.decode(errors="replace") if isinstance(raw, bytes) else raw
            if strict:
                match = re.fullmatch(
                    r'\(([^)]*)\)\s+(?:"(?:\\.|[^"\\])*"|NIL)\s+("(?:\\.|[^"\\])*"|[^\s"(){}\\]+)',
                    line or "", re.I,
                )
                if not match:
                    raise SearchFailed("malformed special-use folder LIST")
                name = match[2].removeprefix('"').removesuffix('"')
                if name in seen:
                    raise SearchFailed("ambiguous folder LIST contains a duplicate name")
                seen.add(name)
                flags = set(match[1].lower().split())
                if flag in flags:
                    if (not name or any(char in name for char in '"\\\r\n')
                            or flags & {"\\noselect", "\\nonexistent"}):
                        raise SearchFailed("invalid special-use folder name")
                    matches.append(name)
            elif flag in line.lower() and '"' in line:
                return line.rsplit('"', 2)[-2]
    if strict:
        if typ != "OK" or len(matches) != 1:
            raise SearchFailed("special-use folder LIST failed or was ambiguous")
        return matches[0]
    return default


@contextmanager
def _observe_sent_inventory_responses(M):
    """Retain state response codes that imaplib's case-sensitive parser drops."""
    if not isinstance(M, imaplib.IMAP4):
        # Protocol doubles may supply the already-parsed response buffer.
        yield
        return
    original = M._get_response

    def receive():
        line = original()
        match = re.match(rb"\S+[ \t]+(OK|NO|BAD|BYE)[ \t]+\[[ \t]*([A-Za-z-]+)(?=[ \t\]]|$)", line or b"", re.I)
        if match and match[2].upper() in (b"UIDVALIDITY", b"UIDNEXT", b"UIDNOTSTICKY", b"CLOSED", b"READ-WRITE"):
            kind = match[2].upper().decode()
            value = re.match(rb"(?: ([^\]]*))?\]", line[match.end():])
            if not value:
                M._append_untagged(kind, b"")  # malformed state evidence must fail validation
            elif not re.match(rb"\S+ (?:OK|NO|BAD) \[[A-Z-]+(?=[ \]]|$)", line):
                M._append_untagged(kind, value[1])
        return line

    M._get_response = receive
    try:
        yield
    finally:
        M._get_response = original


def _check_sent_inventory_changes(M, validity, uidnext, count):
    # response() consumes buffered unsolicited responses without issuing a command.
    # SELECT clears that buffer, so inspect it before reselection and after logout.
    for kind, expected in (("EXPUNGE", None), ("VANISHED", None), ("CLOSED", None),
                           ("READ-WRITE", None), ("UIDNOTSTICKY", None), ("STATUS", None), ("LIST", None),
                           ("FETCH", None), ("SEARCH", None), ("ESEARCH", None), ("EXISTS", count),
                           ("UIDVALIDITY", validity), ("UIDNEXT", uidnext)):
        typ, data = M.response(kind)
        if typ != kind or (data != [None] and (
                not data or expected is None or any(value != expected for value in data))):
            raise SearchFailed(f"Sent mailbox changed during read ({kind})")
    typ, recent = M.response("RECENT")
    if typ != "RECENT" or (recent != [None] and (
            not recent or any(not _valid_count(value) or int(value) > int(count) for value in recent))):
        raise SearchFailed("Sent RECENT count contradicts selected EXISTS")


def sent_inventory_on(M) -> dict:
    """Stable whole-Sent evidence from the primary mailbox's read-only session."""
    folder = _find_folder(M, "\\sent", "[Gmail]/Sent Mail", strict=True)

    def snapshot():
        typ, count = M.select(f'"{folder}"', readonly=True)
        if typ != "OK" or not count or len(count) != 1 or not _valid_count(count[0]):
            raise SearchFailed("Sent SELECT failed or returned an invalid count")
        validity, uidnext = (_inventory_uid_response(M, kind) for kind in ("UIDVALIDITY", "UIDNEXT"))
        _check_sent_inventory_changes(M, validity, uidnext, count[0])
        typ, data = M.uid("SEARCH", None, "ALL")
        _check_sent_inventory_changes(M, validity, uidnext, count[0])
        if typ != "OK" or not data or len(data) != 1 or not isinstance(data[0], bytes):
            raise SearchFailed("Sent SEARCH ALL failed or malformed")
        ids = data[0].split()
        if (len(set(ids)) != len(ids) or any(not _valid_uid(uid) for uid in ids)
                or count != [str(len(ids)).encode()]):
            raise SearchFailed("Sent UID inventory invalid or disagrees with SELECT count")
        ids = sorted(ids, key=int)
        if ids and int(uidnext) <= int(ids[-1]):
            raise SearchFailed("Sent UIDNEXT does not exceed highest UID")
        return validity, uidnext, ids

    validity, uidnext, ids = snapshot()
    headers = _fetch_headers(M, ids, strict_provider_identity=True)
    count = str(len(ids)).encode()
    _check_sent_inventory_changes(M, validity, uidnext, count)
    if snapshot() != (validity, uidnext, ids):
        raise SearchFailed("Sent UIDVALIDITY, UIDNEXT or UID inventory changed during read")
    if _find_folder(M, "\\sent", "[Gmail]/Sent Mail", strict=True) != folder:
        raise SearchFailed("Sent special-use folder changed during read")
    _check_sent_inventory_changes(M, validity, uidnext, count)
    headers.sort(key=lambda h: int(h._provider_uid))
    if any(h._provider_sequence != position for position, h in enumerate(headers, 1)):
        raise ChunkFetchFailed("Sent header FETCH sequence disagrees with UID inventory")
    rows = [_sent_inventory_row(h) for h in headers]
    return {"folder": folder, "uidvalidity": validity.decode(), "uidnext": uidnext.decode(),
            "rows": rows, "complete": True,
            "identity_complete": all(not row["identity_gaps"] for row in rows)}


def _valid_uid(value):
    return isinstance(value, bytes) and re.fullmatch(rb"[1-9][0-9]{0,9}", value) and int(value) <= 4294967295


def _valid_count(value):
    return isinstance(value, bytes) and re.fullmatch(rb"[0-9]{1,10}", value) and int(value) <= 4294967295


def _inventory_uid_response(M, kind):
    typ, data = M.response(kind)
    if typ != kind or not data or len(data) != 1 or not _valid_uid(data[0]):
        raise SearchFailed(f"Sent {kind} missing or invalid")
    return data[0]


def _inventory_date(raw):
    """Validate the entire RFC date before the permissive datetime parser."""
    raw = re.sub(r"\r?\n(?=[ \t])", "", raw)
    parts = []
    while "(" in raw:
        text, _, rest = raw.partition("(")
        comment, raw = _header_value_parser.get_comment("(" + rest)
        if comment.all_defects:
            return None
        parts.append(text + " ")
    text = re.sub(r"[ \t]+", " ", "".join(parts) + raw).strip(" ")
    match = re.fullmatch(
        r"(?:(Mon|Tue|Wed|Thu|Fri|Sat|Sun) *, *)?[0-9]{1,2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) "
        r"(?:19[0-9]{2}|[2-9][0-9]{3}) [0-9]{2}:[0-9]{2}(?::[0-9]{2})? ([+-][0-9]{4}|UT|GMT|[ECMP][SD]T)", text, re.I,
    )
    if not match:
        return None
    zone = match[2]
    if zone[0] in "+-" and (int(zone[1:3]) >= 24 or int(zone[3:]) >= 60):
        return None
    date = parsedate_to_datetime(text)
    if match[1] and match[1].lower() != ("mon", "tue", "wed", "thu", "fri", "sat", "sun")[date.weekday()]:
        return None
    return format_datetime(date)


def _inventory_message_id(value):
    value = re.sub(r"\r?\n(?=[ \t])", "", value)
    if value and value[0] in " \t(":
        comment, value = _header_value_parser.get_cfws(value)
        if comment.all_defects:
            return None
    msg_id, rest = _header_value_parser.get_msg_id(value)
    if rest or msg_id.all_defects:
        return None
    identifier = "".join(str(token) for token in msg_id if token.token_type != "cfws")
    return identifier if value.startswith(identifier) else None


def _empty_bcc(value):
    value = re.sub(r"\r?\n(?=[ \t])", "", value)
    if not value:
        return True
    comment, rest = _header_value_parser.get_cfws(value)
    return not rest and not comment.all_defects


def _addr_spec_tokens(token, inside=False):
    kind = token.token_type
    if kind in ("cfws", "comment"):
        return
    inside = inside or kind == "addr-spec"
    if inside:
        yield kind
    if isinstance(token, list):
        for child in token:
            yield from _addr_spec_tokens(child, inside)


def _address_identity_rewritten(value, raw):
    """Detect address syntax that the permissive RFC parser silently rewrites."""
    kinds = set(_addr_spec_tokens(value._parse_tree))
    if "encoded-word" in kinds:
        return True  # RFC encoded words are allowed in display names, not addr-specs
    if "domain-literal" not in kinds or "\\" not in raw:
        return False
    raw = re.sub(r"\r?\n(?=[ \t])", "", raw)
    # Skip quoted local parts, comments and encoded display names. The parser
    # silently removes quoted pairs in domain literals, losing the exact address.
    while match := re.search(r'=\?[^?\s]+\?[bBqQ]\?[^?]*\?=|[("\[]', raw):
        raw = raw[match.start():]
        token = match[0]
        if token == "(":
            _, raw = _header_value_parser.get_comment(raw)
        elif token == '"':
            _, raw = _header_value_parser.get_bare_quoted_string(raw)
        elif token == "[":
            domain, close, raw = raw.partition("]")
            if not close or "\\" in domain:
                return True
        else:
            raw = raw[len(token):]
    return False


def _sent_inventory_row(header):
    gaps = ["header_parse_defects"] if header.defects else []
    if not header._header_literal_shape:
        gaps.append("header_literal_shape")
    row = {"uid": header._provider_uid, "header_sha256": header._header_sha256, "identity_gaps": gaps}
    for field in ("message_id", "date", "from", "to", "cc", "bcc"):
        try:
            name = field.replace("_", "-")
            raw_values = [value for key, value in header.raw_items() if key.lower() == name]
            if field in ("date", "message_id"):
                parse = _inventory_date if field == "date" else _inventory_message_id
                row[field] = parse(raw_values[0]) if len(raw_values) == 1 else None
                if row[field] is None:
                    gaps.append(field)
                continue
            if field == "bcc" and len(raw_values) == 1 and _empty_bcc(raw_values[0]):
                row[field] = ""
                continue
            values = header.get_all(name, [])
            if len(values) == 1 and not values[0].defects and _address_identity_rewritten(values[0], raw_values[0]):
                gaps.append(field)
                row[field] = None
                continue
            if (len(values) > 1 or any(value.defects for value in values)
                    or (field == "from" and (not values or len(values[0].addresses) != 1))
                    or (field in ("to", "cc") and values and not values[0].groups)):
                gaps.append(field)
            row[field] = str(values[0]) if len(values) == 1 else None
        except Exception:  # malformed historical header may fail lazy RFC decoding
            gaps.append(field)
            row[field] = None
    return row


def _hdr(M, uid: bytes):
    typ, md = M.uid(
        "FETCH",
        uid,
        "(BODY.PEEK[HEADER.FIELDS (DATE FROM TO SUBJECT MESSAGE-ID REFERENCES IN-REPLY-TO)])",
    )
    if typ != "OK" or not md or not md[0]:
        return None
    return email.message_from_bytes(md[0][1], policy=policy.default)


def sent_to_on(M, addr: str, days: int | None = None) -> list[dict]:
    """`sent_to`, on a connection the CALLER owns and keeps open.

    Split out for the cross-mailbox fan-out (`cs/mailboxes.py`), which holds one
    session per mailbox for the whole process: the per-call TLS + LOGIN + LIST +
    SELECT is the entire cost of reading N mailboxes, and a function that
    logs out cannot be called twice cheaply. This decides nothing from "is this
    us", which is what makes it safe to run against a mailbox that is not the
    operator's."""
    sent = _find_folder(M, "\\sent", "[Gmail]/Sent Mail")
    M.select(f'"{sent}"', readonly=True)
    typ, d = M.uid("SEARCH", None, "TO", addr)
    if typ != "OK":
        raise SearchFailed("IMAP header SEARCH was refused — matching messages were not read")
    ids = d[0].split() if d and d[0] else []
    cutoff = datetime.now(timezone.utc) - timedelta(days=days) if days else None
    out = []
    for h in _fetch_headers(M, ids):
        raw = h.get("Date")
        dt = None
        if raw:
            try:
                dt = parsedate_to_datetime(raw)
                if dt is not None and dt.tzinfo is None:
                    dt = dt.replace(tzinfo=timezone.utc)
            except (TypeError, ValueError):
                dt = None
        if cutoff is not None and (dt is None or dt < cutoff):
            continue
        out.append({"date": raw, "subject": h.get("Subject"),
                    "message_id": h.get("Message-ID")})
    return out


def sent_to(settings: Settings, addr: str, days: int | None = None) -> list[dict]:
    """Messages in Gmail's Sent folder addressed TO `addr` — the dedup truth.

    A non-empty result means the operator actually wrote to them (INCLUDING
    replies sent by hand, which the engine never sees). When `days` is given, the window
    is computed from each message's own Date header — NOT IMAP SINCE, whose
    INTERNALDATE the live engine re-touches on every sync, which made the same
    query flip between runs.

    ONE mailbox: the operator's. It answers "did WE write", where "we" is this
    one mailbox — see `cs/mailboxes.sent_to_across` for the same question asked
    across the configured scope with the fixed self-owner skip."""
    M = _imap(settings)
    try:
        return sent_to_on(M, addr, days)
    finally:
        try:
            M.logout()
        except Exception:
            pass


#: How far back `sent_body_match` reads bodies for one contact. Headers are
#: cheap and bodies are not, so the comparison is bounded rather than windowed
#: by days: a draft that repeats a mail delivered more than this many messages
#: ago is not the failure this check exists for (a compose that ran twice, one
#: copy sent and one left behind), and the other verdicts still cover it.
BODY_MATCH_SCAN = 20

#: Bytes of each Sent message fetched for the duplicate comparison.
#:
#: `BODY.PEEK[]` pulls the entire MIME tree, attachments included: 86 MiB over a
#: 120-message sample, ~717 KiB per message, to compare a body `_normalise`
#: truncates at BODY_MAX characters. A bounded prefix carries the headers and
#: the leading text part — attachments come after — and is parsed by exactly the
#: same code, so no MIME reconstruction is involved and nothing about the
#: comparison changes. Measured over that sample: byte-identical `_normalise`
#: output on 120 of 120 messages, 1.8% of the bytes, 162s -> 24s.
BODY_PREFIX_BYTES = 65536


def sent_body_match(settings: Settings, addr: str, body: str,
                    limit: int = BODY_MATCH_SCAN, *, authored: bool = False) -> tuple[dict | None, str | None]:
    """`(match, note)` — the Sent message to `addr` carrying this same text.

    Answers "has this exact reply already been delivered to this person?" —
    the one question that separates a draft the conversation moved past from a
    SECOND COPY of a mail the customer already has. Sending that copy mails
    them the same thing twice, so it deserves its own verdict rather than
    being folded into "somebody answered another way".

    Bodies are compared after `_normalise` (the same collapse every other
    reader here applies), never raw: the delivered copy has been through MIME
    encoding and line folding, so byte equality on the wire form would never
    fire. A markdown-rendered send whose plain-text part no longer matches the
    source simply does not match — a miss costs the caller nothing beyond the
    verdict it would have had anyway.

    Two limits, and both are REPORTED rather than swallowed, because a silent
    limit reads as "checked everything" when it did not:

    - `_normalise` truncates at BODY_MAX, so two long mails sharing a
      BODY_MAX-character prefix would compare equal. A body that reaches the
      cap is therefore not compared at all — a false `duplicate` on a draft
      that only STARTS like a delivered mail is worse than no verdict.
    - at most `limit` bodies are fetched, newest first. When there are more
      messages to that contact than that, the note says how many were read.

    Read-only. The `(value, note)` shape is the module's degradation contract,
    the same one `engine_view.settled` uses.
    """
    from .authored_mail import authored_message, authored_plain, normalize_authored
    wanted, extraction_note = authored_plain(body or "") if authored else (_normalise(body or ""), None)
    if extraction_note:
        return None, extraction_note
    if not wanted:
        return None, None
    if len(wanted) >= BODY_MAX:
        return None, (f"the draft to {addr} is longer than {BODY_MAX} characters "
                      f"— too long to compare against Sent without risking a "
                      f"false match, so it was not compared")
    # The SHARED session, not a private login. Every other reader here reuses
    # `mailboxes.session()`; this one opened its own TLS+LOGIN and logged out
    # again on every call — 1.22s of the cost of each one, paid once per draft.
    from . import mailboxes

    M = mailboxes.session(settings, mailboxes.operator_mailbox(settings))
    try:
        sent = _find_folder(M, "\\sent", "[Gmail]/Sent Mail")
        M.select(f'"{sent}"', readonly=True)
        typ, d = M.uid("SEARCH", None, "TO", addr)
        ids = d[0].split() if (typ == "OK" and d and d[0]) else []
        scanned = list(reversed(ids))[:limit]
        if not scanned:
            # Nothing has been sent to this address, so no copy can exist —
            # and an empty sequence-set is not a FETCH the server accepts.
            return None, None
        truncated = 0
        # ONE round trip for the whole scan, not one per message. Bounding the
        # prefix made each fetch small, which moved the cost back onto the
        # round trips themselves: 20 of them per contact, once per draft.
        typ, md = M.uid("FETCH", b",".join(scanned),
                        f"(RFC822.SIZE BODY.PEEK[]<0.{BODY_PREFIX_BYTES}>)")
        if typ != "OK" or not md:
            return None, (f"could not read the messages sent to {addr} "
                          f"(FETCH returned {typ!r}), so no duplicate check "
                          f"was made")
        for part in md:
            if not isinstance(part, tuple) or not part[1]:
                continue
            if len(part[1]) >= BODY_PREFIX_BYTES:
                truncated += 1
                continue
            msg = email.message_from_bytes(part[1], policy=policy.default)
            if authored:
                size = re.search(rb"RFC822.SIZE\s+(\d+)", part[0] or b"", re.I)
                if not size or int(size[1]) != len(part[1]):
                    truncated += 1
                    continue
                delivered, note = authored_message(part[1])
                if note:
                    continue
            else:
                delivered, _files = _body_and_attachments(msg)
            if delivered and delivered == wanted:
                return {
                    "date": str(msg.get("Date") or ""),
                    "subject": str(msg.get("Subject") or ""),
                    "message_id": str(msg.get("Message-ID") or ""),
                }, None
        if len(ids) > len(scanned):
            return None, (f"read the newest {len(scanned)} of {len(ids)} messages "
                          f"sent to {addr} — an older identical copy would not "
                          f"have been seen")
        if truncated:
            # A miss, never a false match: the comparison is exact equality, so
            # a body cut short can only fail to match. Said out loud anyway —
            # a limit nobody is told about reads as "checked everything".
            return None, (f"{truncated} message(s) to {addr} are longer than "
                          f"{BODY_PREFIX_BYTES} bytes and were compared on their "
                          f"first {BODY_PREFIX_BYTES}; a duplicate whose text "
                          f"begins beyond that would not have been seen")
        return None, None
    finally:
        # The session is shared and stays open for the rest of the run; closing
        # it here is what made every call pay a fresh login.
        pass


def correspondence(settings: Settings, addr: str, *, assignment_metadata: bool = False) -> list[dict]:
    """Real history with `addr`, both directions, DRAFT-FREE by construction.

    - our sends = the Sent folder, TO `addr` (drafts live in Drafts, never Sent);
    - their inbound = All Mail, FROM `addr` (a draft is FROM the operator
      mailbox, so it can never match FROM the contact).

    So a draft we just queued never counts as history (the trap that made a cold
    contact read as 'reply in thread'). Each row carries `direction` (sent|in)."""
    M = _imap(settings)
    try:
        out = []
        sent = _find_folder(M, "\\sent", "[Gmail]/Sent Mail")
        M.select(f'"{sent}"', readonly=True)
        typ, d = M.uid("SEARCH", None, "TO", addr)
        if typ != "OK":
            raise SearchFailed("IMAP header SEARCH was refused — matching messages were not read")
        ids = d[0].split() if d and d[0] else []
        for h in _fetch_headers(M, ids):
            out.append({"date": h.get("Date"), "from": h.get("From") or "",
                        "to": h.get("To") or "", "subject": h.get("Subject"),
                        "direction": "sent", **({"thread_key": thread_key(h.get("Message-ID"), h.get("References"), h.get("In-Reply-To")), "message_id": str(h.get("Message-ID") or "")} if assignment_metadata else {})})
        allm = _find_folder(M, "\\all", "[Gmail]/All Mail")
        M.select(f'"{allm}"', readonly=True)
        typ, d = M.uid("SEARCH", None, "FROM", addr)
        if typ != "OK":
            raise SearchFailed("IMAP header SEARCH was refused — matching messages were not read")
        ids = d[0].split() if d and d[0] else []
        for h in _fetch_headers(M, ids):
            out.append({"date": h.get("Date"), "from": h.get("From") or "",
                        "to": h.get("To") or "", "subject": h.get("Subject"),
                        "direction": "in", **({"thread_key": thread_key(h.get("Message-ID"), h.get("References"), h.get("In-Reply-To")), "message_id": str(h.get("Message-ID") or "")} if assignment_metadata else {})})
        return out
    finally:
        try:
            M.logout()
        except Exception:
            pass


def inbound_since_on(M, addr: str, after=None) -> list[dict]:
    """`inbound_since`, on a connection the CALLER owns and keeps open — same
    split, and for the same reason, as `sent_to_on`.

    Fannable across mailboxes because it names no self: it matches FROM the
    contact and reads nothing from `settings.email_address`. (`inbound_recent`
    and `thread_with` do, which is why neither is fanned out.)"""
    allm = _find_folder(M, "\\all", "[Gmail]/All Mail")
    M.select(f'"{allm}"', readonly=True)
    typ, d = M.uid("SEARCH", None, "FROM", addr)
    if typ != "OK":
        raise SearchFailed("IMAP header SEARCH was refused — matching messages were not read")
    ids = d[0].split() if d and d[0] else []
    out = []
    for h in _fetch_headers(M, ids):
        raw = h.get("Date")
        dt = None
        if raw:
            try:
                dt = parsedate_to_datetime(raw)
                if dt is not None and dt.tzinfo is None:
                    dt = dt.replace(tzinfo=timezone.utc)
            except (TypeError, ValueError):
                dt = None
        if after is not None and (dt is None or dt <= after):
            continue
        out.append({"date": raw, "subject": h.get("Subject")})
    return out


def inbound_since(settings: Settings, addr: str, after=None) -> list[dict]:
    """Customer messages FROM `addr` (All Mail), optionally only those whose Date
    header is strictly after `after` (a tz-aware datetime) — GROUND TRUTH for
    'did they reply'. Independent of engine sync state. A message FROM the
    contact can never be one of our drafts, so this is draft-free by nature.

    ONE mailbox: the operator's. `cs/mailboxes.inbound_since_across` asks it of
    the configured scope with the fixed self-owner skip."""
    M = _imap(settings)
    try:
        return inbound_since_on(M, addr, after)
    finally:
        try:
            M.logout()
        except Exception:
            pass


def inbound_recent(settings: Settings, days: int) -> list[dict]:
    """Every INBOUND message in All Mail whose Date HEADER is within the last
    `days` — the deterministic candidate feed for the unanswered sweep.

    The IMAP SEARCH is bounded by SINCE (cutoff - 3d margin) for efficiency, but
    the precise window is enforced on the Date HEADER, never INTERNALDATE (the
    engine sync re-touches INTERNALDATE and makes SINCE-only queries flip between
    runs — same caveat as `sent_to`). Messages FROM the operator itself (i.e. our
    own sends, which All Mail also holds) are dropped here. Read-only.

    SINGLE-MAILBOX, and not fannable as it stands: "inbound" here means "not
    from the operator" (`self_addr` below), so run against another mailbox it
    would count that mailbox's own sends as inbound customer mail. Widening it
    is separate work with its own correctness question.

    Each row: {email, name, date (tz-aware), subject, message_id, thread_key}.
    `thread_key` is the conversation this message belongs to (`cs/thread_key.py`)
    and costs nothing: REFERENCES and IN-REPLY-TO are already in the one FETCH
    above. It is what lets the sweep ask "was this CONVERSATION answered"
    instead of "was this ADDRESS written to", which are different questions
    whenever a thread has more than one participant."""
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(days=days)
    self_addr = (settings.email_address or "").strip().lower()
    colleagues = getattr(settings, "colleague_address_set", set())
    M = _imap(settings)
    try:
        allm = _find_folder(M, "\\all", "[Gmail]/All Mail")
        selected = M.select(f'"{allm}"', readonly=True)
        if colleagues and (not selected or selected[0] != "OK"):
            raise ChunkFetchFailed("All Mail SELECT failed")
        try:
            validity_type, validity_data = M.response("UIDVALIDITY")
            validity = (validity_data[0].decode() if isinstance(validity_data[0], bytes)
                        else str(validity_data[0])) if validity_type and validity_data and validity_data[0] else None
            if validity is not None and not re.fullmatch(r"[1-9][0-9]{0,19}", validity):
                validity = None
        except (AttributeError, TypeError, ValueError, IndexError):
            validity = None
        typ, d = M.uid("SEARCH", None, "SINCE", _imap_since(cutoff - timedelta(days=3)))
        if colleagues and (typ != "OK" or not d or len(d) != 1 or not isinstance(d[0], bytes)):
            raise ChunkFetchFailed("All Mail SEARCH failed or malformed")
        ids = d[0].split() if d and d[0] else []
        out = []
        for h in _fetch_headers(M, ids, provider_identity=True, colleague_sweep=bool(colleagues)):
            dt = _parse_date(h.get("Date"))
            if dt is None or dt < cutoff:
                continue
            name, addr = parseaddr(h.get("From") or "")
            addr = (addr or "").strip().lower()
            if not addr or addr == self_addr:
                continue
            out.append(
                {
                    "email": addr,
                    "name": name or "",
                    "date": dt,
                    "subject": h.get("Subject") or "",
                    "message_id": h.get("Message-ID") or "",
                    "provider_folder": allm,
                    "provider_uid": getattr(h, "_provider_uid", None),
                    "provider_uidvalidity": validity,
                    "thread_key": thread_key(
                        h.get("Message-ID"), h.get("References"), h.get("In-Reply-To")
                    ),
                    **({"in_reply_to": normalize_key(h.get("In-Reply-To")), "references": normalize_key(h.get("References")),
                        "identity_clear": not _identity_header_issues(h)} if colleagues else {}),
                    **({"is_colleague": True, "to": [a.strip().lower() for _, a in
                        getaddresses(h.get_all("To", []) + h.get_all("Cc", [])) if a.strip()]}
                       if addr in colleagues and h._delivered and h.get("Message-ID")
                       and (h.get("References") or h.get("In-Reply-To")) and not _identity_header_issues(h)
                       and all(str(v).strip().lower() == "no" for v in h.get_all("Auto-Submitted", []))
                       and not any(h.get(k) for k in ("X-Autoreply", "X-Autorespond", "X-Auto-Response-Suppress",
                                   "Precedence", "X-Failed-Recipients", "X-MS-Exchange-Generated-Message-Source"))
                       and str(h.get("Return-Path", "unknown")).strip() not in ("", "<>")
                       and h.get_content_type() != "multipart/report" else {}),
                }
            )
        return out
    finally:
        try:
            M.logout()
        except Exception:
            pass


def _part_text(part) -> str:
    """Decoded text of one non-multipart part; '' when it cannot be decoded."""
    payload = part.get_payload(decode=True)
    if not payload:
        return ""
    charset = part.get_content_charset() or "utf-8"
    try:
        return payload.decode(charset, errors="replace")
    except (LookupError, UnicodeDecodeError):
        return payload.decode("utf-8", errors="replace")


class _HTMLToText(HTMLParser):
    """HTML -> text for HTML-only mail, via the stdlib parser.

    Deliberately NOT a regex: a tag-stripping regex over real mail HTML both
    leaks markup (conditional comments, unclosed tags) and swallows content,
    and the text is fed to a model that then answers a customer. Block-level
    tags become newlines so paragraphs survive; script/style are dropped."""

    _BLOCK = {"p", "div", "br", "tr", "li", "ul", "ol", "table", "blockquote",
              "h1", "h2", "h3", "h4", "h5", "h6", "pre", "hr"}
    _SKIP = {"script", "style", "head", "title"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._out: list[str] = []
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in self._SKIP:
            self._skip += 1
        elif tag in self._BLOCK:
            self._out.append("\n")

    def handle_endtag(self, tag):
        if tag in self._SKIP:
            self._skip = max(0, self._skip - 1)
        elif tag in self._BLOCK:
            self._out.append("\n")

    def handle_data(self, data):
        if not self._skip:
            self._out.append(data)

    def text(self) -> str:
        return "".join(self._out)


def _html_to_text(raw: str) -> str:
    p = _HTMLToText()
    try:
        p.feed(raw)
        p.close()
    except Exception:
        return ""
    return p.text()


_SPACES = re.compile(r"[ \t\f\v]+")
_BLANKS = re.compile(r"\n{3,}")
BODY_MAX = 4000  # chars kept per message body — enough to reply, small enough to prompt


def _normalise(text: str, limit: int = BODY_MAX) -> str:
    """Collapse runs of spaces/blank lines, strip, truncate at `limit` chars."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = _SPACES.sub(" ", text)
    text = "\n".join(line.strip() for line in text.split("\n"))
    return _BLANKS.sub("\n\n", text).strip()[:limit]


def _body_and_attachments(msg, *, limit: int = BODY_MAX, observation: dict | None = None) -> tuple[str, list[str]]:
    """(body, attachment filenames) of a parsed message.

    text/plain wins; an HTML-only mail is tag-stripped. Attachment parts (and
    any part carrying a filename, e.g. an inline screenshot) contribute their
    FILENAME only, never body text — base64 in a prompt is noise."""
    plain, html_alt, html_original, files = [], [], [], []
    for part in msg.walk():
        if part.get_content_maintype() == "multipart":
            continue
        filename = part.get_filename()
        if (part.get_content_disposition() or "").lower() == "attachment" or filename:
            files.append(filename or f"(unnamed {part.get_content_type()})")
            continue
        ctype = part.get_content_type()
        if observation is not None and ctype in ("text/plain", "text/html"):
            try:
                (part.get_payload(decode=True) or b"").decode(part.get_content_charset() or "utf-8", errors="strict")
            except (LookupError, UnicodeError):
                observation["decode_complete"] = False
        if ctype == "text/plain":
            plain.append(_part_text(part))
        elif ctype == "text/html":
            rich = _part_text(part)
            html_original.append(rich)
            html_alt.append(_html_to_text(rich))
    body = "\n\n".join(p for p in plain if p.strip())
    if not body.strip():
        body = "\n\n".join(p for p in html_alt if p.strip())
    full = _normalise(body, limit=len(body) + 1)
    if observation is not None:
        alternatives_match = True
        if plain and html_alt:
            plain_text = " ".join("\n\n".join(plain).split())
            html_text = " ".join("\n\n".join(html_alt).split())
            alternatives_match = plain_text == html_text
        observation["alternatives_equivalent"] = alternatives_match
        alternatives = []
        for kind, values in (("text/plain", plain), ("text/html", html_original)):
            for text in values:
                alternatives.append({"type": kind, "body": text[:limit]})
                if len(text) > limit:
                    observation["decode_complete"] = False
        observation["alternatives"] = alternatives
        observation["body_complete"] = (len(full) <= limit and observation.get("decode_complete", True))
    return full[:limit], files


def _identity_header_issues(msg):
    issues = []
    for header in ("Message-ID", "References", "In-Reply-To", "From", "Date", "Subject"):
        if len(msg.get_all(header, [])) > 1:
            issues.append(f"duplicate singleton header: {header}")
    senders = getaddresses([str(value) for value in msg.get_all("From", [])])
    if len(senders) != 1 or not senders[0][1]:
        issues.append("ambiguous or missing sender header")
    if any(getattr(msg.get(header), "defects", ()) for header in
           ("Message-ID", "References", "In-Reply-To", "From", "Date")):
        issues.append("message header parse defects")
    return issues


def _window_thread_ids(M, root, since, observation):
    """Complete bounded recent header inventory, independent of Gmail's References index."""
    if not isinstance(since, datetime) or since.tzinfo is None:
        raise ValueError("thread_since requires an aware source-window datetime")
    typ, data = M.uid("SEARCH", None, "SINCE", _imap_since(since))
    if typ != "OK" or not data or not isinstance(data[0], bytes):
        raise ValueError("source-window search failed or malformed")
    ids = data[0].split()
    if len(ids) > 1000 or len(set(ids)) != len(ids) or any(not value.isdigit() for value in ids):
        raise ValueError("source-window UID inventory is malformed or exceeds 1000 headers")
    headers = _fetch_headers(M, ids, provider_identity=True)
    returned = [getattr(header, "_provider_uid", None) for header in headers]
    if (len(returned) != len(ids) or len(set(returned)) != len(returned)
            or set(returned) != {value.decode() for value in ids}):
        raise ValueError("source-window header UID coverage is incomplete or ambiguous")
    selected = []
    for header in headers:
        issues = _identity_header_issues(header)
        if issues:
            raise ValueError("source-window header inventory: " + issues[0])
        if thread_key(str(header.get("Message-ID") or ""), str(header.get("References") or ""),
                      str(header.get("In-Reply-To") or "")) == root:
            selected.append(header._provider_uid.encode())
    observation.update(window_since=_imap_since(since), header_count=len(headers),
                       exact_root_count=len(selected), inventory_kind="source_date_window")
    return sorted(selected, key=int)


def thread_with(settings: Settings, addr: str, limit: int = 20, *, observation: dict | None = None,
                body_limit: int = BODY_MAX, thread_root: str | None = None,
                thread_since: datetime | None = None) -> list[dict]:
    """Every message exchanged with `addr` (All Mail), NEWEST FIRST, with bodies.

    The ground-truth conversation reader: one read-only IMAP session
    (`BODY.PEEK`, never a flag change), All Mail so it covers both directions
    — our sends and their replies — independent of any engine sync state. The
    newest inbound is simply the first element with `outbound is False`.

    DRAFT-FREE: All Mail also holds unsent drafts, and Gmail expresses their
    draft-ness only as the `\\Draft` X-GM-LABEL (the IMAP `\\Draft` FLAG is not
    set, so an `UNDRAFT` search does NOT exclude them — verified 2026-07-25).
    They are dropped here: a queued draft is a mail the customer never got,
    and feeding it back as something "we wrote" would ground a reply in a
    conversation that never happened.

    Each row:
      date         tz-aware datetime | None (from the Date HEADER)
      from_addr    bare lowercased address
      outbound     True when we sent it (from_addr == the operator mailbox)
      subject      str ('' when absent)
      message_id   angle-bracketed Message-ID, '' when absent
      references   References header, whitespace-normalised, '' when absent
      body         text/plain (or tag-stripped HTML), truncated at BODY_MAX
      attachments  filenames only

    `limit` keeps the newest N messages of the conversation (0 = all).

    Optional `thread_root` searches an HTML-escape-invariant substring of the
    root in Message-ID, References and In-Reply-To across All Mail, including
    other participants and escaped RFC identifiers. Header-search candidates
    still require exact RFC-key validation by the caller. Optional observation
    distinguishes `inventory_complete` (headers, fetches, labels, bounded read)
    from each row's `body_complete`; `complete` requires both for every row.
    Without observation the historical row shape and body preference remain.
    With `thread_since`, the reader instead inventories at most 1000 recent
    All Mail UIDs and fetches headers in batches with exact UID coverage. It
    filters exact normalized roots locally, avoiding provider header-index
    omissions, and fetches complete bodies only for matching roots. Observation
    records the actual lower bound, header count, and exact-root count.

    SINGLE-MAILBOX, and not fannable as it stands: `outbound` is decided by
    comparing the sender against `settings.email_address`, so in another
    mailbox every row's direction would be wrong."""
    if not isinstance(body_limit, int) or not 1 <= body_limit <= 65536:
        raise ValueError("body_limit must be between 1 and 65536 characters")
    if thread_root is not None and (not isinstance(thread_root, str) or not thread_root
                                    or any(c in thread_root for c in "\r\n")):
        raise ValueError("thread_root must be a nonempty single-line RFC root")
    if observation is not None:
        observation.update(complete=False, inventory_complete=False, issues=[], body_issues=[],
                           fetched=0, draft_skipped=0)
    def incomplete(reason):
        if observation is not None:
            observation["issues"].append(reason)
    addr = (addr or "").strip().lower()
    self_addr = (settings.email_address or "").strip().lower()
    M = _imap(settings)
    try:
        allm = _find_folder(M, "\\all", "[Gmail]/All Mail")
        selected, _ = M.select(f'"{allm}"', readonly=True)
        if selected != "OK":
            incomplete("select failed")
        if thread_since is not None:
            if thread_root is None or observation is None:
                raise ValueError("source-window reads require exact root and observation")
            ids = _window_thread_ids(M, thread_root, thread_since, observation)
            typ, d = "OK", [b" ".join(ids)]
        elif thread_root is None:
            typ, d = M.uid("SEARCH", None, "OR", "FROM", f'"{addr}"', "TO", f'"{addr}"')
        else:
            # Every one-pass entity spelling accepted by thread_key preserves
            # these runs. Searching a literal <root> misses &lt;root&gt;; even
            # the inner ID can contain &, quotes or apostrophes encoded there.
            runs = re.findall(r'''[^&<>"']+''', thread_root)
            if not runs:
                raise ValueError("RFC root has no stable header search token")
            search_token = max(runs, key=len)
            quoted_root = '"' + search_token.replace('\\', '\\\\').replace('"', '\\"') + '"'
            typ, d = M.uid("SEARCH", None, "OR", "HEADER", "MESSAGE-ID", quoted_root,
                           "OR", "HEADER", "REFERENCES", quoted_root, "HEADER", "IN-REPLY-TO", quoted_root)
        if typ != "OK" or not d or not isinstance(d[0], bytes):
            incomplete("search failed or malformed")
        ids = d[0].split() if (typ == "OK" and d and d[0]) else []
        out = []
        labels = True  # X-GM-LABELS is a Gmail extension; degrade on other servers
        # UIDs ascend with arrival: walk from the newest back and stop once
        # `limit` REAL messages are in hand (drafts are skipped, not counted).
        for uid in reversed(ids):
            if limit and limit > 0 and len(out) >= limit:
                incomplete("message limit reached")
                break
            typ, md = "NO", None
            if labels:
                try:
                    typ, md = M.uid("FETCH", uid, "(UID X-GM-LABELS BODY.PEEK[])" if observation is not None
                                    else "(X-GM-LABELS BODY.PEEK[])")
                except imaplib.IMAP4.error:
                    labels = False
                    incomplete("draft labels unavailable")
            if not labels:
                typ, md = M.uid("FETCH", uid, "(BODY.PEEK[])")
            if typ != "OK" or not md or not isinstance(md[0], tuple) or not md[0][1]:
                incomplete("message fetch failed or malformed")
                continue
            line = md[0][0].decode(errors="replace") if md[0][0] else ""
            if observation is not None:
                observation["fetched"] += 1
                provider_uids = re.findall(r"\bUID\s+(\d+)\b", line, re.I)
                if provider_uids != [uid.decode()]:
                    incomplete("full message UID coverage is incomplete or ambiguous")
                if "X-GM-LABELS" not in line.upper():
                    incomplete("draft labels missing")
            if "\\Draft" in line:  # matches both the \Draft and escaped \\Draft forms
                if observation is not None:
                    observation["draft_skipped"] += 1
                continue
            msg = email.message_from_bytes(md[0][1], policy=policy.default)
            if thread_since is not None and thread_key(str(msg.get("Message-ID") or ""),
                    str(msg.get("References") or ""), str(msg.get("In-Reply-To") or "")) != thread_root:
                incomplete("full message disagrees with exact-root header inventory")
            if observation is not None:
                for issue in _identity_header_issues(msg):
                    incomplete(issue)
            mid = str(msg.get("Message-ID") or "").strip()
            if mid and not mid.startswith("<"):
                mid = f"<{mid}>"
            from_addr = (parseaddr(str(msg.get("From") or ""))[1] or "").strip().lower()
            body_observation = {} if observation is not None else None
            body, files = _body_and_attachments(msg, limit=body_limit, observation=body_observation)
            if body_observation is not None and any(part.defects for part in msg.walk()):
                body_observation["body_complete"] = False
            if body_observation is not None and not body_observation.get("body_complete"):
                observation["body_issues"].append("message body incomplete")
            out.append(
                {
                    "date": _parse_date(msg.get("Date")),
                    "from_addr": from_addr,
                    "outbound": bool(from_addr) and from_addr == self_addr,
                    "subject": str(msg.get("Subject") or ""),
                    "message_id": mid,
                    "references": _SPACES.sub(
                        " ", str(msg.get("References") or "").replace("\n", " ")
                    ).strip(),
                    "body": body,
                    "attachments": files,
                    **({"body_complete": body_observation["body_complete"],
                        "provider_uid": uid.decode() if provider_uids == [uid.decode()] else None,
                        "body_alternatives": body_observation["alternatives"],
                        "in_reply_to": _SPACES.sub(" ", str(msg.get("In-Reply-To") or "").replace("\n", " ")).strip()}
                       if body_observation is not None else {}),
                }
            )
        # Date header order, newest first; undated messages sink to the bottom
        # keeping their UID-descending order (sort is stable).
        floor = datetime.min.replace(tzinfo=timezone.utc)
        out.sort(key=lambda m: m["date"] or floor, reverse=True)
        if observation is not None:
            observation["inventory_complete"] = not observation["issues"]
            observation["complete"] = observation["inventory_complete"] and not observation["body_issues"]
        return out
    finally:
        try:
            M.logout()
        except Exception:
            pass


def sent_recent(settings: Settings, days: int) -> list[dict]:
    """Every Sent message whose Date HEADER is within the last `days`. Same
    Date-header windowing + SINCE margin as `inbound_recent`. Read-only.

    Each row: {to (list of bare lowercased addresses from To+Cc), date,
    thread_key}. `thread_key` is the conversation the message answers — the
    same key `inbound_recent` puts on the other side, so the two join without a
    round trip. It is what makes an answer sent to a thread's PRINCIPAL count
    for the colleague who was only in Cc."""
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(days=days)
    colleagues = getattr(settings, "colleague_address_set", set())
    M = _imap(settings)
    try:
        sent = _find_folder(M, "\\sent", "[Gmail]/Sent Mail")
        selected = M.select(f'"{sent}"', readonly=True)
        if colleagues and (not selected or selected[0] != "OK"):
            raise ChunkFetchFailed("Sent SELECT failed")
        typ, d = M.uid("SEARCH", None, "SINCE", _imap_since(cutoff - timedelta(days=3)))
        if colleagues and (typ != "OK" or not d or len(d) != 1 or not isinstance(d[0], bytes)):
            raise ChunkFetchFailed("Sent SEARCH failed or malformed")
        ids = d[0].split() if d and d[0] else []
        out = []
        for h in _fetch_headers(M, ids, colleague_sweep=bool(colleagues)):
            if colleagues and parseaddr(h.get("From") or "")[1].strip().lower() in colleagues:
                continue
            dt = _parse_date(h.get("Date"))
            if dt is None or dt < cutoff:
                continue
            addrs = [
                a.strip().lower()
                for _, a in getaddresses([h.get("To") or "", h.get("Cc") or ""])
                if a and a.strip()
            ]
            out.append(
                {
                    "to": addrs,
                    "date": dt,
                    "thread_key": thread_key(
                        h.get("Message-ID"), h.get("References"), h.get("In-Reply-To")
                    ),
                }
            )
        return out
    finally:
        try:
            M.logout()
        except Exception:
            pass
