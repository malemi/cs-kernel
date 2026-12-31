"""Bounded causal decisions at existing supervisor predicates."""
from __future__ import annotations

import contextlib
import contextvars
import functools
import hashlib
import math
import re
import uuid

from .reply_refusals import CAUSES as REPLY_CAUSES

ASSIGNMENT_AUTHORITY_REASONS = frozenset({
    "AMBIGUOUS_RFC_ANCESTOR_IDENTITY", "AMBIGUOUS_SCOPED_RFC_IDENTITY", "AMBIGUOUS_SENT_RFC_IDENTITY",
    "CONFLICTING_ASSIGNMENTS_IN_RFC_COMPONENT", "CONFLICTING_PROVIDER_COMPONENT_IDENTITY",
    "CONFLICTING_RFC_COMPONENT_IDENTITY", "CONFLICTING_RFC_SOURCE_IDENTITY", "CONFLICTING_RFC_REPLY_TARGET",
    "RFC_ANCESTOR_BELONGS_TO_ANOTHER_MAILBOX", "RFC_PROOF_BELONGS_TO_ANOTHER_ROOT",
    "CYCLIC_RFC_ANCESTRY", "CONFLICTING_RFC_ANCESTRY", "AUTHORITY_UNAVAILABLE",
})

PAIRS = {
    "exact_draft_operation": {'sent_confirmed', 'mailbox_draft_available', 'mailbox_draft_trashed', 'unsupported_operation', 'explicit_operator_request', 'assignment_hold', 'automatic_manual_hold', 'changed_snapshot', 'review_verified', 'operation_not_dispatched', 'mirror_retired', 'sent_verified_cleanup_pending', 'thread_conflict', 'local_send_hold', 'operation_held', 'colleague_roster_mismatch', 'mailbox_source_missing', 'saved_unpublished', 'uncertain_provider_outcome'},
    "assignment_peer_projection": {"remote_invalid_params", "remote_error", "REPLY_SOURCE_UNAVAILABLE", "SOURCE_UNAVAILABLE", "SOURCE_OWNER_REQUIRED", "PRIMARY_MAILBOX_REQUIRED", "PROJECTION_SOURCE_UNAVAILABLE", "PROJECTION_CLEANUP_FAILED", "projection_invalid", "transport_unavailable", "alias_authority_conflict", "alias_scope_unavailable", "unknown"} | ASSIGNMENT_AUTHORITY_REASONS,
    "assignment_peer_reply": {"SENT_REPLY_NOT_SYNCED", "SENT_ARCHIVE_PRESENT_UNSCOPED",
        "SENT_ARCHIVE_MULTIPLE_UNSCOPED", "SENT_ARCHIVE_UNKNOWN", "SENT_SCOPED_MULTIPLE",
        "SENT_REPAIR_UNAVAILABLE", "MEMBER_ACTIVITY_UNAVAILABLE", "REPLY_EVIDENCE_UNAVAILABLE",
        "MALFORMED_SOURCE_UNAVAILABLE", "PROVIDER_CLEANUP_FAILED", "unknown"} | ASSIGNMENT_AUTHORITY_REASONS,
    "assignment_time_budget": {"shared_deadline_exhausted", "request_timeout", "batch_deadline", "timeout_origin_unknown", "deadline_capacity_deferred", "capacity_deferred", "read_failed", "complete", "no_work"},
    "fixture_registry": {"registry_absent", "registry_invalid", "registry_expired", "registry_valid"},
    "fixture_binding": {"source_absent", "source_duplicate", "binding_sender", "binding_message", "binding_subject", "binding_thread", "binding_folder", "binding_uid", "binding_uidvalidity"},
    "fixture_provider": {"provider_started", "provider_passed", "provider_rejected", "provider_exception"},
    "fixture_admission": {"candidates_selected", "confirmation_complete"},
    'assignment_read': {'remote_invalid_params', 'remote_error', 'SOURCE_UNAVAILABLE', 'request_timeout', 'batch_deadline', 'shared_deadline', 'worker_timeout', 'connection_failure', 'transport_unavailable', 'connection_setup_timeout', 'account_timeout_deferred', 'capacity_timeout_deferred', 'read_deferred_after_failure', 'parallel_capability_unavailable', 'parallel_token_unavailable'} | ASSIGNMENT_AUTHORITY_REASONS,
    'discovery_context_capacity': {'context_slots_exhausted'},
    'discovery_publication': {'publication_prepared', 'material_unknown_field', 'material_type_invalid', 'material_complexity'},
    # No longer emitted. A retained event uses them, and an unknown name would
    # make the reader report that event as a damaged log.
    'draft_source_body': {'provider_authored_unquoted_tail', 'engine_authored_unquoted_tail', 'source_authored_ambiguous', 'source_body_different'},
    'draft_source_identity': {'source_identity_uncorroborated'},
    'draft_preparation': {'review_prepared'},
    'person_reply': {*REPLY_CAUSES, 'unknown'},
    'supervisor_completion': {'run_verified', 'run_completed_with_read_gap'},
    'required_phase_presence': {'required_phase_absent'},
    'discovery_tool_cardinality': {'discovery_cardinality_invalid'},
    'read_tool_identity': {'read_tool_id_invalid', 'read_tool_id_duplicate'},
    'read_result_uniqueness': {'read_result_duplicate'},
    'read_error_proof_cardinality': {'read_error_unproved'},
    'read_result_completeness': {'read_result_missing'},
    'process_exit': {'process_nonzero'}, 'native_capture_json': {'native_capture_malformed'},
    'native_capture_capacity': {'native_capture_overflow'}, 'process_wait': {'process_wait_timeout'},
    'native_terminal_presence': {'terminal_unavailable'}, 'native_terminal_error': {'terminal_error'},
    'native_terminal_reason': {'terminal_rejected', 'terminal_observed'},
    'native_task_completion': {'native_task_killed', 'native_task_stopped'},
    'discovery_artifact_presence': {'artifact_missing'}, 'discovery_artifact_access': {'artifact_unreadable'},
    'discovery_artifact_encoding': {'artifact_invalid'}, 'discovery_identity': {'identity_mismatch'},
    'discovery_payload_digest': {'digest_mismatch'}, 'discovery_payload_shape': {'shape_invalid'},
    'discovery_exit': {'exit_mismatch'}, 'workset_identity': {'workset_invalid'},
    'workset_reservation': {'reservation_mismatch'},
    'ordinary_health_result': {'mailbox_read_incomplete', 'assignment_read_incomplete', 'local_state_unreadable',
        'assignments_unreadable', 'execution_operation_failed', 'discovery_inspection_incomplete', 'discovery_transport_invalid',
        'execution_read_failed', 'legitimate_hold', 'complete_empty'},
    'notice_persistence': {'record_write_failed'}, 'mode_authority': {'mode_mismatch'},
    'native_build': {'reviewed_build_unavailable'},
    'mail_intake': {'intake_failed'}, 'pause_state': {'paused'},
    'fallback_configuration': {'fallback_unconfigured', 'quota_wait'}, 'fallback_credential': {'credential_unavailable'},
    'fallback_model_report': {'model_unreported'}, 'supervisor_exception': {'supervisor_exception'},
    'causal_evidence': {'unknown'},
}
# What a completed run may still have been unable to read: the owner of single
# conversations. A run that could not read the mailbox, or no owner at all,
# answered nobody and is not a completed run.
INCOMPLETE_READS = frozenset({'assignment_read_incomplete'})
PHASES = {'identity', 'configuration', 'tasks', 'discovery', 'review', 'campaigns', 'founder_tasks', 'founder_ask'}
COMMANDS = {'whoami', 'config', 'tasks', 'unanswered', 'review', 'campaign', 'ask', 'dossier', 'contacted', 'history', 'assignment', 'draft-reply', 'draft-send', 'reply-send', 'draft-delete', 'draft-retire', 'chat'}
METHODS = {'tasks.assignment.budget', 'fixture.admission', 'fixture.connect', 'fixture.login', 'fixture.select', 'fixture.uidvalidity', 'fixture.fetch', 'fixture.mime', 'fixture.logout', 'tasks.assignment.project', 'operator.discovery.context', 'operator.discovery.publication', 'operator.discovery.prepare', 'operator.discovery.parse', 'operator.discovery.view', 'operator.discovery.material', 'operator.discovery.capture', 'operator.discovery.verify', 'draft.prepare', 'sync.run', 'operator.notice', 'operator.health.assess', 'operator.health.inspection', 'operator.health.native_read', 'operator.native.terminal', 'operator.tick'}
NATIVE_TERMINALS = {'completed', 'budget_exhausted', 'max_turns', 'api_error', 'error', 'unknown'}
FACTS = {'engine_saved', 'review_visible', 'sent_verified', 'cleanup_verified', 'operator_requested', 'native_total_cost_usd', 'native_terminal_reason', 'scoped_sent_match_unique', 'expected_roots', 'effective_entry_ms', 'scheduler_dispatched', 'returned_values', 'read_timeouts', 'scheduler_deferred', 'serial_read_ms', 'global_concurrency', 'account_concurrency', 'inbound_count', 'enrollment_count', 'match_count', 'candidate_count', 'confirmed_count', 'expired_count', 'attempted', 'shared_deadline_selected', 'batch_deadline_selected', 'request_timeout_selected', 'elapsed_ms', 'bound_ms', 'remaining_ms', 'remaining_available', 'available', 'review_material', 'gmail_draft_material', 'engine_body_chars', 'provider_body_chars', 'engine_authored_chars', 'provider_authored_chars', 'engine_parse_ambiguous', 'provider_parse_ambiguous', 'body_comparison_performed', 'generation_started', 'required', 'present', 'expected', 'observed', 'uses', 'results', 'reads', 'completed', 'matching_proofs', 'process_exit', 'malformed', 'overflow', 'timed_out', 'native_is_error', 'delivery_ok', 'no_work_proven'}
# The engine's internal name for a refusal, or the class of an exception it did
# not expect. Never free text, which can quote a mail.
DETAIL = re.compile('[a-z][a-z0-9_]{0,79}|[A-Z][A-Za-z0-9]{0,69}(?:Error|Exception)')
REFS = ('run_id', 'attempt_id', 'child_event_id', 'cause_event_id', 'tool_id_hash', 'session_id_hash')
_STATE = contextvars.ContextVar('causal_decision', default=None)


def _validate(value):
    if not isinstance(value, dict) or set(value) - {'timing', 'detail'} != {'version', 'layer', 'check', 'cause', 'outcome', 'phase', 'command', 'method', 'facts', 'refs', 'missing_refs', 'evidence_complete'}:
        raise ValueError('Invalid causal shape')
    if type(value['version']) is not int or value['version'] != 1:
        raise ValueError('Invalid causal version')
    if value['layer'] not in {'exact_draft', 'source', 'process', 'native', 'ordinary_health', 'intake', 'configuration', 'notice', 'supervisor', 'wrapper'} or value['outcome'] not in {'accepted', 'failed', 'held', 'unknown'}:
        raise ValueError('Invalid causal outcome')
    if value['check'] not in PAIRS or value['cause'] not in PAIRS[value['check']]:
        raise ValueError('Invalid causal pair')
    for key, allowed in (('phase', PHASES), ('command', COMMANDS), ('method', METHODS)):
        if value[key] is not None and value[key] not in allowed:
            raise ValueError('Invalid causal source')
    facts = value['facts']
    if not isinstance(facts, dict) or len(facts) > 16 or set(facts) - FACTS:
        raise ValueError('Invalid causal facts')
    for key, item in facts.items():
        if key == 'native_total_cost_usd':
            if type(item) not in (int, float) or not 0 <= item < 2**53 or not math.isfinite(item):
                raise ValueError('Invalid native cost')
        elif key == 'native_terminal_reason':
            if not isinstance(item, str) or item not in NATIVE_TERMINALS:
                raise ValueError('Invalid native terminal')
        elif type(item) not in (bool, int) or (type(item) is int and (not -(2**53) < item < 2**53 or (key != 'process_exit' and item < 0))):
            raise ValueError('Invalid causal fact')
    if 'detail' in value and (not isinstance(value['detail'], str) or not DETAIL.fullmatch(value['detail'])):
        raise ValueError('Invalid causal detail')
    if 'timing' in value:
        timing = value['timing']
        allowed = {'worker_pid', 'worker_start_ticks', 'worker_start_available', 'worker_exit', 'signal_attempted', 'signal_sent',
            'reap_confirmed', 'exit_status_available', 'cleanup_allowance_us', 'cleanup_elapsed_us',
            'entry_allowance_us', 'launch_elapsed_us', 'work_elapsed_us', 'return_elapsed_us',
            'projection_elapsed_us', 'projection_work_us', 'diagnostic_elapsed_us', 'final_write_excluded',
            'finalization_reserve_us', 'work_allowance_us'}
        if not isinstance(timing, dict) or set(timing) - allowed:
            raise ValueError('Invalid completion timing')
        boolean = {'worker_start_available', 'signal_attempted', 'signal_sent', 'reap_confirmed', 'exit_status_available', 'final_write_excluded'}
        for key, item in timing.items():
            if key in boolean:
                valid = type(item) is bool
            else:
                valid = type(item) is int and (-(2**31) <= item <= 10**12 if key == 'worker_exit' else 0 <= item <= 10**12)
            if not valid:
                raise ValueError('Invalid completion timing value')
    refs = value['refs']
    if not isinstance(refs, dict) or set(refs) != set(REFS):
        raise ValueError('Invalid causal references')
    for key, item in refs.items():
        if item is not None and (not isinstance(item, str) or not re.fullmatch('[a-f0-9]{64}' if key.endswith('_hash') else '[a-f0-9]{32}', item)):
            raise ValueError('Invalid causal reference')
    missing = value['missing_refs']
    if not isinstance(missing, list) or len(missing) != len(set(missing)) or set(missing) != {key for key in REFS if refs[key] is None}:
        raise ValueError('Invalid missing causal references')
    if type(value['evidence_complete']) is not bool or (not value['evidence_complete'] and value['cause'] != 'unknown') or (value['cause'] == 'unknown' and (value['outcome'] != 'unknown' or value['evidence_complete'])):
        raise ValueError('Invalid causal completeness')
    return value


def validate(value):
    try:
        return _validate(value)
    except (TypeError, KeyError) as exc:
        raise ValueError('Invalid causal value') from exc


@contextlib.contextmanager
def scope():
    state = {'causal': None, 'child_event_id': None}
    token = _STATE.set(state)
    try:
        yield state
    finally:
        _STATE.reset(token)


def decision(check, cause, *, layer='ordinary_health', phase=None, command=None, method=None, outcome='failed', tool=None, session=None, replace=False, timing=None, detail=None, **facts):
    try:
        from .observability import current_context, diagnostic_id
        state = _STATE.get()
        ctx = {**(state.get('selected_context', {}) if state else {}), **current_context()}
        if state and state.get('selected_context', {}).get('attempt_id'):
            ctx['attempt_id'] = state['selected_context']['attempt_id']
        refs = {key: None for key in REFS}
        if state is not None and state.get('causal'):
            refs.update(state['causal']['refs'])
        refs.update(run_id=ctx.get('run_id') or refs['run_id'], attempt_id=ctx.get('attempt_id') or refs['attempt_id'], child_event_id=(state.get('child_event_id') if state else None) or refs['child_event_id'])
        for key, item in (('tool_id_hash', tool), ('session_id_hash', session)):
            if isinstance(item, str) and item:
                refs[key] = hashlib.sha256(item.encode()).hexdigest()
        if state is not None:
            facts = {**state.get('native_facts', {}), **facts}
        if state is not None and state.get('process_exit') is not None:
            facts.setdefault('process_exit', state['process_exit'])
        value = validate(dict(version=1, layer=layer, check=check, cause=cause, outcome=outcome, phase=phase, command=command, method=method, facts=facts, **({'timing': timing} if timing is not None else {}), **({'detail': detail} if detail is not None else {}), refs=refs, missing_refs=[key for key in REFS if refs[key] is None], evidence_complete=cause != 'unknown'))
        if state is not None and (replace or state['causal'] is None or (state['causal']['outcome'] in {'accepted', 'held'} and outcome == 'failed')):
            state['causal'] = value
        return value
    except Exception:
        return None


def selected():
    state = _STATE.get()
    return state.get('causal') if state else None


def select(attempt):
    state = _STATE.get()
    if state is not None:
        state['causal'] = state.get('fatal_notice') or getattr(attempt, 'causal', None)
        state['selected_context'] = getattr(attempt, 'diagnostic_context', {})
        state['child_event_id'] = getattr(attempt, 'child_event_id', None)
        if state.get('fatal_notice'):
            selected = state['fatal_notice']
            refs = {**selected['refs'], **{key: value for key, value in state['selected_context'].items() if key in {'run_id', 'attempt_id'}}, 'child_event_id': state['child_event_id']}
            state['causal'] = validate({**selected, 'refs': refs, 'missing_refs': [key for key in REFS if refs[key] is None]})


def retain_notice():
    state = _STATE.get()
    if state is not None and state.get('causal') and state['causal']['check'] == 'notice_persistence':
        state['fatal_notice'] = state['causal']


def child(event, **facts):
    state = _STATE.get()
    if state is not None:
        state['native_facts'] = {key: value for key, value in facts.items()
                                 if key in {'native_total_cost_usd', 'native_terminal_reason', 'native_is_error'}}
    if state is not None and event:
        state['child_event_id'] = event['event_id']
        state['process_exit'] = event.get('exit_code')


def cause(event):
    try:
        from .observability import diagnostic_id
        state = _STATE.get()
        reference = diagnostic_id(event.get('event_id')) if isinstance(event, dict) else None
        if state is None or state.get('causal') is None or reference is None:
            return
        selected = state['causal']
        refs = {**selected['refs'], 'cause_event_id': reference}
        state['causal'] = validate({**selected, 'refs': refs, 'missing_refs': [key for key in REFS if refs[key] is None]})
    except Exception:
        return


def attempt_scope(function):
    @functools.wraps(function)
    def wrapped(*args, **kwargs):
        from .observability import context, current_context
        with scope() as state, context({**current_context(), 'attempt_id': uuid.uuid4().hex}):
            result = function(*args, **kwargs)
            result.causal = state['causal']
            result.child_event_id = state['child_event_id']
            result.diagnostic_context = current_context()
            return result
    return wrapped
