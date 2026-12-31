---
status: completed
created: 2026-12-23
brief: ../briefs/2026-12-23-person-reply-never-refused.md
---
# A person's reply is never refused by a source comparison: execution plan

The [brief](../briefs/2026-12-23-person-reply-never-refused.md) is approved. Its table, requirements and acceptance
items bind this plan. The lead owns the delivery. The operator authorized the code, the releases, both production
deployments, the restart of the second clone production engine and the move of the other five engines on 2026-12-23. No
mail is sent to customers. Model use for this plan's own work stays under USD 5 in total. The total also names the
automatic memory pass that the upgrade adds inside the automatic loop `YZNI` and `ZwpL` already run, each bounded by
its own existing USD 5 daily cap; the upgrade raises neither cap and enables no loop that is off today.

"Person" means a request without the scheduled origin. "Source" is the mail being answered. Engine paths are relative
to `mrcall-desktop/engine/zylch`.

## 0. Facts measured on 2026-12-23 that shape the work

- **Size refusals are real.** In the latest 50 threads, 1 on the support clone and 4 on the second clone exceed the 196,608-byte limit,
  because the limit also counts HTML that the model never sees. No thread in either store has more than 100 rows.
- 1 stored mail on the support clone and 6 on the second clone have HTML and no plain text. The model would receive an empty source for
  them.
- **Certified mail.** Neither store has a row with `pec_markers`. The second clone mailbox holds two certified envelopes
  stored in September, before the engine could unwrap them (`a89e2619`, 5 October). Their stored sender is the
  provider's `posta-certificata@` address. E1 refuses those envelopes because they lack the original. Repairing
  the two rows is separate work (engine backlog).
- **The second clone telephone listener is parked.** Its command has no `--voice-config` and nothing listens on
  `127.0.0.1:8787`. The restart interrupts no call.
- **No generated reply was attempted on the second clone production engine in the last 21 days**, and its last model call is from 16
  December. Its automatic preparation is paused, which does not block replies, and its USD 20 daily budget is free. It
  uses OpenRouter, whose table says that the reply model does not publish structured output. D3 must prove this route.
- The engine baseline for reproduction is `64ea534d`, with the code of `dev83`.

## 1. Every refusal, re-derived from source

**Removed in the kernel** (`cs/interactive_draft.py::source`, `prepare`): every comparison with Gmail; empty authored
text; named source not the latest; two mails in one second; another row without date, sender or direction; the 100-row
limit; the recovery call that replaces the first cause; the refusal for the do-not-contact list, now a warning.

**Removed in the engine for a person**: `bounded_thread_correspondence_required`,
`exact_ordinary_thread_correspondence_required`, `generation_context_too_large`, `authorized_context_changed` and
`correspondence_changed_before_mailbox_effect` when only other mail changed, and `exact_source_required` for certified
mail that has its original. Generation without usable text gets one retry before a refusal.

**Accepted for a person.** The first column is the closed list of refusal causes of the contract.

| Contract cause | Internal causes today | Next step printed |
|---|---|---|
| `source_unknown` | `exact_source_required`, `exact_source_headers_required` | Choose one of the listed mails |
| `source_changed` | `source_changed_before_mailbox_effect`, `Person request source changed…` | Run the command again |
| `source_own_address` | kernel self check, `one_external_source_sender_required` | Choose one of the listed mails |
| `source_sender_unusable` | `one_external_source_sender_required` (none or several From) | Choose one of the listed mails |
| `no_answerable_mail` (new) | kernel "no complete inbound metadata" | The thread holds no mail from outside; write a new mail |
| `certified_receipt` | `exact_source_required` | Answer the mail in `refers_to`, when present |
| `certified_original_unavailable` | same; also an envelope stored before unwrapping existed | Name the original mail, if the thread holds it; otherwise write to the customer's address directly, as a new mail |
| `draft_exists` | `create` returning `created: false` | The exact `--replace HANDLE` command |
| `named_draft_gone` | `named_draft_not_found` | The current draft, or a plain request |
| `named_draft_answers_another_mail` | none today | The current draft of this mail, if any |
| `named_draft_has_attachments` | `draft_attachments_not_supported` | Edit it in Gmail, or trash it and ask again |
| `drafts_unreadable` | the Drafts folder stays unreadable after the repeated tries, for `--replace`, an interrupted request or a scheduled run; a new reply that a person orders goes on with a warning | Retry |
| `text_empty`, `text_too_large` | `bounded_plain_draft_body_required` | The 64 KiB limit |
| `request_too_large` (new) | `bounded_request_required` (16 KiB) | Shorten it, or use `--body-file` |
| `cc_invalid` (new) | `invalid_recipients` | Correct `--cc` |
| `instructions_missing` | `published_identity_and_procedures_required`, `bounded_published_instruction_bundle_required` | Publish them, or `--body-file` |
| `instructions_changed` | `current_instruction_versions_required`, `instructions_changed_before_*` | Run it again, or `--body-file` |
| `budget_reached` | `reply_generation_budget_or_provider_refusal` | `--body-file` |
| `provider_error` | `reply_generation_provider_error` | Retry, or `--body-file` |
| `generation_cut_off` (new) | `incomplete_or_tool_generation_refused` with stop reason `max_tokens` | `--body-file` |
| `generation_unusable` | the other `structured_*`, `review_*`, `incomplete_*`, `generation_response_too_large` | Retry, or `--body-file` |
| `draft_not_saved` (new) | `imap_append_refused`, `imap_message_id_already_exists`, other failures marked not dispatched | Retry; the text is returned |
| `effect_unconfirmed` | `draft_creation_unconfirmed`, `draft_update_unconfirmed`, `legacy_send_unconfirmed`, `reply_operation_without_mailbox_receipt`, `reply_operation_in_progress` | Repeat with `--operation-id KEY` |
| `request_key_conflict` | `request_key_payload_conflict`, `stable_request_key_required`; `reply_operation_not_found`, which only a `recover_only` call from an old kernel can cause | Use a new key |
| `profile_mismatch` | `exact_owner_mailbox_required`, `profile_binding_changed`, `current_profile_mismatch`, `*_provenance_changed`, tool policy | Check the account |
| `engine_unreachable`, `engine_too_old` | kernel | Check or upgrade the engine |

A stored key that is no identifier and joins different conversations ends as `source_unknown` when no mail is named; the
command lists the mails to choose from. A draft named with `--replace` that cannot be read ends as `drafts_unreadable`;
the next step is the same command again. Both leave every draft as it is.

The existing-draft lookup matches a draft on the reply target's `In-Reply-To`/`References` headers before
presenting it. A draft that names the reply target but cannot be presented is reported as `draft_exists` with its
handle. Any other draft that cannot be presented is skipped, with a warning in the result; `drafts_unreadable` stays
only for a real failure to read the folder itself.

New, and **removed**: `rich_draft_body_edit_in_mailbox`. Gmail saves an edited draft as multipart, so `--replace`
would fail on the most common draft. A person's `--replace` replaces the whole body with plain text. The old draft
goes to Trash, as today.

An internal cause that is not mapped becomes `generation_unusable` before any mailbox write, and `effect_unconfirmed`
after it. `detail` always carries the internal name. A test walks `_PRE_DISPATCH_REFUSALS` and fails when a name has
no mapping.

**Boundary.** The operator MCP route shares `ReplyOperations`, `snapshot` and `reply_fields`. Sending a person's
reply uses the source row named in the receipt when that row exists. Without it, different senders under one
Message-ID make the source ambiguous. Foreign references remain a refusal. A draft can be sent when its stored
thread ID differs and its references belong to the source and its copies. MCP preparation keeps the primary mailbox.

## 2. Contract between kernel and engine

**Capability.** `system.capabilities` gains `"person_reply": 1`. `mailbox_reply` stays `1`, because `v0.76.1` requires
exactly 1. The new kernel requires `person_reply` 1 for a person and `mailbox_reply` 1 for a scheduled request.

**Request.** `drafts.compose_reply(thread_key, request_key, source_email_id?, mode?, request_text?,
instruction_versions?, operator_origin?, operator_origin_version?, recover_only?, body?, cc?, replace_draft_id?,
check?, own_addresses?)`

| Parameter | Meaning for a person |
|---|---|
| `source_email_id` | The exact row to answer in any mailbox of the profile. Absent: the newest answerable mail across the conversation, with former mailbox users ranked last |
| `request_text` | Instruction to the model. Default: "Answer the selected source message." |
| `body` | The person's text, used unchanged. No model, instructions or thread context is read. Exclusive with `request_text` |
| `cc` | Array of addresses that replaces the customer's Cc. `[]` means none. Absent keeps it after excluding current and former mailbox addresses and the sender |
| `replace_draft_id` | The handle of the draft to overwrite |
| `check` | `true`: same admission, addressing and context code; no model, no write, no stored operation |
| `own_addresses` | Up to 100 addresses that count as the company's own when a source is chosen. They are not removed from Cc |

A scheduled request still requires `source_email_id`, and any of the last five parameters with a scheduled origin is
an invalid-parameter error. Wrong types are invalid-parameter errors for everybody.

**Answerable mail**: a row of the conversation in any mailbox the profile has or had, with a usable Message-ID, one
From address, a recipient outside by requirement 10 of the brief, and no certified marker without its original. Mail
sent by any of those mailboxes remains own mail in every copy, unless its `Reply-To` names somebody else. "Newest" orders by date, then ID, within each sender preference. A row without a date sorts
oldest. Two mails in one second are not an error. The draft stays in the primary mailbox and leaves from its address.

**Copies**: rows with the same Message-ID and sender address, using original values for certified mail. Nothing else
is compared for copy identity. The same Message-ID with a different sender is a different mail. A copy's usable
thread ID joins its conversation. An empty or unusable thread ID adds nothing, and the mail itself belongs to the
conversation. The exact selected row supplies To, Cc, subject, quoted text and references, within the header and
context bounds. Copies serve only mailbox choice, conversation membership and request replay. A draft answering
that Message-ID counts as existing regardless of sender. Reuse of both ID and sender by different messages and
certified rows stored by different parser versions are accepted identity limits.

**Reply target**: `original_message_id` when present, else `message_id_header`. The draft lookup, `In-Reply-To`,
`References` and the person's binding all use this one function.

**Result**, one shape for success, refusal and check. Every field is always present; unknown values are `null` or
empty.

```json
{"ok": true, "state": "completed", "mode": "draft", "cause": null, "detail": null,
 "effect_certainty": "verified", "request_key": "K", "operation_id": "O",
 "draft_id": "HANDLE", "created": true, "replaced": null, "current_draft": {"exists": true},
 "source": {"id": "S", "thread_id": "R", "from_email": "a@x", "subject": "…", "date": "ISO"},
 "to": ["a@x"], "cc": ["b@x"], "bcc": [], "subject": "Re: …",
 "newer_messages": [{"id": "N", "from_email": "c@x", "date": "ISO", "own": false}],
 "omitted": {"older": 0, "certified": 0, "source_text_cut": false},
 "review": {"reason": "…", "missing_facts": ["…"]},
 "warnings": [{"code": "cc_unreadable", "value": "raw header"}],
 "answerable": [], "existing_draft": null, "unsaved_body": null, "refers_to": null}
```

| Outcome | `ok` | `state` | `effect_certainty` | Kernel exit |
|---|---|---|---|---|
| Draft created, or replaced (`created: false`, `replaced: OLD`, new `draft_id`) | true | `completed` | `verified` | 0 |
| Check passed | true | `checked` | `not-dispatched` | 0 |
| Refused | false | `refused` | `not-dispatched` | 3 |
| A draft exists | false | `draft_exists` | `not-dispatched` | 3 |
| Effect unknown | false | `uncertain` | `unknown` or `unconfirmed` | 5 |
| Wrong command line, unreadable file | – | – | – | 2 |

- `answerable` holds up to 20 newest `{id, from_email, date, subject}` for the source causes.
- `existing_draft` is `{id, to, cc, subject, updated_at}`. `refers_to` adds `answerable: bool`.
- `unsaved_body` holds the text when it was written and no draft holds it: a draft appeared meanwhile, the mailbox
  refused it, or the effect is unknown. It is never stored or logged.
- Warning codes: `already_answered` (an own mail is newer than the source), `cc_unreadable`, `cc_read_leniently`,
  `certified_source` ("some certified mailboxes reject ordinary mail"), `draft_unreadable` (a draft in the folder
  that names no reply target and could not be presented; value is its handle), and `other_mailbox` (the source mailbox
  when it differs from the primary). The kernel adds `do_not_contact` with
  the matching entry, for To and Cc.
- A person's refusal is a normal result. The scheduled path keeps raising as today.
- The same key with the same arguments returns the stored outcome, even through another copy under another thread ID.
  An absent source with a known key means the source of that operation. Different arguments: `request_key_conflict`.
- The operation record stores the hash of `body`, `cc` and `replace_draft_id`, never the text.
- `v0.76.1` reads `ok`, `state`, `draft_id`, `current_draft` and `request_key`. They keep their meaning, so the old
  kernel works with the new engine, and now exits 3 on `draft_exists`.

## 3. Command line, skills, permissions

`cs draft-reply [INSTRUCTION] --thread-id ROOT [--source-id ID] [--body-file PATH|-] [--cc ADDR]… [--replace HANDLE]
[--check] [--operation-id KEY] [--timeout S] [--json]`

- `INSTRUCTION` and `--body-file` exclude each other. `--cc ""` means no Cc. The file is UTF-8.
- Standard output stays one JSON object: the engine result plus `message` and `next_step`.
- Standard error says it in words, for example: `Draft ready in Gmail Drafts: HANDLE`, `To: … Cc: …`, `After the mail
  you are answering: ADDRESS wrote on DATE`, `Left out of the context: 12 older messages`, `Warning: ADDRESS is on the
  do-not-contact list (ENTRY)`, `Check before sending: …`. A refusal prints `No draft was created: …`, then `Next: …`,
  then any text that would be lost.
- `reply-send` accepts none of the new options. A scheduled session that passes one is refused before the engine call.
  A scheduled reply without `--source-id` is refused; every stamped scheduled command already names it (checked in
  `cs-triage-mail`, `cs-campaign-tick`, `cs-operator`).
- Permissions do not change. The four `draft-reply` allow rules cover the new options. `draft-delete` keeps asking.
  The raw `rpc drafts.*` denials stay. `--replace` therefore runs without a prompt, so the skill allows it only when
  the person asked for it.
- The executor grammar in `cs/operator_executor_tools.py` does not change. A test proves that it refuses each new
  option.
- Accepted command-line limits: `cs unanswered` prints a rewritten ID when the conversation is split. An ID containing
  a line break is unsupported for copying a printed command. `cs thread ADDRESS` prints the stored IDs.

Stamped files to change: `cs-customer/SKILL.md.j2` (person's section: choose the mail, own text, Cc, `--check`,
`--replace`, warnings, trash with `draft-delete HANDLE --commit`, which asks permission; the example at line 129 gains
`--source-id`), `AGENTS.md.j2` 195–196, `docs/ARCHITECTURE.md.j2`. Every skill change follows the three-host rule of
`docs/agent-skills.md`.

Docs to change: `docs/draft-lifecycle.md`, `docs/operator-observability.md` (section "Interactive source-corroboration
diagnostics"), `docs/log-diagnosis-workflow.md` 127–133, `docs/task-assignment.md` 38 and 170,
`docs/harness-backlog.md` 57, `README.md` 416–441, `docs/known-issues-and-solutions.md` (new incident),
`docs/active-context.md`, `docs/README.md`, `CHANGELOG.md`, and on `main` also `docs/interactive-reply-source.md`.

## 4. Milestones

Evidence lives in `~/.local/state/codex-evidence/person-reply-20261223/` (mode 700), called `$EV`. Workers commit by
explicit path on their branch and do not push.

### Test environments, run and verified on 2026-12-23

Engine, with the Python packages of the deployed release:

```bash
python3.12 -m venv $EV/tv
$EV/tv/bin/pip install pytest pytest-asyncio pytest-xdist jsonschema
echo /home/mrcalld/releases/hosted-engine-0.1.57.dev83-3ba8d3b55876/venv/lib/python3.12/site-packages \
  > $EV/tv/lib/python3.12/site-packages/zz_release.pth
cd /home/mal/worktrees/mrcall-desktop-person-reply/engine
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$PWD $EV/tv/bin/python -m pytest -q -p no:cacheprovider -W ignore -n 4 \
  tests/assignments/test_scheduled_reply_generation.py tests/assignments/test_mailbox_caller_journey.py \
  tests/assignments/test_personal_flat_reply_generation.py tests/assignments/test_person_request.py \
  tests/mailbox_drafts tests/assignments/test_operator_mcp_prepare.py \
  tests/assignments/test_operator_mcp_send.py tests/operator_mcp
```

On `64ea534d` this gives 234 passed and **48 failed**, before any change. M0 gives `test_person_request.py`,
`test_operator_mcp_prepare.py` and `tests/rpc/test_exact_drafts.py` the synthetic mailbox fixture that
`test_mailbox_caller_journey.py` already uses, so all three are green before E1 starts and gated at zero failures
from then on; most of their failures opened a real mailbox that the fixture lacked. The remaining failures, in
`test_operator_mcp_send` and `test_read_contract`, stay a saved list compared by test ID and exception message, not
by ID alone. Every fail-first test asserts the specific cause it reproduces, never an infrastructure error.
`test_mailbox_caller_journey.py` passes and drives the operator MCP route with a synthetic mailbox, so MCP proofs go
there.

RPC contract check: `npm ci --ignore-scripts` in `app/`, copy `src/main/oauthSecrets.example.ts` to `oauthSecrets.ts`,
then `ENGINE_PYTHON=$EV/tv/bin/python CS_KERNEL_ROOT=<cs-kernel checkout at ba79cc13> npm run test:rpc-contracts` with
`PYTHONPATH` on the engine. It passes on `64ea534d`. `npm run inventory:rpc` regenerates the file.

Kernel: `uv venv --python 3.12 $EV/kv && uv pip install --python $EV/kv/bin/python -e .`, then `$EV/kv/bin/python
tests/test_interactive_draft_continuity.py` and `test_draft_source_logging.py` (both pass on `v0.76.1`). The full gate
`bash tests/run.sh` builds its own environment and needs the Git tags. On `v0.76.1` one test fails here in five runs
of five, at machine load 10 to 30: `test_operator_executor.py::test_timed_out_effect_reaped_not_retried`. It allows
every child process 1 second, and importing the command alone takes 0.5. The first child held the run before the
effect under test. M0 repeats it on a quiet machine. If it still fails, limit the 1-second timeout to the effect call
in a separate commit, because D4 needs a green gate at the tag. The kernel's GitHub gate is red on every recent run,
`v0.76.1` included, so the local gate is the evidence; add a repair of that workflow to `docs/harness-backlog.md`.

### M0. Baseline (lead)

1. After a fresh reviewer approves this plan, commit it alone. Create the worktrees: `git -C
   /home/mal/hb/mrcall-desktop worktree add -b person-reply /home/mal/worktrees/mrcall-desktop-person-reply
   origin/main` and `git -C /home/mal/hb/cs-kernel worktree add -b release/v0.77.0
   /home/mal/worktrees/cs-kernel-person-reply v0.76.1`.
2. Give `tests/assignments/test_person_request.py`, `tests/assignments/test_operator_mcp_prepare.py` and
   `tests/rpc/test_exact_drafts.py` the synthetic mailbox fixture that
   `tests/assignments/test_mailbox_caller_journey.py` already uses, so all three are green on `64ea534d` before E1
   starts. They are gated at zero failures from then on.
3. Save the baseline failure lists of both suites in `$EV`, comparing any other already-red test by test ID and
   exception message, not by ID alone.
4. The initial base checkout is `64ea534d`. Section 5 states the rule that keeps it current.

### E1. Source, addressing, copied people (engine worker)

Files: `services/person_request.py`, `services/operator_reply_generation.py`, `services/mailbox_drafts.py`,
`operator_mcp/effects.py`, `email/imap_client.py`.

- `person_request`: add `reply_target(row)` and the answerable rule. `from_row` and `matches_row` accept a certified
  row that has its original, and bind to the reply target. A row without markers whose sender's local part is
  `posta-certificata` is `certified_original_unavailable`.
- `reply_fields`, `preflight` and `existing_for_source` use the reply target. `effects.send` (line 186) finds the
  source by it, or MCP could not send a draft that answers certified mail.
- **Findings of the independent review of `3ba8d3b5`, both confirmed in source:**
  1. Line 121 keeps Cc only when `client_id == "desktop"`. The MCP route uses the client's own ID, so a person's MCP
     draft loses Cc. Use `person_request.active() is not None`.
  2. `copied()` excludes the primary address and the declared aliases only. Exclude
     `identity.user_addresses(actor.mailbox_address)`, which also covers the profile's other mailboxes.
- One malformed entry empties the whole Cc list under the strict parser of Python 3.12, without a report (1 stored
  mail on the support clone, 7 on the second clone). Parse strictly first. If that yields nothing and the header has an `@`, parse
  leniently, keep only complete addresses, once each, and warn `cc_read_leniently`. If nothing is readable, warn
  `cc_unreadable`.
- `_parse_message_bytes` line 486 keeps the first of several Cc headers. Repair it: join all of them. Only mail
  synchronized afterwards changes.

Tests, new file `tests/assignments/test_person_reply.py` plus the existing ones: Cc through the MCP route (in
`test_mailbox_caller_journey.py`), another mailbox of the profile in Cc, malformed and semicolon-separated Cc, two Cc
headers, certified source, receipt, envelope without original, old envelope without markers. All fail on `64ea534d`,
except that the two envelope cases fail only by their cause name. The wrapped-row assertion in
`test_person_request.py` changes to the new contract.

### E2. The person's reply (engine worker, after E1)

Files: new `services/person_reply.py`; `services/mailbox_reply.py`, `services/operator_reply_operations.py`,
`services/operator_reply_context.py`, `services/operator_reply_generation.py`, `services/mailbox_drafts.py`,
`services/mailbox_draft_mime.py`.

- `mailbox_reply.compose` hands a request without scheduled origin to `person_reply.compose`. The scheduled code stays
  as it is, and `snapshot()` is not changed, because MCP uses it too.
- Order: choose the source; look for a draft on it, or verify the `--replace` handle; build the context; return if
  `check`; obtain the text; write. No model call happens before the draft lookup.
- `check` skips the pending-receipt recovery in `MailboxDrafts.preflight` (`_source_safe`, `_legacy_safe`): it reads
  pending operations without recovering them, so it writes nothing.
- Context for the model: the source with its full plain text, which covers a bare forward, and the other mails without
  their quotes. HTML is not included; a mail that has only HTML is converted to text with the standard library parser.
  A source text over 65,536 bytes is cut and reported. Other mails are added from the newest until 100 rows or 196,608
  bytes. Certified rows other than the source are left out and counted.
- `ReplyOperations` gains a person's mode. The two rechecks compare the source and the instructions, not the other
  mail. `check_mailbox_write` keeps the source check, and skips the correspondence check, plus the instruction check
  when the text is the person's own. After the write the thread is read again for `newer_messages`.
- Generation for a person has its own prompt: answer `context.source`, even if later mail exists; always write the
  body; put doubts, missing facts and required escalations in `reason` and `missing_facts`, never in the body. It
  states adaptive reasoning with effort `low` and `max_tokens` 16,384, because a formatted request gets no reasoning
  limit and shares the cap (`llm/request_shape.py`). It accepts the JSON object inside one code fence. The scheduled
  and MCP generation request retain their existing contract.
- Replace: `MailboxDrafts.update` gains a whole-body option that turns a multipart draft without attachments into
  plain text. To, Cc, subject and body are replaced. Bcc is kept and shown.

Tests that must fail first on `64ea534d`: 101 rows; HTML over the limit; HTML-only source; certified mail elsewhere;
mail arriving during generation; `needs_review` with doubts; bare forward, whose text must reach the model; own text
with no instructions published and the model patched to fail when called; draft present on each route; one malformed
unrelated draft and one malformed draft on the same source; draft appearing meanwhile, with `unsaved_body`;
`--replace` on plain, multipart, attached, gone and foreign drafts; `check` with no operation row, no model, no
write, and the stores byte-identical before and after; cut-off answer; every cause of section 1.

Additional coverage, which may already pass: named older mail; two participants; reasoning after the text; the
reasoning setting and its budget reservation on both providers; the exact `v0.76.1` request. Reasoning without text is
already covered by the `empty` case, because the fixture puts a reasoning block before every answer. All scheduled
tests pass unchanged.

### E3. Interface, documentation, CI (engine worker, after E2)

`rpc/draft_actions.py` (docstring signature and required list), `rpc/methods.py` (capability), `docs/ipc-contract.md`,
`docs/rpc-contract-inventory.json`, `docs/mailbox-drafts.md`, `engine/docs/features/mailboxes.md`, both
`active-context.md`. The workflow `reply-generation.yml` also runs the new test file.

**Kernel package inside the engine release.** The deployed `cs_kernel 0.51.0` is a local build of kernel `main`. Its
`operator_read.py` exists in no commit, its staging folder is gone, and neither `v0.51.0` nor `v0.76.1` contains that
module, which the operator MCP imports. `dev84` therefore carries the same installed package, byte for byte, and the
environment above tests with it. CI keeps `3e393c4` as a second combination. Replacing that package is a separate
release: add it to `docs/harness-backlog.md`, together with the missing `cs.operator_import`, which
`services/operator_rule_proposals.py:251` imports.

**Gate E**: a fresh reviewer for E1 to E3. The reviewer who returned REVISE on commits `4320299a` and `3ba8d3b5`
checks the repairs of E1 (acceptance 8). No other engine receives them before both are APPROVED.

### K1. The command (kernel worker, parallel with E1 to E3)

Files: `cs/interactive_draft.py`, new `cs/reply_refusals.py` (cause to sentence and next step), `cs/cli.py`,
`cs/observability_causal.py`.

- Delete `source`, `_body`, `_compare_source_body`, `_same_source_body`, `_source_observe`, `_SOURCE`, the person's
  recovery branch and the person's use of `_bound_source`. The table `mailbox_reply_sources` stays unread. The
  scheduled branch keeps its guard, its modes and its recovery. `gmail_archive.thread_with` keeps its unused
  `thread_root`/`thread_since` arguments; cleaning them up is not needed here.
- A person's request makes two calls: `system.capabilities` and `drafts.compose_reply`. `own_addresses` carries
  `settings.self_email_set`.
- Logging: a new check `person_reply` in the registry, layer `source`, method `draft.prepare`, with the causes of
  section 1. Each refusal emits one ERROR with cause, `detail` name and thread. A later
  `draft_preparation/review_prepared` on the thread still clears it. `--check` emits INFO only. Keep the names
  `draft_source_body` and `draft_source_identity` readable, not emitted: one retained event uses them, and an unknown
  name would be counted as a damaged log.

Tests: the four cases of the brief, each reaching exactly one engine call, and failing with exit 3 on `v0.76.1`; one
test that makes Gmail, `authored_plain` and `emails.list_by_thread` raise; each cause with its sentence, next step,
exit code and event, seen through collector and inbox; a cause unknown to the kernel printed as it is; an engine
without `person_reply`; the executor refusing the new options. In `test_interactive_draft_continuity.py` and
`test_draft_source_logging.py`, replace the tests that require the refusal. Update lines 286 and 1443 of
`tests/run.sh` to match.

### K2. Skills, documentation (kernel worker, after K1) and K3. Measurement tool

K2 is section 3. K3 is section 6; its `before` part can start at M0, because it needs `v0.76.1` only.

**Gate K**: fresh reviewer, after `bash tests/run.sh` and a check of the engine's real example results (E2 writes one
JSON per outcome to `$EV/contract/`; the kernel test reads a copy without real data).

### R1. The collector starts again, printed next steps can be run, a scheduled run goes on (kernel worker, `v0.77.1`)

Acceptance items on `cs-diagnose` need a collector that runs. On both clones it had stopped, because the state of one
component had passed the limit of 256 KiB for one stored value. `v0.77.0` prints the next step of `cs draft-reply`
under the display name of the clone, which is not a command. The review gained a field in this milestone, and the
scheduled run refuses a review with a field that it does not know. The same refusal was older for the error fields of
the review and for an open company assignment, so one of them stopped a whole run and nobody was answered.

Files: `cs/monitor.py`, `cs/monitor_evaluate.py`, `cs/monitor_store.py`, `cs/monitor_cli.py`,
`cs/operational_inbox.py`, `cs/review.py`, new `cs/invocation.py` and the messages that use it. For the scheduled run:
`cs/operator_inventory_material.py`, `cs/operator_inventory_view.py`, `cs/operator_workset.py`,
`cs/operator_health.py`, `cs/unanswered.py`, `cs/campaign.py`, `cs/cli.py` and four templates. For the report of a
run that stops: `cs/operator_recovery.py`, `cs/operator_executor.py`, `cs/operator_executor_tools.py`,
`cs/operator_discovery_receipt.py`, `cs/operator_notices.py`, `cs/operator_diagnostics.py` and
`cs/observability_causal.py`.

- **What it deletes.** Problems not seen again for 30 days leave the inbox. When the store passes three quarters of
  64 MiB, the oldest rows go, first of `seen`, then of `incidents`, then of `events`. When a component's state passes
  its limit, the oldest open stages and failures go, the newest failure of every kind last, and the gap
  `observer-capacity` records it. Logs, mails and drafts are not touched.
- **What it saves.** `observed_sequence` in a component's state is the position of the last event that the state has
  seen. A scan that stops early continues from there, and a state without it starts from the oldest retained event.
  `inbox_written_at` in the record of the last scan is the time of the last written inbox.
- **What a person sees.** `cs monitor status`, `cs review` and `cs-diagnose` report an inbox older than one hour.
  `cs review --json` carries that line in `problem_collection`.
- **What a scheduled run does when a part cannot be read.** It goes on with the parts that were read and names the
  failed one. It holds a conversation when the missing part could hide that a person answers it. The table is in
  [operator runtime](../operator-runtime.md#when-a-part-cannot-be-read). The run still stops without the list of
  drafts.
- **What a stop leaves.** Without the clone's own records any conversation could belong to a person, so the run
  answers nobody. It then ends with exit 1 and the notice `local_state_unreadable`, at every tick. The open problem
  closes by itself with the first run that completes, also when that run could not tell who owns one conversation.
  A program that watches the schedule sees the exit code, and can tell the operator.

Verification: the first scans on the stored state of both clones, loaded into memory from a read-only store, until the
inbox has caught up; a next step run exactly as printed in each clone's folder; the real review payload of both clones
accepted by the scheduled material check; a test that publishes the output of the real `cs tasks --json` and
`cs review --json` with each part of the review failing, and takes the names of the top-level fields from the review
code; the real supervisor with a damaged records file, which fails at every tick, is mailed once a day by the program
that watches the schedule, and is reported as working again after the repair; the full gate.
The live checks before and after the installation are in the `v0.77.1` section of `CHANGELOG.md`.

**Gate R**: a fresh reviewer on the frozen release commit, before publication. The first review, on `c31d203`, returned
REVISE: the scheduled material check refused `problem_collection`, which would have stopped every scheduled run. The
repaired commit, which also holds the older gap of the same check, went back to that reviewer. The second review, on
`49c77a8`, returned REVISE with one blocking finding: a run that could not read the clone's own records held every
conversation and ended as completed, so nobody would have known. The third review approved `feafef4`, which repairs it
and is the public tag. The results on both clones are in the `v0.77.1` section of `CHANGELOG.md`.

The approved commit also renews two records that bind template texts to a review, because no gate had reached the
steps 63 and 64 that compare them: `tests/fixtures/mailbox-guidance.json` for four templates of this release, and
`tests/fixtures/reviewed-stripe-recovery-guidance.json` for the sentence of `cs-stripe` that `main` corrected on
2026-11-30 (`66bd3f7`). The reviewer read these texts too.

### R2. The thread ID goes to the engine as typed (kernel worker, `v0.78.1`)

The kernel normalised a typed thread ID before the request. It undid an HTML escape, removed a line break and decoded a
MIME word. The engine finds a mail under the ID it stored, and reads only `<ID>` and its escaped form as one. For an
escaped ID inside brackets, two IDs separated by a line break and a MIME-encoded ID, a person was told that the thread
holds no mail to answer.

Files: `cs/interactive_draft.py`, `cs/reply_refusals.py`, `docs/draft-lifecycle.md`, `tests/test_person_reply.py`.

- The request and printed next commands carry the typed ID with outer whitespace removed. The request key and the diagnostic records keep the
  normalised form, so a draft under one form still clears the refusal under another. Scheduled replies are unchanged.
- `cs unanswered` prints the normalised form when that key splits a conversation. It is also the identity in the
  scheduled run and in the keys against double sending. The refusal for a thread without an answerable mail names
  `cs thread ADDRESS`, which prints the stored IDs. This and copying an ID with a line break are accepted limits.

Verification: seven stored forms, each with and without `--source-id`, in `tests/test_person_reply.py`; 12 of the 14
fail on the old line, and all pass against the engine's own code. Commit `89e430e`, reviewed and approved with
`v0.78.1`.

### E4. Mail across profile mailboxes and closure of answered tasks (engine, dev91)

`services/person_request.py`, `services/person_reply.py` and `operator_mcp/effects.py` implement the source and copy
rules of section 2. `services/person_reply_operations.py` recognises the same request through another copy. The
receipt establishes the MCP send source, and the foreign-reference and ambiguity checks remain.
`tests/assignments/test_person_reply_every_mailbox.py` exercises these cases.

`workers/task_answered.py::close_answered_tasks` closes the tasks of provably answered conversations. It runs after
mail sync in `services/sync_service.py` without a model call. It judges all open ordinary tasks using valid thread IDs,
Message-IDs and In-Reply-To links from active mailboxes. A nonautomatic own reply to someone outside the profile must
be newer than the task's creation, last reopening and all stored mail requiring an answer. Missing or switched-off
source mail, unusable dates, unresolved malformed identifiers and different senders under the same Message-ID leave
closure unproven. Removed mailboxes supply collision evidence. The guarded write rejects intervening stored changes.
Only mailboxes successfully synced can supply closure evidence. The paid detection retains its recipient fallback for
standalone mail, and the paid reanalysis may close a task that the model judges answered. An answered task that stays open is an accepted limit, and sending never waits for closure.
`tests/workers/test_task_answered.py` covers the closure and refusal cases.

### R3. Scheduled read outcomes (kernel, v0.78.2)

For the ordinary Claude scheduled run, `cs/operator_read_notices.py` records refused or failed reads, including
allowed RPC reads, with their reason and conversation when known in `read-notices.json`. The rule fails the run
for an effect on the same conversation without a proven read of it. An unresolved effect target can also fail the
run. Required discovery, inventory and other failure checks remain. Receipt authentication and unresolved effect
targets are harness gaps. Skipping agent startup for an empty scheduled run is outside scope.

## 5. Release, deployment, verification, rollback

### Delivered state, 2026-12-25

Both clones run the public kernel `v0.79.0` at
`515198fd6ae8024b74fa4c5d00c4521f74752fcc`.
All seven hosted engines run `0.1.57.dev94` at
`cfcb2b4d30fcd8d75dac2d38f62e1e073c9fe94c`.
Delivered reply acceptance passes on both clones. The separate final review approves all ten
acceptance points on 2026-12-25 at 13:04 UTC.

D1 to D8 below retain the release and verification instructions. The incident record of the meta-repository,
`docs/known-issues/2026-12-23-person-reply-refused-by-source-comparison.md`, holds the evidence of both clones.

| Step | State | Evidence and remaining checks |
|---|---|---|
| D1 | Done | All seven engines run the dev94 build named above |
| D2, D3 | Done | Both clones pass checks and live drafts on `dev86`, with one generated draft each on `dev87`. Certified mail has synthetic coverage only |
| D4 | Done | `v0.77.0`: public tag `1dfeca58`, gate at the tag, FULL on both clones before publication and on the installed package |
| D5 | Done | The original measurement and live draft acceptance pass on both clones. The measurement also covers 131 further threads on one clone and 158 on the other |
| D6 | Done | In the 24 hours after its preparation is on again, `YZNI…` makes 19 paid model requests, against 319 to 362 a day from 17 to 23 December; 12 mails pass extraction and none fails for a missing identity block. `ZwpL…` makes none, before and after: its mailbox refuses the login. The check counts paid requests in the service journal, because no clone can read the USD spending of `YZNI…`; at the USD 0.013 measured for one extraction request, 19 requests are about USD 0.25 |
| D7 | Done | Merge `62913fd8`, approved. `901be594` and `67192355` contain the release branch corrections. The complete gate at `feafef4a` covers the merge |
| D8 | Done | On dev94 with kernel `v0.78.2`, the installed commands accept 20/20 and 67/67 stored conversations, including all seven dev93 refusals. Each clone passes real Outlook, older-participant and supplied-text/Cc draft creation, readback and Trash, including explicit replacement of the supplied-text draft, with Sent unchanged. Both pass a controlled foreign Reply-To delivery and task closure; test mails are trashed. Installed FULL on `v0.79.0` also passes on both clones: `unanswered` exits 3 for incomplete assignment authority, with four selected, no new Sent or Drafts, and 50 and 45 accepted checks respectively (five verified existing drafts on the latter). Controlled evidence is in `release94/accept94.txt`, `proof94.txt`, `proof94-clean.txt` and `upgrade-v0.79.0/full-*.txt`. With `v0.79.0` and dev94 each clone also answers a mail that its own mailbox sends to itself with a foreign Reply-To, as a contact form does: draft, delivery and task closure pass and the test mails are trashed (`release94/proof-own94.txt`, `proof-own94-clean.txt`). The separate final review approves the delivery |
| D9 | Done | Engine dev93 implements foreign Reply-To, identifier extraction, bounded References and tolerance of individually unreadable draft headers (requirements 10 to 12). Dev94 supersedes it and both clones pass the repeated acceptance |
| D10 | Done | Engine dev94 isolates the short legacy lookup deadline, retries Drafts on fresh connections and warns a person when a new reply may duplicate an unreadable draft. The 80-read live probe improves from 76/80 on dev93 to 80/80 on dev94. Compared with dev93, the complete engine-suite report has 40 additional tests and no newly failing tests, with 411 previously failing/error test names. All seven engines run dev94 and complete 15-minute observations. The first four roll back to dev93, the remaining three to dev92; both rollback paths pass on a throwaway engine. All five branch checks and the main reply-generation check pass. Main workflow-file scanning fails with GitHub Not Found; the Python and JavaScript checks pass |

No restart between 23:30 and 00:15 UTC. The scheduled runs of both clones are on, drafts only; the active context of each clone names their hours. The base checkout
`/home/mrcalld/mrcall-desktop` must track `main`. After every push
to `mrcall-desktop` main, fast-forward the base checkout — `sudo -u mrcalld git -C /home/mrcalld/mrcall-desktop pull
--ff-only` — before the next 00:00 UTC reconcile, or all seven engines restart onto it anyway. A missed pull does not
undo a deployment: every engine comes back on its own drop-in.

**D1. Build `dev84`.** Merge the engine branch to main, push, pull the base checkout (M0.4), tag
`hosted-engine-0.1.57.dev84`. Do not change `engine/pyproject.toml`: a change would make the reconcile reinstall the
base environment. The proper build exists: `~/.local/state/codex-evidence/memory-list-20261217/build_release.sh OLD
NEW TAR COMMIT EVIDENCE`, run as root with OLD = the `dev83` directory and NEW =
`hosted-engine-0.1.57.dev84-<commit12>`. Use a copy in `$EV` with two changes: the import check asserts `person_reply`
and the new parameters; and the scripts in `venv/bin` get their first line rewritten to NEW, by writing a new file and
renaming it, because the copy is hardlinked. In `dev83` those scripts still start `dev81`. Then test the built release
itself: copy `engine/tests` and `pyproject.toml` to an empty folder, and run `$EV/tv/bin/pytest` there with
`PYTHONPATH` on NEW's `site-packages`. Run from the worktree, the tests would import the worktree's code instead
(verified).

**D2. Support clone** (`9nXe…`), with `switch_unit.sh UID OLD NEW dev84 EVIDENCE` from the same directory. Verify: unit
active, no automatic restart, `ExecStart` names NEW, `person_reply` 1, other capabilities unchanged, no new kind of
error in 15 minutes. From the kernel worktree, run inside the clone folder: `--check` on five threads, one generated
draft and one own-text draft, read back and trashed (section 6).

**D3. Second clone production** (`Gn9I…`), after D2 passes. Before: confirm no `--voice-config` in `ExecStart` and no
listener on 8787. If a listener exists, require `calls_available: true` from `http://127.0.0.1:8787/healthz`
immediately before the restart, and the same afterwards. Do not enable it. After the switch, the D2 checks, plus:
`ws.sock` and `operator-mcp.sock` listen, and `https://desktop.mrcall.ai/operator/<uid>/mcp` answers 401. One
generated draft must succeed here before the kernel is released. Nothing in
this delivery writes to a live profile database: the two old certified envelopes stay unwrapped, and neither can be
answered without that repair. Certified mail is therefore proven by synthetic tests only. This is the certified-mail limit of brief
acceptance 6. The two envelopes get one backlog entry in `mrcall-desktop/engine/docs/harness-backlog.md`, as separate work.

**Rollback of an engine**: delete the one drop-in that the script added (its path is in the evidence), `systemctl
daemon-reload`, restart. No migration is involved. Operations written by `dev84` stay readable: the table does not
change.

**D4. Kernel `v0.77.0`** follows `docs/release-procedure.md`: release commit, tag, gate at the tag, post-tag commit,
sweep, publish `release/v0.77.0` with the tag. `main` has unreleased parts, so the tag claims no integration. Tier
FULL on both clones, run on the frozen commit before publication. Clones: `cs update --pin v0.77.0`, `uv pip install
-r requirements.txt`, `cs update`, `requirements.lock`, `cs verify-install --json`, `cs whoami`, commit by path, push.
Never `pip`. Rollback: `cs update --pin v0.76.1` and the same steps; `v0.76.1` works with `dev84`. After D4, roll back
a clone before its engine, because `v0.77.0` refuses a person's request on an older engine.

**D5. Acceptance** 5 and 6 on both clones (section 6). Only then D6.

**D6. The other five engines**, one at a time, 15 minutes apart. From `dev81`: `C06x…`. From `dev16`: `YZNI…`,
`ZwpL…`, the staff peer engine, then `HxiZ…`.
- `dev16` to `dev84` changes 136 files and adds no database migration. It brings the role table that is downloaded to
  `<profile>/model-table`, the retirement of saved models without a price, and an automatic memory pass. That pass
  runs only where `AUTO_UPDATE_ENABLED=y`: `YZNI` and `ZwpL`, both already capped at USD 5 a day. The upgrade raises
  neither cap and starts no paid loop that is not already running.
- No `.env` changes. After each start run
  `~/.local/state/codex-evidence/saved-model-retirement-20261217/model_cleanup.py evaluate`. Use `apply`, which makes
  a backup, only for a profile where a role cannot run.
- `HxiZ` has no drop-in for the release. Change `INTERPRETER` in
  `/etc/mrcalld/tenant-exec/<uid>` to NEW's `venv/bin/zylch`, run `mrcall-tenant create <uid>`,
  restart. The base checkout must be current first, since `create` can start a reconcile. The rewritten first line
  from D1 is essential here, or it would run `dev81`. Rollback restores the declaration, then the same two commands.
- Known noise before the change: the `ZwpL` mailbox login is rejected; `YZNI` and `C06x` log budget refusals. Read the
  first day's spending of `YZNI` and `ZwpL` 24 hours later.

**D9. Engine `dev93`.** Order: this plan, the code in `mrcall-desktop`, its review, the built release, the engines, then
acceptance 3, 5, 6 and 10.
- One new nullable column on the stored mails holds `Reply-To`. The engine adds it at its start, as it adds every other
  column. No stored row is rewritten. `dev92` ignores the column, which the way-back test proves on the built release
  before anything is published.
- The sync stores Message-ID as `dev92` does and recognizes stored mail by it. The code reads the identifiers out of the
  stored text at use. A test runs the same sync again after an upgrade from `dev92` and after the way back: row IDs and
  row count stay the same.
- Stored mail has no value for `Reply-To`. The engine reads the header of the answered mail from its mailbox when a
  person asks, once and with a short time limit. A failure becomes a warning. When the person names no mail, stored mail
  from our own addresses is read in this way only if the conversation has no other mail to answer, the newest three at
  most: every reply that we ever sent is such a mail.
- Measured on both clones on 2026-12-25, over 2,570 conversations: ten stored thread IDs hold text around identifiers,
  one of them with more than one outside sender. Stored conversations are therefore not rebuilt. A key that is no
  identifier and joins different conversations gives a list of its mails when the person names none.
- The installed kernel stays `v0.78.2`. If a guard of the kernel stands in the way, the release waits for a kernel change
  on both clones.
- The built release is driven by the clones' own commands on a throwaway engine. The full engine suite must show no
  failure that `dev92` does not have.
- The release of an engine moves to one drop-in with a fixed name, because the name that grew with each release has
  reached the limit of the file system. It is the last in the sort order. The way back rewrites the same file.
- The two personal-use accounts change first, then the second clone production and support engines. The other three follow after acceptance 5, 6,
  7 and 10 on both clones, with the outcome of a scheduled run for a foreign `Reply-To`. Each is watched for 15 minutes, and the release that really runs is read back after each start
  and after the nightly run. `Gn9I…` does not restart between 05:30 and 06:45 UTC, nor any engine between 23:30 and 00:15 UTC.
- Rollback: `dev92`, with the same script in the other direction.

**D7. Integration in kernel `main`** in a separate worktree: merge `release/v0.77.0`, resolve
`docs/draft-lifecycle.md`, rewrite `docs/interactive-reply-source.md`, run `bash tests/run.sh`, review, push.

**D8. Closure**: `doc-end` in both repositories, incident entry with both releases, operational pin marker, release
identities in `mrcall-desktop/docs/remote-backend.md`, separate final review through the final-user path. Nobody
writes "resolved" before acceptance 1 to 10 pass on both clones.

## 6. Measurement and live drafts

**Tool**: `scripts/person_reply_measure.py` in the kernel, not packaged. It holds no company data and prints counts
and causes only. Three commands, each run in the clone folder with `--dir $EV/<clone>` (mode 700):

- `select`: pages `emails.list_inbox` for each active mailbox and samples up to `--count` threads per mailbox (default
  50), spread across its history. It selects mail from outside that is not automatic or from an own address. It writes
  thread and mail IDs with mailbox number and the several-senders and certified flags. The list is written once.
  `after` reports counts by mailbox.
- `before`: run with a `v0.76.1` environment. It calls the real `source()` with settings copied to a temporary state
  directory: a copy of `cs.db`, and a separate event store. It only reads Gmail and the engine. It records the
  exception text or the diagnostic cause per thread. Compare the modification time of the clone's event store before
  and after.
- `after`: calls the installed `cs draft-reply --check` on the same list, and records exit code and cause. It fails
  when a cause is not in section 1, or when `draft_exists` names a draft that is not there.

**Acceptance 5** passes when `after` shows accepted causes only, each listed by thread in `$EV`. Reports carry counts
per cause, never addresses or subjects.

**Live drafts (acceptance 6)**, chosen from the private list by structure, not by reading customers' mail into a
report:
1. Generated reply to an Outlook mail: a thread that `before` refused for its quote format.
2. Generated reply to a participant who did not write last: a thread with the "several senders" flag, with
   `--source-id` on the older one. If the 50 hold none, search the newest 300.
3. Own text and Cc: `--body-file`, with `--cc` set to the clone's own second address, read from its manifest.

The certified-mail case has synthetic coverage only (D3).

Read each draft back twice: `cs rpc drafts.get`, and independently from Gmail's Drafts folder with the clone's own
IMAP reader. Compare To, Cc, subject, `In-Reply-To` and the hash of the body. Repeat case 3 once without `--replace`
(exit 3, draft unchanged) and once with it. Then `cs draft-delete HANDLE --commit`, and confirm that the draft is in
Trash and that Sent has no new message. Two generated replies for each clone cost well under USD 1.

## 7. Risks, and what stops a deployment

Scheduled draft preparation for conversations spanning two mailboxes is owned by
`mrcall-desktop/docs/briefs/2026-12-24-scheduled-mailbox-scope.md` and the matching execution plan.
Until that delivery, the scheduled operator must hold cross-mailbox conversations. Existing assignment checks hold
conversations with unproven scope, and the daily mail names the holds. A person's reply to them is in scope. Replies
from a colleague's address that is no mailbox of the profile, and skipping agent startup for an empty scheduled run are
outside scope. The colleague-address case needs its own plan.
The [harness backlog](../harness-backlog.md) records remaining defects. The open answered-task and command-line
limits in sections 3 and 4 are accepted.

| Risk | Handling |
|---|---|
| The reply model on OpenRouter returns text that is not the requested object | D3 proves it before the kernel release. If it fails, repair the engine and build `dev85`; do not release the kernel |
| A person's change alters scheduled replies | Separate module, preservation of scheduled generation and effect checks, and a test that compares the scheduled model request with the one of `64ea534d` |
| Two drafts on one mail | Lookup before generation and again in `create`; an unreadable folder is read again on a new connection, then warns a person and refuses a scheduled run |
| `--replace` loses a person's edits | Only with the exact handle; the old draft stays in Trash |
| Certified format from real providers differs from the standard | No real envelope is touched in this delivery; synthetic tests are the only proof, and the two real envelopes are tracked separately |
| Six engines share company stores with older releases | `dev81` and `dev16` already share them; no store change in `dev84` |
| Drop-in file names grew with every switch, to 244 of 255 characters | From `dev93` one drop-in with a fixed name, last in the sort order, holds the release; the script refuses when another file sorts after it |

**Stop and roll back the engine** when: the unit is not active after 90 seconds or restarts by itself; a capability
disappears; `ws.sock` or the MCP socket does not answer; a new kind of error appears; a draft goes to a wrong address;
anything appears in Sent except the exchanges between our own addresses. **Do not release the kernel** when any thread shows a cause outside section 1, a draft exits
non-zero, or a refusal is missing from the problem inbox. **Do not continue with the five engines** until D5 passes on
both clones. A gate that fails is repaired and repeated; it does not end the assignment.
