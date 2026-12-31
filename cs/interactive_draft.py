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
import html
import json
import os
import re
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
from .thread_key import normalize_key, unescape_ids

# What a person may add to a request. A scheduled session may use none of it.
PERSON_OPTIONS = {"body_file": "--body-file", "cc": "--cc", "replace": "--replace", "check": "--check"}
# A file above this size is no reply, and one frame of it would close the
# engine connection. The engine itself refuses more than 64 KiB.
FILE_BYTES = 1024 * 1024
OWN_ADDRESSES = 100
# Raised before the request leaves this machine, so nothing can have happened.
NOT_SENT = (config.ConfigError, ConnectionRefusedError, socket.gaierror, InvalidHandshake)
INVALID_PARAMS, METHOD_NOT_FOUND = -32602, -32601
MISSING_SOURCE = "mailbox_source_missing"
_ID_ATOM = r"[A-Za-z0-9!#$%&'*+/=?^_`{|}~-]+"
_ID_DOT_ATOM = rf"{_ID_ATOM}(?:\.{_ID_ATOM})*"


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
        return _nonce_key(mode, context.get("nonce"), identity)
    return str(uuid4())


def _nonce_key(mode, nonce, identity):
    material = json.dumps([mode, nonce, identity], separators=(",", ":"))
    return "cs:" + hashlib.sha256(material.encode()).hexdigest()


def missing_source_claim(value, *, negotiated=False):
    return (value.get("state") == MISSING_SOURCE or "missing_source_hold_version" in value
            or value.get("cause") == MISSING_SOURCE and (negotiated or value.get("ok") is True))


def _canonical_uuid(value):
    try:
        return str(UUID(value)) == value
    except (ValueError, AttributeError, TypeError):
        return False


def _valid_reservations(value):
    return isinstance(value, list) and len(value) <= 1 and all(_canonical_uuid(item) for item in value)


def _valid_message_id(value, maximum=998):
    return isinstance(value, str) and len(value) <= maximum and bool(re.fullmatch(rf"<{_ID_DOT_ATOM}@{_ID_DOT_ATOM}>", value))


def _valid_source_alias(value):
    if not isinstance(value, str):
        return False
    plain = unescape_ids(value)
    return _valid_message_id(plain, 16384) and value in (plain, html.escape(plain, quote=False), html.escape(plain))


def valid_missing_source_hold(value, *, mode, root, source_id, request_key, source=None, recovery=False):
    """Check the versioned no-effect receipt before attaching any local identity."""
    fields = {"ok", "state", "cause", "missing_source_hold_version", "effect_certainty", "mode",
              "request_key", "thread_key", "source_email_id", "source_message_id", "review"}
    admitted = {"operation_id", "generation_operation_id", "reservation_ids", "result"}
    if (not isinstance(value, dict) or not fields <= value.keys() <= fields | admitted
            or value["ok"] is not True or mode != "draft" or value["mode"] != mode
            or value["state"] != MISSING_SOURCE or value["cause"] != MISSING_SOURCE
            or type(value["missing_source_hold_version"]) is not int or value["missing_source_hold_version"] != 1
            or value["effect_certainty"] != "not-dispatched" or not request_key or value["request_key"] != request_key
            or value["thread_key"] != root or value["source_email_id"] != source_id):
        return False
    if not _canonical_uuid(source_id) or not _valid_message_id(root):
        return False
    message_id = value["source_message_id"]
    review = value["review"]
    if (not _valid_message_id(message_id)
            or review != {"reason": f"Source {message_id} is missing from the eligible source inventory."}):
        return False
    if source is not None and (source.get("id") != source_id
            or source.get("message_id_header") != message_id
            or source.get("message_id", message_id) != message_id):
        return False
    if not admitted & value.keys():
        return not recovery
    if not admitted <= value.keys():
        return False
    operation = value.get("operation_id")
    reservations = value["reservation_ids"]
    return (_canonical_uuid(operation) and value["generation_operation_id"] == operation
            and _valid_reservations(reservations)
            and value.get("result") == {"cause": MISSING_SOURCE, "stage": "context", "effect_certainty": "not-dispatched"})


_PRE_DISPATCH_STAGES = {"context": "reply_context_check_failed", "generation": "reply_generation_failed",
                        "review": "reply_review_recording_failed", "addressing": "reply_addressing_failed"}
_PRE_DISPATCH_CAUSES = {
    "structured_draft_required", "structured_reply_decision_required", "incomplete_or_tool_generation_refused",
    "generation_response_too_large", "bounded_plain_draft_body_required", "bounded_internal_review_required",
    "review_reason_not_string", "review_reason_blank", "review_reason_invalid_utf8", "review_reason_too_large",
    "review_missing_facts_not_array", "review_missing_facts_too_many", "review_fact_not_string",
    "review_fact_blank", "review_fact_invalid_utf8", "review_fact_too_large", "reply_generation_provider_error",
    "reply_generation_budget_or_provider_refusal", "authorized_context_changed", "current_instruction_versions_required",
    "exact_source_required", "scheduled_answered", "scheduled_draft_exists", "profile_binding_changed",
    "colleague_roster_mismatch", "current_profile_mismatch", "published_identity_and_procedures_required",
    "instructions_changed_before_private_commit", "correspondence_changed_before_private_commit",
    "native_review_profile_mismatch", "native_review_source_scope_held", "exact_authorized_mailbox_required",
    "exact_source_headers_required", "one_external_source_sender_required", "exact_authorized_context_required",
    "generation_context_too_large", "exact_ordinary_thread_correspondence_required", "bounded_thread_correspondence_required",
    "bounded_published_instruction_bundle_required", "instruction_content_integrity", "instruction_revision_identity_required",
    "duplicate_instruction_path", "locked_company_instruction_accessor_required", "locked_instruction_company_mismatch",
    "operation_not_claimed_or_already_completed", "reply_operation_cancelled",
}


def _valid_review_text(value, maximum):
    return isinstance(value, str) and bool(value.strip()) and len(value.encode("utf-8")) <= maximum


def _valid_no_effect_receipt(value, mode, source_id, *, allow_preadmission):
    if not value["ok"] and value.get("effect_certainty") in ("unknown", "unconfirmed"):
        return True
    if allow_preadmission and value.get("effect_certainty") == "not-dispatched":
        common = {"ok", "state", "request_key", "effect_certainty"}
        if value["ok"] and value.get("state") in ("answered", "draft_exists") and value.keys() == common:
            return True
        if value.keys() == common | {"cause"}:
            return not value["ok"] and value.get("state") == "refused" and value["cause"] == "colleague_roster_mismatch"
        if value.keys() == common | {"cause", "review"}:
            return (value["ok"] and value.get("state") == "needs_review" and value["cause"] == "reply_to_requires_review"
                    and value["review"] == {"reason": "The customer asks for a reply at another address."})
    fields = {"ok", "state", "mode", "request_key", "operation_id", "generation_operation_id", "source",
              "result", "review", "current_draft", "correspondence", "context_changed", "context_status", "reservation_ids"}
    failure_fields = {"cause", "effect_certainty", "stage", "mailbox_operation_id"}
    source, failure = value.get("source"), value.get("result")
    operation = value.get("operation_id")
    if (not value.keys() <= fields | failure_fields or value.get("mode") != mode or not _canonical_uuid(operation)
            or value.get("generation_operation_id") != operation or not isinstance(source, dict)
            or not source.keys() <= {"id", "thread_id", "from_email", "subject"} or source.get("id") != source_id
            or not _valid_source_alias(source.get("thread_id"))
            or not _valid_reservations(value.get("reservation_ids")) or value.get("current_draft") is not None):
        return False
    state, review = value.get("state"), value.get("review")
    if state == "needs_review":
        return (value["ok"] is True and failure is None and not failure_fields & value.keys()
                and isinstance(review, dict) and review.keys() == {"reason", "missing_facts"}
                and _valid_review_text(review["reason"], 4096)
                and isinstance(review["missing_facts"], list)
                and len(review["missing_facts"]) <= 20
                and all(_valid_review_text(fact, 1024) for fact in review["missing_facts"]))
    if (review is not None or not isinstance(failure, dict) or failure.get("effect_certainty") != "not-dispatched"
            or not isinstance(failure.get("cause"), str) or {key: value[key] for key in failure_fields & value.keys()} != failure):
        return False
    cause = failure["cause"]
    common = {"cause", "effect_certainty"}
    if failure.keys() == common | {"stage"}:
        stage = failure["stage"]
        if not isinstance(stage, str) or stage not in _PRE_DISPATCH_STAGES:
            return False
        if stage == "context" and cause in ("scheduled_answered", "scheduled_draft_exists"):
            return value["ok"] is True and state == cause.removeprefix("scheduled_")
        return (value["ok"] is False and state == "failed_before_dispatch"
                and (cause == _PRE_DISPATCH_STAGES[stage] or cause in _PRE_DISPATCH_CAUSES
                     or cause == MISSING_SOURCE and stage == "context"))
    if failure.keys() == common | {"mailbox_operation_id"} and _canonical_uuid(failure["mailbox_operation_id"]):
        return ((value["ok"] is True and state == "answered" and cause == "scheduled_answered")
                or (value["ok"] is False and state == "failed_before_dispatch" and cause == "colleague_roster_mismatch"))
    return False


def _report(settings, command, value, root=None, *, recovery_outcome=False):
    if not (causal.selected() and value.get("effect_certainty") == "not-dispatched" and not value.get("ok")):
        observability_operations.record(settings, value, command=command, root=root, recovery_outcome=recovery_outcome)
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
    explicit_key = bool(getattr(args, "operation_id", None))
    prior_key = mode == "draft" and (explicit_key or key.startswith("cs:"))
    attempted = False
    recovery = False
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
        try:
            task_assignment.guard(settings, root)
        except Exception:
            if not (source_id and explicit_key):
                if source_id and prior_key:
                    recovery = attempted = True
                    attempted = _capability(settings, "scheduled_missing_source_hold", args.timeout)
                raise
            recovery = True
            attempted = mode == "draft"
        if not source_id:
            raise ValueError("a scheduled reply requires --source-id")
        attempted = attempted or prior_key
        caps = _require(settings, "mailbox_reply", args.timeout)
        negotiated = mode == "draft" and _supports(caps, "scheduled_missing_source_hold")
        attempted = mode == "draft" and (recovery or negotiated and prior_key)
        if str(UUID(source_id)) != source_id:
            raise ValueError("exact source email ID required")
        params = {"thread_key": root, "source_email_id": source_id, "request_key": key, "mode": mode}
        if recovery:
            params["recover_only"] = True
        if args.message:
            params["request_text"] = args.message
        params.update(operator_origin="scheduled_operator", operator_origin_version=1)
        if negotiated:
            params["missing_source_hold_version"] = 1
        source = None
        if not recovery:
            from .operator_dossier import require_local_effect_allowed
            source = require_local_effect_allowed(settings, root, source_id, timeout=args.timeout)
            roster = getattr(settings, 'colleague_address_set', set())
            if roster:
                if not _supports(caps, "scheduled_colleague_answers"):
                    raise ValueError("engine capability scheduled_colleague_answers version 1 required with colleague addresses")
                canonical = json.dumps(sorted(roster), separators=(",", ":"), ensure_ascii=True)
                params["colleague_roster_sha256"] = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
        print(f"Reply request key {key}", file=sys.stderr)
        attempted = mode == "draft" or not recovery
        result = rpc.call_sync(settings, "drafts.compose_reply", params, timeout=args.timeout)
        if not isinstance(result, dict) or type(result.get("ok")) is not bool or result.get("request_key") != key:
            raise ValueError("reply operation returned an invalid receipt")
        hold = missing_source_claim(result, negotiated=negotiated)
        if hold:
            if not (params.get("missing_source_hold_version") == 1 and valid_missing_source_hold(
                    result, mode=mode, root=root, source_id=source_id, request_key=key, source=source, recovery=recovery)):
                raise ValueError("reply operation returned an invalid missing-source receipt")
        elif (mode == "draft" and (recovery or negotiated or prior_key
                                   or {"generation_operation_id", "reservation_ids", "result"} & result.keys())
              and (not result["ok"] or result.get("state") in ("answered", "draft_exists", "needs_review")
                   or result.get("effect_certainty") == "not-dispatched")
              and not _valid_no_effect_receipt(result, mode, source_id, allow_preadmission=not recovery)):
            raise ValueError("reply operation returned an unproven recovery receipt")
        elif result["ok"]:
            if result.get("state") in ("draft_exists", "answered", "needs_review"):
                pass
            elif mode == "send":
                if result.get("state") != "sent" or result.get("effect_certainty") != "verified" or not result.get("message_id"):
                    raise ValueError("direct send lacks a confirmed Sent receipt")
            elif result.get("state") != "completed" or not result.get("draft_id") or result.get("current_draft", {}).get("exists") is not True:
                raise ValueError("prepared mailbox draft is no longer available")
        if not hold:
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
                or state == "needs_review" and result.get("operation_id") and result.get("review") or state == MISSING_SOURCE):
            from .operator_workset import complete_root
            complete_root(settings, root, {"completed": "draft_prepared", MISSING_SOURCE: "needs_review"}.get(state, state))
    if result.get("ok") and result.get("state") == "completed":
        _prepared(settings, root, generated=True)
    recovery_outcome = recovery and mode == "draft" and (
        result.get("state") == MISSING_SOURCE and result.get("ok") is True
        or not result.get("ok") and result.get("effect_certainty") in ("unknown", "unconfirmed"))
    return _report(settings, command, result, root, recovery_outcome=recovery_outcome)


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
