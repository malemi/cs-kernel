"""Finite exact-operation observations carried by the existing diagnostic registry."""

from . import observability_causal as causal

CAUSES = {
    "explicit_operator_request": "explicit_operator_request",
    "sent_mirror_retired": "mirror_retired",
    "sent_mirror_reconciled": "mirror_retired",
    "publication_outcome_unresolved": "uncertain_provider_outcome",
    "append_readback_unresolved": "uncertain_provider_outcome",
    "operation_held": "operation_held",
    "thread_copy_conflict": "thread_conflict",
    "residual_copy_conflict": "thread_conflict",
    "publication-unsupported": "saved_unpublished",
    "generation-returned-error-after-save": "saved_unpublished",
    "stale_snapshot": "changed_snapshot",
    "draft_changed": "changed_snapshot",
    "exact_send_binding_changed": "changed_snapshot",
    "operation_binding_changed": "changed_snapshot",
    "exact_send_unconfirmed": "uncertain_provider_outcome",
    "retirement_unconfirmed": "uncertain_provider_outcome",
    "exact_send_operation_held": "operation_held",
    "thread_operation_held": "operation_held",
    "colleague_roster_mismatch": "colleague_roster_mismatch",
    "mailbox_source_missing": "mailbox_source_missing",
    "exact_send_not_dispatched": "operation_not_dispatched",
    "exact_sent_verified": "sent_verified_cleanup_pending",
    "automatic_manual_hold": "automatic_manual_hold",
    "assignment_hold": "assignment_hold",
    "paused": "local_send_hold",
    "self_recipient": "local_send_hold",
    "suppressed_recipient": "local_send_hold",
    "interactive_exact_send_unsupported": "unsupported_operation",
    "sent_mirror_recovery_unsupported": "unsupported_operation",
}


def summary():
    state = causal._STATE.get()
    return state.get("operation_summary") if state else None


def record(settings, value, *, command, root=None, recovery_outcome=False):
    try:
        if not isinstance(value, dict):
            return
        from .observability_producers import emit

        stages = value.get("achieved_stages") or []
        certainty = value.get("effect_certainty", "unknown")
        cause = CAUSES.get(value.get("cause"), "unknown")
        state = value.get("state")
        if value.get("ok") is True:
            if state == "sent" and value.get("message_id") and certainty == "verified":
                cause, stages = "sent_confirmed", ["sent-confirmed"]
            elif state == "completed" and value.get("draft_id") and (value.get("current_draft") or {}).get("exists"):
                cause, stages, certainty = "mailbox_draft_available", ["mailbox-draft-available"], "verified"
            elif state == "trashed":
                cause, stages = "mailbox_draft_trashed", ["mailbox-draft-trashed"]
            elif state in {"answered", "draft_exists", "needs_review"}:
                cause = "operation_held"
        if certainty in {"unknown", "unconfirmed"} and not value.get("ok"):
            cause, certainty = "uncertain_provider_outcome", "unknown"
        if (cause in {"automatic_manual_hold", "assignment_hold", "local_send_hold", "operation_held", "colleague_roster_mismatch"}
                or cause == "mailbox_source_missing" and state == cause and value.get("ok") is True and certainty == "not-dispatched"):
            status, reason, outcome = "held", "policy-hold", "held"
        elif value.get("ok") is True:
            status, reason, outcome = "verified", "none", "accepted"
            if cause == "sent_verified_cleanup_pending":
                status = "delivered-cleanup-incomplete"
        else:
            status, reason, outcome = "failed", "incomplete-input", "failed"
        if certainty == "unknown" and status != "verified":
            status, reason = "unknown-effect", "unknown"
        certainty = "none" if certainty == "not-dispatched" else certainty
        if certainty not in {"none", "unknown", "accepted", "verified"}:
            certainty = "unknown"
        if cause == "unknown":
            check, outcome = "causal_evidence", "unknown"
        else:
            check = "exact_draft_operation"
        if cause == "explicit_operator_request":
            status = "accepted"
        previous = summary()
        selected = causal.selected()
        prior_operation = previous["metadata"].get("causal") if previous else None
        replaces_assignment = (recovery_outcome and prior_operation is not None
                               and prior_operation["check"] == "exact_draft_operation"
                               and prior_operation["cause"] in ("assignment_hold", "automatic_manual_hold"))
        if previous and selected and selected["outcome"] != "accepted" and not replaces_assignment:
            return
        decision = causal.decision(check, cause, layer="exact_draft", command=command, outcome=outcome, replace=bool(replaces_assignment or selected and selected["outcome"] == "accepted"),
            engine_saved="engine-saved" in stages, review_visible="mailbox-draft-available" in stages,
            sent_verified="sent-confirmed" in stages or "sent" in stages, operator_requested=value.get("audit_reason") == "explicit_operator_request")
        metadata = {"command": command, "draft_id": value.get("draft_id"), "root_id": value.get("root") or root,
                    "operation_id": value.get("request_key") or value.get("operation_id"), "request_revision": value.get("expected_snapshot"),
                    "achieved_stages": stages, "causal": decision}
        stage = "cleanup" if command == "draft-retire" else "authority" if reason == "policy-hold" else "verification"
        event = emit(settings, stage, status, reason=reason, effect_certainty=certainty, **metadata)
        causal.cause(event)
        state = causal._STATE.get()
        if state is not None:
            state["operation_summary"] = {"status": status, "reason": reason, "effect_certainty": certainty, "metadata": metadata}
            if recovery_outcome:
                metadata["causal"] = causal.selected()
                state["reply_summary"] = state["operation_summary"]
    except Exception:
        pass


def person_reply(settings, value, *, root, check, uncertain, error=None):
    """Log the outcome of a reply a person asked for.

    A refusal is one ERROR with its cause, so the problem inbox shows it before
    the operator has to. A check is an observation: it is INFO and neither
    raises nor clears a problem. `reply_summary` gives the enclosing command
    the same facts, which its exit code alone would misreport.
    """
    try:
        from .observability_producers import emit, error_metadata

        command, method = "draft-reply", "draft.prepare"
        if value.get("ok") is True and not check:
            record(settings, value, command=command, root=root)
            return
        known = value.get("cause") in causal.PAIRS["person_reply"]
        cause, detail = value.get("cause") if known else "unknown", value.get("detail")
        metadata = {"command": command, "root_id": root, "method": method}
        if not value.get("ok"):
            metadata["causal"] = causal.decision(
                "person_reply", cause, layer="source", method=method, phase="review", command=command,
                outcome="unknown" if cause == "unknown" else "held" if check else "failed",
                detail=detail if isinstance(detail, str) and causal.DETAIL.fullmatch(detail) else "unnamed")
        if error is not None:
            metadata.update(error_metadata(error))
        if check:
            status, reason, certainty = "not-attempted", "none", "none"
            metadata["level"] = "INFO"
        elif uncertain:
            status, reason, certainty = "unknown-effect", "unknown", "unknown"
            metadata.update(level="ERROR", operation_id=value.get("request_key"))
        else:
            status, reason, certainty = "failed", "incomplete-input", "none"
            metadata["level"] = "ERROR"
        emit(settings, "generation", status, reason=reason, effect_certainty=certainty, **metadata)
        state = causal._STATE.get()
        if state is not None and (check or uncertain):
            state["operation_summary"] = state["reply_summary"] = {
                "status": status, "reason": reason, "effect_certainty": certainty, "metadata": metadata}
    except Exception:
        pass


def assignment_hold(settings, value, root, *, operator=False):
    evidence = value.get("reply_evidence") or []
    positive = (value.get("state") == "needs-assignment" and value.get("reason") == "NEEDS_HUMAN_VERIFICATION"
        and value.get("task") is None and value.get("authority_complete") is not False
        and bool(evidence) and all(isinstance(item, dict) and item.get("complete") is True for item in evidence)
        and any(item.get("judgement") in {"NONAUTOMATIC_MEMBER_REPLY_CANDIDATE", "MEMBER_ACTIVITY_REQUIRES_HUMAN_VERIFICATION"} for item in evidence))
    cause = "automatic_manual_hold" if positive and not operator else "assignment_hold"
    record(settings, {"cause": cause, "ok": False, "effect_certainty": "not-dispatched"}, command="draft-send", root=root)
    return cause
