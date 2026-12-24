"""What a person reads about a reply: the outcome, its cause and the next step.

The engine decides and returns one cause of the closed list below; the kernel
only words it. A sentence names the cause, and the next step is a command that
works, built from the command the person typed. A cause that is not in the list
is printed as the engine sent it: it is a defect to repair, never one to hide.
"""
from __future__ import annotations

import dataclasses
import shlex
from typing import Sequence

# Cause -> what happened, completing "No draft was created: …".
CAUSES = {
    "source_unknown": "the mail to answer was not found in this thread",
    "source_changed": "the mail you are answering changed while the reply was being prepared",
    "source_own_address": "the mail you chose was sent from one of your own addresses",
    "source_sender_unusable": "the mail you chose does not have exactly one sender to answer",
    "no_answerable_mail": "this thread holds no mail from outside that can be answered",
    "certified_receipt": "the mail you chose is a certified-mail receipt, written by the provider and not by a customer",
    "certified_original_unavailable":
        "the mail you chose is a certified-mail envelope and the customer's original mail cannot be read from it",
    "draft_exists": "a draft that answers this mail already exists",
    "named_draft_gone": "the draft you named is no longer in Drafts",
    "named_draft_answers_another_mail": "the draft you named answers another mail",
    "named_draft_has_attachments": "the draft you named has attachments, and replacing it would lose them",
    "drafts_unreadable": "the Drafts folder could not be read, so a draft already there could have been missed",
    "text_empty": "the text of the reply is empty",
    "text_too_large": "the text of the reply is longer than 64 KiB",
    "request_too_large": "the instruction is longer than 16 KiB",
    "cc_invalid": "an address given with --cc is not valid",
    "instructions_missing": "the company's identity and procedures are not published, and a generated reply needs them",
    "instructions_changed": "the company's published instructions changed while the reply was being written",
    "budget_reached": "the engine's spending limit is reached, or the model provider refused the request",
    "provider_error": "the model provider returned an error",
    "generation_cut_off": "the generated text was cut off before its end",
    "generation_unusable": "the model did not return a text that can be used",
    "draft_not_saved": "the mailbox did not save the draft",
    "effect_unconfirmed": "the mailbox did not confirm the result",
    "request_key_conflict": "this operation ID already belongs to a different request",
    "profile_mismatch": "the engine serves a different mailbox or profile than this workspace",
    "engine_unreachable": "the engine could not be reached",
    "engine_too_old": "the engine does not have this version of the reply command yet",
}

WARNINGS = {
    "already_answered": "somebody on your side wrote in this thread after the mail you are answering",
    "cc_unreadable": "the people the customer copied could not be read, so nobody is copied",
    "cc_read_leniently": "the customer's Cc is malformed; check the people copied",
    "certified_source": "the customer wrote by certified mail, and some certified mailboxes reject ordinary mail",
    "draft_unreadable": "a draft in the folder could not be read, and it does not name the mail it answers",
    "do_not_contact_unreadable": "the do-not-contact list could not be read, so nobody was checked against it",
}

# The internal names of an earlier operation that must end first -> what is not finished.
# This request wrote nothing, and `operation_id` names that operation.
WAITS = {
    "source_create_unconfirmed": "another draft for this mail is still being written",
    "source_update_unconfirmed": "the draft that answers this mail is still being changed",
    "source_operation_unconfirmed": "an earlier operation on this mail is not finished",
    "source_send_unconfirmed": "an answer to this mail was sent, or is being sent, and is not confirmed in Sent yet",
    "legacy_send_unconfirmed": "an answer to this mail was sent, or is being sent, and is not confirmed in Sent yet",
    "draft_update_operation_unconfirmed": "the draft you named is still being changed by an earlier request",
    "draft_send_operation_unconfirmed": "the draft you named was already sent, or is being sent",
}

TEXT_FILE = "TEXT_FILE"
ADDRESS = "ADDRESS"


@dataclasses.dataclass(frozen=True)
class Request:
    """The command a person typed, so the next one can be printed exactly."""

    program: str  # Shell text, as `invocation.program` gives it.
    root: str
    key: str
    instruction: str | None = None
    body_file: str | None = None
    source_id: str | None = None
    cc: Sequence[str] | None = None
    replace: str | None = None
    check: bool = False

    def command(self, *, operation_id: str | None = None, **changes) -> str:
        value = dataclasses.replace(self, **changes)
        parts = ["draft-reply"]
        if value.instruction and value.body_file is None:
            parts.append(value.instruction)
        parts += ["--thread-id", value.root]
        if value.source_id:
            parts += ["--source-id", value.source_id]
        if value.body_file is not None:
            parts += ["--body-file", value.body_file]
        if value.cc is not None:
            for address in value.cc or [""]:
                parts += ["--cc", address]
        if value.replace:
            parts += ["--replace", value.replace]
        if value.check:
            parts.append("--check")
        if operation_id:
            parts += ["--operation-id", operation_id]
        return f"{value.program} {shlex.join(parts)}"


def clean(value) -> str:
    """One printable line: a customer's header can carry breaks and controls."""
    text = "".join(c if c.isprintable() else " " for c in str(value if value is not None else ""))
    return " ".join(text.split())


def _people(values) -> str:
    return ", ".join(clean(value) for value in values or []) or "nobody"


def _named(draft: dict) -> str:
    facts = [clean(draft.get("id"))]
    if draft.get("to"):
        facts.append("to " + _people(draft["to"]))
    if draft.get("subject"):
        facts.append('subject "' + clean(draft["subject"]) + '"')
    if draft.get("updated_at"):
        facts.append("last changed " + clean(draft["updated_at"]))
    return ", ".join(facts)


def _with_text(result: dict, request: Request, **changes) -> str:
    """Repeat the request; text that no draft holds is reused, never regenerated."""
    if result.get("unsaved_body") and request.body_file in (None, "-"):
        return (f"save the text below as {TEXT_FILE} and run: "
                + request.command(**{**changes, "body_file": TEXT_FILE, "check": False}))
    return "run: " + request.command(**changes)


def _own_text(request: Request) -> str:
    return f"write the text yourself in a file and run: {request.command(body_file=TEXT_FILE)}"


def _choose(result: dict, request: Request) -> str:
    if result.get("answerable"):
        return ("choose one of the mails listed below and run: "
                + request.command(source_id="ID"))
    return "this thread lists no other mail that can be answered; write a new mail to the person instead"


def _current_draft(result: dict, request: Request) -> str:
    current = result.get("existing_draft") or {}
    if current.get("id"):
        return ("the draft that answers this mail now is " + _named(current) + "; to replace it, "
                + _with_text(result, request, replace=current["id"], check=False))
    return "no draft answers this mail now; to create one, " + _with_text(result, request, replace=None)


def _original(result: dict, request: Request) -> str:
    original = result.get("refers_to") or {}
    if original.get("id") and original.get("answerable"):
        return "answer the mail it refers to: " + request.command(source_id=original["id"])
    if result.get("answerable"):
        return _choose(result, request)
    return "write a new mail directly to the customer's address"


def _waiting(result: dict) -> str | None:
    return result.get("detail") if result.get("cause") == "effect_unconfirmed" and result.get("detail") in WAITS else None


def _after_waiting(result: dict, request: Request) -> str:
    """The engine settles a write from Drafts after five minutes, and a send from Sent only."""
    if _waiting(result) == "draft_send_operation_unconfirmed":
        named = shlex.quote(request.replace or "HANDLE")
        return (f"look in Sent. If the reply is not there after a few minutes, send that draft from Gmail. If it is there "
                f"and you want to write another one, move that draft to Trash ({request.program} draft-delete {named} "
                "--commit) and " + _with_text(result, request, replace=None))
    if _waiting(result) in ("source_send_unconfirmed", "legacy_send_unconfirmed"):
        # Repeating the command ends the wait only once Sent shows the reply.
        return ("look in Sent. If the reply is not there after a few minutes, answer in Gmail. If it is there and you "
                "want to write another one, " + _with_text(result, request))
    return "wait five minutes, look in Drafts, then " + _with_text(result, request)


def _bad_copy(result: dict, request: Request) -> int | None:
    """The position in --cc of the address the engine cannot use, from its `..._cc_N`."""
    number = str(result.get("detail") or "").rpartition("invalid_recipients_cc_")[2]
    return int(number) - 1 if number.isdecimal() and 0 < int(number) <= len(request.cc or ()) else None


def next_step(result: dict, request: Request) -> str:
    """The step that works for this outcome, with the exact command when there is one."""
    cause = result.get("cause")
    if cause in ("source_unknown", "source_own_address", "source_sender_unusable"):
        return _choose(result, request)
    if cause in ("source_changed", "drafts_unreadable", "draft_not_saved"):
        return "try again; " + _with_text(result, request)
    if cause == "no_answerable_mail":
        return (f"take the thread ID from {request.program} thread {ADDRESS} (the person's address), "
                "or write a new mail to the person")
    if cause in ("certified_receipt", "certified_original_unavailable"):
        return _original(result, request)
    if cause == "draft_exists":
        current = result.get("existing_draft") or {}
        if not current.get("id"):
            return "open Drafts in Gmail to find the draft of this mail, then edit or delete it there"
        return ("edit that draft in Gmail, or replace all its text: "
                + _with_text(result, request, replace=current["id"], check=False))
    if cause in ("named_draft_gone", "named_draft_answers_another_mail"):
        return _current_draft(result, request)
    if cause == "named_draft_has_attachments":
        return (f"edit it in Gmail, or move it to Trash with its attachments ({request.program} draft-delete "
                f"{shlex.quote(request.replace or 'HANDLE')} --commit) and " + _with_text(result, request, replace=None))
    if cause == "text_empty":
        return "put the text of the reply in the file and run: " + request.command()
    if cause == "text_too_large":
        return "shorten the text to 64 KiB or less and run: " + request.command()
    if cause == "request_too_large":
        return "shorten the instruction, or " + _own_text(request)
    if cause == "cc_invalid":
        bad = _bad_copy(result, request)
        people = [ADDRESS if place == bad else value for place, value in enumerate(request.cc or ())]
        return (f"write a complete address in place of {ADDRESS}, or --cc '' to copy nobody, and run: "
                + request.command(cc=people if bad is not None else [ADDRESS]))
    if cause == "instructions_missing":
        return f"publish them ({request.program} instructions shows how), or " + _own_text(request)
    if cause in ("instructions_changed", "provider_error", "generation_unusable"):
        return f"try again (run: {request.command()}), or " + _own_text(request)
    if cause in ("budget_reached", "generation_cut_off"):
        return _own_text(request)
    if _waiting(result):
        return _after_waiting(result, request)
    if cause == "effect_unconfirmed":
        same = " and the same text" if request.body_file == "-" else ""
        return (f"look in Drafts, then repeat the same request with its own key{same}, which never creates a second "
                "draft: " + request.command(operation_id=request.key))
    if cause == "request_key_conflict":
        return "run the command without --operation-id: " + request.command()
    if cause == "profile_mismatch":
        return f"check the account: {request.program} whoami"
    if cause == "engine_unreachable":
        return f"check that the engine is running and that you are signed in ({request.program} whoami), then run: " \
            + request.command()
    if cause == "engine_too_old":
        return "upgrade the engine of this mailbox, then run: " + request.command()
    return "report this cause: the reply command does not know it. A reply can still be written in Gmail"


def message(result: dict, request: Request) -> str:
    """One sentence with the outcome."""
    handle = clean(result.get("draft_id"))
    if result.get("ok"):
        if result.get("state") == "checked":
            return "Check passed: this mail can be answered. No draft was created"
        if result.get("replaced"):
            return f"Draft replaced in Gmail Drafts: {handle}"
        return f"Draft ready in Gmail Drafts: {handle}"
    cause = result.get("cause")
    sentence = CAUSES.get(cause)
    if sentence is None:
        detail = clean(result.get("detail"))
        sentence = clean(cause) or "the engine gave no cause"
        if detail and detail != sentence:
            sentence += f" ({detail})"
    elif cause == "named_draft_gone" and result.get("detail") == "stored_draft_gone":
        sentence = "the draft this request created is no longer in Drafts; it was sent, moved or deleted"
    elif cause == "request_key_conflict" and result.get("detail") == "stable_request_key_required":
        sentence = "the operation ID is not one this command can use: it needs 16 to 128 letters, digits or _ . : -"
    elif _waiting(result):
        operation = clean(result.get("operation_id"))
        sentence = WAITS[_waiting(result)] + (f" (operation {operation})" if operation else "")
    elif cause == "cc_invalid" and _bad_copy(result, request) is not None:
        sentence += f': "{clean(request.cc[_bad_copy(result, request)])}"'
    elif cause == "draft_exists" and (result.get("existing_draft") or {}).get("id"):
        sentence += ": " + _named(result["existing_draft"])
    elif cause == "engine_unreachable" and result.get("detail"):
        sentence += f" ({clean(result['detail'])})"
    if result.get("state") == "uncertain" and not _waiting(result):
        return "It is not certain whether a draft was created: " + sentence
    return "No draft was created: " + sentence


def _warning(item) -> str:
    code, value = clean(item.get("code")), clean(item.get("value"))
    if code == "do_not_contact":
        return f"{clean(item.get('address'))} is on the do-not-contact list ({value})"
    sentence = WARNINGS.get(code, code)
    return f"{sentence}: {value}" if value else sentence


def _facts(result: dict) -> list[str]:
    lines = []
    if result.get("to"):
        lines.append(f"To: {_people(result['to'])}  Cc: {_people(result.get('cc'))}"
                     + (f"  Bcc: {_people(result['bcc'])}" if result.get("bcc") else ""))
    for item in result.get("newer_messages") or []:
        who = clean(item.get("from_email")) + (" (your side)" if item.get("own") else "")
        lines.append(f"After the mail you are answering: {who} wrote on {clean(item.get('date'))}")
    omitted = result.get("omitted") or {}
    left = [f"{omitted[key]} {name} message{'' if omitted[key] == 1 else 's'}"
            for key, name in (("older", "older"), ("certified", "certified-mail")) if omitted.get(key)]
    if left:
        lines.append("Left out of the context: " + ", ".join(left))
    if omitted.get("source_text_cut"):
        lines.append("Left out of the context: the end of the mail you are answering, which is too long")
    lines += ["Warning: " + _warning(item) for item in result.get("warnings") or [] if isinstance(item, dict)]
    review = result.get("review") or {}
    label = "Check before sending: " if result.get("ok") else "Missing for the reply: "
    lines += [label + clean(item)
              for item in (review.get("reason"), *(review.get("missing_facts") or [])) if clean(item)]
    return lines


def spoken(result: dict) -> list[str]:
    """The result in words, for a person reading the terminal."""
    if result.get("ok"):
        return [result["message"], *_facts(result), "Next: " + result["next_step"]]
    lines = [result["message"], "Next: " + result["next_step"]]
    lines += [f"  {clean(row.get('id'))}  {clean(row.get('from_email'))}  {clean(row.get('date'))}  "
              f"{clean(row.get('subject')) or '(no subject)'}" for row in result.get("answerable") or []]
    lines += _facts(result)
    if result.get("unsaved_body"):
        unknown = result.get("state") == "uncertain" and not _waiting(result)
        lines += ["The text of the reply, " + ("in case no draft holds it:" if unknown else "which no draft holds:"),
                  str(result["unsaved_body"])]
    return lines


def success_step(result: dict, request: Request) -> str:
    if result.get("state") == "checked":
        return "create the draft: " + request.command(check=False)
    return f"read it in Gmail, then send it: {request.program} draft-send {shlex.quote(str(result['draft_id']))}"
