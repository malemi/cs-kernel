---
status: active
created: 2026-12-25
brief: ../briefs/2026-12-25-more-customers-per-run.md
---
# More waiting customers per scheduled run: execution plan

## Delivered state, 2026-12-25

M1–M5 are delivered in the public `v0.79.0` tag
(`515198fd6ae8024b74fa4c5d00c4521f74752fcc`). Kernel gates pass, both
clones install it with `operator_workset_limit = 4`, and the installed and
lock-rebuilt payloads match the 179 package files. Installed FULL passes on
both clones: all tested read conditions hold, with `unanswered` exiting 3 for
incomplete assignment authority, four selected positions, unchanged Drafts
and Sent, and 50 and 45 accepted checks (five existing drafts on the latter).

Release-order exception: the tag precedes FULL so that collaudo runs against
the exact installed public release, before any scheduled run uses it.

At the 25 December checkpoint M6 is active. The first scheduled runs on this
release begin at 14:50 UTC on 25 December and 06:00 UTC on 26 December. The
checkpoint has no verdict for either run. The rollback target is the verified
installation baseline `v0.78.2`
(`a2906edb80f4c633f298e41e8742e1217524fe14`). A rollback of the initial
installation restores both clones cleanly; the installed-release recheck
and ordinary-run acceptance remain separate.

## Ordinary-run acceptance, 2026-12-31

Both clones now run v0.81.0 with engine dev96. The five ordinary runs on
31 December exit 0 with four selected conversations each. Preparation is
faster. The first subscription run uses four untouched earlier reservations.
Three waiting tasks with early rotation tickets receive places in the 08:00
run. Two yield drafts and one needs a human decision. The fourth waiting
task remains deferred after its earlier selection on 28 December. Started
attempts rotate to the tail. The API-key clone creates one draft in the
10:50 run. All three drafts are confirmed by mailbox readback. One draft
requires correction or confirmation of a promise before sending.

The observed inventories preserve 30 earlier open tasks and six identical
drafts on the subscription clone, with two additional tasks and two new drafts.
The API-key clone preserves 45 earlier tasks and nine identical drafts and
adds one draft. Its primary Sent inventory is unchanged across the 10:50 run.
The subscription clone lacks equivalent paired full Sent evidence.

The assignment-read qualification persists. M6 remains open for every named
obligation, per-conversation research, complete no-effect and preservation
proof, and verified delivery of outstanding questions to people. The approved
partial-draft instruction change is absent from the installed tag.
See the [release acceptance](../../CHANGELOG.md#v0810-acceptance-2026-12-31).

The implementation and acceptance steps below define the delivery. Existing
tests remain gates. Use anonymized complete inventories for diagnosis.

## M1. Configurable limit and interruption recovery

- `cs/manifest.py`, `cs/config.py`, `cs/project_init.py`, `cs/templates/project/manifest.toml.j2`: declare, propagate and validate `operator_workset_limit`
  (strict 1–8, default 4); preserve existing clones and template defaults. Bind the limit in the owner/nonce-bound context created by `operator_recovery.py` and
  checked by `operator_health.py`. Reject tampering and mismatches; accept historical reservation sizes independently of today's setting.
- `cs/operator_workset.py` owns priority, exact root merging, reservation and cursor. Replace every two-place assumption, including failure payloads in
  `cs/cli.py` and `cs/unanswered.py`, `cs/assignment_cli.py --selected`, `cs/operator_read_outcomes.py`, `cs/operator_read_notices.py`, receipt and inventory
  consumers (`cs/operator_inventory_material.py`, `cs/operator_inventory_view.py`) and executor grammar. `cs-operator` and `cs-triage-mail` skill templates iterate actual selected positions in order and expose unfinished places.
  Search all consumers and tests for the old bound; keep host aliases linked to the one render.
- `reserve()` advances the cursor before work begins (399–410); `_stable` and revision aggregation (203–208,321–323) include changing metadata. Use a versioned
  cursor beside v1 (import order once, preserve v1 for rollback), with root-keyed age and service-turn order independent of revision hashes. Preserve age and
  unworked position across metadata/new inbound; attempted unresolved roots append to the fair-turn tail, even at limit one. Bind each reservation to limit,
  owner, nonce and observations. Persist and fsync one root/revision/nonce-bound attempt-start under cursor lock before first substantive selected command (assignment/
  root guards); refuse work if write fails. A killed started root rotates; untouched roots retain priority. Refactor `operator_executor_work.py::selected_roots` to validate each root; use native/Pydantic evidence before retention in
  `observability_retention.py` (`operator_recovery.py`, `operator_health.py`, `operator_executor_evidence.py`); superseded proof cannot settle new inbound. Unknown effects
  remain pending, never assume handling from task/draft creation. Keep strict whole-run health checks. Atomic cursor writes, nonce idempotency and recovery
  preserve never-worked priority and avoid replay of verified effects; no new public command.
- Red/green in `tests/test_operator_workset.py`: `test_default_four_and_configured_bounds`, `test_task_signal_fresh_slot_and_old_round_robin`,
  `test_contact_reads_leave_unattempted_siblings_in_front`, `test_kill_after_attempt_start_rotates_only_started_root`, `test_failed_roots_rotate_past_third_at_limit_one`,
  `test_metadata_and_new_inbound_preserve_wait_age`, `test_cursor_upgrade_and_limit_reduction`,
  `test_partial_root_evidence_persisted_before_retention`. In `tests/test_config.py`: `test_operator_workset_limit_manifest_and_settings_validation`.
  In `tests/test_operator_workset_cli.py`: `test_four_selected_positions_and_tampered_limit_refused`.
  In `tests/test_operator_read_outcomes.py`: `test_third_and_fourth_selected_read_receipts` (also tests the notices).
  The partial-root test covers retention and restart; a separate budget/timeout-specific partial-progress proof remains unverified. Exercise real subprocess paths and actual exit events, including no final result and invalid position. Extend
  existing default/rotation/idempotence cases and template/default gates in `tests/run.sh`.

## M2. Machine-owned tasks

- `cs/operator_workset.py::_inventory` excludes literal false before root/hold processing. `cs/review.py:330–332` filters false from assignment coverage while
  retaining task rows; `cs/cli.py::cmd_tasks` keeps raw totals. `cs/operator_inventory_material.py` and `cs/operator_inventory_view.py` retain bounded invalid
  flags as typed unknown/opaque raw references (no exclusion or authority), preserving raw digests and delivery of other valid rows; `operator_diagnostics.py`
  counts filtered conversation roots only. Preserve strict validation of every other field and existing source/authority guards.
- Red/green `tests/test_operator_workset.py::test_machine_tasks_without_roots_are_not_held`, `test_machine_tasks_do_not_hide_actionable_same_root`;
  `tests/test_operator_inventory_material.py::test_machine_task_root_does_not_expand_assignment_coverage` (28 machine records in the complete inventory),
  `tests/test_operator_inventory_material.py::test_invalid_action_flag_keeps_inventory_deliverable`. Include false with valid root, missing/invalid
  flags, unresolved actionable task and independently actionable overlapping mail; raw inventory stays complete.

## M3. Current human holds

- Reuse `cs/state.py`, `cs/review.py`, `cs/unanswered.py::_partition` and `cs/task_assignment.py::split_inbound` (798–817), `cs/operator_dossier.py:202`.
  Apply full review/discovery human records before reservation in `cs/operator_workset.py::_inventory`, including old task/draft-only roots. Distinguish dated
  `handled`/acknowledged closure covering latest proven inbound from active takeover/assignment. A later inbound reopens dated resolution; active ownership
  still holds until independently released, even after newer mail. Keep current dossier, assignment and effect checks; no scheduler writes to human ledgers.
  Unknown newest inbound cannot prove coverage or release; retain exact-root separation, owner scopes, incomplete-read holds and human report/history.
- Red/green `tests/test_operator_workset.py::test_review_human_hold_covers_task_and_draft_without_slot`, `test_new_inbound_reopens_dated_human_hold`,
  `test_active_takeover_holds_new_inbound_until_release`, `test_unverified_human_record_neither_suppresses_nor_authorizes`;
  `tests/test_operator_workset.py::test_report_keeps_covered_human_roots_and_reopens_new_revision`. Exercise real discovery and dossier, both dated closure
  and active takeover, mixed sources, same-address separate roots, foreign owner, ledger failure and unchanged effect guards.

## M4. Integration and release

Review each milestone before dependent work; review M1–M3 together, run `bash tests/run.sh`, verify actual scheduled CLI and rendered skills on all three hosts through both clone fixtures. Use existing
logs to prove counts and reasons without exposing customer data; add a blind evidence check under the log-diagnosis workflow. Reconcile
`docs/operator-runtime.md`, `docs/operator-observability.md`, affected CLI/manifest docs and active context, then run doc-end and final review. Follow [release
procedure](../release-procedure.md), including exact frozen commit, both clone checks and version sweep, tag tests and separately authorized publication. MINOR
(`v0.79.0` if next available): new field and selected-position range. Use read re-collaudo on both clones, because the number of live reads changes while effect
guards and permission surfaces are untouched; escalate to FULL before tag if implementation touches an invariant-4 escalation surface. Record tier and rationale
in CHANGELOG. Never incorporate unrelated unreviewed main changes in the released artifact.

## M5. Install the exact release on both clones

Use `install-kernel.sh --dry-run TAG COMMIT`, then `install-kernel.sh TAG COMMIT` under release
 authorization. Precedent: kernel `a2906ed`, `960c77d`, `fc8bd55`; second clone `8db215b`, `be9d13b`; support clone `b73a057`, `58a675c`, `da2d380`. Hold both tick locks
 (`<clone-state>/cs_operator.lock` for each clone) throughout, including recovery. Persist each original Git head, lock digest, original pause
 state and installer pause token before any pull/change. Establish both pauses, then patch the wrappers under lock before changing the environment: acquire
 lock before Python, move lock block before `diag()`, make `exec 9>"$LOCK" || exit 1`, remove `diag lock-skipped` (keep log); recheck pause. Drain legacy wrapper
 invocations. Review the identical change to `cs/templates/project/bin/cs_operator_cron.sh.j2` under M4,
 with subprocess tests `test_cron_lock_precedes_python_and_rechecks_pause`, `test_cron_failed_lock_open_inherited_fd_refuses` in `tests/test_operator_recovery.py`; preserve all other wrapper and
 settings content. The old-pin rollback keeps this shell-only ordering fix. No changes to cron schedules, auth, mode or campaigns.

In both clone working directories: verify remote tag/commit and baseline, pull fast-forward, set `[knobs] operator_workset_limit = 4`,
`cs update --pin TAG`, `uv pip install --python .venv/bin/python -r requirements.txt`, refresh installed `cs update`, regenerate the lock and prove lock-only
rebuild. `cs verify-install --json` proves actual bytes and commit in both interpreters/rebuilds; check rendered skills/aliases, wrapper lock order, unchanged
permissions, settings, draft mode, `cs whoami`, architecture and active-context claims and mandatory version sweep. Commit explicit changed paths and push
both clones only after verification; persist each deployed Git revision in journal/receipt. Update operational-pin marker after both. Restore installer-owned pauses; journal
retains ownership across kill/failure; any interrupted installation remains paused until verified rollback or recovery.

## M6. Proof in use and rollback

Wait for the next ordinary cron-started tick on each clone (subscription clone every two hours from 06:00 to 18:00 UTC; support clone 06:50/10:50/14:50/18:50 UTC). Capture start/end, tag
and actual payload, effective limit, full inventory and selected order, independently proven dispositions and draft IDs, unfinished/held/deferred counts and
reasons, usage/cost and time, unchanged Sent and send receipts. Verify the 28 signup records cause zero conversation holds; covered human records remain
reported, newer inbound can enter, and any unworked places lead the next eligible run. No manual tick substitutes. A result with no draft requires a verified
reason for each selected root and evidence of reaching real waiting work; otherwise keep acceptance open and diagnose. If the tick is interrupted, observe its
next cron successor for recovery. No budget or schedule increase.

For a rollback of the current delivery, pause and clear the colleague roster.
Suspend and drain any active analysis job according to the [release procedure](../release-procedure.md#upgrade-each-clone--in-order).
Use the release-specific installer transaction for each affected cohort:
`install-kernel.sh --cohort cafe --rollback v0.81.0 9993c0551670e88689dabd9b10c1b026b1f5fbe2`
or the same command with `--cohort support`. The tag and commit identify the
transaction to reverse. Its journal or receipt supplies the baseline `v0.80.0`
(`1373773fbfdb72d396aa799ebb6bad1c53ac720a`). Recover partial installs and
already-repinned clones against their recorded original/deployed commits and
exact dependency locks. Reverse the installation delta and preserve later
nonconflicting edits. Refuse overlapping changes. Rebuild, restamp and verify
before committing and pushing. Restore installer-owned pauses and the suspended
analysis entry after verification. Keep pauses on failure. Keep dev96 until both
old kernel pins are restored. Verify the next scheduled tick and reconcile the
actual pin marker and version sweep on both clones. The old cursor remains usable.
