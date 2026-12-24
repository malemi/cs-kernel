# Harness Backlog

Enforcement / tooling gaps: what check is missing and what class of error it
would prevent. Delete an entry as the enforcement lands.

- [ ] **The next step of `cs draft-reply` names a command that does not exist.**
  Discovered: 2026-12-24, on both clones with `v0.77.0`. `cs/interactive_draft.py`
  builds every printed command from `settings.prog_name`, which `cs/config.py`
  declares display only. A person who copies `Next: … <prog_name> draft-reply
  … --replace HANDLE` gets "command not found"; `.venv/bin/cs` with the same
  arguments works. Build `reply_refusals.Request.program` from the command that
  is running: the path of `sys.argv[0]` for the console script, `sys.executable`
  with `-m cs` for the module, each relative to the current folder. The test runs
  a printed command as it is. Other messages in `cs/cli.py` and `cs/drive.py`
  print the same name and need the same helper.

- [ ] **The ten-minute collector stops for good when its state passes 256 KB.**
  Discovered: 2026-12-24, on both clones; `problems.json` was last written on
  2026-12-19 and 2026-11-24. `cs/monitor_evaluate.py` keeps up to 512 failures by
  count, and `cs/monitor_store.py` refuses a value above 262,144 bytes. Between
  164 and 293 failures already weigh that much, so each scan ends with
  "Monitoring state limit", prints only "Problem collection unavailable" and never
  reaches the inbox. New problems, refused replies included, are in the event log
  (`cs logs`) and not in `cs-diagnose`. Bound the collection by bytes, or raise the
  store limit above what 512 entries can weigh, and add a test with 512 failures of
  real size. Name the exception in the collector log, and report an inbox that is
  older than one hour.

- [ ] **A conversation whose ID a mail program HTML-escaped is held in two halves.**
  Discovered: 2026-12-24; 1 of the latest 300 threads of the MrCall mailbox, none of
  300 on Café 124. Owner: the engine, `Storage.get_thread_emails`. Rows are stored under `&lt;ID&gt;` and
  under `<ID>`. The kernel asks for the second form (`cs/thread_key.py`), so
  `cs draft-reply` sees that half only: with `--source-id` of a mail in the other
  half it answers `source_unknown`, and without it, it answers an older mail.
  Read both forms as one thread in the engine, and test a person's reply to a mail
  of each half.
  One more thread in each mailbox is held apart for another reason: its mail has a
  MIME-encoded `References` header and the engine stores the first encoded word as
  the ID. A reply to that mail is accepted, but without a warning about an answer
  that is stored in the other half.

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
  2026-07-22, still open — an out-of-office or "casella disabilitata" auto-reply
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

- [ ] **`tests/test_operator_dossier.py` is not in the gate and is stale.**
  Owner: cs-kernel. Its `M2_NATIVE` settings lack `cs_triage_mode`, so the cases
  that expect one assignment check stop before it, on `v0.76.1` too. Its
  two-second limits also fail on a loaded host. Repair the fixture, measure the
  limits from the start of the work as `test_operator_executor.py` does, and add
  the file to `tests/run.sh`. Discovered: 2026-12-24.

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
