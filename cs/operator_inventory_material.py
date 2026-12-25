"""Project complete private recurring material without granting action authority."""
import hashlib
import json
import re

NAMES = ('workset-tasks.json', 'workset-review.json')
RAW_DEEP = {'task', 'events', 'current_inbound', 'covered_inbound', 'route_digest', 'current_message_ids', 'covered_message_ids'}
NOTE = 'Complete ordered recurring material. RAW REF is UNINSPECTED, grants no body inspection, attention, assignment authority, dossier completeness or send permission; fresh selected-root reads and engine guards remain mandatory. Visible typed_values definitions contain full original JSON values; VALUE indexes them. OBJECT contains an object_columns index and ordered cells. ABSENT:true means field absence. RAW REF:true marks only enumerated uninspected details; source index, pointer pattern and ordered numeric indices reconstruct its exact original JSON pointer. No definition grants authority.'

# The scheduled run reads these files strictly: a field or a type without a row
# here stops the run. Keys `*` declare a map with free keys and one value shape.

# One conversation's company assignment, as `cs.task_assignment.provenance`
# builds it from the engine projection. `review` shows it in four places; the
# discovery record shows it in one (`cs.operator_inventory_view`).
ASSIGNMENT_ROWS = [
    ('', 'dict', 'actor_uid,authoritative_thread_key,authority_complete,complete,component_scope_present,component_thread_keys,covered_inbound,covered_message_ids,current_inbound,current_message_ids,events,hold_auto_reply,hold_scope,provenance,reason,reply_evidence,route_digest,source_owner_uid,space_id,state,task,thread_key,version'),
    ('/actor_uid', 'str', ''),
    ('/authoritative_thread_key', 'str', ''),
    ('/authority_complete', 'bool', ''),
    ('/complete', 'bool', ''),
    ('/component_scope_present', 'bool', ''),
    ('/component_thread_keys', 'list', ''),
    ('/component_thread_keys/*', 'str', ''),
    ('/covered_inbound', 'list', ''),
    ('/covered_inbound/*', 'str', ''),
    ('/covered_message_ids', 'list', ''),
    ('/covered_message_ids/*', 'str', ''),
    ('/current_inbound', 'list', ''),
    ('/current_inbound/*', 'str', ''),
    ('/current_message_ids', 'list', ''),
    ('/current_message_ids/*', 'str', ''),
    ('/events', 'list', ''),
    ('/events/*', 'dict', 'actor_uid,approval_issuer,approver_os_uid,created_at,intent,operation,operation_id,revision,space_id,task_id'),
    ('/events/*/actor_uid', 'str', ''),
    ('/events/*/approval_issuer', 'str', ''),
    ('/events/*/approver_os_uid', 'int', ''),
    ('/events/*/created_at', 'int', ''),
    ('/events/*/intent', 'dict', 'actor_uid,assignee_uid,component_digest,covered_inbound,created_at,expected_revision,expires_at,handled_ref,operation,operation_id,reason,source_confirmation,source_snapshot,space_id,task_id,thread_key,version'),
    ('/events/*/intent/actor_uid', 'str', ''),
    ('/events/*/intent/assignee_uid', 'NoneType,str', ''),
    ('/events/*/intent/component_digest', 'str', ''),
    ('/events/*/intent/covered_inbound', 'list', ''),
    ('/events/*/intent/covered_inbound/*', 'str', ''),
    ('/events/*/intent/created_at', 'int', ''),
    ('/events/*/intent/expected_revision', 'int', ''),
    ('/events/*/intent/expires_at', 'int', ''),
    ('/events/*/intent/handled_ref', 'NoneType,str', ''),
    ('/events/*/intent/operation', 'str', ''),
    ('/events/*/intent/operation_id', 'str', ''),
    ('/events/*/intent/reason', 'str', ''),
    ('/events/*/intent/source_confirmation', 'NoneType,dict', 'digest,source_id'),
    ('/events/*/intent/source_confirmation/digest', 'str', ''),
    ('/events/*/intent/source_confirmation/source_id', 'str', ''),
    ('/events/*/intent/source_snapshot', 'NoneType,dict', 'digest,observed_at'),
    ('/events/*/intent/source_snapshot/digest', 'str', ''),
    ('/events/*/intent/source_snapshot/observed_at', 'int', ''),
    ('/events/*/intent/space_id', 'str', ''),
    ('/events/*/intent/task_id', 'str', ''),
    ('/events/*/intent/thread_key', 'str', ''),
    ('/events/*/intent/version', 'int', ''),
    ('/events/*/operation', 'str', ''),
    ('/events/*/operation_id', 'str', ''),
    ('/events/*/revision', 'int', ''),
    ('/events/*/space_id', 'str', ''),
    ('/events/*/task_id', 'str', ''),
    ('/hold_auto_reply', 'bool', ''),
    ('/hold_scope', 'str', ''),
    ('/provenance', 'list', ''),
    ('/provenance/*', 'dict', 'assignee_uid,basis,owner,reason'),
    ('/provenance/*/assignee_uid', 'str', ''),
    ('/provenance/*/basis', 'str', ''),
    ('/provenance/*/owner', 'str', ''),
    ('/provenance/*/reason', 'str', ''),
    ('/reason', 'str', ''),
    ('/reply_evidence', 'list', ''),
    ('/reply_evidence/*', 'dict', 'actor_uid,complete,digest,judgement,reason,source,source_id,space_id,thread_key,version'),
    ('/reply_evidence/*/actor_uid', 'str', ''),
    ('/reply_evidence/*/complete', 'bool', ''),
    ('/reply_evidence/*/digest', 'NoneType,str', ''),
    ('/reply_evidence/*/judgement', 'str', ''),
    ('/reply_evidence/*/reason', 'str', ''),
    ('/reply_evidence/*/source', 'NoneType,dict', 'actor_uid,content_digest,in_reply_to,mailbox_id,message_id,observation_only,provider,raw_header_digest,recipients,route_digest,target_header_digest,thread_key'),
    ('/reply_evidence/*/source/actor_uid', 'str', ''),
    ('/reply_evidence/*/source/content_digest', 'str', ''),
    ('/reply_evidence/*/source/in_reply_to', 'str', ''),
    ('/reply_evidence/*/source/mailbox_id', 'str', ''),
    ('/reply_evidence/*/source/message_id', 'str', ''),
    ('/reply_evidence/*/source/observation_only', 'bool', ''),
    ('/reply_evidence/*/source/provider', 'dict', 'folder,uid,uidvalidity'),
    ('/reply_evidence/*/source/provider/folder', 'str', ''),
    ('/reply_evidence/*/source/provider/uid', 'int', ''),
    ('/reply_evidence/*/source/provider/uidvalidity', 'int', ''),
    ('/reply_evidence/*/source/raw_header_digest', 'str', ''),
    ('/reply_evidence/*/source/recipients', 'list', ''),
    ('/reply_evidence/*/source/recipients/*', 'str', ''),
    ('/reply_evidence/*/source/route_digest', 'str', ''),
    ('/reply_evidence/*/source/target_header_digest', 'str', ''),
    ('/reply_evidence/*/source/thread_key', 'str', ''),
    ('/reply_evidence/*/source_id', 'NoneType,str', ''),
    ('/reply_evidence/*/space_id', 'str', ''),
    ('/reply_evidence/*/thread_key', 'str', ''),
    ('/reply_evidence/*/version', 'int', ''),
    ('/route_digest', 'NoneType,str', ''),
    ('/source_owner_uid', 'str', ''),
    ('/space_id', 'str', ''),
    ('/state', 'str', ''),
    ('/task', 'NoneType,dict', 'assignee_uid,close_reason,closed_at,covered_inbound,creator_uid,handled_ref,id,revision,source_confirmation,space_id,state,thread_key,updated_at'),
    ('/task/assignee_uid', 'str', ''),
    ('/task/close_reason', 'NoneType,str', ''),
    ('/task/closed_at', 'NoneType,int', ''),
    ('/task/covered_inbound', 'list', ''),
    ('/task/covered_inbound/*', 'str', ''),
    ('/task/creator_uid', 'str', ''),
    ('/task/handled_ref', 'NoneType,str', ''),
    ('/task/id', 'str', ''),
    ('/task/revision', 'int', ''),
    ('/task/source_confirmation', 'NoneType,dict', 'digest,source_id'),
    ('/task/source_confirmation/digest', 'str', ''),
    ('/task/source_confirmation/source_id', 'str', ''),
    ('/task/space_id', 'str', ''),
    ('/task/state', 'str', ''),
    ('/task/thread_key', 'str', ''),
    ('/task/updated_at', 'int', ''),
    ('/thread_key', 'str', ''),
    ('/version', 'int', ''),
]
ASSIGNMENT_PATHS = [
    'workset-review.json:/payload/assignment_audit/*/assignment',
    'workset-review.json:/payload/assignment_coverage/roots/*/projection',
    'workset-review.json:/payload/assignments/*',
    'workset-review.json:/payload/human_work/*/assignment',
    'discovery.json:/assignment',
]

# One conversation that `cs.task_assignment.split_inbound` keeps for a person.
HELD_ROWS = [
    ('', 'dict', 'assignment,days_waiting,email,last_inbound_date,name,state,subject,thread_key'),
    ('/days_waiting', 'int', ''),
    ('/email', 'str', ''),
    ('/last_inbound_date', 'str', ''),
    ('/name', 'str', ''),
    ('/state', 'str', ''),
    ('/subject', 'str', ''),
    ('/thread_key', 'str', ''),
]
HELD_PATHS = [
    'workset-review.json:/payload/assignment_audit/*',
    'workset-review.json:/payload/human_work/*',
    'workset-review.json:/payload/colleague_review/*',
]

# One engine task. The review adds the contact's `email` to it.
TASK_ROWS = [
    ('', 'dict', 'action_required,analyzed_at,channel,close_actor,close_note,completed_at,contact_email,contact_name,contact_phone,created_at,dedup_skip_until,due_at,email,event_id,event_type,id,last_signal_at,owner_id,pinned,reason,source_root_state,sources,suggested_action,thread_key,title,urgency'),
    ('/action_required', 'bool', ''),
    ('/analyzed_at', 'NoneType,str', ''),
    ('/channel', 'NoneType,str', ''),
    ('/close_actor', 'NoneType,str', ''),
    ('/close_note', 'NoneType,str', ''),
    ('/completed_at', 'NoneType,str', ''),
    ('/contact_email', 'NoneType,str', ''),
    ('/contact_name', 'NoneType,str', ''),
    ('/contact_phone', 'NoneType,str', ''),
    ('/created_at', 'NoneType,str', ''),
    ('/dedup_skip_until', 'NoneType,int', ''),
    ('/due_at', 'NoneType,float,int', ''),
    ('/email', 'NoneType,str', ''),
    ('/event_id', 'str', ''),
    ('/event_type', 'str', ''),
    ('/id', 'str', ''),
    ('/last_signal_at', 'NoneType,str', ''),
    ('/owner_id', 'str', ''),
    ('/pinned', 'bool', ''),
    ('/reason', 'NoneType,str', ''),
    ('/source_root_state', 'str', ''),
    ('/sources', 'NoneType,dict', 'blobs,business_id,calendar_events,closes,contact_identity,emails,notifier_email,signup_created_at,skipped_at,snoozes,thread_id,whatsapp_chat_jid,whatsapp_messages'),
    ('/sources/blobs', 'list', ''),
    ('/sources/blobs/*', 'str', ''),
    ('/sources/business_id', 'str', ''),
    ('/sources/calendar_events', 'list', ''),
    ('/sources/calendar_events/*', 'str', ''),
    ('/sources/closes', 'list', ''),
    ('/sources/closes/*', 'dict', 'actor,at,display_note,why'),
    ('/sources/closes/*/actor', 'str', ''),
    ('/sources/closes/*/at', 'str', ''),
    ('/sources/closes/*/display_note', 'NoneType,str', ''),
    ('/sources/closes/*/why', 'str', ''),
    ('/sources/contact_identity', 'str', ''),
    ('/sources/emails', 'list', ''),
    ('/sources/emails/*', 'str', ''),
    ('/sources/notifier_email', 'str', ''),
    ('/sources/signup_created_at', 'str', ''),
    ('/sources/skipped_at', 'str', ''),
    ('/sources/snoozes', 'list', ''),
    ('/sources/snoozes/*', 'dict', 'actor,at,due_at,previous_due_at,why'),
    ('/sources/snoozes/*/actor', 'str', ''),
    ('/sources/snoozes/*/at', 'str', ''),
    ('/sources/snoozes/*/due_at', 'float,int', ''),
    ('/sources/snoozes/*/previous_due_at', 'NoneType,float,int', ''),
    ('/sources/snoozes/*/why', 'NoneType,str', ''),
    ('/sources/thread_id', 'str', ''),
    ('/sources/whatsapp_chat_jid', 'str', ''),
    ('/sources/whatsapp_messages', 'list', ''),
    ('/sources/whatsapp_messages/*', 'str', ''),
    ('/suggested_action', 'NoneType,str', ''),
    ('/thread_key', 'str', ''),
    ('/title', 'NoneType,str', ''),
    ('/urgency', 'NoneType,str', ''),
]
TASK_PATHS = [
    'workset-review.json:/payload/tasks/*',
    'workset-tasks.json:/payload/*',
    'workset-tasks.json:/payload/tasks/*',
]

OWN_ROWS = [
    ('workset-review.json:', 'dict', 'digest,nonce,owner_uid,payload,source'),
    ('workset-review.json:/digest', 'str', ''),
    ('workset-review.json:/nonce', 'str', ''),
    ('workset-review.json:/owner_uid', 'str', ''),
    ('workset-review.json:/payload', 'dict', 'assignment_audit,assignment_coverage,assignments,assignments_error,campaigns,campaigns_error,colleague_review,drafts,drafts_error,drafts_inventory,drafts_notes,drafts_reconcile_error,escalated,escalated_error,handled_out_of_band,handled_out_of_band_error,human_work,last_tick,mailbox_drafts,problem_collection,review_coverage,review_incomplete,tasks,tasks_error'),
    ('workset-review.json:/payload/assignment_audit', 'list', ''),
    ('workset-review.json:/payload/assignment_coverage', 'dict', 'requested_order,roots'),
    ('workset-review.json:/payload/assignment_coverage/requested_order', 'list', ''),
    ('workset-review.json:/payload/assignment_coverage/requested_order/*', 'str', ''),
    ('workset-review.json:/payload/assignment_coverage/roots', 'list', ''),
    ('workset-review.json:/payload/assignment_coverage/roots/*', 'dict', 'projection,sources,thread_key'),
    ('workset-review.json:/payload/assignment_coverage/roots/*/sources', 'list', ''),
    ('workset-review.json:/payload/assignment_coverage/roots/*/sources/*', 'str', ''),
    ('workset-review.json:/payload/assignment_coverage/roots/*/thread_key', 'str', ''),
    ('workset-review.json:/payload/assignments', 'list', ''),
    ('workset-review.json:/payload/assignments_error', 'str', ''),
    ('workset-review.json:/payload/campaigns', 'list', ''),
    ('workset-review.json:/payload/campaigns/*', 'dict', 'campaign,counts,excluded,flagged,outcomes'),
    ('workset-review.json:/payload/campaigns/*/campaign', 'str', ''),
    ('workset-review.json:/payload/campaigns/*/counts', 'NoneType,dict', '*'),
    ('workset-review.json:/payload/campaigns/*/counts/*', 'int', ''),
    ('workset-review.json:/payload/campaigns/*/excluded', 'bool', ''),
    ('workset-review.json:/payload/campaigns/*/flagged', 'list', ''),
    ('workset-review.json:/payload/campaigns/*/flagged/*', 'dict', 'email,escalated,outcome,reason,state'),
    ('workset-review.json:/payload/campaigns/*/flagged/*/email', 'str', ''),
    ('workset-review.json:/payload/campaigns/*/flagged/*/escalated', 'bool', ''),
    ('workset-review.json:/payload/campaigns/*/flagged/*/outcome', 'NoneType,str', ''),
    ('workset-review.json:/payload/campaigns/*/flagged/*/reason', 'NoneType,str', ''),
    ('workset-review.json:/payload/campaigns/*/flagged/*/state', 'str', ''),
    ('workset-review.json:/payload/campaigns/*/outcomes', 'dict', '*'),
    ('workset-review.json:/payload/campaigns/*/outcomes/*', 'int', ''),
    ('workset-review.json:/payload/campaigns_error', 'str', ''),
    ('workset-review.json:/payload/drafts', 'list', ''),
    ('workset-review.json:/payload/drafts/*', 'dict', 'body,cc_recipients,composed_at,composed_iso,draft_id,evidence_incomplete,mailbox_id,recipients,signal,signal_at,subject,thread_key,to,to_display,verdict,workset_hold_reasons'),
    ('workset-review.json:/payload/drafts/*/body', 'str', ''),
    ('workset-review.json:/payload/drafts/*/cc_recipients', 'list', ''),
    ('workset-review.json:/payload/drafts/*/cc_recipients/*', 'str', ''),
    ('workset-review.json:/payload/drafts/*/composed_at', 'NoneType,str', ''),
    ('workset-review.json:/payload/drafts/*/composed_iso', 'NoneType,str', ''),
    ('workset-review.json:/payload/drafts/*/draft_id', 'str', ''),
    ('workset-review.json:/payload/drafts/*/evidence_incomplete', 'list', ''),
    ('workset-review.json:/payload/drafts/*/evidence_incomplete/*', 'str', ''),
    ('workset-review.json:/payload/drafts/*/mailbox_id', 'str', ''),
    ('workset-review.json:/payload/drafts/*/recipients', 'list', ''),
    ('workset-review.json:/payload/drafts/*/recipients/*', 'str', ''),
    ('workset-review.json:/payload/drafts/*/signal', 'NoneType,str', ''),
    ('workset-review.json:/payload/drafts/*/signal_at', 'NoneType,str', ''),
    ('workset-review.json:/payload/drafts/*/subject', 'str', ''),
    ('workset-review.json:/payload/drafts/*/thread_key', 'str', ''),
    ('workset-review.json:/payload/drafts/*/to', 'str', ''),
    ('workset-review.json:/payload/drafts/*/to_display', 'str', ''),
    ('workset-review.json:/payload/drafts/*/verdict', 'str', ''),
    ('workset-review.json:/payload/drafts/*/workset_hold_reasons', 'list', ''),
    ('workset-review.json:/payload/drafts/*/workset_hold_reasons/*', 'str', ''),
    ('workset-review.json:/payload/drafts_error', 'str', ''),
    ('workset-review.json:/payload/drafts_inventory', 'dict', 'complete,identity_sha256,mailbox_count,row_count,version'),
    ('workset-review.json:/payload/drafts_inventory/complete', 'bool', ''),
    ('workset-review.json:/payload/drafts_inventory/identity_sha256', 'NoneType,str', ''),
    ('workset-review.json:/payload/drafts_inventory/mailbox_count', 'int', ''),
    ('workset-review.json:/payload/drafts_inventory/row_count', 'int', ''),
    ('workset-review.json:/payload/drafts_inventory/version', 'int', ''),
    ('workset-review.json:/payload/drafts_notes', 'list', ''),
    ('workset-review.json:/payload/drafts_notes/*', 'str', ''),
    ('workset-review.json:/payload/drafts_reconcile_error', 'bool', ''),
    ('workset-review.json:/payload/escalated', 'list', ''),
    ('workset-review.json:/payload/escalated/*', 'dict', 'days,email,escalated_at,escalated_on,owner,reason'),
    ('workset-review.json:/payload/escalated/*/days', 'int', ''),
    ('workset-review.json:/payload/escalated/*/email', 'str', ''),
    ('workset-review.json:/payload/escalated/*/escalated_at', 'str', ''),
    ('workset-review.json:/payload/escalated/*/escalated_on', 'str', ''),
    ('workset-review.json:/payload/escalated/*/owner', 'str', ''),
    ('workset-review.json:/payload/escalated/*/reason', 'str', ''),
    ('workset-review.json:/payload/escalated_error', 'str', ''),
    ('workset-review.json:/payload/handled_out_of_band', 'list', ''),
    ('workset-review.json:/payload/handled_out_of_band/*', 'dict', 'email,handled_at,handled_on,reason'),
    ('workset-review.json:/payload/handled_out_of_band/*/email', 'str', ''),
    ('workset-review.json:/payload/handled_out_of_band/*/handled_at', 'str', ''),
    ('workset-review.json:/payload/handled_out_of_band/*/handled_on', 'str', ''),
    ('workset-review.json:/payload/handled_out_of_band/*/reason', 'str', ''),
    ('workset-review.json:/payload/handled_out_of_band_error', 'str', ''),
    ('workset-review.json:/payload/human_work', 'list', ''),
    ('workset-review.json:/payload/colleague_review', 'list', ''),
    ('workset-review.json:/payload/last_tick', 'list', ''),
    ('workset-review.json:/payload/last_tick/*', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts', 'list', ''),
    ('workset-review.json:/payload/mailbox_drafts/*', 'dict', 'attachments,bcc,bcc_addresses,body,body_editable,body_format,cc,cc_addresses,created_at,id,in_reply_to,mailbox_id,message_id_header,operation_id,owner_id,provider,provider_draft_id,provider_message_id,provider_thread_id,references,source_id,status,subject,thread_id,to,to_addresses,updated_at'),
    ('workset-review.json:/payload/mailbox_drafts/*/attachments', 'list', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/attachments/*', 'dict', 'content_type,name'),
    ('workset-review.json:/payload/mailbox_drafts/*/attachments/*/content_type', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/attachments/*/name', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/bcc', 'list', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/bcc/*', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/bcc_addresses', 'list', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/bcc_addresses/*', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/body', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/body_editable', 'bool', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/body_format', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/cc', 'list', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/cc/*', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/cc_addresses', 'list', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/cc_addresses/*', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/created_at', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/id', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/in_reply_to', 'NoneType,str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/mailbox_id', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/message_id_header', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/operation_id', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/owner_id', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/provider', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/provider_draft_id', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/provider_message_id', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/provider_thread_id', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/references', 'list', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/references/*', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/source_id', 'NoneType,str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/status', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/subject', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/thread_id', 'NoneType,str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/to', 'list', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/to/*', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/to_addresses', 'list', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/to_addresses/*', 'str', ''),
    ('workset-review.json:/payload/mailbox_drafts/*/updated_at', 'NoneType,str', ''),
    ('workset-review.json:/payload/problem_collection', 'str,NoneType', ''),
    ('workset-review.json:/payload/review_coverage', 'dict', 'aggregation,assignment_listing,cleanup_complete,mailbox_discovery'),
    ('workset-review.json:/payload/review_coverage/aggregation', 'str', ''),
    ('workset-review.json:/payload/review_coverage/assignment_listing', 'str', ''),
    ('workset-review.json:/payload/review_coverage/cleanup_complete', 'bool', ''),
    ('workset-review.json:/payload/review_coverage/mailbox_discovery', 'str', ''),
    ('workset-review.json:/payload/review_incomplete', 'str', ''),
    ('workset-review.json:/payload/tasks', 'list', ''),
    ('workset-review.json:/payload/tasks_error', 'str', ''),
    ('workset-review.json:/source', 'str', ''),
    ('workset-tasks.json:', 'dict', 'digest,nonce,owner_uid,payload,source'),
    ('workset-tasks.json:/digest', 'str', ''),
    ('workset-tasks.json:/nonce', 'str', ''),
    ('workset-tasks.json:/owner_uid', 'str', ''),
    ('workset-tasks.json:/payload', 'dict,list', 'tasks,complete,error,errors,total,truncated,has_more,next_cursor,next_page,next_page_token'),
    ('workset-tasks.json:/payload/complete', 'bool', ''),
    ('workset-tasks.json:/payload/error', 'str,NoneType', ''),
    ('workset-tasks.json:/payload/errors', 'list', ''),
    ('workset-tasks.json:/payload/errors/*', 'str', ''),
    ('workset-tasks.json:/payload/has_more', 'bool', ''),
    ('workset-tasks.json:/payload/next_cursor', 'str,NoneType', ''),
    ('workset-tasks.json:/payload/next_page', 'str,int,NoneType', ''),
    ('workset-tasks.json:/payload/next_page_token', 'str,NoneType', ''),
    ('workset-tasks.json:/payload/tasks', 'list', ''),
    ('workset-tasks.json:/payload/total', 'int', ''),
    ('workset-tasks.json:/payload/truncated', 'bool', ''),
    ('workset-tasks.json:/source', 'str', ''),
]

SCHEMA_ROWS = OWN_ROWS + [
    (path + field, types, keys)
    for rows, paths in ((ASSIGNMENT_ROWS, ASSIGNMENT_PATHS), (HELD_ROWS, HELD_PATHS), (TASK_ROWS, TASK_PATHS))
    for path in paths for field, types, keys in rows
]

SCHEMA = {path: (types.split(','), set(keys.split(',')) if keys else set()) for path, types, keys in SCHEMA_ROWS}

def parse(raw):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError('duplicate material JSON key')
            result[key] = value
        return result
    return json.loads(raw, object_pairs_hook=pairs, parse_constant=lambda _: (_ for _ in ()).throw(ValueError('nonfinite material JSON')))

def commitment(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode()).hexdigest()

class MaterialValidationError(ValueError):
    def __init__(self, cause, path, message):
        super().__init__(message)
        self.cause = cause
        self.review_material = path.startswith('workset-review.json:')
        self.gmail_draft_material = path.startswith('workset-review.json:/payload/mailbox_drafts')


def validate(value, path, depth=0, counter=None):
    counter = [0] if counter is None else counter
    counter[0] += 1
    if depth > 64 or counter[0] > 250000:
        raise MaterialValidationError('material_complexity', path, 'material complexity')
    shape = SCHEMA.get(path)
    if path.endswith('/action_required') and shape == (['bool'], set()) and type(value) is not bool:
        # A malformed flag is unknown, not authority to exclude work. Validate
        # finite JSON complexity while retaining the exact value as opaque material.
        if type(value) in (dict, list):
            for item in (value.values() if type(value) is dict else value):
                validate(item, path, depth+1, counter)
        elif type(value) not in (str, int, float, type(None)):
            raise MaterialValidationError('material_type_invalid', path, 'invalid action flag material')
        return
    if shape is None or type(value).__name__ not in shape[0]:
        raise MaterialValidationError('material_type_invalid', path, 'unclassified material type at '+path)
    if type(value) is dict:
        free = '*' in shape[1]
        if not free and set(value)-shape[1]:
            raise MaterialValidationError('material_unknown_field', path, 'unknown material field at '+path)
        for key, item in value.items():
            validate(item, path+'/'+('*' if free else key), depth+1, counter)
    elif type(value) is list:
        for item in value:
            validate(item, path+'/*', depth+1, counter)

def raw_detail(path):
    pieces = path.split('/')
    if len(pieces)==4 and pieces[0]=='payload' and pieces[1] in ('drafts','mailbox_drafts') and pieces[3]=='body':
        return True
    if any(name in pieces for name in ('assignment','assignments','projection')):
        if pieces[-1] in RAW_DEEP:
            return True
        if 'reply_evidence' in pieces and pieces[-1]=='digest':
            return True
        if 'reply_evidence' in pieces and 'source' in pieces and pieces[-1] in ('message_id','route_digest','raw_header_digest','target_header_digest','content_digest'):
            return True
    return False

def project(records):
    refs = []
    def visit(value, name, path):
        if raw_detail(path) or (path.endswith('/action_required') and type(value) is not bool):
            refs.append([name, '/'+path, type(value).__name__, len(value) if type(value) in (str,list,dict) else None])
            return {'RAW REF': True}
        if type(value) is dict:
            return {key:visit(item,name,path+'/'+key) for key,item in value.items()}
        if type(value) is list:
            return [visit(item,name,path+'/'+str(i)) for i,item in enumerate(value)]
        return value
    output=[]
    for name in NAMES:
        data=records[name]['payload']
        if type(data) is list:
            columns=list(dict.fromkeys(key for row in data for key in row))
            output.append({'table':name+':tasks','columns':columns})
            output.extend([[visit(row[key],name,'payload/'+str(i)+'/'+key) if key in row else {'ABSENT':True} for key in columns] for i,row in enumerate(data)])
        else:
            for key,value in data.items():
                base=records[NAMES[0]]['payload']
                if key=='tasks' and type(base)is list and type(value)is list:
                    index={row.get('id'):i for i,row in enumerate(base)}
                    if len(index)==len(base) and None not in index and len({row.get('id')for row in value})==len(value) and all(row.get('id')in index for row in value):
                        output.append({'table':name+':tasks_delta','columns':['source_task_index','ordered_fields','changed_values']})
                        for i,row in enumerate(value):
                            previous=base[index[row['id']]]
                            changes={field:visit(item,name,'payload/tasks/'+str(i)+'/'+field)for field,item in row.items()if field not in previous or json.dumps(item,ensure_ascii=False,separators=(',',':'))!=json.dumps(previous[field],ensure_ascii=False,separators=(',',':'))}
                            output.append([index[row['id']],list(row),changes])
                        continue
                if type(value) is list and value and all(type(row)is dict for row in value):
                    columns=list(dict.fromkeys(field for row in value for field in row))
                    output.append({'table':name+':'+key,'columns':columns})
                    output.extend([[visit(row[field],name,'payload/'+key+'/'+str(i)+'/'+field) if field in row else {'ABSENT':True} for field in columns] for i,row in enumerate(value)])
                else:
                    output.append({'table':name+':'+key,'columns':['value']})
                    output.append([visit(value,name,'payload/'+key)])
    patterns=[];compact=[]
    for source,pointer,kind,count in refs:
        indices=[int(piece) for piece in pointer.split('/') if piece.isdecimal()]
        pattern='/'.join('*' if piece.isdecimal() else piece for piece in pointer.split('/'))
        if pattern not in patterns:patterns.append(pattern)
        compact.append([NAMES.index(source),patterns.index(pattern),indices,kind,count])
    output.append({'table':'recurring_raw_patterns','columns':['source_order','pointer_patterns']})
    output.append([list(NAMES),patterns])
    output.append({'table':'recurring_raw_details','columns':['source_index','pattern_index','ordered_indices','present_type','count_or_length']})
    output.extend(compact)
    return output

def load_sources(directory, context, discovery, read):
    records, sources = {}, []
    for name in NAMES:
        raw=read(directory/name);record=parse(raw)
        validate(record,name+':')
        if set(record)!={'digest','nonce','owner_uid','payload','source'} or record['source']!=name[8:-5] or record['nonce']!=context['nonce'] or record['owner_uid']!=context['owner_uid'] or record['digest']!=commitment(record['payload']):
            raise ValueError('material source binding')
        records[name]=record
        sources.append({'basename':name,'raw_bytes':len(raw),'raw_sha256':hashlib.sha256(raw).hexdigest(),'payload_digest':record['digest'],'source':record['source'],'nonce':record['nonce'],'owner_uid':record['owner_uid']})
    from .operator_workset import _rows, WorksetError
    try:
        _rows('tasks', records[NAMES[0]]['payload'])
    except WorksetError as exc:
        raise ValueError('incomplete task inventory') from exc
    from .draft_state import inventory_proof
    review=records[NAMES[1]]['payload']
    proof=inventory_proof(review.get('mailbox_drafts'),review.get('drafts'))
    if proof.get('complete') is not True or proof!=review.get('drafts_inventory'):
        raise ValueError('material draft identity proof')
    reserved=parse(read(directory/'workset-reserved.json'))
    original=dict(discovery);original.pop('triage_workset')
    expected=commitment([original,{'tasks':records[NAMES[0]]['payload'],'review':review}])
    if set(reserved)!={'nonce','owner_uid','digest','selected','contacts'} or reserved['nonce']!=context['nonce'] or reserved['owner_uid']!=context['owner_uid'] or reserved['digest']!=expected:
        raise ValueError('material reservation binding')
    return records,sources

def append(view, records):
    rows=[{'recurring_material_schema':'cs.semantic_inventory.material.v2','legend':NOTE}]+pack(project(records))
    return view+'\n'+'\n'.join(json.dumps(row,ensure_ascii=False,separators=(',',':')) for row in rows)


def pack(rows):
    counts={};original={}
    def key(item):return json.dumps(item,ensure_ascii=False,separators=(',',':'))
    def count(item):
        if type(item)in (str,list,dict):
            token=key(item);counts[token]=counts.get(token,0)+1;original[token]=item
        if type(item)is dict:
            for value in item.values():count(value)
        elif type(item)is list:
            for value in item:count(value)
    for row in rows:
        if type(row)is list:count(row)
    chosen={token for token,n in counts.items()if n>1 and (len(token)-8)*(n-1)>len(token)+32}
    used=set();shapes=[]
    def encode(item,indices):
        token=key(item)if type(item)in (str,list,dict)else None
        if token in indices:used.add(token);return {'VALUE':indices[token]}
        if type(item)is dict:
            fields=list(item)
            if fields not in shapes:shapes.append(fields)
            return {'OBJECT':[shapes.index(fields),[encode(value,indices)for value in item.values()]]}
        if type(item)is list:return [encode(value,indices)for value in item]
        return item
    candidates={token:index for index,token in enumerate(sorted(chosen))}
    for row in rows:
        if type(row)is list:encode(row,candidates)
    active=sorted(used);used.clear();shapes.clear()
    indices={token:index for index,token in enumerate(active)}
    encoded=[encode(row,indices)if type(row)is list else row for row in rows]
    definitions=[[type(original[token]).__name__,original[token]]for token in active]
    return [{'table':'recurring_visible_definitions','columns':['typed_values','object_columns']},[definitions,shapes]]+encoded
