"""Mailbox replies through the engine: a person's request and the scheduled one.

A person's request is never compared with anything here. The engine owns the
mail, chooses or verifies the source, addresses the reply and writes the draft;
this module sends one request and reports the outcome in words. Scheduled
replies keep their guard, their modes and their recovery.
"""
from __future__ import annotations

import dataclasses
import functools
import hashlib
import json
import os
import socket
import sys
from email.utils import getaddresses
from pathlib import Path
from uuid import UUID, uuid4

from websockets.exceptions import InvalidHandshake

from . import config, invocation, observability_operations, reply_refusals, rpc, state
from . import observability_causal as causal
from .addr_match import AddrSet
from .observability_producers import emit, observe
from .thread_key import normalize_key

# What a person may add to a request. A scheduled session may use none of it.
PERSON_OPTIONS = {"body_file": "--body-file", "cc": "--cc", "replace": "--replace", "check": "--check"}
# A file above this size is no reply, and one frame of it would close the
# engine connection. The engine itself refuses more than 64 KiB.
FILE_BYTES = 1024 * 1024
OWN_ADDRESSES = 100
# Raised before the request leaves this machine, so nothing can have happened.
NOT_SENT = (config.ConfigError, ConnectionRefusedError, socket.gaierror, InvalidHandshake)
INVALID_PARAMS, METHOD_NOT_FOUND = -32602, -32601


def _preparation_scope(function):
    @functools.wraps(function)
    def wrapped(*args, **kwargs):
        with causal.scope() as inner:
            result = function(*args, **kwargs)
        outer = causal._STATE.get()
        if outer is not None and inner.get("reply_summary"):
            outer["operation_summary"] = inner["reply_summary"]
        return result
    return wrapped


def scheduled():
    return any(os.environ.get(key) for key in (
        "CS_OPERATOR_HEADLESS", "CS_HEADLESS_SEND", "CS_OPERATOR_HEALTH_CONTEXT"))


def _supports(caps, capability):
    return isinstance(caps, dict) and type(caps.get(capability)) is int and caps[capability] == 1


def _capability(settings, capability, timeout):
    return _supports(rpc.call_sync(settings, "system.capabilities", {}, timeout=timeout), capability)


def _require(settings, capability, timeout):
    caps = rpc.call_sync(settings, "system.capabilities", {}, timeout=timeout)
    if not _supports(caps, capability):
        raise ValueError(f"engine capability {capability} version 1 required")
    return caps


def _key(args, mode, identity):
    if getattr(args, "operation_id", None):
        return args.operation_id
    context = json.loads(os.environ.get("CS_OPERATOR_HEALTH_CONTEXT") or "{}")
    if mode in ("send-draft", "trash") or context.get("nonce"):
        material = json.dumps([mode, context.get("nonce"), identity], separators=(",", ":"))
        return "cs:" + hashlib.sha256(material.encode()).hexdigest()
    return str(uuid4())


def _report(settings, command, value, root=None):
    if not (causal.selected() and value.get("effect_certainty") == "not-dispatched" and not value.get("ok")):
        observability_operations.record(settings, value, command=command, root=root)
    print(json.dumps(value, ensure_ascii=False, sort_keys=True))
    return 0 if value.get("ok") is True else 5 if value.get("effect_certainty") in ("unknown", "unconfirmed") else 3


def named_action(settings, args, action):
    command = "draft-send" if action == "send" else "draft-delete"
    key = _key(args, "send-draft" if action == "send" else "trash", args.draft_id)
    params = {"draft_id": args.draft_id}
    attempted = False
    try:
        if scheduled():
            raise ValueError("named mailbox actions require a person's instruction")
        _require(settings, "mailbox_drafts", args.timeout)
        if action != "get":
            params["request_key"] = key
        attempted = action != "get"
        result = rpc.call_sync(settings, "drafts." + action, params, timeout=args.timeout)
        if not isinstance(result, dict) or type(result.get("ok")) is not bool:
            raise ValueError("mailbox operation returned an invalid receipt")
        if result["ok"] and action != "get" and (
                result.get("request_key") != key or result.get("draft_id") != args.draft_id
                or result.get("effect_certainty") != "verified"
                or result.get("state") != {"send": "sent", "trash": "trashed"}[action]
                or action == "send" and not result.get("message_id")):
            raise ValueError("mailbox operation returned an incomplete receipt")
    except Exception as exc:
        result = {"ok": False, "cause": str(exc), "draft_id": args.draft_id,
                  "request_key": key, "effect_certainty": "unknown" if attempted else "not-dispatched"}
    return _report(settings, command, result)


@_preparation_scope
@observe("generation", success="result", effect="unknown")
def prepare(settings, args):
    mode = getattr(args, "reply_mode", "draft")
    if mode == "send" or scheduled():
        return _scheduled_reply(settings, args, mode)
    return _person_reply(settings, args)


def _scheduled_reply(settings, args, mode):
    from . import task_assignment
    command = "reply-send" if mode == "send" else "draft-reply"
    root = args.thread_id
    key = _key(args, mode, root)
    attempted = False
    try:
        if mode == "send" and (not scheduled() or settings.cs_triage_mode.lower() != "send"
                or os.environ.get("CS_HEADLESS_SEND") != "1" or settings.pause_path.exists()):
            raise ValueError("scheduled send authority required")
        if settings.cs_triage_mode.lower() != mode:
            raise ValueError("scheduled launcher mode disagrees with reply operation")
        used = [flag for name, flag in PERSON_OPTIONS.items() if getattr(args, name, None) not in (None, False)]
        if used:
            raise ValueError("only a person's request accepts " + ", ".join(used))
        if not root or normalize_key(root) != root:
            raise ValueError("exact RFC thread is required")
        source_id = getattr(args, "source_id", None)
        recovery = False
        try:
            task_assignment.guard(settings, root)
        except Exception:
            if not (source_id and getattr(args, "operation_id", None)):
                raise
            recovery = True
        if not source_id:
            raise ValueError("a scheduled reply requires --source-id")
        caps = _require(settings, "mailbox_reply", args.timeout)
        if str(UUID(source_id)) != source_id:
            raise ValueError("exact source email ID required")
        params = {"thread_key": root, "source_email_id": source_id, "request_key": key, "mode": mode}
        if recovery:
            params["recover_only"] = True
        if args.message:
            params["request_text"] = args.message
        params.update(operator_origin="scheduled_operator", operator_origin_version=1)
        if not recovery:
            from .operator_dossier import require_local_effect_allowed
            require_local_effect_allowed(settings, root, source_id, timeout=args.timeout)
            roster = getattr(settings, 'colleague_address_set', set())
            if roster:
                if not _supports(caps, "scheduled_colleague_answers"):
                    raise ValueError("engine capability scheduled_colleague_answers version 1 required with colleague addresses")
                canonical = json.dumps(sorted(roster), separators=(",", ":"), ensure_ascii=True)
                params["colleague_roster_sha256"] = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
        print(f"Reply request key {key}", file=sys.stderr)
        attempted = not recovery
        result = rpc.call_sync(settings, "drafts.compose_reply", params, timeout=args.timeout)
        if not isinstance(result, dict) or type(result.get("ok")) is not bool or result.get("request_key") != key:
            raise ValueError("reply operation returned an invalid receipt")
        if result["ok"]:
            if result.get("state") in ("draft_exists", "answered", "needs_review"):
                pass
            elif mode == "send":
                if result.get("state") != "sent" or result.get("effect_certainty") != "verified" or not result.get("message_id"):
                    raise ValueError("direct send lacks a confirmed Sent receipt")
            elif result.get("state") != "completed" or not result.get("draft_id") or result.get("current_draft", {}).get("exists") is not True:
                raise ValueError("prepared mailbox draft is no longer available")
        result = {k: result[k] for k in ("ok", "state", "cause", "operation_id", "request_key",
                  "draft_id", "message_id", "effect_certainty", "current_draft", "review") if k in result}
        result.update(thread_key=root, source_email_id=source_id, mode=mode)
    except Exception as exc:
        result = {"ok": False, "cause": str(exc), "request_key": key,
                  "effect_certainty": "unknown" if attempted else "not-dispatched"}
    if mode == "draft" and result.get("ok"):
        state = result.get("state")
        if (state == "completed" or state in ("answered", "draft_exists")
                and result.get("effect_certainty") == "not-dispatched"
                or state == "needs_review" and result.get("operation_id") and result.get("review")):
            from .operator_workset import complete_root
            complete_root(settings, root, "draft_prepared" if state == "completed" else state)
    if result.get("ok") and result.get("state") == "completed":
        _prepared(settings, root, generated=True)
    return _report(settings, command, result, root)


def _prepared(settings, root, *, generated):
    """The one event that clears an earlier refusal on the same thread."""
    emit(settings, "generation", "result", reason="none", effect_certainty="verified", root_id=root,
         method="draft.prepare", causal=causal.decision(
             "draft_preparation", "review_prepared", layer="source", method="draft.prepare", phase="review",
             command="draft-reply", outcome="accepted", generation_started=generated))


def _usage(problem, step):
    print(f"No draft was created: {problem}", file=sys.stderr)
    print(f"Next: {step}", file=sys.stderr)
    return 2


def _addresses(values):
    """`--cc` as bare addresses; one the parser cannot read goes on as typed.

    The engine judges the list. This only undoes the shell form, so several
    addresses in one option or a display name are not an error.
    """
    result = []
    for value in values:
        if not value.strip():
            continue
        found = [address for _, address in getaddresses([value])]
        result += found if found and all("@" in address for address in found) else [value.strip()]
    return result


def _blank(key):
    """The contract's result with nothing known, for an answer that never came."""
    return {"ok": False, "state": "refused", "mode": "draft", "cause": None, "detail": None,
            "effect_certainty": "not-dispatched", "request_key": key, "operation_id": None, "draft_id": None,
            "created": None, "replaced": None, "current_draft": None, "source": None, "to": [], "cc": [], "bcc": [],
            "subject": None, "newer_messages": [], "omitted": {"older": 0, "certified": 0, "source_text_cut": False},
            "review": None, "warnings": [], "answerable": [], "existing_draft": None, "unsaved_body": None,
            "refers_to": None}


def _compose(settings, params, timeout, blank):
    """One capability read and one request; every failure becomes a result.

    Returns the result and the exception behind it, if any, for the diagnostics.
    """
    check, body = params.get("check", False), params.get("body")

    def refused(cause, detail, exc=None):
        return {**blank, "cause": cause, "detail": detail}, exc

    def unconfirmed(detail, exc=None):
        if check:  # A check writes nothing, so nothing can be uncertain.
            return refused("engine_unreachable", detail, exc)
        return {**blank, "state": "uncertain", "cause": "effect_unconfirmed", "detail": detail,
                "effect_certainty": "unknown", "unsaved_body": body}, exc

    def reason(exc):
        return getattr(exc, "message", None) or str(exc) or type(exc).__name__

    try:
        available = _capability(settings, "person_reply", timeout)
    except Exception as exc:
        return refused("engine_unreachable", reason(exc), exc)
    if not available:
        return refused("engine_too_old", "person_reply_capability_required")
    try:
        result = rpc.call_sync(settings, "drafts.compose_reply", params, timeout=timeout)
    except NOT_SENT as exc:
        return refused("engine_unreachable", reason(exc), exc)
    except Exception as exc:
        code = getattr(exc, "code", None)
        if code == METHOD_NOT_FOUND:
            return refused("engine_too_old", "compose_reply_method_required", exc)
        if code == INVALID_PARAMS:
            return refused("invalid_parameters", reason(exc), exc)
        return unconfirmed(reason(exc), exc)
    if (not isinstance(result, dict) or type(result.get("ok")) is not bool
            or result.get("request_key") != blank["request_key"]
            or result["ok"] and result.get("state") != ("checked" if check else "completed")
            or result["ok"] and not check and not result.get("draft_id")):
        return unconfirmed("invalid_receipt")
    result = {**blank, **result}
    if result["ok"] and not check and (result["current_draft"] or {}).get("exists") is not True:
        # The stored outcome of this key: its draft was sent, moved or deleted.
        result.update(ok=False, state="refused", cause="named_draft_gone", detail="stored_draft_gone",
                      effect_certainty="not-dispatched")
    return result, None


def _suppressed(settings, result):
    """Warn about the do-not-contact list. The person decides, so it never stops a draft."""
    people = list(dict.fromkeys([*(result.get("to") or []), *(result.get("cc") or [])]))
    if not people:
        return []
    try:
        local = state.State(settings.db_path)
        try:
            listed = AddrSet(local.do_not_contact_set())
        finally:
            local.conn.close()
    except Exception as exc:
        return [{"code": "do_not_contact_unreadable", "value": type(exc).__name__}]
    return [{"code": "do_not_contact", "value": listed.entry_for(address), "address": address}
            for address in people if address in listed]


def _person_reply(settings, args):
    # The engine finds a mail under the ID it stored, so it gets the ID as typed.
    # Keys and records keep one form of it, whichever form was typed.
    typed = (args.thread_id or "").strip()
    root = normalize_key(typed) or typed
    body_file, check = getattr(args, "body_file", None), bool(getattr(args, "check", False))
    named, cc = getattr(args, "replace", None), getattr(args, "cc", None)
    instruction = getattr(args, "message", None) or None
    if not typed:
        return _usage("the thread is missing", "add --thread-id with the thread of the mail to answer")
    if named is not None and not named.strip():
        return _usage("--replace needs the handle of a draft", "copy the handle from the message that named the draft")
    body = None
    if body_file is not None:
        try:
            raw = sys.stdin.buffer.read() if body_file == "-" else Path(body_file).expanduser().read_bytes()
            body = raw.decode("utf-8-sig")
        except (OSError, UnicodeDecodeError) as exc:
            reason = exc.strerror if isinstance(exc, OSError) else "it is not UTF-8 text"
            return _usage(f"the text file {body_file} could not be read: {reason}",
                          "give a readable UTF-8 file, or - for standard input")
    key = _key(args, "draft", root)
    request = reply_refusals.Request(
        program=invocation.program(), root=typed, key=key, instruction=instruction, body_file=body_file,
        source_id=(getattr(args, "source_id", None) or "").strip() or None, cc=None if cc is None else _addresses(cc),
        replace=named.strip() if named else None, check=check)
    own = sorted({settings.email_address.strip().lower(), *settings.self_email_set} - {""})
    params = {"thread_key": typed, "request_key": key, "mode": "draft", "own_addresses": own[:OWN_ADDRESSES]}
    for name, value in (("source_email_id", request.source_id), ("body", body), ("cc", request.cc),
                        ("replace_draft_id", request.replace), ("check", check or None),
                        ("request_text", instruction if body is None else None)):
        if value is not None:
            params[name] = value
    blank = _blank(key)
    if body is not None and len(raw) > FILE_BYTES:
        result, error = {**blank, "cause": "text_too_large", "detail": "file_too_large"}, None
    else:
        if not check:
            print(f"Reply request key {key}", file=sys.stderr)
        result, error = _compose(settings, params, args.timeout, blank)
    if body is not None and body_file == "-" and not result["ok"] and not check:
        # Text that came through a pipe exists nowhere else.
        result["unsaved_body"] = result["unsaved_body"] or body
    result["warnings"] = [*(result["warnings"] or []), *_suppressed(settings, result)]
    if result.get("source") and request.source_id is None:
        # Name the mail in the next command, so a later arrival cannot change it.
        request = dataclasses.replace(request, source_id=result["source"].get("id"))
    result["message"] = reply_refusals.message(result, request)
    result["next_step"] = (reply_refusals.success_step if result["ok"] else reply_refusals.next_step)(result, request)
    unknown = result["state"] == "uncertain" or result["effect_certainty"] in ("unknown", "unconfirmed")
    code = 0 if result["ok"] else 5 if unknown else 3
    if code == 0 and not check:
        _prepared(settings, root, generated=body is None)
    observability_operations.person_reply(settings, result, root=root, check=check, uncertain=code == 5, error=error)
    for line in reply_refusals.spoken(result):
        print(line, file=sys.stderr)
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return code
