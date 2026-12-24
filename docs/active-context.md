---
doc_baseline_commit: 47ff294a22cddaa622e882729c1a45eaa8608953
doc_baseline_date: 2026-11-30
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Latest release tag: `v0.78.0`; Current HEAD status: tagged as `v0.78.0`.** The tag is local and not published. The newest public tag is `v0.77.1`, immutable at `feafef4a`. `main` holds nine embedded Desktop modules, which no `cs` command imports; the [main integration plan](execution-plans/2026-11-25-mailbox-main-integration.md) owns their verification.
- **From `v0.78.0` the scheduled run does not depend on what the operator's Claude Code account holds or updates.** Each clone runs its own copy of the reviewed build with the settings the kernel writes. No clone runs that version before `cs cron install --copy-only` and the trial of the [delivery plan](execution-plans/2026-12-24-cron-survives-claude-updates.md). [Contract](operator-runtime.md#the-scheduled-run-build-settings-and-engine-methods).
- **A person's reply is not compared with Gmail any more.** `cs draft-reply` sends one request to the engine and needs `person_reply: 1`, so the engine of a clone is upgraded before the clone and rolled back after it. It has `--body-file`, `--cc`, `--replace` and `--check`; scheduled replies must name `--source-id` and keep every check. From `v0.77.1` each next step it prints runs as printed. [Contract](draft-lifecycle.md), [incident](known-issues-and-solutions.md), [delivery plan](execution-plans/2026-12-23-person-reply-never-refused.md). A person's reply is proven from both clones. The incident stays open until the final review of the delivery plan.
- **The ten-minute collector starts again by itself from `v0.77.1`.** Three limits had stopped it for good. [Contract](operator-observability.md), [incident](known-issues-and-solutions.md). Until a clone installs that version, `cs-diagnose` shows no problem after 2026-12-19 on the MrCall clone and after 2026-11-24 on Café 124; the newer ones are in `cs logs recent`. After the installation the first run shows the clone's own problems, refused replies among them. The engine's problems follow over about 125 runs, which is 21 hours.
- **A scheduled run goes on when a part of the review cannot be read, from `v0.77.1`.** Until a clone installs that version, an open company assignment, an escalated campaign contact or a failed read of the tasks, the campaigns or the clone's own records stops the whole run, and nobody is answered. With that version it still stops without the list of drafts, and without the clone's own records it answers nobody and ends as failed until it can read them. [What the run does for each part](operator-runtime.md#when-a-part-cannot-be-read).
- Both maintained clones pin and install the public `v0.77.0` at `1dfeca58`. Hosted engines are released and restarted independently of the clone version; the two engines the clones compose with report `person_reply: 1`.

The mailbox delivery is complete with explicit qualifications. Gmail acceptance
covers saved-body public-MCP send, recoverable unflagged Trash and external send
followed by old-handle refusal without recreation. Recipient/body verification
is approved composed evidence with an engine recipient correction; uninterrupted
Gmail-recipient-edit-to-SMTP remains unestablished. Browser actions are
operator-reported. The ordinary send on dev16 has semantic approval, one
Sent, zero drafts and stable same-key accounting; its recipient is unobserved.
The absent original generated draft is not recreated. Packaged Linux Desktop
opening proof uses a separate manual fixture and does not establish recovery of
that original. [Mailbox delivery](execution-plans/2026-11-23-mailbox-drafts.md).

Public Desktop `v0.1.57` is immutable at `50ee8316`; its documentation main and
service checkout are `03175949`. All four tag jobs, full archive checks and public
installer download pass. Runner signing is established. Apple agreement HTTP 403
leaves the package unnotarized; native Mac/Windows execution and independent Mac
signature inspection remain unverified. Qualified terminal evidence remains in
`mailbox-final-delivery-20261125/{final-state.json,report.md}` under the November 24
private evidence root.

Recurring operators remain paused with exact cron, pause permissions and send
fences preserved. Ordinary launchers use Claude Code 2.1.296 and an 8 USD cap;
signup onboarding uses no model. Earlier paid cohorts remain stopped with their
aggregate ceiling and uncertain charges retained. Mailbox acceptance does not
certify the separate protected executor workstream.

Durable contracts are the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations and verification sequences remain archived.

## Unresolved

- `cs unanswered --json` exits 3 on both clones while the engine cannot establish
  the assignment of some threads. It still prints the list; the held threads are
  in `--all-buckets` under `human_work`. `v0.76.1` does the same.
- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- The Pydantic executor's OpenRouter route refuses a cached run with
  `wire_usage_bucket_binding_differs` when the package is installed in a fresh
  environment. No test covers that route's cache accounting. No maintained clone
  selects the Pydantic executor.
- The pinned native validator can reject a whole result when a required task failed. The retained stream is needed to distinguish a literal identifier from an unrelated lifecycle failure. A completed incomplete read exits 0 when it is the only defect. A second failure remains visible in the tick log.
- The inventory delivery hook has 64 slots and a 60-second timeout. Remaining coverage gaps include fallback with incomplete reads, conflicting launcher budget flags and invalid budget configuration at tick startup.
- Earlier releases and the protected-surface ledger retain the review limitations in their release records.

- The pinned external R7 checker accepts only disabled/5m and hardcodes60USD.
  It cannot accept the reviewed1h/95USD correction through a new artifact index.
  Free private release/adoption may proceed; the new paid cohort is held until
  a supported reviewed acceptance path resolves this contract and interface.
  No checker/service/index mutation or legacy goal completion is performed.
- Protected goal-client inspect exceeds its4MiB response bound; the service has
  no compact inspect request. A stale generation prevents reporting with the old
  token. Final protected acceptance remains unverified; client/service guards
  are unchanged. The earlier cohort retains historical
  legacy-or-foreign CLAUDE evidence. Current mailbox adoption preserves both v9
  native entries and retires Café’s exact generated bootstrap; that separate
  repair does not establish the earlier cohort’s protected acceptance. No baseline
  advancement is claimed for that earlier protected candidate.
- The earlier private executor workstream retains its own strict BOTH-clone FULL,
  signup and publication obligations. Mailbox delivery has current operator
  authorization and its own reviews and installed acceptance requirements. Failed runs
  and uncertain charges/effects remain retained; a component read certifies no FULL.
- Recurring peer ingestion history and mutable scheduling remain unknown.
  E13 repairs one exact source counterpart; it grants no automatic business
  authority or recurring scheduling change.
- Historical SELECT, empty-fixture and discarded helper exceptions remain
  UNKNOWN. Later success and controlled reproductions cannot recover missing
  production observations. Time ceilings and economic quotas are separate.
- [Assignment recovery](execution-plans/2026-10-15-ordinary-assignment-recovery.md)
  retains failed V27 and separate permission/ordinary acceptance. Earlier V14,
  scoped Café draft and R9 proofs certify only their respective cases.
- OpenCode diagnosis selection and conditional-instruction reading have qualified
  native coverage. Native Gmail edits, wide dossier latency and live unanswered
  parity retain their owners; incomplete authority continues to hold named roots.
- The [contextual-email guard](execution-plans/2026-10-08-contextual-email-assignment-guard.md)
  remains undeployed; newer explicit bindings require stronger policy, while
  compatible released workflows retain current guards and separate launch limits.
- Engine/classifier failover, SIP/customer trunks, PBX, secondary-account onboarding
  and factory update/help debt remain separate work.

## Next

Preserve recurring pauses, exact cron, spending controls and uncertain receipts.
Continue unrelated kernel work only under its existing owner and acceptance.

1. Review `v0.77.1`, publish it together with `main` and install it on both clones.
   Before and after the installation run the live checks that its `CHANGELOG.md`
   section names, the pass with scheduled origin first.
2. Repair the log cleanup, the first item of the [harness backlog](harness-backlog.md).
   It causes nine in ten of the open problems on both clones.
