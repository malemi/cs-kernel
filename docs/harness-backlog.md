# Harness Backlog

Enforcement / tooling gaps: what check is missing and what class of error it
would prevent. Delete an entry as the enforcement lands.

- [ ] **The stamped clone architecture omits the v0.81.0 contracts and mislabels schedules.**
  Discovered: 2026-12-31, in both clone documentation reviews. Update
  `cs/templates/project/docs/ARCHITECTURE.md.j2` with the negotiated scheduled
  draft projection limits of four independent roots per engine and eight globally,
  including sequential fallback. Describe `[knobs].colleague_addresses`, mirrored
  `COLLEAGUE_ADDRESSES` engine settings, `scheduled_colleague_answers: 1`, the
  normalized roster's SHA-256 binding and refusal if the roster changes.
  Explain that a verified colleague answer excludes covered work from scheduled
  selection while preserving tasks and drafts. Post-sync automatic task closure
  requires evidence of the profile's own reply. Explain the `superseded` draft
  verdict, complete recipient coverage and preservation of partially covered drafts.
  Describe the dev96 protective hold on reopened conversations when required Sent
  ancestry or recovered witnesses are unavailable. The cron row appends the fixed
  phrase "every 2h, business hours, weekdays" to any rendered schedule. Render the
  declared schedule accurately and retain the instruction to verify the installed
  crontab. Verify both clone renders against the runtime and draft contracts.
  The template repair passes fixture rendering. Close this item after Release 1's
  installation checks on both clones.

- [ ] **Read-proof capture gaps remain.** Discovered: 2026-12-24. Individual
  failed or refused reads are run notices in the ordinary Claude judge, subject
  to the scheduled RPC read allowlist and existing required inventory and effect
  checks. The typed proof capture
  still has these gaps:
  (a) A damaged typed receipt can discard unrelated proofs.
  (b) Capture-failure notes count toward the receipt limit of 24 files.
  (c) Output above 30000 characters cannot be proven.
  (d) Stderr can invalidate otherwise complete typed evidence.
  (e) The 4.5-second capture budget includes hashing the 256 MB Claude binary.
  (f) Thread IDs with control characters need shell quoting in printed commands.
  (g) An effect whose conversation cannot be resolved, such as a campaign
  mutation by contact ID, can still make an unrelated failed read fatal.

- [ ] **IMPORTANT: `cs update` silently drops refusals that a clone added by hand.**
  Discovered: 2026-12-24, at the upgrade of Café 124 to `v0.78.0`. `.claude/settings.json`
  and `bin/cs_operator_cron.sh` are rewritten from the templates whenever a template
  changes. The clone's own version is left as `*.local-bak` and no line says what it
  lost: there, the refusals of the payment links, of the assignment commands and of the
  exact draft operations. `cs update` has to keep the clone's own refusals, or stop and
  list what it would remove; test with a clone file that holds a refusal the template
  lacks. Until then compare both files with their state before the upgrade
  ([upgrade procedure](release-procedure.md#upgrade-each-clone--in-order)).

- [ ] **Log retention never removes expired operator-run folders.**
  Discovered: 2026-12-24, on both clones. `cs/observability_retention.py:20–47,153–170`
  recognises a fixed set of files and unlinks individual files. It leaves even empty
  directories behind. Unknown executor, business-read and context files remain, so
  cleanup repeatedly reports `cleanup/failed/logging`. Once those files exceed 96 MiB,
  cleanup can also erase the known evidence of recent finished runs. The Support clone's
  runs take 157 MB. Its expired run folders are set aside in
  `<state>/operator-runs-past-retention-2026-12-24`, awaiting the repaired procedure.
  Inventory the layouts from the modules that write them, including
  `cs/operator_recovery.py`, `cs/operator_executor_*.py`, `cs/operator_discovery_receipt.py`
  and `cs/operator_context_delivery.py`. Safely remove expired inactive run trees and
  empty directories while preserving live runs. Test expiration and size limits with
  every producer's files.

- [ ] **Scheduled read receipts do not authenticate their producer.**
  Discovered: 2026-12-24. `cs/operator_health.py:65–103` and
  `cs/operator_read_outcomes.py:469–538` check ownership and internal consistency.
  A trusted supervisor or isolated reader must produce evidence through a channel
  reserved for that producer. Verify its origin before accepting the proof.

- [ ] **A scheduled tick starts the agent even with an empty selection.**
  Discovered: 2026-12-24. After mail intake, `cs/operator_recovery.py:1481–1504`
  starts the primary executor. `cs/cli.py:530–531` and `cs/operator_workset.py:327–340`
  reserve the complete workset later from discovery, tasks and draft review.
  Move complete inventory and reservation to the supervisor before the executor starts.
  Record a successful empty tick only when all sources are complete. Preserve the
  incomplete-source outcome otherwise.
  The supervisor takes the mail in before the launch, but discovery, the review of drafts and
  tasks and the eligibility of campaigns are read by the agent after it. A complete inventory
  before the launch is what lets the supervisor record `nothing_to_do` safely.

- [ ] **The scheduled operator indefinitely holds conversations with unusable mail identifiers.**
  Discovered: 2026-12-24. The delivery reports 28 affected mails for Support and 8 for
  Café 124. `cs/unanswered.py:653–658` excludes missing keys from projection.
  `cs/task_assignment.py:70–75,798–820` holds unknown authority.
  `cs/operator_workset.py:192–200,266–269` excludes non-exact roots.
  Resolve the exact engine source from the provider's stable message identity before
  assignment and selection. Retain the hold for genuinely ambiguous or unresolved sources.

- [ ] **One assignment check writes about a hundred progress events.**
  Owner: the engine, `tasks.assignment.project`. Discovered: 2026-12-24, in the logs
  of both engines. In a sample of their busiest hours about nine in ten events are
  `acquisition/running` of that method: 105 for each call on Café 124 and 159 on the
  MrCall clone. Such an hour holds up to about 100,000 events, and the collector reads
  at most 24,000 an hour, so the engine's newest problems arrive hours late. The
  clone's own problems do not wait. Write progress at most once every few seconds for
  each call, and test the number of events of one long check.

- [ ] **The collector can lose problems without saying so.**
  Discovered: 2026-12-24, in the review of `v0.77.1`. Three places remove data and
  leave the wrong trace, or none.
  1. `MonitorStore.prune` (`cs/monitor_store.py`) makes room at three quarters of
     64 MiB. It deletes open problems before old events that were already read, and the
     limit of 10,000 events sets the same marker, so the loss of a problem looks like
     ordinary cleaning. Delete the events already read first, and give deleted problems
     their own gap.
  2. `bound_state` (`cs/monitor_evaluate.py`) drops the oldest spans first. A stage that
     stalled long ago can then appear only as the gap `observer-capacity`, without a
     problem of its own. Turn a span into a problem before it is dropped.
  3. A scan that reads more than 10,000 events can prune events that the state has not
     seen, and nothing compares `observed_sequence` with the oldest event left. Report a
     gap when the sequence jumps.

- [ ] **A taken-over contact who has been silent for 14 days is not held by the code.**
  Discovered: 2026-12-24, in the second review of `v0.77.1`; older than that release.
  `cs/operator_workset.py` holds the addresses in the `escalated` rows of the discovery,
  and those rows come from the mail of the last 14 days. A contact that a person took
  over can have an open engine task on an older conversation, or a draft whose verdict is
  not `ready`. If he has not written since, the scheduled run can select that
  conversation. `cs dossier` then answers `STOP`, but neither `cs draft-reply` nor the
  scheduled `cs reply-send` reads takeovers: only the instructions of the skill stop a
  second answer. Hold every address of `State.escalated_to_human()`, and test a silent
  contact with an open task.

- [ ] **A new field inside a draft or a task passes the tests and stops every run.**
  Discovered: 2026-12-24, in the second review of `v0.77.1`. The scheduled run refuses a
  field that `cs/operator_inventory_material.py` does not declare. The test takes the
  names of the top-level fields from `cs/review.py`; it sees a nested field only when its
  data produces it. Its draft has the verdict `ready`, so a field that another branch of
  `cs/draft_state.py` adds (`duplicate`, `overtaken`, `superseded`, `settled`) is not
  seen. Its task row is written by hand, so a new field of the engine's tasks is not seen
  either, and an upgrade of the engine alone can then stop the runs of a clone. Let the
  test produce a draft of each verdict, and take the fields of a task from the engine's
  contract. Consider leaving out an unknown field and naming it in the report: today it
  stops every answer.

- [ ] **Five test files go red when the machine is busy.** Discovered: 2026-12-24, before
  the release of `v0.77.1`. `test_operator_diagnostics`, `test_review_budget` and
  `test_scheduled_discovery_budget` give a new Python process 0.1 to 0.8 seconds to start
  and answer; `test_rpc_reads` and `test_observability_assignment_budget` compare a whole
  exchange with fixed seconds. With a load of 45 on 8 processors a bare Python start
  took up to 131 ms, and all five were red. Five failing cases of the first three files
  passed at that load with longer limits. A red gate therefore needs a second run by
  hand, and a real fault in these files can be taken for a busy machine. Let the child of
  a test report that it has started, and count from there.

- [ ] **About fifty messages tell a person to run a bare `cs …`.**
  Discovered: 2026-12-24. `cs/invocation.py` replaced the clone's display name in
  printed commands. Messages that write `cs` as a literal remain, for example in
  `cs/review.py`, `cs/login.py`, `cs/setup.py`, `cs/project_update.py` and
  `cs/project_memory.py`. Without the clone's environment active, the shell does not
  find `cs`, or finds another program: on the host of both clones it is Coursier. Use
  the same helper there, and add a test that refuses a literal `cs <verb>` in a
  printed message.

- [ ] **`cs unanswered` can print an ID that differs from the stored escaped ID.**
  Discovered: 2026-12-24. An escaped ID inside brackets is one of the stored forms.
  `cs draft-reply` names `cs thread ADDRESS` when the printed ID finds no mail.
  Carry the stored ID in a field of its own for copying. Preserve the normalised
  `thread_key` that the scheduled run uses for conversation identity and dedup.
  The split-conversation and line-break limits are accepted in the delivery brief.

- [ ] **Nothing stops a tag shipping over a red suite** — Discovered:
  2026-07-27, narrowed 2026-07-30 — gate 1 was red at every tag `v0.3.1` …
  `v0.3.7` and they all shipped anyway. The gate itself is FIXED as of
  `v0.4.0` (literal purged, pattern widened to the operator's name/mailbox,
  plus gate 12 rendering every template and sweeping the output), and the
  suite is green — but the missing enforcement is unchanged: no release
  step refuses to tag while `bash tests/run.sh` exits 1. A pre-tag hook or a
  `make release` that runs the suite first would close it.

- [ ] **Release integrity is not automatically enforced on every normal command.**
  `cs verify-install` explicitly compares the requirements tag, applicable lock
  and installed origin/version/content against immutable Git objects. The upgrade
  procedure also aligns the template-manifest stamp. No prelaunch or scheduled
  enforcement automatically runs this verification; operators must use the
  release procedure and retain its proof.

- [ ] **Running any `cs` command with the CWD inside this repo silently bypasses
  the pin** — Discovered: 2026-07-27 — Python puts the CWD on `sys.path`, so `cs`
  resolves to `./cs/` (the source tree) rather than the clone's pinned install,
  and a stale `cs_kernel.egg-info/` makes `importlib.metadata.version('cs-kernel')`
  report an old version with total confidence (observed: `0.3.4` while the venv
  held `0.3.7`). It cost a real diagnostic detour. The cron wrappers `cd` into the
  clone so production is unaffected, but this is exactly the "a clone cannot drift
  a package whose source it does not hold" guarantee failing for a human at a
  prompt. Enforcement idea: keep the build artifacts out of the working tree, or
  have `cs whoami` print the resolved package path alongside the version.

- [ ] **The reply-check treats autoresponders as human replies**
  (`campaign._inbound_since`, used by `send_reminder` + `send_sms`) — Discovered:
  2026-07-22, still open — an out-of-office or disabled-mailbox auto-reply
  counts as "they replied", so the kernel silences both the SMS nudge and the
  daily reminders for that contact. It hit two dead mailboxes in the batch-2
  campaign, where SMS was the only channel that still reached them. `mrcall-cs`
  worked around it with a machine-detector in its own campaign prompt, which is
  clone-local prompt text, not a kernel capability. The fix belongs here:
  LLM-classify the newest inbound (human vs autoresponder/NDR) before treating it
  as a reply. Verified still open on 2026-08-26 — `_inbound_since`
  (`cs/campaign.py:113`) returns `gmail_archive.inbound_since` unfiltered. The
  classification no longer has to be built: the engine answers it
  (`is_auto_reply` on `emails.list_by_thread`, and `emails.needs_reply` since
  `v0.26.0`), which is also the only place charter invariant 4 allows it to live.

- [ ] **Dynamic kernel RPC call analysis is incomplete.** Owner: cs-kernel,
  coordinated with Desktop contract tooling. The bounded 2026-10-07 AST inventory
  identifies ten computed-method/variable-payload call sites without resolving
  their dataflow; aliases outside its candidate names are unproved. Add reviewed
  coverage before claiming an exhaustive caller/schema contract. Runtime value
  and response schemas belong to the [Desktop backlog](../../mrcall-desktop/docs/harness-backlog.md)
  and the [generated inventory](../../mrcall-desktop/docs/rpc-contract-inventory.json).

- [ ] **The hosted gate of this repository is red on every recent run.** Owner:
  cs-kernel. The GitHub workflow `ci.yml` fails on releases whose local
  `bash tests/run.sh` is green, `v0.76.1` included, so only the local run is
  evidence. Find what the hosted environment lacks, repair it, and require a
  green run before a tag. Discovered: 2026-12-23.

- [ ] **`gmail_archive.thread_with` keeps two arguments that no command uses.**
  Owner: cs-kernel. `thread_root` and `thread_since` served the deleted source
  comparison of `cs draft-reply`; only `tests/test_interactive_draft_continuity.py`
  calls them. Remove both with `_window_thread_ids` and their tests, after
  checking that no clone's `ext/` uses them. Discovered: 2026-12-24.

- [ ] **Eighteen test files run in no gate step, and six of them are red.**
  Discovered: 2026-12-24. `test_workflow_cli.py`, `test_operator_context_delivery.py`,
  `test_assignment_status_permissions.py` and `test_operator_dossier.py` (next entry)
  fail on `v0.77.0` too. `test_desktop_diagnostic.py` and `test_desktop_operator.py`
  need the package `mcp`, which `pyproject.toml` does not name. Repair or delete each
  one, then let `tests/run.sh` fail when a file `tests/test_*.py` belongs to no step.

- [ ] **`tests/test_operator_dossier.py` is not in the gate and is stale.**
  Owner: cs-kernel. Its `M2_NATIVE` settings lack `cs_triage_mode`, so the cases
  that expect one assignment check stop before it, on `v0.76.1` too. Its
  two-second limits also fail on a loaded host. Repair the fixture, measure the
  limits from the start of the work as `test_operator_executor.py` does, and add
  the file to `tests/run.sh`. Discovered: 2026-12-24.

- [ ] **Judge a scheduled run by the clone's own records, not by Claude Code's events.**
  Discovered: 2026-12-24. The kernel accepts one reviewed build because it reads that
  build's undocumented events as proof of finished work. A record written by the
  kernel's own `cs` commands (what was read, with which exit) would hold for any
  build. It is the design that lasts longest. The day the service refuses 2.1.296,
  the daily alert says so.

- [ ] **Refuse every command of a scheduled run that no rule names.** Discovered:
  2026-12-24. The run keeps permission mode `auto`, so a script written during it
  can call the engine past the `cs rpc` list. `--permission-mode dontAsk` closes
  that, but review found that it lets a run stop by itself: a `$` inside free text,
  an `echo`, or a forgotten command form records a finished run as stopped. It
  needs a list built from every command form in the templates and both clones, with
  a test that walks them. Seen on 2.1.296: a `printf:*` rule does not cover
  `printf '%s\n' "$VAR"`, and `Bash(dd if=:*)` does not match `dd if='...'`.

- [ ] **Replace `dd` in the skills with a `cs` command.** Discovered: 2026-12-24.
  The rule that lets a run read a page with `dd` also lets it write any file
  (`of=`). A verb that reads a byte range inside the run directory or the discovery
  receipt replaces it in the skills, the page plan and the read audit.

- [ ] **Deny `git` to a scheduled run.** Discovered: 2026-12-24. The clone's rule
  `Bash(git log:*)` lets a run write any file with `--output=`.

- [ ] **Refuse, in a scheduled run, `cs` commands that write to a chosen path.**
  Discovered: 2026-12-24. `project show --output`, `project checkout` and
  `memory --output` write where their caller says.

- [ ] **End the processes a scheduled run leaves behind.** Discovered: 2026-12-24.
  A detached process without the scheduled markers is no longer recognised once
  its parents exit. A child-subreaper supervisor that ends its descendants closes
  it.

- [ ] **Tell the operator that a tick ran on the OpenRouter fallback.** Discovered:
  2026-12-24. A successful fallback spends money on the OpenRouter key, leaves a
  warning in the private problem inbox and exits 0; the daily alert reports only
  stops.

## Oversized docs — reviewed

Verdicts recorded for every document the gate's size advisory names. `split` is
work and gets its own `OPEN` entry above; `keep whole` carries its reason.

| doc | lines at review | verdict | date |
|---|---|---|---|
| docs/execution-plans/2026-10-19-semantic-complete-inventory-view.md | 443 | keep whole — approved experimental history and bounded runtime plan; read by milestone | 2026-10-19 |
| docs/execution-plans/2026-10-08-capability-discovery.md | 402 | keep whole — one approved delivery plan; read acceptance and historical Results by section | 2026-10-10 |
| docs/sessions/fccb0d91-e8bc-4b0d-b92a-e5cd72d306ed.md | 993 | keep whole — per-session scratch reconciled by its owning session, not maintained reference | 2026-10-01 |
| docs/execution-plans/2026-07-28-eternal-operator-loop.md | 631 | keep whole — one argument, read start to finish when the plan is unblocked | 2026-08-26 |
| docs/sessions/5df6e400-9157-4214-8267-426c0ebea560.md | 560 | keep whole — gitignored per-session scratch, not repository knowledge | 2026-08-26 |
| README.md | 465 | keep whole — the clone-onboarding manual, read by section | 2026-08-26 |
| docs/sessions/72c03d57-2961-4f9c-84d3-a5b02836bcbd.md | 633 | keep whole — router session memory, reconciled by /router sweep, not a maintained doc | 2026-09-02 |
| docs/sessions/e8628bca-e073-4894-9a7b-24e2578c0fc4.md | 474 | keep whole — gitignored per-session scratch, closed at consolidation, not repository knowledge | 2026-09-04 |
| docs/briefs/2026-09-07-review-latency.md | 557 | keep whole — one brief, one argument, read start to finish | 2026-09-08 |
| docs/sessions/f1bfd7e1-d81f-42cf-9205-60aeefece296.md | 409 | keep whole — gitignored per-session scratch, closed at consolidation, not repository knowledge | 2026-09-08 |
| docs/sessions/6b2b4c2e-107c-442d-af0b-61b1fe961552.md | 1578 | keep whole — per-session scratch reconciled separately, not maintained reference | 2026-09-11 |
| docs/execution-plans/2026-10-15-ordinary-assignment-recovery.md | 499 | keep whole — one active recovery dependency plan; read acceptance and retained evidence by section | 2026-10-16 |
| docs/operator-runtime.md | 457 | keep whole — one runtime/control contract with distinct execution boundaries; read by section | 2026-10-19 |
| docs/operator-observability.md | 415 | keep whole — one producer, propagation and manual diagnosis contract; read by section | 2026-10-27 |
| docs/execution-plans/2026-10-25-canonical-release-alignment.md | 914 | keep whole — existing release recovery plan and immutable failed-case decisions; read current acceptance and bounded continuation by section | 2026-10-25 |
| docs/briefs/2026-10-25-canonical-release-alignment.md | 494 | keep whole — the existing reviewed release brief and bounded continuations; read by acceptance section | 2026-10-26 |
| docs/execution-plans/2026-10-29-executor-first-cause-diagnostics.md | 483 | keep whole — one retained diagnostic and bounded-history workstream; read by milestone | 2026-11-01 |
| docs/execution-plans/2026-12-23-person-reply-never-refused.md | 573 | keep whole — one approved delivery plan with the state of each step; read by milestone | 2026-12-24 |
