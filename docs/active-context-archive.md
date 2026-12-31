## 2026-12-25 — Context before reconciliation of the reply delivery

````markdown
## State now

- **Latest release tag: `v0.78.1`; Current HEAD status: untagged.** The tag is public and immutable at `03785fdc`, a commit of `main`. `main` holds nine embedded Desktop modules, which no `cs` command imports; the [main integration plan](execution-plans/2026-11-25-mailbox-main-integration.md) owns their verification.
- **From `v0.78.0` the scheduled run does not depend on what the operator's Claude Code account holds or updates.** Each clone runs its own copy of the reviewed build with the settings the kernel writes. No clone schedules such a run again before `cs cron install --copy-only` and the trial of the [delivery plan](execution-plans/2026-12-24-cron-survives-claude-updates.md). [Contract](operator-runtime.md#the-scheduled-run-build-settings-and-engine-methods).
- **A person's reply is not compared with Gmail any more.** `cs draft-reply` sends one request to the engine and needs `person_reply: 1`, so the engine of a clone is upgraded before the clone and rolled back after it. It has `--body-file`, `--cc`, `--replace` and `--check`; scheduled replies must name `--source-id` and keep every check. From `v0.77.1` each next step it prints runs as printed, and from `v0.78.1` the thread ID goes to the engine as typed. [Contract](draft-lifecycle.md), [incident](known-issues-and-solutions.md), [delivery plan](execution-plans/2026-12-23-person-reply-never-refused.md). A person's reply is proven from both clones. The incident stays open until the final review of the delivery plan.
- **The ten-minute collector starts again by itself since `v0.77.1`.** Three limits had stopped it for good. [Contract](operator-observability.md), [incident](known-issues-and-solutions.md). Both clones write their inbox again since 2026-12-24 18:20 UTC, their own refused replies among the shown problems. The engine's problems follow over about 125 runs, which is 21 hours; until then the inbox reports `collector-lag`.
- **A scheduled run goes on when a part of the review cannot be read.** It still stops without the list of drafts. Without the clone's own records it answers nobody and ends as failed until it can read them. [What the run does for each part](operator-runtime.md#when-a-part-cannot-be-read).
- Both maintained clones pin and install the public `v0.78.1` at `03785fdc`. Hosted engines are released and restarted independently of the clone version; the two engines the clones compose with report `person_reply: 1`.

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
- A fixed-template campaign can keep returning a previously classified reply. The untagged 0.78.2 candidate records individual failed or refused reads as notices. Effects on the same conversation still require another proven read. Idle-run detection remains open. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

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

1. Repair the log cleanup, which refuses every old operator run
   ([harness backlog](harness-backlog.md)). It causes nine in ten of the open problems
   on both clones.
2. Finish the reply that a person asks for: the proof between our own addresses, then
   the final review of its [delivery plan](execution-plans/2026-12-23-person-reply-never-refused.md).
````

## 2026-12-24 — Before v0.78.0 on both clones

````markdown
- Both maintained clones pin and install the public `v0.77.1` at `feafef4a`. Hosted engines are released and restarted independently of the clone version; the two engines the clones compose with report `person_reply: 1`.

## Next

1. Repair the log cleanup, the first item of the [harness backlog](harness-backlog.md).
   It causes nine in ten of the open problems on both clones.
````

## 2026-12-24 — Before v0.77.1 release metadata

````markdown
- **Latest release tag: `v0.77.0` (published); Current HEAD status: untagged.** The public tag is immutable at `1dfeca58` on `release/v0.77.0`. Main holds that release plus the nine independent embedded Desktop helpers, without a new tag, repin or runtime rollout. The [main integration plan](execution-plans/2026-11-25-mailbox-main-integration.md) owns the helpers' source verification; the [delivery plan](execution-plans/2026-12-23-person-reply-never-refused.md) owns this release.
- **A person's reply is not compared with Gmail any more.** `cs draft-reply` sends one request to the engine and needs `person_reply: 1`, so the engine of a clone is upgraded before the clone and rolled back after it. It has `--body-file`, `--cc`, `--replace` and `--check`; scheduled replies must name `--source-id` and keep every check. [Contract](draft-lifecycle.md), [incident](known-issues-and-solutions.md). A person's reply is proven from both clones. The incident stays open until the final review of the delivery plan.

## Next

Preserve recurring pauses, exact cron, spending controls and uncertain receipts.
Continue unrelated kernel work only under its existing owner and acceptance.

Print next steps of `cs draft-reply` that a person can run as they are, and repair
the ten-minute collector: the first two items of the [harness backlog](harness-backlog.md).
````

## 2026-12-24 — Before the integration of v0.77.0 in main

````markdown
**Latest release tag: `v0.76.1` (published); Current HEAD status: untagged.**
The public tag is immutable at `6b5fa007`. Both maintained normal clones
install that tag with exact 164-file inventories and approved FULL acceptance.
Seven hosted engines run immutable dev16 from Desktop product source `626d303d`.
Main integration adds the nine independent embedded Desktop helpers to the
released source without a new tag, repin, installed pairing or runtime rollout.
The [main integration plan](execution-plans/2026-11-25-mailbox-main-integration.md)
owns combined-source verification.

## Unresolved

- `cs draft-reply` refuses a person's request when the customer's mail is an
  Outlook reply. Both clones are affected at `v0.76.1`; no release repairs it. The
  Café 124 production engine also refuses every generated reply. The approved
  [brief](briefs/2026-12-23-person-reply-never-refused.md) defines the repair.

- The unchanged release baseline has a timing-sensitive executor timeout fixture failure: a preliminary CLI read fails before the intended effect. An isolated exact-case run passes and records the intended unknown-effect terminal result. The full baseline failure remains retained separately from integration checks.
````

## 2026-12-24 — Before the publication of v0.77.0

````markdown
- **Latest release tag: `v0.77.0`; Current HEAD status: untagged.** The tag is frozen and local at `1dfeca58`; it is not published. The release branch `release/v0.77.0` starts at `v0.76.1` and carries nothing of `main`; it claims no integration with `main`. The brief and the delivery plan are on `main`.
- **A person's reply is not compared with Gmail any more.** `cs draft-reply` sends one request to the engine and needs `person_reply: 1`, so the engine of a clone is upgraded before the clone. It gains `--body-file`, `--cc`, `--replace` and `--check`; scheduled replies must name `--source-id` and keep every check. [Contract](draft-lifecycle.md), [incident](known-issues-and-solutions.md). Open: FULL on both clones, publication, adoption by both clones, and a person's reply proven from each. The incident stays open until then.
- Both maintained clones pin and install the public `v0.76.1` at `6b5fa007`. Hosted engines are released and restarted independently of the clone version.

## Next

1. Run FULL for `v0.77.0` on both clones with the frozen tag, each against an
   engine that reports `person_reply: 1`. Then publish the release branch and the
   tag, upgrade both clones and verify public-tag provenance. The recurring
   schedules stay paused.
````

## 2026-12-24 — Before v0.77.0 release metadata

````markdown
---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Latest release tag: `v0.76.1`; Current HEAD status: untagged.** This branch, `release/v0.77.0`, starts at `v0.76.1` and prepares `v0.77.0`; it carries nothing of `main`.
- **A person's reply is not compared with Gmail any more.** `cs draft-reply` sends one request to the engine and needs `person_reply: 1`, which no deployed engine reports yet. It gains `--body-file`, `--cc`, `--replace` and `--check`; scheduled replies must name `--source-id` and keep every check. [Contract](draft-lifecycle.md), [incident](known-issues-and-solutions.md). Open: the engine release, adoption by both clones, and a person's reply proven from each.
- Both normal maintained clones still install exact local `v0.76.0` at `06568d5e`. The independently reviewed v0.76.1 candidate preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Its complete pre-tag suite passes on unchanged 164-file product bytes; the mandatory at-tag suite, forward artifact adoption, BOTH normal-clone FULL and public provenance remain required. The [delivery plan](execution-plans/2026-11-23-mailbox-drafts.md) follows the governing HB plan. Hosted engines run dev12 independently of the clone version.
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Both recurring clone schedules are paused. The operators use pinned Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The existing completion record accepts current lead startup attestation. Its
  remaining obligations include refreshed documentation/focused evidence, M5 and
  final review. Historical workflow-hash refusals remain retained; no reset or
  migration is performed. Baseline advancement and runtime acceptance stay open.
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

1. Complete IMAP engine compatibility and run FULL on both normal
   clones with the frozen local release artifact before public publication.
   Verify public-tag provenance after publication and preserve paused schedules.
2. Public publication and the earlier protected acceptance remain open under their existing owners.

````

## 2026-11-25 — Pre-closure integration snapshot

---
doc_baseline_commit: e70d2885e1a0501a5366448e8f4d12aaa965d15b
doc_baseline_date: 2026-11-25
---

# Active Context — cs-kernel

Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).

## State now

- Main integration combines the released native mailbox source with the nine independent embedded Desktop helper modules. The [integration plan](execution-plans/2026-11-25-mailbox-main-integration.md) owns source and entry-point verification. This merge creates no release, repin or runtime rollout; installed versions and qualifications below remain unchanged.

- **Latest release tag: `v0.76.1` (published); Current HEAD status: untagged.** Both normal maintained clones install the actual HTTPS tag at `6b5fa007`. It preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Pre-tag and at-tag suites exit zero on unchanged 164-file product bytes, with the optional golden-pack case skipped. Independent final review approves cumulative FULL acceptance on both normal local installations. This includes both package comparisons, retained dependencies, 115 denies and four installed safety suites per clone, and authenticated identities. All seven hosted engines independently run dev16 from Desktop `626d303d`; their actual R2 switch and full payload/process bindings pass independent verification. [Delivery plan](execution-plans/2026-11-23-mailbox-drafts.md).
- The released kernel supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Two ordinary Café ticks exit 0 on dev12 and dev13 with the same examined original, one byte-identical draft and zero sends. The second identifies the draft in its bound review and final explanation; its incomplete Sent-body hold is separate from clean existing-draft suppression. Packaged Linux Desktop has retained opening proof on dev15. The earlier controlled draft is now absent in exact native reads, with unknown cause; it is never recreated for continuity. Corrected ordinary MrCall `run-v3wrbl3l` succeeds against the original without resubmission: one received and Sent reply, sum 416, zero drafts and unchanged same-key recovery/accounting. Exact cron, pauses and seven process identities are restored. The earlier failed generation stays fenced. Ordinary launchers retain Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

The installed mailbox delivery is complete with explicit qualifications. The
final installed review is APPROVED; the governing HB and Desktop primary plans
are completed. Public Desktop `v0.1.57` is immutable at
`50ee8316e1d9b793e2bbbc9a7520ef088c1f6b10`; Desktop documentation main and
service checkout are `03175949b2a9781424b348b0724627fb0122ee46`. Seven engines
retain dev16 product source `626d303db35c41f9b189da3197a5c1476185bf4a`.
The terminal Gmail cases verify saved-body/public-MCP send, recoverable unflagged
Trash and external Gmail send followed by old-handle refusal without recreation.
Recipient verification is independently approved composed evidence, including
an explicit engine recipient correction; uninterrupted Gmail-recipient-edit-to-
SMTP remains unestablished. Browser actions are operator-reported. The current
ordinary dev16 send has semantic approval, one Sent, zero draft effects and stable
same-key accounting; its recipient remains unobserved. Controlled dev14 transport
proof stays historical and the additional controlled 518 case remains failed.
Public full-download/archive/CRC and all four tag jobs pass. Runner signing is
established; Apple agreement HTTP 403 leaves the package unnotarized. Native
Mac/Windows execution and independent Mac signature inspection remain unverified.
Terminal evidence is under the November 24 private evidence root in
`mailbox-final-delivery-20261125/{final-state.json,report.md}`. Recurring schedules
remain paused, with exact cron, budgets and previous send fences preserved.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- The unchanged release baseline has a timing-sensitive executor timeout fixture failure: a preliminary CLI read fails before the intended effect. An isolated exact-case run passes and records the intended unknown-effect terminal result. The full baseline failure remains retained separately from integration checks.

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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

## 2026-11-25 — Pre-integration release snapshot

---
doc_baseline_commit: e70d2885e1a0501a5366448e8f4d12aaa965d15b
doc_baseline_date: 2026-11-25
---

# Active Context — cs-kernel

Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).

## State now

- **Latest release tag: `v0.76.1` (published); Current HEAD status: untagged.** Both normal maintained clones install the actual HTTPS tag at `6b5fa007`. It preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Pre-tag and at-tag suites exit zero on unchanged 164-file product bytes, with the optional golden-pack case skipped. Independent final review approves cumulative FULL acceptance on both normal local installations. This includes both package comparisons, retained dependencies, 115 denies and four installed safety suites per clone, and authenticated identities. All seven hosted engines independently run dev16 from Desktop `626d303d`; their actual R2 switch and full payload/process bindings pass independent verification. [Delivery plan](execution-plans/2026-11-23-mailbox-drafts.md).
- The released kernel supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Two ordinary Café ticks exit 0 on dev12 and dev13 with the same examined original, one byte-identical draft and zero sends. The second identifies the draft in its bound review and final explanation; its incomplete Sent-body hold is separate from clean existing-draft suppression. Packaged Linux Desktop has retained opening proof on dev15. The earlier controlled draft is now absent in exact native reads, with unknown cause; it is never recreated for continuity. Corrected ordinary MrCall `run-v3wrbl3l` succeeds against the original without resubmission: one received and Sent reply, sum 416, zero drafts and unchanged same-key recovery/accounting. Exact cron, pauses and seven process identities are restored. The earlier failed generation stays fenced. Ordinary launchers retain Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

The installed mailbox delivery is complete with explicit qualifications. The
final installed review is APPROVED; the governing HB and Desktop primary plans
are completed. Public Desktop `v0.1.57` is immutable at
`50ee8316e1d9b793e2bbbc9a7520ef088c1f6b10`; Desktop documentation main and
service checkout are `03175949b2a9781424b348b0724627fb0122ee46`. Seven engines
retain dev16 product source `626d303db35c41f9b189da3197a5c1476185bf4a`.
The terminal Gmail cases verify saved-body/public-MCP send, recoverable unflagged
Trash and external Gmail send followed by old-handle refusal without recreation.
Recipient verification is independently approved composed evidence, including
an explicit engine recipient correction; uninterrupted Gmail-recipient-edit-to-
SMTP remains unestablished. Browser actions are operator-reported. The current
ordinary dev16 send has semantic approval, one Sent, zero draft effects and stable
same-key accounting; its recipient remains unobserved. Controlled dev14 transport
proof stays historical and the additional controlled 518 case remains failed.
Public full-download/archive/CRC and all four tag jobs pass. Runner signing is
established; Apple agreement HTTP 403 leaves the package unnotarized. Native
Mac/Windows execution and independent Mac signature inspection remain unverified.
Terminal evidence is under the November 24 private evidence root in
`mailbox-final-delivery-20261125/{final-state.json,report.md}`. Recurring schedules
remain paused, with exact cron, budgets and previous send fences preserved.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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

## 2026-11-25 — Pre-integration main snapshot

---
doc_baseline_commit: baa9b0d7245089c1d046fe67860165746bb19148
doc_baseline_date: 2026-10-11
---

# Active Context — cs-kernel

Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).

## State now

- The [M5 workflow source](execution-plans/2026-11-06-interactive-reply-m5-main.md)
  binds canonical preparation, exact requested send and recovery instructions to
  main commands. Capability refusals remain explicit; three-host distribution
  checks do not establish native execution or live engine effects.

- The [M4 diagnostic candidate](operational-diagnostics-source.md) connects ordinary
  logs and bounded collection to the filesystem inbox. Focused local CLI, cause,
  uncertainty/recovery and sink-failure controls pass. Integration/publication
  gates remain scoped separately from installed monitoring and engine acceptance.

- The [embedded Desktop helpers](desktop-operator-source.md) have reviewed
  main-source bindings and exact owner-method denies. Local diagnostics remain
  credential-free and loopback-only. Desktop pairing and native managed workflow
  acceptance are separate; no installed package is adopted.

- The [M1–M3 source candidate](interactive-reply-source.md) has fresh integration
  approval and focused CLI/import/publication/resume/retirement/send-failure
  checks. Main scheduled reply paths, runner, native workflow bodies and v9 guard are retained.
  Source approval does not certify installed engine pairing or live effects.

- Stripe's canonical skill uses fixed `cs rpc stripe.*` reads, independently of
  generic finance chat/history. Bootstrap routes advertised systems to their
  installed workflow even without the general catalog. Both maintained clones
  expose the updated skill on all three host paths; support has authenticated
  connected/live status and one bounded invoice read, Café reports disconnected.
  Package pins, permissions, cron and hosted engines are preserved. Native model
  selection and installed package adoption remain separate; [Stripe](integrations/stripe.md)
  owns the route and verification limits.

- **Latest release tag: `v0.53.0`. Current HEAD status: untagged.** These sentences
  are parsed by `tests/test_release_consistency.py`; preserve their wording.
  Both maintained clones pin public `v0.52.0` at `3c0e78c`; active repair layers
  remain owner-held. Public `v0.53.0` is the isolated Stripe-only release; adoption is pending. MrCall's lock-only rebuild, authenticated identity and scoped
  read-tier checks pass. The shared operational sign-off stays at `v0.51.0`.
  Historical FULL evidence and the red July harness remain separately retained.
- Released [assignments](task-assignment.md) use signed engine authority, scoped
  drafts and exact inbound coverage. Six hosted engines have verified reads and
  root-owned trust. Local hardening is closed with limits in the
  [closure record](execution-plans/2026-10-07-desktop-kernel-hardening-closure.md).
- Untagged bootstrap uses `cs-bootstrap`, local procedure loading and
  `company/other-systems.md`; released `v0.52.0` retains `cs-capabilities` and
  `company/claude-extra.md`. Old guide/skill bytes are preserved on restamping.
  [Integration](execution-plans/2026-10-10-bootstrap-integration.md) and
  [rename verification](execution-plans/2026-10-11-bootstrap-name.md) own current
  distribution evidence. Retained native observations qualify their frozen
  predecessor, not current model behavior or universal compliance.
- The local [contextual-email guard](execution-plans/2026-10-08-contextual-email-assignment-guard.md)
  negotiates strengthened engine enforcement for chat and exact draft sending,
  carrying original source/thread/draft context. Fixed-template bulk retains its
  existing path. It is excluded from `v0.52.0`; the hosted contextual policy remains unavailable.
  The bootstrap tag preserves the released chat and sending contracts.
  The separately owned MrCall launcher remains an uninstalled handoff.
- `cs-legal-research` is the released Italian/EU research workflow; its
  distribution and instructional limits are in [agent-skills.md](agent-skills.md).
- Company procedures and mailbox identity are authoritative clone-owned files.
  `cs instructions` compiles them into reserved engine `operator-instructions`
  documents; only `instructions.store` publishes them. Project verbs refuse
  that slug. `cs setup` and `cs memory` expose this standing-instructions store.
  Loopback publication is verified; production publication and Firebase
  authentication for that acceptance remain unverified.
- `cs-instructions` is the canonical three-host teaching workflow. MrCall uses
  its explanation update; Café retains the predecessor. Historical native
  acceptance remains qualified by the [plan](execution-plans/2026-10-07-cs-instructions-skill.md).
- Stamped AGENTS owns workspace instructions. Canonical v9 AGENTS-only profiles
  suppress CLAUDE bootstrap creation on init/update; absent-profile legacy clones
  retain it. Custom instructions and shared skill aliases are preserved. This is
  source-only until separately adopted; [publication scope](execution-plans/2026-11-06-bootstrap-guard-main-publication.md)
  retains verification and exclusions. `cs-triage-mail` reads the optional company
  playbook while preserving send and approval boundaries.
- The engine owns classification, task judgement and company memory. Written
  projects are revisioned engine records; legacy folders remain in private Git.
  `cs ask` negotiates read-only policy version 1. Scheduled launchers deny raw
  mutating memory/update/preparation RPCs and instruction publication.
- Cross-mailbox reads retain the fixed self-owner skip and explicit unreadable
  scope. Incomplete evidence refuses applicable sends; `send-first` keeps its
  existing contact-state path. [Fan-out acceptance](execution-plans/2026-10-06-fanout-bounded-reads.md)
  owns provider parity, RFC-key and bounded FETCH evidence on both clones.
- Ordinary `cs draft-send <full-engine-draft-id>` approves the exact engine
  draft and verifies sent/cleanup state. Cron denies it. The separate exact
  `--operator-request` route enforces interactive and pause admission. Ambient
  Gmail connectors remain read/review tools.
- Descriptor-based `cs init` and `cs setup` verify workspace, identity,
  preparation evidence, memory and agent tools. Preparation counts do not
  certify reply quality or mailbox credential validity.
- Engine APIs, direct classifiers and unattended Claude have separate models,
  billing and stop controls. Engine caps do not cover all operator activity;
  CS_PAUSE blocks new guarded ticks, not running Claude or engine work.
  [Runtime controls](operator-runtime.md) own details, including optional
  CS_LLM_ROUTE, OpenRouter retry after proven pre-tool quota/payment refusal,
  fixed owner notices and permission checks against resolved triage mode.
  Both clones configure $4 fallback budgets; MrCall has its own Anthropic primary.
- Vonage supports clone-scoped reads, previews, supervised domain/user creation
  and additive ACLs with credential references; paused/headless mutations refuse.
  [Provider guides](provider-connections.md) also cover Shopify, Drive and Faire.
  Faire authenticated use and a kernel adapter remain unverified/unimplemented.

## Unresolved

- Current engine pairing still lacks the three exact publication/recovery/send
  capabilities required by the interactive workflow. M6, native/provider and both
  ordinary FULL obligations remain open; controlled recipients and bounded
  spending are required. Parent checker binding is separately owned. Source
  publication does not establish installed adoption or overall completion.

- The [bootstrap release and MrCall adoption](execution-plans/2026-10-11-bootstrap-release.md)
  are verified. Remote MCP remains separate; wide dossier/review latency remains
  unresolved. Native observations still qualify their frozen parent configurations.
- Engine/direct-classifier failover remains separate from scheduled recovery;
  the [broader plan](execution-plans/2026-09-27-operator-llm-recovery.md) is active.
- Exact draft identity and retirement are present in the untagged M1–M3 source;
  installed mailbox behavior and real provider acceptance remain unverified.
- MrCall support and Mario share support's company space through a separately
  authorized fenced join. Assignment/project reads pass; private tasks/mail
  remain isolated. No real assignment is created.
- Live unanswered-mail parity and review latency remain open. Incomplete
  assignment authority yields exit 3 from `cs unanswered --all-buckets`;
  canonical triage guidance retains held threads.
- Clone-local help/triage corrections beyond tagged templates need preservation
  on update; factory descriptions still need alignment. Paid agent-tick/draft
  behavior is outside read-only FULL checks. Instruction tests revoke no ambient
  permissions; historical send posture needs checks in the actual clone.
- [Pricing integration](execution-plans/2026-09-21-pricing-skill-production-economics.md)
  and acceptance remain open on `work/pricing-triage-20261001` at `d16e3e5`.
- Live SIP/customer trunks, number association, PBX and secondary-account
  onboarding remain separate. Operator-facing update output still carries
  internal verification terminology.

## Next

1. Test interactive procedure loading in a fresh MrCall session when requested;
   its local bootstrap requires no MCP or engine catalog.
2. Continue exact draft identity and unanswered-mail evidence/latency work from
   their existing plans before a corresponding release; doc-end sends no mail.
3. Continue secondary-account onboarding when requested and correct internal
   vocabulary in operator-facing update output.

## 2026-11-25 — Main archive retained during integration

## 2026-11-06 — Bootstrap ownership before the v9 guard

- Stamped AGENTS owns workspace instructions; CLAUDE is its one-time bootstrap.
  Hosts share canonical skills. `cs-triage-mail` reads the optional company
  playbook while preserving send and approval boundaries.

## 2026-11-06 — M5 source prerequisite predecessor

- M5 workflows remain a separate follow-on. M6, native/provider acceptance and
  both ordinary FULL obligations remain open; controlled recipients and bounded
  spending are still required. Parent checker binding is separately owned.
  Source publication does not establish installed adoption or overall completion.

## 2026-11-06 — Before the M4 prerequisite binding

- M4 collector dependencies and M5 workflows remain separate from the reviewed
  M1–M3 source slice. M6, native/provider acceptance and both ordinary FULL
  obligations remain open; controlled recipients and bounded spending are still
  required. Parent checker binding is separately owned. No installed adoption
  or overall completion follows from source publication.

## 2026-11-06 — Prior ordinary send description

- Interactive `cs draft-send <full-engine-draft-id>` approves the exact engine
  draft and checks recorded sent status. Cron denies it; the CLI has no
  headless/pause guard. Ambient Gmail connectors remain read/review tools.

## 2026-11-06 — Consolidated predecessor acceptance detail

- The released [bootstrap workflow](execution-plans/2026-10-08-capability-discovery.md)
  adds `cs-capabilities`: authoritative local procedures, canonical workflow
  bodies and engine catalog discovery without MCP. Engine acceptance and 19
  qualified native observations pass for the frozen bootstrap parent; these are
  retained observations, not fresh native execution of the integrated tree.
  Canonical instructions and discovery read routes retain the reviewed parent
  behavior; [integration verification](execution-plans/2026-10-10-bootstrap-integration.md)
  owns current kernel checks. Claude's standalone profile excludes identified
  ai-kit injection while preserving permissions and non-kit hooks. Historical
  runtime/configuration limits remain qualified; no universal compliance is established.
- Untagged source uses `cs-bootstrap` with a local-only plain invocation and
  brief confirmation, and `company/other-systems.md` for other systems. Published
  `v0.52.0` and MrCall retain `cs-capabilities` and `company/claude-extra.md`.
  Old guide bytes and bootstrap directories are preserved during restamping;
  [rename verification](execution-plans/2026-10-11-bootstrap-name.md) owns checks.
- `cs-instructions` supplies the interactive teaching workflow on all three
  hosts. Its predecessor has 33 accepted native cases for publication, narrow
  Git commits and refusals; current explanation behavior passes its separate observed cases. MrCall installs the explanation update; Café 124 retains the predecessor; see the
  [completed plan](execution-plans/2026-10-07-cs-instructions-skill.md).
- `cs-legal-research` is a released interactive Italian/EU legal-research skill
  with four references and a date-arithmetic helper. MrCall installs its canonical
  files on all three host paths; Café 124 retains its previous pin. The instruction-level
  boundary and distribution contract live in [agent-skills.md](agent-skills.md),
  with evidence in the [legal plan](execution-plans/2026-10-08-legal-research-skill.md).

## 2026-11-06 — Pre-integration source status

- Interactive-reply M1–M5 main integration needs reviewed predecessor dependencies.
  M6, native/provider acceptance and both ordinary FULL obligations remain open;
  controlled fixture identities and bounded spending remain required. Parent
  completion-checker binding is separately owned. This publication closes none
  of those obligations and changes no installed package or service.

- [Exact draft identity](execution-plans/2026-09-16-exact-draft-identity.md)
  preservation, pairing and reconciliation are unimplemented. Gmail sends can
  leave stale mirrored drafts; current pairing uses thread/recipient inference,
  and Gmail-only review rows have no authored body.

## 2026-10-16 — Stripe source state before operator adoption

- The [Stripe candidate](../../docs/execution-plans/2026-10-16-stripe-connection.md)
  adds an interactive shared skill and typed bridge to Desktop-owned private
  reads. Credential setup belongs to Desktop; no provider write, scheduled
  enrichment or automatic memory retention is authorized. Source/native/provider
  acceptance and publication remain separate gates.

## 2026-10-11 — Source integration before isolated bootstrap release

- The integrated [bootstrap candidate](execution-plans/2026-10-08-capability-discovery.md)
  adds `cs-capabilities`: authoritative local procedures, canonical workflow
  bodies and engine catalog discovery without MCP. Engine acceptance and 19
  qualified native observations pass for the frozen bootstrap parent; these are
  retained observations, not fresh native execution of the integrated tree.
  Canonical instructions and discovery read routes retain the reviewed parent
  behavior; [integration verification](execution-plans/2026-10-10-bootstrap-integration.md)
  owns current kernel checks. Claude's standalone profile excludes identified
  ai-kit injection while preserving permissions and non-kit hooks. Historical
  runtime/configuration limits remain qualified; no universal compliance or
  live-clone adoption is established.

- The local [contextual-email guard](execution-plans/2026-10-08-contextual-email-assignment-guard.md)
  negotiates strengthened engine enforcement for chat and exact draft sending,
  carrying original source/thread/draft context. Fixed-template bulk retains its
  existing path. It is unreleased; hosted pins and installed clones are unchanged.
  The separately owned MrCall launcher remains an uninstalled handoff.

- `cs-legal-research` is an untagged interactive Italian/EU legal-research skill
  with four references and a date-arithmetic helper. Three-host discovery and
  local gates pass; no maintained clone installs it. The instruction-level
  boundary and distribution contract live in [agent-skills.md](agent-skills.md),
  with evidence in the [legal plan](execution-plans/2026-10-08-legal-research-skill.md).

1. Release and adopt the integrated bootstrap candidate only under a separately
   authorized release task.

## 2026-10-11 — Superseded pre-adoption state

  Both maintained clones install public `v0.51.0` at `5609207` and report `0.51.0`.
  Scoped FULL, provider acceptance and lock-only rebuilds pass; the legacy July
  harness remains red on retained `v0.50.0`. Release evidence belongs to the
  [playbook plan](execution-plans/2026-09-20-company-customer-service-playbooks.md).

- The [authorized bootstrap release](execution-plans/2026-10-11-bootstrap-release.md)
  passes pre-release and at-tag suites plus scoped read-tier fixture acceptance.
  Publication and MrCall adoption remain pending; Café 124 stays on its existing
  pin. Remote MCP remains separate. Wide dossier/review latency is still unresolved.

**Current operational pin** (2026-10-08): **`v0.51.0` on both maintained
clones**. Both install public tag `5609207`, report `0.51.0`, and pass independent
lock-only rebuilds resolving that exact commit. Scoped current FULL acceptance,
real provider reads, preserved permissions, paused-launcher checks and authenticated
identity/assignment/capability reads pass. Clone-local triage corrections and v9
harness layouts are preserved. Six hosted engines have compatible source and trust;
MrCall support and a staff member’s personal mailbox remain in separate company spaces. Customer sends, paid ticks,
real assignment mutations and installer GUI acceptance are outside these checks.
The prior operational record is preserved in `docs/active-context-archive.md`,
with identified outside correspondence details and personal-mailbox labels
replaced by neutral descriptions.


## 2026-10-11 — Pre-bootstrap release state

- **Latest release tag: `v0.51.0`. Current HEAD status: untagged.** These sentences
  are parsed by `tests/test_release_consistency.py`; preserve their wording.
  Both maintained clones install public `v0.51.0` at `5609207` and report `0.51.0`.
  Scoped FULL, provider acceptance and lock-only rebuilds pass; the legacy July
  harness remains red on retained `v0.50.0`. Release evidence belongs to the
  [playbook plan](execution-plans/2026-09-20-company-customer-service-playbooks.md).

# Archived active context

## 2026-10-11 — Authorized bootstrap release boundary

- The uncommitted [bootstrap candidate](execution-plans/2026-10-08-capability-discovery.md)
  adds `cs-capabilities`: authoritative local procedures, canonical workflow
  bodies and engine catalog discovery without MCP. Engine acceptance and the
  nineteen observed kernel cases on Claude Code, Codex and OpenCode pass with
  independent review. Complete retained observations are rechecked by the frozen
  current auditor; this is not a new native execution. Catalog negotiation stops
  and explanation-only routing are verified for these cases. The standalone
  Claude profile excludes identified ai-kit injection while preserving permissions
  and non-kit hooks. Runtime/configuration limitations remain qualified in the
  plan; no universal compliance or live-clone adoption is established.

- Bootstrap release and maintained-clone adoption remain separate authorization;
  remote MCP remains a separate workstream.

1. Release and adopt the isolated bootstrap candidate only under a separately
   authorized release task.

## 2026-10-10 — Bootstrap candidate before local integration

- The uncommitted [bootstrap candidate](execution-plans/2026-10-08-capability-discovery.md)
  adds `cs-capabilities`: authoritative local procedures, canonical workflow
  bodies and engine catalog discovery without MCP. Engine acceptance and the
  nineteen observed kernel cases on Claude Code, Codex and OpenCode pass with
  independent review. Complete retained observations are rechecked by the frozen
  current auditor; this is not a new native execution. Catalog negotiation stops
  and explanation-only routing are verified for these cases. The standalone
  Claude profile excludes identified ai-kit injection while preserving permissions
  and non-kit hooks. Runtime/configuration limitations remain qualified in the
  plan; no universal compliance or live-clone adoption is established.

## 2026-10-10 — Bootstrap evidence-definition predecessor snapshot

- The uncommitted [bootstrap candidate](execution-plans/2026-10-08-capability-discovery.md)
  adds `cs-capabilities`: authoritative local procedures, canonical workflow
  bodies and engine catalog discovery without MCP. Engine catalog acceptance
  and closure are complete. Kernel static checks pass; native acceptance and
  final closure remain open. The current candidate makes catalog negotiation
  stops and explanation-only routing explicit. Its Codex audit verifies actual
  requested working directories; its OpenCode secret audit separates numeric
  host clocks from tool and engine contents. The standalone Claude profile
  excludes identified ai-kit injection while preserving permissions and non-kit
  hooks. Acceptance requires all nineteen cases on the same current candidate
  and independent semantic review. No maintained clone installs this candidate.

## 2026-10-10 — Bootstrap acceptance before qualified closure

- The uncommitted [bootstrap candidate](execution-plans/2026-10-08-capability-discovery.md)
  adds `cs-capabilities`: authoritative local procedures, canonical workflow
  bodies and engine catalog discovery without MCP. Engine acceptance is complete;
  kernel static checks pass and native acceptance remains open. Catalog negotiation
  stops and explanation-only routing are explicit. Acceptance requires nineteen
  observed cases on one frozen runtime, a separately frozen current post-capture
  auditor and independent semantic review. Retained observations require exact
  runtime equality and actual current-auditor replay; failed behavior requires a
  fresh attempt. The standalone Claude profile excludes identified ai-kit
  injection while preserving permissions and non-kit hooks. No maintained clone
  installs this candidate.

- Bootstrap native local and remote cases and kernel final closure remain open
  under the bootstrap plan. Engine fixture handoff and engine closure pass;
  remote MCP is separate work.

1. Complete bootstrap acceptance and review on the isolated candidates.

## 2026-10-10 — Bootstrap native acceptance predecessor snapshot

- The uncommitted [bootstrap candidate](execution-plans/2026-10-08-capability-discovery.md)
  adds `cs-capabilities`: local company rules, canonical workflow bodies and
  engine catalog discovery without MCP. Dispatcher and static distribution
  reviews pass. Engine catalog acceptance and closure are complete. Kernel
  native acceptance remains open. The operator has resumed completion on
  2026-10-10, including Claude and models other than Luna. Six Codex/Luna
  attempts passed only named-system and workflow cases; other attempts include
  wrong historical working directories, external skill reads and a catalog
  call after the engine advertised no catalog support. A repair makes the
  negotiation stop explicit and names the current clone's skill path; a
  supplementary Codex session audit checks actual requested working directories.
  The operator excludes ai-kit from clones; the tested profile preserves native
  permissions and non-kit hooks while excluding kit injection. Final acceptance
  requires all nineteen cases on the same current candidate and independent
  semantic review. Earlier native passes do not establish the repaired candidate.
  No maintained clone installs this candidate.

## 2026-10-09 — Bootstrap integration predecessor snapshot

## State now

Released [thread assignments](task-assignment.md) use signed engine authority,
guarded scoped drafts and exact inbound coverage. Both maintained clones install
`v0.51.0`; current scoped FULL and real bounded provider acceptance pass. The
legacy July harness remains red on the retained `v0.50.0` baseline. Six hosted
engines have verified assignment reads and root-owned trust. Local hardening is
closed with limits in the [closure record](execution-plans/2026-10-07-desktop-kernel-hardening-closure.md).

The unattended operator runs through Claude Code; engine APIs and kernel direct
classifiers have separate models, billing and stop controls. See
[runtime boundaries](operator-runtime.md). Engine daily caps do not cover all
operator activity, and CS_PAUSE does not stop engine processing.

- **Latest release tag: `v0.51.0`. Current HEAD status: untagged.** These
  sentences are parsed by `tests/test_release_consistency.py`; preserve their
  wording. Release verification records are in the [customer-service playbook plan](execution-plans/2026-09-20-company-customer-service-playbooks.md).
  Both maintained clones install public `v0.51.0` at `5609207` and report
  `0.51.0`. Lock-only rebuilds resolve that exact tag; authenticated identity,
  complete assignment-list and draft-policy capability reads pass on both.
- Vonage supports clone-scoped reads, provisioning previews, supervised
  domain/user creation and additive ACL changes with explicit credential
  references. Headless/paused mutations refuse. See [integration](integrations/vonage.md).
- Integration guides separate Vonage, Shopify, Drive and Faire. Faire application
  setup is documented; authenticated use and a kernel adapter remain unverified
  and unimplemented respectively.
- The engine owns mail classification, task judgement and company memory.
  Shared written projects are revisioned engine records; legacy clone folders
  remain recoverable in private Git history.
- `cs init --descriptor` consumes the explicit Desktop handoff. `cs setup` checks
  workspace, identity, preparation evidence, memory and agent tools; preparation
  counts do not certify reply quality or mailbox credential validity.
- Stamped AGENTS.md owns workspace instructions. CLAUDE.md is a one-time
  bootstrap; Claude Code, Codex and OpenCode share canonical skills.
- `cs-triage-mail` reads an optional clone-owned
  `company/customer-service-playbook.md`; the shared skill retains send and
  tool-approval boundaries across all three agent surfaces.
- Release `v0.51.0` adds bounded cross-mailbox reads with a fixed self-owner
  skip and named read/unreadable/skipped scope. Incomplete evidence refuses
  applicable sends; `send-first` retains its existing ungated contact-state path.
  [Fan-out acceptance](execution-plans/2026-10-06-fanout-bounded-reads.md) records
  real provider history, RFC-key parity and bounded FETCH latency on both clone
  candidates. Both original clones now install the immutable release.
- Role routing is opt-in through CS_LLM_ROUTE; send guards can use a direct
  classifier. `cs memory` reports the ten-store memory map.
- `cs ask` negotiates engine read-only chat policy version
  1 before sending a question. The scheduled wrapper denies all six command
  spellings of each raw mutating memory/update/preparation RPC surface. Focused
  policy tests, the deny-enumeration gate and `cs memory` pass.
- `cs instructions` compiles
  `company/customer-service-playbook.md`, `company/mailbox-identity.md` and
  `company/mailboxes/<email>.md` into the engine's reserved
  `operator-instructions` documents and, with `--commit`, stores them only
  through `instructions.store`. `cs project new/save/import` refuse the
  reserved slug; the cron wrapper denies the verb and the raw RPC in all six
  spellings; `cs setup` and `cs memory` report the company files as the
  standing-instructions store. The engine side is a separate `mrcall-desktop`
  change. Publication is verified against the real loopback fixture;
  production publication and Firebase authentication remain unverified.
- `cs-instructions` provides a canonical interactive standing-rule workflow
  across Claude, Codex and OpenCode. All 33 native fixture cases pass with
  independently checked publication, Git and refusal evidence. Implementation
  and final review are approved; both maintained clones install the workflow
  through the [completed plan](execution-plans/2026-10-07-cs-instructions-skill.md).
- `cs-legal-research` is a stamped skill for the interactive human's own legal
  questions under Italian and EU law, with four reference documents and a
  date-arithmetic helper, all shipped as `.j2` templates and stamped verbatim
  ([agent-skills.md](agent-skills.md)). Its interactive-only boundary is
  instruction-level. Local gates pass and each host discovers it natively in a
  fixture ([plan](execution-plans/2026-10-08-legal-research-skill.md)). It is
  untagged and no clone installs it.
- Interactive `cs draft-send <full-engine-draft-id>`:
  it approves the exact engine draft and checks recorded sent status. The
  supplied cron wrapper denies the command; the CLI has no headless/pause guard.
  Guidance reserves ambient Gmail connectors for reviewing engine-owned drafts.
- Scheduled Claude retries only after a proven pre-tool quota/payment refusal.
  The optional OpenRouter model and per-tick budget are manifest knobs. Fixed
  owner mail reports route/model changes and stops. Café 124 runs the generated
  draft-only wrapper; MrCall runs its clone-owned send launcher through the
  same supervisor. The supervisor checks each launcher's permissions against
  its resolved triage mode before starting Claude. Both clones configure $4
  fallback budgets. MrCall uses its clone-owned Anthropic API primary and
  fixed missing/restored-key notices. Reply quality requires separate acceptance.

- Pricing and triage integration and acceptance remain open under the
  [pricing plan](execution-plans/2026-09-21-pricing-skill-production-economics.md),
  with candidate work on `work/pricing-triage-20261001` at `d16e3e5`.

## Unresolved

- Engine and direct-classifier failover remain separate from scheduled Claude
  recovery; the [broader plan](execution-plans/2026-09-27-operator-llm-recovery.md)
  is still active.

- The [exact-draft-identity plan](execution-plans/2026-09-16-exact-draft-identity.md)
  specifies preservation proof, exact pairing and reconciliation. These are not
  implemented; a Gmail send outside the engine can still leave a stale mirrored
  draft. Current pairing uses thread/recipient inference, and Gmail-only rows
  have no authored body in review. Dated inventory counts are in the archive.
- MrCall support and Mario have separate company spaces: peer assignment
  evidence remains unknown across that boundary. No company join is part of
  this release. Live unanswered-mail parity and review-latency acceptance
  remain open.
  `cs unanswered --all-buckets` reports incomplete assignment authority and
  exits 3; canonical triage guidance retains held threads.
- Clone-local help routing and MrCall triage prose contain reviewed corrections
  beyond the tagged templates. Preserve these documentation adaptations on the
  next stamp; the factory help/triage descriptions still need alignment.

- Paid agent-tick/live draft behavior remains outside read-only FULL checks.
  Instruction tests do not establish agent-behavior proof or revoke ambient
  permissions. Historical clone send posture requires checks in that clone.
- Live SIP/customer-trunk acceptance, telephone-number association, PBX setup
  and secondary-account onboarding remain separate from the release checks.

## Next

1. Continue exact draft identity from its active plan; verify canonical send and
   reconciliation before a new release/clone rollout. No send is part of doc-end.
2. Diagnose unanswered-mail disagreement and close evidence/latency gaps in the
   owning engine or kernel path rather than adding parallel judgement.
3. Complete secondary-account onboarding when requested and replace internal
   verification terminology in operator-facing update output.

## 2026-10-08 — Before authorized MrCall company sharing

- The [exact-draft-identity plan](execution-plans/2026-09-16-exact-draft-identity.md)
  specifies preservation proof, exact pairing and reconciliation. These are not
  implemented; a Gmail send outside the engine can still leave a stale mirrored
  draft. Current pairing uses thread/recipient inference, and Gmail-only rows
  have no authored body in review. Dated inventory counts are in the archive.
- MrCall support and Mario have separate company spaces: peer assignment
  evidence remains unknown across that boundary. No company join is part of
  this release. Live unanswered-mail parity and review-latency acceptance
  remain open.
  `cs unanswered --all-buckets` reports incomplete assignment authority and
  exits 3; canonical triage guidance retains held threads.
- Clone-local help routing and MrCall triage prose contain reviewed corrections
  beyond the tagged templates. Preserve these documentation adaptations on the
  next stamp; the factory help/triage descriptions still need alignment.

## 2026-10-08 — Superseded release state

**Current operational pin** (2026-10-08): **`v0.50.0` on both maintained
clones**. Both install public tag `29ab764`, report `0.50.0`, and pass
independent lock-only rebuilds resolving that exact commit. Static verification
passes on both clones, including runtime equality, command help, canonical
instruction skills, preserved controls and authenticated `cs whoami` reads.
Local documentation adaptations preserve the installed harness routing and
correct older company/triage guidance. Production standing-rule publication and
paid draft/send behavior are outside these checks. The prior operational record
is preserved in `docs/active-context-archive.md`, with identified outside
correspondence details and personal-mailbox labels replaced by neutral
descriptions.

## 2026-10-08 — Before contextual email candidate reconciliation

Released [thread assignments](task-assignment.md) use signed engine authority,
guarded scoped drafts and exact inbound coverage. Both maintained clones install
`v0.51.0`; current scoped FULL and real bounded provider acceptance pass. The
legacy July harness remains red on the retained `v0.50.0` baseline. Six hosted
engines have verified assignment reads and root-owned trust. Local hardening is
closed with limits in the [closure record](execution-plans/2026-10-07-desktop-kernel-hardening-closure.md).

## 2026-10-08 — Superseded release state

Both maintained clones install public `v0.50.0` at `29ab764` and report
  `0.50.0`. Their lockfiles independently rebuild that exact tag; static
  verification and authenticated identity reads pass on both.

## 2026-10-08 — Superseded release state

Candidate [thread assignments](task-assignment.md) pass local CLI/transport,
full-suite and nine native workflow cases across Claude, Codex and OpenCode.
Version `v0.51.0` is prepared for authorized release. Both clone candidates pass
current scoped FULL acceptance and real bounded provider reads; the legacy July
harness remains red on the installed `v0.50.0` baseline. Production trust,
activation and original-clone upgrades remain pending. Local hardening is closed
with limits in the [closure record](execution-plans/2026-10-07-desktop-kernel-hardening-closure.md).

## 2026-10-08 — Release candidate before current FULL acceptance

Candidate [thread assignments](task-assignment.md) pass local CLI/transport,
full-suite and nine native workflow cases across Claude, Codex and OpenCode.
Version `v0.51.0` is prepared for release; production trust setup and both-clone
FULL acceptance remain pending before publication. Local hardening is closed
with limits in the [closure record](execution-plans/2026-10-07-desktop-kernel-hardening-closure.md).

  [Fan-out acceptance](execution-plans/2026-10-06-fanout-bounded-reads.md) retains
  live clone history, source-parity and latency obligations.

## 2026-10-08 — Release candidate supersedes prior source summary

- Cross-mailbox history includes configured profiles and read mailboxes.
  Incomplete evidence refuses applicable sends; send_first remains deliberately
  ungated. Sent/All Mail owns message-existence evidence; the engine owns judgement.

- Unanswered-mail disagreements and review-latency fixture gaps remain open.
  `cs unanswered --all-buckets` can exit 3 after unreadable mail without stderr;
  stamped skills do not explain that outcome.

## 2026-10-08 — Assignment verification before final native acceptance

Local [thread assignments](task-assignment.md) pass the fresh K1 CLI/transport
review and full kernel suite. Canonical three-host native acceptance is running.
Production trust setup, clone upgrades and release remain separate under the
[delivery plan](execution-plans/2026-10-08-engine-task-assignment-consumer.md).



## 2026-10-08 — Superseded assignment verification snapshot

Local [thread assignments](task-assignment.md) pass the fresh K1 CLI/transport
review. Canonical workflows are updated; full-suite and three-host native
acceptance are running. Production trust setup, clone upgrades and release
remain separate under the [delivery plan](execution-plans/2026-10-08-engine-task-assignment-consumer.md).


## 2026-10-08 — Superseded local hardening and unanswered snapshot

Local Desktop/kernel reliability gates and task/RPC contract checks pass.
The August umbrella is retired; exact source-only evidence, withdrawn work and
remaining owners are in the [closure record](execution-plans/2026-10-07-desktop-kernel-hardening-closure.md).
No new release, clone upgrade, installer/fleet acceptance or live cleanup is implied.

- Unanswered-mail disagreements and review-latency fixture gaps remain open.
  `cs unanswered --all-buckets` can exit 3 after unreadable mail without stderr;
  stamped skills do not explain that outcome.


## 2026-10-08 — Fan-out scope supersedes prior summary

- Cross-mailbox history includes configured profiles and read mailboxes.
  Incomplete evidence refuses applicable sends; send_first remains deliberately
  ungated. Sent/All Mail owns message-existence evidence; the engine owns judgement.



## 2026-10-08 — Standing-instruction closure status

- `cs-instructions` has native fixture acceptance on Claude, Codex and OpenCode
  (33 cases). Independent integration/final closure remains in its
  [plan](execution-plans/2026-10-07-cs-instructions-skill.md); no clone rollout.


## 2026-10-07 — Standing-instruction fixture verification supersedes prior status

- `cs instructions` compiles
  `company/customer-service-playbook.md`, `company/mailbox-identity.md` and
  `company/mailboxes/<email>.md` into the engine's reserved
  `operator-instructions` documents and, with `--commit`, stores them only
  through `instructions.store`. `cs project new/save/import` refuse the
  reserved slug; the cron wrapper denies the verb and the raw RPC in all six
  spellings; `cs setup` and `cs memory` report the company files as the
  standing-instructions store. The engine side is a separate `mrcall-desktop`
  change; the verb is untested against a live engine.


## 2026-10-08 — Superseded release-tag snapshot

- **Latest release tag: `v0.49.0`. Current HEAD status: untagged.** These
  sentences are parsed by `tests/test_release_consistency.py`; preserve their
  wording. Release verification records are in the [customer-service playbook plan](execution-plans/2026-09-20-company-customer-service-playbooks.md).
  Both maintained clones install the public `v0.49.0` tag at `1aea012` and
  report `0.49.0`. Their pinned lockfiles rebuild the same package.


## 2026-10-08 — Prior operational pin and pending adoption

**Current operational pin** (2026-09-30): **`v0.49.0` on both maintained
clones**. Both install the public tag at `1aea012`, report `0.49.0`, and their
lockfiles resolve that commit. Upgrade commits: `mrcall-cs` `2f01ea5`,
`124-cs` `48af02c`/`824206a`. The standing-instructions documents were stored
through the running engine before its deploy (nine documents, read-back
verified). Re-collaudo actually run: the FULL harness tier on both clones
against the day-0 baselines — every red is the reviewed baseline drift the
v0.43–v0.48 pins already classify (help/skill additions, allow-list growth,
whoami/mailbox state, dedup snapshot, removed rate-cap locks); the paused-cron
proof is green on both, and no red is attributable to this release. On top:
`cs instructions` dry-run "unchanged" and `cs setup` "match" on both clones,
and on `mrcall-cs` (whose engine runs the new code) a rule round-trip —
playbook edit → `cs instructions --commit` → the engine quotes it → revert.
The Café 124 daemons still run pre-M1 engine releases, so 124's live reads
ran against the old engine; its documents are stored, unread until those
releases are rebuilt. Record and open items: meta-repo plan
`docs/execution-plans/2026-09-30-retire-user-notes.md`. `mario124-cs` stays
on `v0.35.0`; its identity document is stored by `124-cs`.


  Both maintained clones install the public `v0.49.0` tag at `1aea012` and
  report `0.49.0`. Their pinned lockfiles rebuild the same package.

  and final review are approved; live clone adoption remains pending under the
  [plan](execution-plans/2026-10-07-cs-instructions-skill.md).

## 2026-10-08 — Standing-instruction acceptance before recovery completion

  change; the verb is untested against a live engine.
- `cs-instructions` provides a canonical interactive standing-rule workflow
  across Claude, Codex and OpenCode. Native acceptance and release remain
  pending under the [plan](execution-plans/2026-10-07-cs-instructions-skill.md).

## 2026-10-08 — Pre-closure instruction and runtime observations

- `cs-instructions` provides a canonical interactive standing-rule workflow
  across Claude, Codex and OpenCode. Acceptance evidence is being regenerated
  after temporary evidence loss; the [plan](execution-plans/2026-10-07-cs-instructions-skill.md)
  records completion and release obligations.

  fixed missing/restored-key notices; its funded OpenRouter probe succeeded.
  Recent observed scheduled ticks exit 0; that alone does not certify each reply.

- Pricing and triage work is committed separately on
  `work/pricing-triage-20261001` at `d16e3e5`; its five source files preserve
  the original working copies exactly. Integration and acceptance remain open
  under the [pricing plan](execution-plans/2026-09-21-pricing-skill-production-economics.md).

# Active Context — archive (cs-kernel)

Pruned session narrative from `docs/active-context.md`, relocated verbatim,
dated, newest-first. Cold storage: `/doc-start` never reads this file. It
exists to answer "when did we do X" without reconstructing it from
`git log -p docs/active-context.md`.


## 2026-10-01 — Snapshot before cross-session reconciliation

## State now

The unattended operator runs through Claude Code; engine APIs and kernel direct
classifiers have separate models, billing and stop controls. See
[runtime boundaries](operator-runtime.md). Engine daily caps do not cover all
operator activity, and CS_PAUSE does not stop engine processing.

- **Latest release tag: `v0.48.0`. Current HEAD status: untagged.** These
  sentences are parsed by `tests/test_release_consistency.py`; preserve their
  wording. Release verification records are in the [customer-service playbook plan](execution-plans/2026-09-20-company-customer-service-playbooks.md).
  Both maintained clones install the public `v0.48.0` tag at `fd669008`
  and report `0.48.0`. This local checkout is behind `origin/main`; its
  `pyproject.toml` still declares `v0.46.1`.
- Vonage supports clone-scoped reads, provisioning previews, supervised
  domain/user creation and additive ACL changes with explicit credential
  references. Headless/paused mutations refuse. See [integration](integrations/vonage.md).
- Integration guides separate Vonage, Shopify, Drive and Faire. Faire application
  setup is documented; authenticated use and a kernel adapter remain unverified
  and unimplemented respectively.
- The engine owns mail classification, task judgement and company memory.
  Shared written projects are revisioned engine records; legacy clone folders
  remain recoverable in private Git history.
- `cs init --descriptor` consumes the explicit Desktop handoff. `cs setup` checks
  workspace, identity, preparation evidence, memory and agent tools; preparation
  counts do not certify reply quality or mailbox credential validity.
- Stamped AGENTS.md owns workspace instructions. CLAUDE.md is a one-time
  bootstrap; Claude Code, Codex and OpenCode share canonical skills.
- `cs-triage-mail` reads an optional clone-owned
  `company/customer-service-playbook.md`; the shared skill retains send and
  tool-approval boundaries across all three agent surfaces.
- Cross-mailbox history includes configured profiles and read mailboxes.
  Incomplete evidence refuses applicable sends; send_first remains deliberately
  ungated. Sent/All Mail owns message-existence evidence; the engine owns judgement.
- Role routing is opt-in through CS_LLM_ROUTE; send guards can use a direct
  classifier. `cs memory` reports the ten-store memory map.
- Untagged source makes `cs ask` negotiate engine read-only chat policy version
  1 before sending a question. The scheduled wrapper denies all six command
  spellings of each raw mutating memory/update/preparation RPC surface. Focused
  policy tests, the deny-enumeration gate and `cs memory` pass; this is not
  released or installed in a clone.
- Untagged source includes interactive `cs draft-send <full-engine-draft-id>`:
  it approves the exact engine draft and checks recorded sent status. The
  supplied cron wrapper denies the command; the CLI has no headless/pause guard.
  Guidance reserves ambient Gmail connectors for reviewing engine-owned drafts.
  The command is absent from the released tag; clone installation is unverified.
- Untagged source adds a deterministic scheduled-Claude fallback for a proven
  pre-tool quota/payment refusal. The optional OpenRouter model and per-tick
  budget are manifest knobs. Fixed owner mail reports route/model changes and
  stops. The generated wrapper reuses its draft-only deny list. Source tests
  pass locally; neither clone has this revision installed.
- A temporary read-only IMAP evidence reader was present in this snapshot;
  it was removed on 2026-10-01 after mailbox integration landed in an engine
  worktree. Live acceptance of that integration was still open.

## Unresolved

- The [exact-draft-identity plan](execution-plans/2026-09-16-exact-draft-identity.md)
  specifies preservation proof, exact pairing and reconciliation. These are not
  implemented; a Gmail send outside the engine can still leave a stale mirrored
  draft. Current pairing uses thread/recipient inference, and Gmail-only rows
  have no authored body in review. Dated inventory counts are in the archive.
- Unanswered-mail disagreements and review-latency fixture gaps remain open.
  `cs unanswered --all-buckets` can exit 3 after unreadable mail without stderr;
  stamped skills do not explain that outcome.
- Paid agent-tick/live draft behavior remains outside read-only FULL checks.
  Instruction tests do not establish agent-behavior proof or revoke ambient
  permissions. Historical clone send posture requires checks in that clone.
- Live SIP/customer-trunk acceptance, telephone-number association, PBX setup
  and secondary-account onboarding remain separate from the release checks.

## Next

1. Continue exact draft identity from its active plan; verify canonical send and
   reconciliation before a new release/clone rollout. No send is part of doc-end.
2. Diagnose unanswered-mail disagreement and close evidence/latency gaps in the
   owning engine or kernel path rather than adding parallel judgement.
3. Complete secondary-account onboarding when requested and replace internal
   verification terminology in operator-facing update output.


## 2026-09-16 — Snapshot before cross-repository session closure

## State now

The unattended operator is a Claude Code process; engine API calls and kernel
direct classifiers have separate model/billing/stop controls. See [runtime boundaries](operator-runtime.md).

- **Latest release tag: `v0.45.0`. Current HEAD status: untagged.**
  The published tag and both maintained clones passed their release
  verification under the [rollout plan](execution-plans/2026-09-14-vonage-production-rollout.md).
  Both production clones have v0.45.0 installed and independent lock rebuilds.
  Original operator pause states are restored; crontab is unchanged.
- The Vonage CLI supports clone-scoped reads, provisioning previews, supervised
  domain/user creation and additive public ACL updates. Provider credentials
  resolve only from explicit clone references. Headless and paused mutations
  refuse; password handoff stays outside model prompts. See
  [Vonage](integrations/vonage.md) for the exact boundary.
- The README's integration index routes to separate Vonage, Shopify, Drive and
  Faire guides. Faire application setup is documented; authenticated API use
  and a kernel adapter remain unverified/unimplemented respectively.
- The engine owns mail classification, task judgement and company memory.
  Shared written projects use revisioned engine records, separate from entity
  memory. Legacy project folders remain recoverable in private clone Git.
- `cs init --descriptor` uses an explicit desktop handoff; `cs setup` checks
  workspace, engine identity, preparation evidence, memory and agent tools.
  Preparation counts do not prove reply quality or mailbox credential validity.
- Workspace instructions live in stamped `AGENTS.md`; `CLAUDE.md` is a one-time
  bootstrap. Claude Code, Codex and OpenCode share canonical skills.
- Cross-mailbox history spans configured profiles and read mailboxes. Incomplete
  evidence refuses applicable sends; `send_first` remains deliberately ungated.
  Sent/All Mail owns message-existence evidence; the engine owns judgement.
- General role routing remains opt-in through `CS_LLM_ROUTE`; the send guard
  can use a direct classifier. `cs memory` reports the ten-store memory map.
- The untagged working tree adds `cs draft-send <full-engine-draft-id>` as the
  canonical interactive path for contextual mail. It approves one exact engine
  draft ID, verifies the engine recorded `status=sent`, and remains denied to
  headless execution. Stamped guidance reserves Gmail and other ambient mail
  connectors for review rather than sending engine-owned drafts.

## Unresolved

- No customer trunk mutation or real SIP authentication/call was part of release
  validation. Telephone-number association and PBX configuration remain separate.
- The six reported disagreements between `cs unanswered` and Sent evidence remain
  undiagnosed. Repair the engine verdict or sweep window, not a parallel judgement.
- Review-latency criteria 2–4 lack fixture gates for verdict corrections and
  round-trip/message bounds; historical engine LLM latency is not remeasured.
- `cs unanswered --all-buckets` can exit 3 after unreadable mail without stderr;
  the stamped skills do not explain that outcome.
- Paid agent-tick/live draft behavior, including an `evidence_incomplete` refusal,
  remains outside the read-only FULL harness. Outbound sourcing has instruction
  tests but no demonstrated agent-behavior proof.
- Historical clone observations of send posture and ambient provider credentials
  need checks in their owning environments. Interactive skills cannot revoke
  ambient permissions. MrCall preparation backlog needs normal engine updating.
- Secondary-account onboarding remains separate from the released mint command.
- The contextual-send command is not released or installed in maintained clones.
  A Gmail send performed outside the engine can still leave its mirrored engine
  draft stale; exact reconciliation belongs in the engine and is not designed.
- The Café 124 audit currently sees 5 Gmail drafts and 61 engine drafts, paired
  into 63 logical rows. Three Gmail rows pair with engine drafts; two exist only
  in Gmail. Existing pairing is inferred from thread/recipient, and Gmail-only
  rows carry no body into review. See the active exact-draft-identity plan.

## Next

1. Implement the exact-draft-identity plan, then release and roll out the
   canonical send and reconciliation changes after clone verification.
2. Diagnose unanswered-mail disagreement and close evidence/latency gaps.
3. Complete secondary-account onboarding when requested; replace internal
   verification terminology exposed by `cs update` with operator-facing language.


## 2026-09-14 — Snapshot before Vonage production adoption


- **Latest release tag: `v0.45.0`. Current HEAD status: untagged.** These
  sentences are parsed by `tests/test_release_consistency.py`; preserve their
  wording. Release, push and operational clone upgrades require explicit
  authorization and the release procedure's verification gates.
- Workspace instructions are stamped into `AGENTS.md`; `CLAUDE.md` is a
  one-time bootstrap. Claude Code, Codex and OpenCode share canonical skills.
- The engine owns mail classification, task judgement and company memory.
  Shared company memory exists in the companion engine implementation;
  `cs setup` checks its availability through `memory.status`; both maintained
  operational clones passed this read during the authorized release verification.
- `cs memory` reports the ten-store map. Outbound sourcing instructions require
  memory first and a second source when memory is empty. Their runtime semantic
  effectiveness is still a verification gap below.
- Cross-mailbox history uses profile accounts and declared read mailboxes.
  Unreadable evidence causes applicable send gates to refuse; `send_first`
  remains deliberately ungated. The engine remains authoritative for judgement,
  while Sent/All Mail remains the dedup source.
- Provider routing is partial: the send guard can use a direct classifier;
  general role routing remains opt-in through `CS_LLM_ROUTE`.
- Both maintained clones now run the public `v0.44.0` tag. Their locks rebuild
  independently; read-only FULL comparisons found no material regression.
  Existing crontab and clone-specific deny rules were preserved, and temporary
  upgrade pauses removed. The release record identifies remaining harness drift.

**Vonage connection.** The integrated candidate adds clone-scoped provider
configuration, account inspection, preview/authorized SIP provisioning and
public ACL additions. Publication and deployment are in progress under the
[authorized rollout plan](execution-plans/2026-09-14-vonage-production-rollout.md).
The current production pin remains v0.44.0 until each upgrade is verified.

**Workspace setup.**

`cs init --descriptor PATH` selects an explicit desktop handoff, reuses that
selection for mailbox settings and credentials, and distinguishes creation,
installation and optional login outcomes. Login requires the engine to confirm
the configured UID and signed-in state.

`cs setup [--json]` checks workspace files, mailbox configuration, expected engine
identity, preparation evidence, company memory and external-agent executables.
Missing old-engine evidence stays unverified. Completed preparation requires
all three agent prompts and no pending memory processing. Processing counts do
not prove reply quality; mailbox credential validity and agent login are not
probed. Auth can refresh local caches; no business mutation is initiated.

Full local gates pass, including an isolated generated workspace, installation
of changed source into its own environment and a controlled local WebSocket.
The published v0.43.0 release includes these commands and guarded `login --mint`,
refresh-cache invalidation and closed cron stdin. Both operational clones prove
engine identity and shared-memory access. 124 is ready; MrCall has fourteen
messages awaiting preparation at the release check. Evidence lives in
[the delivery plan](execution-plans/2026-09-10-desktop-workspace-setup.md).

**Shared written projects.** Project documents move from
clone `docs/projects/` folders to revisioned company-engine storage, separate
from entity blobs. The work includes explicit import, checkout/save and selective
reads. The public v0.44.0 tag is installed in both maintained clones with independent
lock-only proofs. The hosted engine contains six 124 projects (28 documents) and
four MrCall projects (23 documents); independent downloads match source hashes.
Original folders are archived byte-exactly in the private clone Git histories
(124 `abd48c8`, MrCall `3f53462`) and removed from their working trees. A second 124 owner sees all
six shared projects. FULL comparisons have no unexplained regression. The
[brief](briefs/2026-09-10-shared-project-memory.md) and
[plan](execution-plans/2026-09-10-shared-project-memory.md) own current acceptance.

## Unresolved

- An operator report dated 2026-09-08 found six disagreements between
  `cs unanswered` and Sent evidence. It remains undiagnosed; resolve the engine
  verdict or sweep window rather than adding a parallel kernel judgement.
- Review-latency brief criteria 2–4 still lack fixture gates for the reported
  verdict corrections and round-trip/message bounds. Historical operator runs
  also reported substantial engine LLM latency; no new timing was measured.
- `cs unanswered --all-buckets` can exit 3 after a mailbox-read failure without
  stderr, and the stamped skills do not document that outcome.
- End-to-end observation of a draft-only tick encountering `evidence_incomplete`
  remains outstanding. The historical live gate also compares variable LLM prose
  and clock-dependent state; its reproducibility defect remains open.
- Outbound sourcing is tested as rendered instructions, not demonstrated agent
  behavior. Interactive skills cannot revoke ambient session permissions.
- Historical clone notes identify a mismatch between documented send posture
  and observed cron state, plus reliance on an ambient provider credential in
  another clone. These require deliberate checks in their owning environments;
  neither condition was re-observed or changed here.
- Secondary-account migration remains separate from the released mint capability.
  Automated FULL does not establish paid agent-tick or live draft behavior;
  the external harness still needs its obsolete rate-cap and cron assumptions
  updated. MrCall preparation backlog requires the normal engine update flow.

## Next

1. Complete secondary-account onboarding when requested and repair obsolete
   external-harness assumptions; the kernel rollout and lock proofs are complete.
2. Diagnose unanswered-mail disagreement and close the evidence/latency gaps.
3. Replace internal verification terminology still exposed by `cs update` with
   operator-facing language; promote clone-specific tools only under rule two.


## 2026-09-10 — snapshot before workspace-setup reconciliation

The following snapshot is preserved verbatim. Deployment and clone observations
are historical reports, not checks performed during workspace-setup development.

---
doc_baseline_commit: dd7b873579c9203b39bc04afdc2542a4d0e7b593
doc_baseline_date: 2026-09-08
---

# Active Context — cs-kernel

Scope: the volatile state of this kernel — the tag in force, what each clone
actually runs, and what is still open. Durable rules live in
[`AGENTS.md`](../AGENTS.md), per-tag detail in [`CHANGELOG.md`](../CHANGELOG.md),
and pruned narrative in [`active-context-archive.md`](active-context-archive.md).

## State now

- **Latest release tag: `v0.42.0`. Current HEAD status: untagged.** These
  sentences are parsed by `tests/test_release_consistency.py`; keep the wording
  and change only the values. Every published tag has a CHANGELOG entry with
  its re-test tier. Releasing, pushing, or upgrading a clone still requires the
  operator's explicit approval.
- **`v0.42.0` (2026-09-08, MINOR, static tier)**: a clone's charter is
  rendered into `AGENTS.md`; `CLAUDE.md` is a one-time bootstrap (`@AGENTS.md`)
  the kernel writes when absent and never re-stamps or ledgers, so a
  documentation harness that manages it is never reported as drift. The legacy
  `AGENTS.md -> CLAUDE.md` symlink is retired at write time on both stamping
  paths, the bootstrap lands only once `AGENTS.md` is a regular file, and a
  ledger-proven, untouched kernel default is superseded once. Brief and plan:
  `docs/briefs/2026-09-08-clone-harness-v8-shape.md`,
  `docs/execution-plans/2026-09-08-clone-harness-v8-shape.md`.
- **`v0.41.0` (2026-09-08, MINOR, FULL tier)**: the review-latency and
  engine-exit-code work of 2026-09-07/08 plus the three review fixes of gate
  51; all gates green at the tag. The engine defect behind the `cs ask`
  overflow on one clone is fixed and DEPLOYED (`mrcall-desktop` `2af67a5`,
  all five units restarted 15:41 UTC; meta-repo
  `docs/known-issues/2026-09-08-engine-chat-prompt-unbounded.md`).
- **The deployed mrcall-desktop engine is `2af67a5`** (deployed 2026-09-08
  15:41 UTC). All five `zylch-server@` units run it and serve
  `settings.get_secret`.
  Engine deployment means checkout HEAD plus restarted processes, never a pull
  alone.
- **The memory map is live on both clones.** `cs memory` (read-only,
  `--json`) prints the ten memory stores — authority, read/write surfaces,
  resolved location, presence or reachability. The membership rule and the
  store set live in charter § 10 (`templates/project/AGENTS.md.j2`); gate 48
  holds verb ≡ § 10 with no count literal. The engine row reports the RPC
  endpoint plus one of four probe verdicts, never a filesystem path — proven
  `reachable` against the real engine on both clones at the `v0.40.0`
  collaudo, and headless-under-the-cron-deny-set on `124-cs`.
  [Work trace](execution-plans/2026-09-03-memory-layer-map.md) (completed).
- **Two sourcing rules bind every outbound message.** Memory is the first source
  for any fact that will appear in one — not only entity facts — and an empty
  search obliges a second source rather than a derivation. They are stated once
  in `cs/templates/partials/outbound-fact-sourcing.md.j2` and included by
  `AGENTS.md.j2` § 9, `cs-triage-mail` § 2b and `cs-campaign-tick`. `cs-review`
  is not a host: it composes nothing and inherits them by reading `AGENTS.md`.
  The read path is `cs ask`; `cs chat` is denied to the cron. The rules ship
  abstract, because a concrete value correct in one country is inherited as
  false everywhere else.
- **Contact history is cross-mailbox everywhere — the human verbs and every
  send gate.** The fan-out reads profile accounts (credential from the engine
  handover) plus manifest-declared mailboxes (app passwords in
  `CS_READ_MAILBOX_PASSWORDS`, plain IMAP, strictly parsed). A mailbox that
  cannot be read is `unreadable`, never absent; a send gate meeting one
  refuses, names it, and mutates nothing; a `ready` draft row carries its
  incomplete evidence inline; the dossier verdict keys off "ever". Proven live
  on `124-cs` including fail-closed under a real authentication refusal.
  `send_first` stays deliberately ungated.
  [Work trace](execution-plans/2026-09-01-contact-history-across-mailboxes.md).
- **Both maintained clones declare, install and run `v0.42.0`** (2026-09-08,
  static tier: `cs --version`, one `cs whoami` and the stamped-file diffs on
  both; no cron tick inside either update window; both `requirements.txt` pin
  the tag). The tag is not yet on GitHub, so both venvs were installed from
  the local checkout; anything that rebuilds a venv from `requirements.txt`
  before the push fails. The CHANGELOG operational-pin marker carries the
  sign-off. `mario124-cs` (`/home/mal/124/mario124-cs`) is pinned at `v0.35.0`
  in the pre-`v0.42.0` shape; its tree has no commits and no remote, so that
  clone's own history starts whenever its operator makes it start.
- **The provider-routing seam is partial.** The send guard can call a direct
  classifier through `cs/worker_llm.py`; general `role=` routing remains opt-in
  through `CS_LLM_ROUTE`. Kernel-owned LLM work must stay fixed-output and
  company-neutral.

## Development workspace setup

The untagged development tree adds explicit `cs init --descriptor PATH`,
selected-profile mailbox handoff, truthful install/login outcomes, and
`cs setup [--json]`. Setup uses identity, preparation and memory read RPCs;
missing old-engine evidence stays unverified. Its email counts describe memory
processing, not reply quality. Agent executable presence does not verify agent
login. No new permission entries, versions, releases, or operational clone
upgrades accompany this work. [Delivery plan](execution-plans/2026-09-10-desktop-workspace-setup.md).

## Unresolved

- **`cs unanswered` disagreed with the Sent-archive evidence on six contacts**
  in a `124-cs` operator tick (2026-09-08 17:48 UTC, kernel `v0.41.0`): it
  listed three contacts whose last message had been answered and omitted
  three who were waiting. Reported by the tick's own review, not yet
  reproduced or diagnosed; the verb's answer comes from the engine's
  `needs_reply` judgement and the operator's screen, so the disagreement is
  either an engine verdict or a sweep window, not a kernel re-derivation.
- **Criteria 2–4 of the review-latency brief have no gate**: the three verdict
  corrections are proven by identical live counts across three runs, not by a
  fixture world; the round-trip and message bounds are unasserted.
- **`cs unanswered` exits 3 on a failed mailbox read with nothing on stderr
  under `--all-buckets`**, and no stamped skill documents that code.
- **One collaudo leg remains unobserved on both clones**: a draft-only campaign
  tick meeting an `evidence_incomplete` refusal end-to-end. Ticks run and pass,
  but with healthy credentials no refusal occurs, so the leg discharges only at
  a real credential failure or a deliberately injected one. Recorded in each
  clone's own active-context.
- **`mrcall-cs/docs/owner-actions.md` records a stopped-sends posture that is
  not current** — its two send crons were live before and after the upgrade
  window, and no `~/.mrcall-cs/CS_PAUSE` file exists. That file records the operator's own posture decision, so it is his
  to reconcile, not the kernel's.
- **The outbound sourcing rules are proven as rendered text, not as behaviour.**
  Gates hold that they appear once per surface and that no fourth surface can
  paste them in unnoticed. Whether a session actually reaches memory before
  composing needs a live engine and has not been exercised.
- **Interactive review has an ambient-permission boundary.** A rendered skill
  can contain no mutation path and can stop before repair, but it cannot revoke
  tools already granted to the surrounding Claude Code session. Hard isolation
  would require a separate restricted process and a different operator flow.
- **`mario124-cs` can consume an undeclared provider credential.** Its own env
  carries no provider key, but an ambient `ANTHROPIC_API_KEY` can make
  `llm_available()` true interactively and absent under cron.
- **A `/cs-operator` run is dominated by engine LLM latency** — about four
  minutes measured; `cs ask` and per-candidate `draft-reply` scale with count.
- Public-release onboarding on a fresh machine remains unverified. The development
  setup gate stamps an isolated workspace, installs the changed source into its
  own environment, and checks login/readiness against a controlled local engine;
  this does not prove public tag installation or live provider authentication.
- The collaudo `live` gate remains red-by-default because it diffs LLM prose and
  clock-dependent state. The meta-repo harness backlog owns that defect.
- **Shared company memory is decided, not built.** The product brief
  (meta-repo `docs/briefs/2026-09-05-shared-company-memory.md`, review-approved)
  lands in `mrcall-desktop`; the kernel's only follow-up, when it ships, is the
  engine-memory row's authority prose in `cs/memory_report.py`.

## Next

1. Observe the outstanding collaudo leg — a draft-only campaign tick meeting an
   `evidence_incomplete` refusal — at a cron cycle where one occurs.
2. Replace internal `re-collaudo` wording still exposed by `cs update` with
   plain operator language.
3. Promote reusable attachment-reading and scheduling pieces only when a second
   clone needs them, per the rule of two.

## 2026-09-08 — pruned at the v0.41.0 consolidation

Replaced in the living context by the `v0.41.0` state; kept verbatim.

- **Both clones declare, install and run `v0.40.0`** (2026-09-05, verified on
  the installed package, locks proven by solo-install, FULL collaudo green on
  both under their `CS_PAUSE` windows). The CHANGELOG
  operational-pin marker carries the sign-off. `mario124-cs`
  (`/home/mal/124/mario124-cs`) is pinned at `v0.35.0`; its tree has no commits
  and no remote, so that clone's own history starts whenever its operator makes
  it start.
- Next: FULL collaudo on both clones, then tag `v0.41.0` and re-pin them.

## 2026-09-04 — pruned at the memory-map consolidation

Stable behaviour shipped across v0.31.0–v0.36.0, each with its own CHANGELOG
entry; kept here rather than in the living context, which tracks what is
moving.

- **The open-work sources are intentionally different facts.** `cs unanswered`
  is a conversation-level, Gmail-Sent-anchored candidate sweep; the engine owns
  reply/automatic classification and its task ledger; `cs review` reconciles
  drafts, tasks, human takeovers, out-of-band closures, campaigns, and the last
  scheduled run. Gmail answers whether a message exists; the engine answers
  what kind of message it is.
- **Draft freshness is recomputed at review time.** `overtaken` and `superseded`
  are Gmail signals, `settled` is the engine's verdict, `ready` means only that
  none fired. Draft deletion is a named human action; the cron denies both
  draft-retirement paths.
- **The `cs-review` skill adjudicates attention.** It builds a
  conversation/task/draft ledger, reads full current threads, requires one of
  five explicit verdicts per candidate, and puts only positive-evidence
  `act_now` rows in the main agenda. Its work trace is
  [`execution-plans/2026-08-28-attention-agenda.md`](execution-plans/2026-08-28-attention-agenda.md).

## 2026-09-02 — pruned at the v0.37.0 consolidation

Stable behaviour with its own charter entry; kept here rather than in the living context, which tracks what is moving.

- **Two human-only ledger verbs remain distinct.** `cs handled` records work
  resolved outside email; `cs escalated` records a still-open contact taken over
  by a named human. Both remain visible and both are denied to the unattended
  operator.

## 2026-09-01 — settled by v0.34.0, pruned at the v0.37.0 release

Recorded here when it stopped carrying operational value: the behaviour is stable and documented in its own release entry.

- **`cs init` discovers engine identity and mailbox credentials.** It selects a
  matching mrcall-desktop descriptor, reads the mailbox password through
  owner-authenticated `settings.get_secret`, and falls back to a prompt only
  when the engine cannot provide it.

## 2026-09-01 — superseded by the v0.36.0 release

These claims were replaced when `v0.36.0` published the skills-only migration
together with the outbound-fact sourcing rules. Relocated verbatim from
`active-context.md`, grouped under their original sections.

### State now

- **All operator workflows are now project-scoped skills in the source tree.**
  `.claude/skills` is canonical; `.agents/skills` and `.opencode/skills` resolve
  those same bytes. Fresh renders have ten skills and no command directory;
  `cs update` retires the exact five command-era Claude/OpenCode paths and
  home-global Codex prompts while preserving unrelated files. The 43-gate suite
  and all ten independent skill validations are green. This work is untagged;
  its completed trace is
  [`execution-plans/2026-08-28-agent-skills-only.md`](execution-plans/2026-08-28-agent-skills-only.md).
- **Clone pins and installed packages are aligned only for `mario124-cs`.** On
  2026-08-28, it declares and runs `v0.35.0`. `mrcall-cs` still declares
  `v0.32.1` while its venv reports `0.35.0`; it must not be described as
  pinned-and-running one version until declaration and environment agree and
  are re-tested.

### Unresolved

- **The attention agenda is released but not yet live-operator verified after
  upgrade.** `mario124-cs` now declares and runs `v0.35.0`; the generated review
  skill still needs a read-only run against its live mailbox.
- **The skills-only migration is implemented but unreleased.** Its disposable
  `mario124-cs` proof passed without touching the real clone; publishing the
  MINOR release and upgrading the clone remain separate explicit actions.

### Next

1. Publish the skills-only MINOR release when authorized; the operator will
   perform the real clone upgrade separately.
2. Upgrade each clone when its operator chooses, run the release's static +
   live read-only re-test, then verify the real mario124 review against its
   live mailbox.
3. Reconcile each clone's declared pin with its installed package, then run the
   required re-test only after the operator explicitly requests the upgrade.

## 2026-08-28 — narrative pruned from `State now` at the v0.31.0 consolidation

Relocated verbatim from `active-context.md`; the binding constraints stayed
there, the mechanism detail and the tale of how each fact was learned moved
here.

From the `cs unanswered` bullet: "The unit is the thread, joined on
`References`/`In-Reply-To`/`Message-ID` already being FETCHed (`v0.25.0`); the
engine's `emails.needs_reply` decides whether a settled thread's last message
owes an answer, so a closing courtesy prints in its own section instead of as
work (`v0.26.0`). [...] charter invariant 4, *the engine is authoritative for
what it owns; when it is wrong, fix the engine*, was written from this."

From the deployed-engine bullet: "which the docs claimed for a day it was not.
[...] all five `zylch-server@` units restarted 2026-08-26 15:18–15:19 UTC, and
`cs rpc emails.needs_reply '{"thread_ids": []}'` answers
`{"threads": {}, "asked": 0, "note": null}` instead of `-32601 Method not
found`."

From the clone matrix: "Each `requirements.lock` [...] was installed ALONE
into a fresh `uv venv` rather than assumed to. **Re-pinning a clone is the
operator's own move unless he asks for it** — stated twice on 2026-08-21,
after a `cs update` overwrite cost him a hand-authored `manifest.toml`.
`124-cs`'s re-pin commit is separate from a same-session commit that only
catches its git history up to the `v0.27.0` it was already running (CHANGELOG
has the detail); an unrelated business-dossier edit on `124-cs` predates this
release and is untouched."

From the poisoned-ledger bullet: "A stored checksum may still fail to describe
its file — the manifest holds ONE value per path and answers both 'did the
template change' and 'did the clone change' with it — but no run can now leave
such an entry silently: the 'template unchanged' fast path reads the clone
file, restores it when it is missing, and lists it when it differs. [...] so
`docs/ARCHITECTURE.md`'s 'Kernel pin' row re-renders instead of being typed."

From the multi-provider bullet: "`cs/send_mail.py:162` → `send_guard.check` →
`evaluate` → `judge_register`, reached only on the **model-composed** send
path (`body_md is not None`), never on a fixed-template one. [...] — do not
infer this from the packaging, which is how this file carried the wrong answer
for a day. `ROLE_FAMILIES` (`v0.9.6`) resolves CLASSIFIER to `@glm` on
OpenRouter; Anthropic direct keeps `@claude-sonnet`, not served there."

## 2026-08-26 — two `Unresolved` items closed, verified against the code

Relocated verbatim from `active-context.md`. Both were still listed as open
when they had already been fixed.

**The `cs update` conflict amnesia is fixed in `v0.22.0`**: declining an
overwrite now restores the OLD stored checksum (`cs/project_update.py:627` and
`:630`), so the conflict is offered again on the next run. What survives is the
poisoned ledger on a clone that declined BEFORE that tag — `mrcall-cs`
`docs/ARCHITECTURE.md` — which is in `State now`.

**The duplicate declarations are gone**: `cs config` run inside each clone on
2026-08-26 ends with `No setting is declared in more than one place.` on BOTH.

- **`cs update` asks about a template conflict ONCE and then forgets it for
  ever.** `cs/project_update.py:528` records the newly rendered checksum into
  `file_checksums` before any branch runs, so declining the overwrite (or
  hitting the no-tty default, which keeps the local file) still stores "the
  clone is in sync with this render". On the next run the `rendered_checksum
  == old_tpl_checksum` short-circuit at `:535` skips the file entirely and the
  operator is never asked again — the clone keeps a stale template-owned file
  with no way for `cs update` to notice. It bit both clones at the `v0.14.0`
  re-pin: each kept a `campaigns/README.md` that was one release behind AND
  still carried an untranslated Italian sentence. Recovering it needed the
  stored checksum to be forced back to the clone file's own hash so the
  "unmodified, safe to overwrite" branch would fire. The fix is to record the
  rendered checksum only when the render is actually WRITTEN, and to keep the
  previous value when the operator declines.
- **`cs config` reports duplicate declarations on BOTH clones and nobody has
  acted on them**: 11 on `mrcall-cs`, 9 on `124-cs` — the same value written
  into `~/.<slug>-cs/.env` and `manifest.toml`. They agree today and the env
  layer wins in every case, so nothing is broken; the point is that two
  repositories of truth for one value eventually disagree, and on `124-cs` one
  of the duplicates is `cs_triage_mode` itself. Deleting the losing
  declaration is an operator decision (which of the two he wants to keep), so
  the 2026-08-24 re-pin reported them and changed neither.

## 2026-08-26 — the v0.12.0 … v0.26.0 arc, tag by tag (superseded by CHANGELOG.md)

Relocated from `active-context.md`, with the outside correspondents’ addresses and quoted acknowledgement replaced by neutral descriptions. The source had again accumulated a
release-by-release narrative that `CHANGELOG.md` owns properly. The
present-tense summary of what the surface IS now lives in `State now`.

- **Latest release tag: `v0.26.0`. Current HEAD status: untagged.**
  `v0.26.0` stops `cs unanswered` showing a closing courtesy as work. The
  judgement — *does this message need a reply* — was BUILT IN THE ENGINE
  (`zylch/utils/reply_need.py`, RPC `emails.needs_reply`, mrcall-desktop
  `1139da2`) rather than guessed here, because it is a judgement about what a
  person meant, in four languages, and a gratitude keyword list in `cs/` would
  have been a second source of truth drifting from the engine's. The kernel
  asks once per sweep (`cs/engine_view.settled`) and only ever moves a row into
  its own printed section, with the engine's own reason on the line. It keeps
  its own precondition: a verdict can re-label only a conversation Gmail says WE
  answered. An out-of-band `handled` record is no longer expired by a thank-you
  — the record is dated against the contact's newest message that actually owes
  something, which is what put one customer back on the queue
  the morning after a phone call closed the case. Live 45-day queue: headline 11 → 11
  byte-identical, *answered then they wrote again* 22 → 9, new *closing
  courtesy* 11; at 90 days the headline is 30 → 30 and another customer’s request
  stays at 71d. Against an engine without the method the verb degrades to
  exactly the `v0.25.0` reading and says so. FULL tier.
  `v0.25.0` makes `cs unanswered` read CONVERSATIONS instead of addresses, and
  ask the ENGINE what kind of message something is instead of re-deriving it
  from IMAP headers. Three rules the engine settled months ago now reach the
  sweep: our own auto-acknowledgement is not an answer (it was closing a
  customer's four product questions 17 seconds after he asked them, and had
  hidden him for 70 days), an inbound autoresponder is not a customer waiting,
  and a conversation we already answered — the one a closing acknowledgement lands
  on — is not the same job as one nobody has touched. The queue keeps every row
  and re-labels: `open` / `answered, then they wrote again` / `automatic, per
  the engine`. The charter gains the rule behind it — **the engine is
  authoritative for what it owns; when it is wrong, fix the engine** — in the
  kernel AND in the clone template, so a clone inherits it. FULL tier: it
  touches `gmail_archive`. `v0.24.0` makes `/cs-review` the ONE command an operator types when he sits
  down: `cs config` (the switch and the triage mode, read rather than inferred
  from a log tail), `cs unanswered --days 45 --crm` (the support queue, with
  customers as their own group via the CRM port), `cs --version` + `git log`
  (the pin actually installed, and what changed), a digest of
  `docs/owner-actions.md`, per-draft uids and the out-of-band records — paid
  for by a campaign block that had become 31 identical `[engaged]` rows. Its
  tone rule is a gate, not a preference: the kill-switch is the operator's
  standing decision and appears exactly once, as neutral state, with no alarm
  and no suggestion to lift it (gate 36). FULL tier — the operator's primary
  surface. `cs config` also gained the `system_senders` section.
  `v0.23.0` lets a `CS_SYSTEM_SENDERS` entry be an fnmatch pattern, because a
  bounce daemon's sending host rotates per message and an exact list is stale on
  the next bounce; the same matcher (`cs/addr_match.py`) now reads the
  `do_not_contact` table, which had kept comparing exactly and would have made a
  wildcard suppression quieten the queue while outreach still went out. FULL
  tier — the failure class is "a rule hides a real customer's mail".
  `v0.21.0` changes no code: it drops the clone index template to 162 rendered
  lines, moves its mechanism prose to `docs/ARCHITECTURE.md` § How it works,
  and deletes three passages that recounted history rather than describing the
  system. `v0.22.0` fixes `cs update`: declining an overwrite no longer
  advances the stored checksum, so a declined conflict is offered again
  instead of vanishing. Both are static tier.
  The `v0.9.x` train (2026-08-21) rebuilt the operator-facing surface. What each
  tag did is in `CHANGELOG.md`, not here — static tier through `v0.11.1`;
  `v0.12.0` (2026-08-23) removed the `RATE_CAP` send quota from the code;
  `v0.13.0` (2026-08-24) adds `cs config`, `cs draft-delete` and `cs handled`,
  puts `handled` in the cron wrapper's deny set, lets
  `[campaigns].excluded_campaign` hold more than one campaign, and finishes the
  `RATE_CAP` removal in the templates; `v0.14.0` (2026-08-24) makes a FINISHED
  campaign deliver nothing on any of the five send paths, enforcing
  `[pack].status` and the new typed `[pack].ends_on`. Those three are FULL
  re-collaudo. `v0.15.0` (2026-08-24) touches no `cs/` code: it cuts the
  stamped clone index from 290 to 187 lines so a clone's own doc gate passes
  again, and adds `docs/sessions/` to this repo's `.gitignore` and to the
  clone template's — **static tier, and the suites were waived by the
  operator, not run**. `v0.16.0` (2026-08-24) takes one company's operational
  facts out of the project templates — the `company/` prose slots are now
  instructions rather than the mother clone's own internals — extends the grep
  gate to the bare brand and adds a shape contract on those slots, and makes
  `company/**` create-if-missing so `cs update` never prompts about authored
  prose again; **static tier, suites waived by the operator, not run**.
  `v0.17.0` (2026-08-24) finishes that job on the last file that needed it:
  `docs/ARCHITECTURE.md` is generated all the way down, and the section it used
  to declare "NOT stamped" moves to the new `company/clone-notes.md` slot —
  **static tier, suites waived by the operator, not run**. `v0.18.0`
  (2026-08-24) makes `manifest.toml` the list of knobs that exist: six stamped
  fields nothing read are gone (`[knobs].dry_run`, `[knobs].autonomous`,
  `[repo].kernel_version`, `[skills]`, `[extensions]`,
  `[campaigns].posture_note`), and the three the code reads on every tick —
  `system_senders` and both send-guard knobs — are stamped for the first time.
  `founder_sweep_enabled` and `platform_env_path` were proposed for the same
  cut and KEPT, because what `cs config` reports for them is true.
  **Static tier, suites waived by the operator, not run.** `v0.19.0`
  (2026-08-24) makes the SMS send endpoint a kernel default, so
  `[sms].enabled` is the whole switch and `cs init` can no longer emit an SMS
  configuration that cannot send — **FULL tier by what it touches (`sms.py`,
  `campaign.py`, and send capability itself); the suites were waived by the
  operator and NOT run, so this tag shipped without the collaudo its own tier
  calls for.** `v0.20.0` (2026-08-25) adds `cs escalated`: the sibling of
  `handled` that says NOT resolved — still open, still owed an answer, but a
  named human has personally taken the contact over, so the machine stops
  offering them as work and no campaign path delivers to them. Every surface
  that hides them also prints them, aged; the cron denies the verb in all six
  command-text spellings, taking the wrapper's deny set from 34 to 40 entries.
  **FULL tier by what it touches (the campaign delivery paths and the
  permission surface).** `v0.8.0` remains the recorded tag→0.7.1 exception
  (object pinned immutable).

## 2026-08-21 — correction: the LLM path was never fully "unwired"

`active-context.md` claimed for weeks that the multi-provider LLM path was
"unwired — behavior-neutral for a clone until one call site opts in",
reasoning only about the `role=` / `CS_LLM_ROUTE` routing seam. A doc-critic
pass found the send guard's register judgment
(`cs/send_guard.py::judge_register` → `worker_llm.classify`) is a direct
provider call on the model-composed send path, gated by `llm_available()`
alone. The claim was materially wrong about when a clone spends provider
tokens. First repair inverted the send path (said "fixed-template" where the
code gates precisely the model-composed one) and was corrected in the same
session. The present-tense fact now lives in `State now`.

## 2026-08-21 — the v0.9.x arc, tag by tag (superseded by CHANGELOG.md)

Relocated from `active-context.md`, which had accumulated a release-by-release
narrative that `CHANGELOG.md` already owns properly:

`v0.9.4` clears the maintainer-facing noise from `cs update`'s output
(`--verbose` now owns the "left alone" notices). `v0.9.3` fixes `cs update
--check`, which still recommended the manual three-step upgrade v0.9.2 had
just replaced. `v0.9.2` makes `cs update` genuinely one command (the offer's
install used `python -m pip`, absent from uv-made venvs), exempts
`manifest.toml` from the overwrite flow, and stops the empty-diff conflict
prompt. `v0.9.1` added the `cs init` install offer (one y, venv+install done)
on top of `v0.9.0`'s session-surface release (`/cs-review` merge, `cs-`
prefix, `/cs-cron` `/cs-campaign` `/cs-help`, the `cs update` release offer,
human `cs whoami`, wizard slug + derived pin default, uvx quick-start).
Static tier throughout.

Shipped in `v0.8.0`/`v0.8.1` (MINOR, new CLI surface; static tier): `cs
init` writes `~/.<slug>-cs/.env` itself (getpass for the mailbox password,
`FIREBASE_WEB_API_KEY` from the Step-0 descriptor, `CS_ACCOUNTS` from the
accounts registry; never overwrites, EOF-safe, 0600) — gate 24; the README
quick-start cut to size, install snippets resolving the newest tag
dynamically (a literal `cs-kernel@vX.Y.Z` in README is now a gate failure);
the wizard's clone-pin default follows the operational pin.

Both live clones were re-stamped in place as the v0.9.0/v0.9.1 surface was
built (2026-08-19/21: renamed commands, new workflows, checksums), so their
re-pin changes no stamped file — it makes the installed CLI match the
surface they already carry.

## 2026-08-16 — v0.7.1 release: a tag must install as the version it claims

`v0.7.1` (commit `57c2caf`, 2026-08-16, pushed) fixes a package that
installed under the wrong number — `v0.6.1` and
`v0.7.0` were both tagged without bumping `pyproject.toml`, so a clone
pinned at either reports `0.6.0`, including from the `cs --version` that
`v0.7.0` adds. The release gate now checks `git show <tag>:pyproject.toml`
against every tag; writing that check surfaced the same drift at `v0.4.0`
and `v0.5.0`, all four recorded in `TAG_VERSION_EXCEPTIONS` because a
published tag is immutable and a recorded mistake beats a hidden one.

## 2026-08-16 — v0.7.0 release: the three things a newcomer reaches for

`v0.7.0` (commit `79d8ea3`, 2026-08-16) adds the three things a newcomer
reaches for and does not find: a root `cs --version` (it used to exit 2
with a usage dump), `cs login` auto-selecting the descriptor whose uid
matches the configured identity instead of offering a menu in which every
other entry is refused after the fact, and `cs update --check` / `--pin`
so a clone can learn a newer kernel tag exists without a hand-edit — with
no auto-bump, because requirements.txt is the operator's pin. Re-collaudo
declared **STATIC, both clones**: the first release under the amended
charter rule (tier decided by what the release touches, not by the semver
digit) — nothing here touches a send path, the auth boundary, a manifest
field or a permission byte. Deliberately NOT in it: the report-language
manifest field, reverted under the rule of two (both clones are Italian,
so no company needs the knob yet).

## 2026-08-16 — v0.6.1 onboarding-path patch

`v0.6.1` (commit `f75969e`, 2026-08-16) is the onboarding-path patch an
adversarial UX review forced: rendered files under `bin/` are created 0755
by both `cs init` and `cs update` (every clone ever stamped had a mode-0644
cron wrapper, so the documented crontab entry failed SILENTLY), an
unreachable engine prints one actionable line instead of a
`ConnectionRefusedError` traceback (catching `ConnectionError`, never
`OSError` — whose `FileNotFoundError` subclass would misreport a missing
file as an unreachable engine), the stamped templates stop shipping
`desktop.example.com` / "this is the mother clone" / unguarded `none`
adapter bullets / references to the non-existent `cs-template` and
`copier`, and the README documents `cs login`, the desktop app and its
daemon, troubleshooting, and the Gmail prerequisite. Three new gates
(20-22). The clones are NOT re-pinned to it yet — the operational pin
below is still `v0.6.0`.

## 2026-08-16 — both clones re-pinned to v0.6.0, FULL collaudo signed

Both clones were re-pinned to `v0.6.0` on 2026-08-16 and signed in live with
the new auth: `cs login` for the primary mailbox plus
`cs --account <name> login` for each configured secondary, each account
holding its own session file (mode 0600, per uid). FULL collaudo signed the
same day on both — the RED gates were the three declared deltas (help tree,
per-uid session paths, stamped auth-chain paragraph) plus live diffs that
were root-caused as non-regressions: engine-authored prose over identical
items, and `campaign_pending` losing its `send_sms` entries purely because
that branch is gated on `local_hour >= sms_hour` (18:00 Rome) and baseline
and candidate straddled it. Baselines re-frozen on both (cs-collaudo
`20e8785`); that live gate is RED-by-default by construction and the fix is
filed in `hb/docs/harness-backlog.md`. Operators remain paused on both
clones.

## 2026-08-16 — pin matrix at v0.6.0, operators paused (superseded by the v0.7.1 re-pin)

| Clone | Declared | Locked | Installed | Collaudo |
|---|---|---|---|---|
| `mrcall-cs` | `v0.6.0` | `v0.6.0` (commit `0d75ea6`) | `0.6.0` | full — signed 2026-08-16 |
| `124-cs` | `v0.6.0` | `v0.6.0` (commit `0d75ea6`) | `0.6.0` | full — signed 2026-08-16 |

The kernel runs per-invocation from each clone's venv (no long-running kernel
process). The provider side — the engine RPC contract the signed closes need —
is the mrcall-desktop daemons, deployed at `d239e5f` on 2026-08-03. Both
operators remain PAUSED (`CS_PAUSE`); revival is a separate operator action.

## 2026-08-15 — v0.6.0 auth release (Firebase refresh-token exchange)

The auth release (tag `v0.6.0`, commit `0d75ea6`, 2026-08-15) moves auth to a Firebase
refresh-token exchange via the Secure Token API: the vendor-only
service-account file leaves the mint path entirely, `cs login` reads the
profile descriptor the mrcall-desktop app writes at sign-in, and sessions
are stored PER ACCOUNT UID (`refresh_token-<uid>.json` / `id_token-<uid>.json`)
so `cs --account <name>` keeps working across logins. `cs --help` finally
lists `init`/`update`/`login`. FULL collaudo signed on BOTH clones
2026-08-16: permission bytes byte-identical, the three declared deltas being
the help tree, the per-uid session paths and the stamped auth-chain
paragraph (cs-collaudo `20e8785`). Do not move any released tag.

## 2026-08-09 — v0.5.2 release (`cs` console script + onboarding-wall fixes)

The previous release (tag `v0.5.2`, commit `7c4933c`, 2026-08-09) ships the `cs` console script
with the permission surface finished around it — deny sets enumerate six
command-text spellings (24-entry cron block, settings 65/7), placement-aware
gate — plus the customer-onboarding wall fixes (public install URLs, handled
`ConfigError` for unconfigured verbs, EOF/^C-safe `cs init`, release-tracking
wizard defaults), the reviewed-literals registry replacing the regex-law
charter grep, and the new `cs update` semantics (requirements.txt is
operator-owned; security-critical templates apply with a `*.local-bak`).
All 17 gates green at that tag (19 at v0.6.0).

## 2026-08-04 — v0.5.2 candidate — EOF-safe `cs update`

- The two `cs update` conflict prompts resolve a closed stdin (EOFError) to
  the declared keep-local default instead of crashing mid-run; the decision
  is printed. Gate 16 (`tests/test_project_update.py`) proves the real
  `python -m cs update` subprocess path with `stdin=DEVNULL` against a
  manufactured conflict. Not tagged; `v0.5.1` remains the latest release.
  Static re-collaudo at the next re-pin.

## 2026-08-04 — resolved watch items and completed steps

- ~~Both clones sit on `v0.4.5`~~ — RESOLVED 2026-08-04: `v0.5.1` released and
  both clones re-pinned with full collaudo (matrix above).
- ~~`cs update` crashes (EOFError) on a conflict prompt when stdin is not a
  tty~~ — FIXED on main 2026-08-04 (v0.5.2 candidate, gate 16): EOF resolves
  to the declared keep-local default and the decision is printed. Ships to
  clones at the next tag + re-pin (static tier).
- ~~Tag the corrective `v0.5.1`~~ — DONE 2026-08-03 (`b2f07b2`, gates green at
  the tag, pushed). `v0.5.0` never moves.
- ~~Re-pin both clones to `v0.5.1` with FULL collaudo~~ — DONE 2026-08-04,
  one clone at a time, `mrcall-cs` first (matrix above; probe closes verified
  live on both engines).

## 2026-08-01 — v0.5.1 corrective candidate — release truth gate

- Package metadata, changelog, active context and README guidance are checked by
  the release-consistency gate in `tests/run.sh` — repo files plus local git
  refs, no network. Latest release and current HEAD are separate facts, so a
  docs-only commit does not manufacture release drift.
- `v0.5.0` now documents the send-guard/draft-warning behavior and full
  re-collaudo tier instead of pointing at ephemeral agent reports.
- `cs tasks close` now signs the provider call as `actor="operator"` and sends
  a non-empty audit reason. This shape requires the engine RPC contract at
  `677e319` plus the follow-up close-history repair `1367e71` — both deployed
  to the five live daemons 2026-08-03, so the provider side is live. Rollout
  stays engine first (done), kernel second, paused operators last.
- Tagging procedure the release gate imposes: the release commit itself must
  already claim `Latest release tag:` + `Current HEAD status: tagged as` for
  the new vX.Y.Z, so the gate is red in the gap between that commit and the
  tag — commit, tag immediately, then verify the 15 gates AT the tag. The
  first post-tag commit flips the HEAD status back to untagged prose and pins
  the new tag's commit id in `IMMUTABLE_TAG_TARGETS`
  (`tests/test_release_consistency.py`); the anchor cannot ride the tagged
  commit because its own id does not exist yet.
- This section records working-tree intent only; it must not be described as
  tagged, pushed, installed or live before those actions are separately approved.

## 2026-07-30 — Gates all green (12/12 at v0.4.0, first time since v0.3.0)

Gate 1 (zero company literals) was red at every tag since `v0.3.0`. The fix
turned out to need **no new manifest fields**: the offending paragraph already
had `{{ engine_ws_url }}` available and simply never used it. Pulling that
thread exposed the real size of the problem — the operator's first name in 20+
places across the project templates, his personal mailbox as a search example,
a real customer's name in an incident note, and a `… | reject(…) | first`
expression in four templates that **crashed `cs init` under StrictUndefined
for any single-account clone**. All purged/fixed. Two new enforcements:

- Gate 1's pattern now also matches the operator's name and mailbox (the
  pattern documented in `CLAUDE.md` must be kept in sync with it).
- **Gate 12** (`tests/test_template_render.py`) renders all project templates
  (29 today; the test rglobs, no hardcoded count) with
  `cs init`'s own jinja env (StrictUndefined) in single- AND multi-account
  shapes, and sweeps the RENDERED output for literals — the source grep
  cannot see a literal the template engine assembles.

`tests/test_llm_client.py` (91 assertions, offline, hermetic — it neither
fetches the live catalog nor touches the operator's real cache file) runs as
gate 11 and includes the routing-seam tests: no `role=` never reaches the
worker even with the opt-in set; `role=` without the opt-in never reaches it
either.

## 2026-07-28..30 — v0.4.0 — multi-provider LLM + template literal purge

The kernel can now make its own LLM calls, with the provider and model as
configuration. Built in the `feat/multi-provider-llm` worktree, adversarially
reviewed (a subagent review produced 7 confirmed findings — all fixed and
re-verified), and verified end-to-end the way a clone runs it: clean venv,
`pip install "cs-kernel[llm]"`, real billed calls through both OpenRouter and
Anthropic direct.

- **`cs/model_catalog.py`** — the catalog is FETCHED, not hardcoded:
  `GET /v1/models` (no key) gives ids, ship dates and real prices for ~357
  models; 17 curated **families** (`@glm`, `@claude-opus`, …) resolve to a
  product line's newest member at call time. Disk cache (24 h TTL, atomic
  write), stale-cache fallback, static offline snapshot last; a corrupt cache
  reads as a missing cache. A hand-written model list was measurably wrong
  within eight days (three superseded ids, one price off 37%).
- **`cs/model_config.py`** — `Provider`/`Tier`/`Role` (one role:
  `CLASSIFIER`), `MODEL_<ROLE>` → `MODEL_<TIER>` → tier-family default
  (LEAD `@claude-opus`, WORKER `@claude-sonnet` — moving a role to a cheaper
  model must be EARNED by a measurement on that role's real task),
  `resolve_spec()` (dotted OpenRouter versions normalized to Anthropic's
  dashed form for the direct wire — `claude-haiku-4.5` 404s there, verified
  live 2026-07-30), `llm_env()` endpoint
  resolution over the same env chain as `Settings`, host-based (never
  substring) provider detection, `CS_LLM_PROVIDER=custom` without a base URL
  refuses to resolve (a config typo must not send a gateway credential to
  Anthropic's host).
- **`cs/llm_client.py`** — provider-correct auth header, `""` base_url
  normalization, unchosen credential nulled post-construction,
  `text_of()` raises on `stop_reason=="max_tokens"` BEFORE extracting text.
- **`cs/worker_llm.py`** — `call`/`complete`/`classify`;
  `DEFAULT_MAX_TOKENS=2048` sized for reasoning-model *thinking*, not the
  answer (at 64, two of seven A/B candidates truncated on all 61 items);
  `LLMConfigError` raised pre-send when a gateway-style id meets the
  Anthropic-direct wire.
- **`cs/rpc.py::chat(role=)`** — the routing seam. A ROLE-DECLARED call is
  served directly by the configured provider iff `CS_LLM_ROUTE=direct`
  (default: engine, unchanged). An empty `allow_tools` is deliberately NOT
  the signal: `cs draft-reply` and campaign composers also run tool-free and
  write customer-facing words, which stay on the engine (charter §4).
  `CS_LLM_ROUTE=engine` is the kill switch; direct-path errors are LOUD, no
  silent engine fallback. Engine response shape preserved verbatim.
- **`cs llm` verb group** — `show` / `models` (family, newest id, ship date,
  real price, what it is for) / `set` (validates the family before writing;
  refuses without a manifest slug) / `test` (one real round trip,
  `max_retries=0`).
- **Dependency:** `anthropic>=0.107` as the optional extra `cs-kernel[llm]`,
  imported lazily.
- **Nothing calls the new path yet.** No kernel call site passes `role=`, and
  `CS_LLM_ROUTE` defaults to the engine — v0.4.0 is behavior-neutral for a
  clone until it wires one call site (one argument) and opts in via env.

**Model choice, measured (2026-07-28, corrected 07-30):** A/B on the LIVE
classification task (`giada.py::_verdict` in the batch-2 campaign: 4-field
verdict with calendar date resolution, real prompt captured by monkeypatch,
61 real replies, engine baseline, hand-adjudicated gold, scored through the
clone's own `parse_verdict`). Recommendation **`MODEL_CLASSIFIER=@glm`**
(z-ai/glm-5.2): ties the engine's accuracy on the calls both completed
(56/58 each), zero unagreed schedule writes (the engine has one — a brief
acknowledgement interpreted as an immediate migration request), answered 61/61 where the engine's transport
failed 3, 3.1 s vs 33 s median, $1.17/1k calls. Per-token price does NOT
rank per-call cost (deepseek-v4-pro: 2.8× cheaper per token, 1.8× dearer
per call — it thinks in 434 tokens). Full record with per-item tables:
meta-repo `docs/briefs/2026-07-28-multi-provider-llm-ab.md` (quotes customer
mail; never enters this repo).

## 2026-11-25 — State before terminal mailbox reconciliation

````markdown
---
doc_baseline_commit: 1e7a429d2f44029b481d2bf558a612c21f75af5e
doc_baseline_date: 2026-11-25
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Latest release tag: `v0.76.1` (published); Current HEAD status: untagged.** Both normal maintained clones install the actual HTTPS tag at `6b5fa007`. It preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Pre-tag and at-tag suites exit zero on unchanged 164-file product bytes, with the optional golden-pack case skipped. Independent final review approves cumulative FULL acceptance on both normal local installations. This includes both package comparisons, retained dependencies, 115 denies and four installed safety suites per clone, and authenticated identities. All seven hosted engines independently run dev16 from Desktop `626d303d`; their actual R2 switch and full payload/process bindings pass independent verification. [Delivery plan](execution-plans/2026-11-23-mailbox-drafts.md).
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Two ordinary Café ticks exit 0 on dev12 and dev13 with the same examined original, one byte-identical draft and zero sends. The second identifies the draft in its bound review and final explanation; its incomplete Sent-body hold is separate from clean existing-draft suppression. Packaged Linux Desktop has retained opening proof on dev15. The earlier controlled draft is now absent in exact native reads, with unknown cause; it is never recreated for continuity. Corrected ordinary MrCall `run-v3wrbl3l` succeeds against the original without resubmission: one received and Sent reply, sum 416, zero drafts and unchanged same-key recovery/accounting. Exact cron, pauses and seven process identities are restored. The earlier failed generation stays fenced. Ordinary launchers retain Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- The kernel component has actual cumulative BOTH-clone FULL and separate final
  approval. Exact public publication and both normal public-tag installations
  are verified. Default console and module verification match all 164 files;
  complete dependency origins/payloads, independent lock rebuilds, permissions,
  native instruction aliases, cron and pauses retain evidence. Postpublication
  documentation and scoped final closure remain in progress. Desktop canonical
  personal-K3 preparation/replay and parent Gmail acceptance remain separate.

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The kernel completion record awaits post-adoption verification and documentation closure before baseline advancement.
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

1. Reconcile postpublication documentation and final closure with the completed public-tag installations. Preserve both original Café examinations, ordinary support delivery and all uncertain identities.
2. Complete kernel documentation closure against the installed results. Desktop positive preparation and parent acceptance remain open.
````

## 2026-11-25 — Snapshot before current dev16 compatibility reconciliation

`````markdown
---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Latest release tag: `v0.76.1` (published); Current HEAD status: untagged.** Both normal maintained clones install the actual HTTPS tag at `6b5fa007`. It preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Pre-tag and at-tag suites exit zero on unchanged 164-file product bytes, with the optional golden-pack case skipped. Independent final review approves cumulative FULL acceptance on both normal local installations. This includes both package comparisons, retained dependencies, 115 denies and four installed safety suites per clone, and authenticated identities. All seven hosted engines independently run dev15 from Desktop `96f02460`. [Delivery plan](execution-plans/2026-11-23-mailbox-drafts.md).
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Two ordinary Café ticks exit 0 on dev12 and dev13 with the same examined original, one byte-identical draft and zero sends. The second identifies the draft in its bound review and final explanation; its incomplete Sent-body hold is separate from clean existing-draft suppression. Packaged Linux Desktop has retained opening proof on dev15. The earlier controlled draft is now absent in exact native reads, with unknown cause; it is never recreated for continuity. Corrected ordinary MrCall `run-v3wrbl3l` succeeds against the original without resubmission: one received and Sent reply, sum 416, zero drafts and unchanged same-key recovery/accounting. Exact cron, pauses and seven process identities are restored. The earlier failed generation stays fenced. Ordinary launchers retain Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- The kernel component has actual cumulative BOTH-clone FULL and separate final
  approval. Exact public publication and both normal public-tag installations
  are verified. Default console and module verification match all 164 files;
  complete dependency origins/payloads, independent lock rebuilds, permissions,
  native instruction aliases, cron and pauses retain evidence. Postpublication
  documentation and scoped final closure remain in progress. Desktop canonical
  personal-K3 preparation/replay and parent Gmail acceptance remain separate.

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The kernel completion record awaits post-adoption verification and documentation closure before baseline advancement.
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

1. Reconcile postpublication documentation and final closure with the completed public-tag installations. Preserve both original Café examinations, ordinary support delivery and all uncertain identities.
2. Complete kernel documentation closure against the installed results. Desktop positive preparation and parent acceptance remain open.
`````

## 2026-11-25 — Snapshot before controlled-draft continuity qualification

````markdown
---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Latest release tag: `v0.76.1` (published); Current HEAD status: untagged.** Both normal maintained clones install the actual HTTPS tag at `6b5fa007`. It preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Pre-tag and at-tag suites exit zero on unchanged 164-file product bytes, with the optional golden-pack case skipped. Independent final review approves cumulative FULL acceptance on both normal local installations. This includes both package comparisons, retained dependencies, 115 denies and four installed safety suites per clone, and authenticated identities. All seven hosted engines independently run dev15 from Desktop `96f02460`. [Delivery plan](execution-plans/2026-11-23-mailbox-drafts.md).
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Two ordinary Café ticks exit 0 on dev12 and dev13 with the same examined original, one byte-identical draft and zero sends. The second identifies the draft in its bound review and final explanation; its incomplete Sent-body hold is separate from clean existing-draft suppression. Packaged Linux Desktop opens that draft on dev15. Corrected ordinary MrCall `run-v3wrbl3l` succeeds against the original without resubmission: one received and Sent reply, sum 416, zero drafts and unchanged same-key recovery/accounting. Exact cron, pauses and seven process identities are restored. The earlier failed generation stays fenced. Ordinary launchers retain Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- The kernel component has actual cumulative BOTH-clone FULL and separate final
  approval. Exact public publication and both normal public-tag installations
  are verified. Default console and module verification match all 164 files;
  complete dependency origins/payloads, independent lock rebuilds, permissions,
  native instruction aliases, cron and pauses retain evidence. Postpublication
  documentation and scoped final closure remain in progress. Desktop canonical
  personal-K3 preparation/replay and parent Gmail acceptance remain separate.

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The kernel completion record awaits post-adoption verification and documentation closure before baseline advancement.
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

1. Reconcile postpublication documentation and final closure with the completed public-tag installations. Preserve both original Café examinations, ordinary support delivery and all uncertain identities.
2. Complete kernel documentation closure against the installed results. Desktop positive preparation and parent acceptance remain open.

````

## 2026-11-25 — Snapshot before public installation reconciliation

````markdown
---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Latest release tag: `v0.76.1` (published); Current HEAD status: untagged.** Both normal maintained clones run the locally installed artifact at the public tag's exact commit, `6b5fa007`. It preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Pre-tag and at-tag suites exit zero on unchanged 164-file product bytes, with the optional golden-pack case skipped. Independent final review approves cumulative FULL acceptance on both normal local installations. This includes both package comparisons, retained dependencies, 115 denies and four installed safety suites per clone, and authenticated identities. All seven hosted engines independently run dev15 from Desktop `96f02460`. [Delivery plan](execution-plans/2026-11-23-mailbox-drafts.md).
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Two ordinary Café ticks exit 0 on dev12 and dev13 with the same examined original, one byte-identical draft and zero sends. The second identifies the draft in its bound review and final explanation; its incomplete Sent-body hold is separate from clean existing-draft suppression. Packaged Linux Desktop opens that draft on dev15. Corrected ordinary MrCall `run-v3wrbl3l` succeeds against the original without resubmission: one received and Sent reply, sum 416, zero drafts and unchanged same-key recovery/accounting. Exact cron, pauses and seven process identities are restored. The earlier failed generation stays fenced. Ordinary launchers retain Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- Both normal installations still need adoption from the published HTTPS tag, default installed verification and independent lock rebuilds. Desktop canonical personal-K3 preparation and replay remain a separate open parent requirement.

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The kernel completion record awaits post-adoption verification and documentation closure before baseline advancement.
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

1. Prepare and review both public-tag installations. Verify HTTPS origins, the 164-file package, dependencies, configuration, permissions, cron and pauses on each normal clone after adoption.
2. Complete kernel documentation closure against the installed results. Desktop positive preparation and parent acceptance remain open.

````

## 2026-11-25 — Snapshot before verified public tag publication

````markdown
---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Latest release tag: `v0.76.1` (local prepublication); Current HEAD status: untagged.** Both normal maintained clones install exact local `v0.76.1` at `6b5fa007`. It preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Pre-tag and at-tag suites exit zero on unchanged 164-file product bytes, with the optional golden-pack case skipped. Exact normal adoption, both package comparisons, retained dependencies, 115 denies and four installed safety suites per clone, and authenticated identities pass. All seven hosted engines independently run dev15 from Desktop `96f02460`. [Delivery plan](execution-plans/2026-11-23-mailbox-drafts.md).
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Two ordinary Café ticks exit 0 on dev12 and dev13 with the same examined original, one byte-identical draft and zero sends. The second identifies the draft in its bound review and final explanation; its incomplete Sent-body hold is separate from clean existing-draft suppression. Packaged Linux Desktop opens that draft on dev15. Corrected ordinary MrCall `run-v3wrbl3l` succeeds against the original without resubmission: one received and Sent reply, sum 416, zero drafts and unchanged same-key recovery/accounting. Exact cron, pauses and seven process identities are restored. The earlier failed generation stays fenced. Ordinary launchers retain Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- The kernel component release requires fresh scoped FULL and final judgment under the approved November 25 framing. Fresh execution-plan review approves the exact amended release dependencies. The earlier REVISE remains effective. Desktop canonical personal-K3 preparation/replay remains a separate open parent requirement. Ordinary MrCall direct-send acceptance is complete. The completed cumulative read matrix, independent read-only provider oracle, historical fixed-template goldens, installed safety and both paused ordinary launchers have qualified evidence. The exact local tag has no public provenance yet.

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The current completion record requires refreshed documentation, semantic
  criticism and separate final review. Baseline advancement and full release
  acceptance remain open. Existing review evidence is preserved.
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

1. Complete current documentation closure and the separate final kernel
   judgment. The fresh M1 integration verifies current RPC compatibility.
   Preserve both Café examinations,
   ordinary support delivery, restored pauses and all original accounting.
   Desktop positive preparation and parent acceptance remain open.
2. Complete cumulative FULL on both normal clones before publishing the exact
   tag and reviewed release branch. Verify normal public-tag adoption and
   provenance. The earlier protected acceptance retains its own owner.
````

## 2026-11-25 — Snapshot before canonical release-state marker repair

````markdown
---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Local prepublication tag: `v0.76.1`; current HEAD: untagged.** Both normal maintained clones install exact local `v0.76.1` at `6b5fa007`. It preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Pre-tag and at-tag suites exit zero on unchanged 164-file product bytes, with the optional golden-pack case skipped. Exact normal adoption, both package comparisons, retained dependencies, 115 denies and four installed safety suites per clone, and authenticated identities pass. All seven hosted engines independently run dev15 from Desktop `96f02460`. [Delivery plan](execution-plans/2026-11-23-mailbox-drafts.md).
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Two ordinary Café ticks exit 0 on dev12 and dev13 with the same examined original, one byte-identical draft and zero sends. The second identifies the draft in its bound review and final explanation; its incomplete Sent-body hold is separate from clean existing-draft suppression. Packaged Linux Desktop opens that draft on dev15. Corrected ordinary MrCall `run-v3wrbl3l` succeeds against the original without resubmission: one received and Sent reply, sum 416, zero drafts and unchanged same-key recovery/accounting. Exact cron, pauses and seven process identities are restored. The earlier failed generation stays fenced. Ordinary launchers retain Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- The kernel component release requires fresh scoped FULL and final judgment under the approved November 25 framing. Fresh execution-plan review approves the exact amended release dependencies. The earlier REVISE remains effective. Desktop canonical personal-K3 preparation/replay remains a separate open parent requirement. Ordinary MrCall direct-send acceptance is complete. The completed cumulative read matrix, independent read-only provider oracle, historical fixed-template goldens, installed safety and both paused ordinary launchers have qualified evidence. The exact local tag has no public provenance yet.

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The current completion record requires refreshed documentation, semantic
  criticism and separate final review. Baseline advancement and full release
  acceptance remain open. Existing review evidence is preserved.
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

1. Complete current documentation closure and the separate final kernel
   judgment. The fresh M1 integration verifies current RPC compatibility.
   Preserve both Café examinations,
   ordinary support delivery, restored pauses and all original accounting.
   Desktop positive preparation and parent acceptance remain open.
2. Complete cumulative FULL on both normal clones before publishing the exact
   tag and reviewed release branch. Verify normal public-tag adoption and
   provenance. The earlier protected acceptance retains its own owner.
````

## 2026-11-25 — Snapshot before current integration milestone approval

````markdown
---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Local prepublication tag: `v0.76.1`; current HEAD: untagged.** Both normal maintained clones install exact local `v0.76.1` at `6b5fa007`. It preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Pre-tag and at-tag suites exit zero on unchanged 164-file product bytes, with the optional golden-pack case skipped. Exact normal adoption, both package comparisons, retained dependencies, 115 denies and four installed safety suites per clone, and authenticated identities pass. All seven hosted engines independently run dev15 from Desktop `96f02460`. [Delivery plan](execution-plans/2026-11-23-mailbox-drafts.md).
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Two ordinary Café ticks exit 0 on dev12 and dev13 with the same examined original, one byte-identical draft and zero sends. The second identifies the draft in its bound review and final explanation; its incomplete Sent-body hold is separate from clean existing-draft suppression. Packaged Linux Desktop opens that draft on dev15. Corrected ordinary MrCall `run-v3wrbl3l` succeeds against the original without resubmission: one received and Sent reply, sum 416, zero drafts and unchanged same-key recovery/accounting. Exact cron, pauses and seven process identities are restored. The earlier failed generation stays fenced. Ordinary launchers retain Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- The kernel component release requires fresh scoped FULL and final judgment under the approved November 25 framing. Fresh execution-plan review approves the exact amended release dependencies. The earlier REVISE remains effective. Desktop canonical personal-K3 preparation/replay remains a separate open parent requirement. Ordinary MrCall direct-send acceptance is complete. The completed cumulative read matrix, independent read-only provider oracle, historical fixed-template goldens, installed safety and both paused ordinary launchers have qualified evidence. The exact local tag has no public provenance yet.

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The current completion record requires refreshed documentation, semantic
  criticism and separate final review. Baseline advancement and full release
  acceptance remain open. Existing review evidence is preserved.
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

1. Complete the separately reviewed kernel component gate, current RPC
   compatibility and documentation closure. Preserve both Café examinations,
   ordinary support delivery, restored pauses and all original accounting.
   Desktop positive preparation and parent acceptance remain open.
2. Complete cumulative FULL on both normal clones before publishing the exact
   tag and reviewed release branch. Verify normal public-tag adoption and
   provenance. The earlier protected acceptance retains its own owner.
````

## 2026-11-25 — Snapshot before component execution-plan approval

````markdown
---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Local prepublication tag: `v0.76.1`; current HEAD: untagged.** Both normal maintained clones install exact local `v0.76.1` at `6b5fa007`. It preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Pre-tag and at-tag suites exit zero on unchanged 164-file product bytes, with the optional golden-pack case skipped. Exact normal adoption, both package comparisons, retained dependencies, 115 denies and four installed safety suites per clone, and authenticated identities pass. All seven hosted engines independently run dev15 from Desktop `96f02460`. [Delivery plan](execution-plans/2026-11-23-mailbox-drafts.md).
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Two ordinary Café ticks exit 0 on dev12 and dev13 with the same examined original, one byte-identical draft and zero sends. The second identifies the draft in its bound review and final explanation; its incomplete Sent-body hold is separate from clean existing-draft suppression. Packaged Linux Desktop opens that draft on dev15. Corrected ordinary MrCall `run-v3wrbl3l` succeeds against the original without resubmission: one received and Sent reply, sum 416, zero drafts and unchanged same-key recovery/accounting. Exact cron, pauses and seven process identities are restored. The earlier failed generation stays fenced. Ordinary launchers retain Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- The kernel component release requires fresh scoped FULL and final judgment under the approved November 25 framing. Execution-plan approval is pending. The earlier REVISE remains effective. Desktop canonical personal-K3 preparation/replay remains a separate open parent requirement. Ordinary MrCall direct-send acceptance is complete. The completed cumulative read matrix, independent read-only provider oracle, historical fixed-template goldens, installed safety and both paused ordinary launchers have qualified evidence. The exact local tag has no public provenance yet.

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The current completion record requires refreshed documentation, semantic
  criticism and separate final review. Baseline advancement and full release
  acceptance remain open. Existing review evidence is preserved.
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

1. Complete the separately reviewed kernel component gate, current RPC
   compatibility and documentation closure. Preserve both Café examinations,
   ordinary support delivery, restored pauses and all original accounting.
   Desktop positive preparation and parent acceptance remain open.
2. Complete cumulative FULL on both normal clones before publishing the exact
   tag and reviewed release branch. Verify normal public-tag adoption and
   provenance. The earlier protected acceptance retains its own owner.
````

## 2026-11-25 — Snapshot before independent kernel release dependency review

````markdown
---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Local prepublication tag: `v0.76.1`; current HEAD: untagged.** Both normal maintained clones install exact local `v0.76.1` at `6b5fa007`. It preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Pre-tag and at-tag suites exit zero on unchanged 164-file product bytes, with the optional golden-pack case skipped. Exact normal adoption, both package comparisons, retained dependencies, 115 denies and four installed safety suites per clone, and authenticated identities pass. All seven hosted engines independently run dev15 from Desktop `96f02460`. [Delivery plan](execution-plans/2026-11-23-mailbox-drafts.md).
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Two ordinary Café ticks exit 0 on dev12 and dev13 with the same examined original, one byte-identical draft and zero sends. The second identifies the draft in its bound review and final explanation; its incomplete Sent-body hold is separate from clean existing-draft suppression. Packaged Linux Desktop opens that draft on dev15. Corrected ordinary MrCall `run-v3wrbl3l` succeeds against the original without resubmission: one received and Sent reply, sum 416, zero drafts and unchanged same-key recovery/accounting. Exact cron, pauses and seven process identities are restored. The earlier failed generation stays fenced. Ordinary launchers retain Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- Both-clone FULL awaits canonical Café personal-K3 preparation on dev15 and final independent judgment. Ordinary MrCall direct-send acceptance is complete. The completed cumulative read matrix, independent read-only provider oracle, historical fixed-template goldens, installed safety and both paused ordinary launchers have qualified evidence. The exact local tag has no public provenance yet.

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The current completion record requires refreshed documentation, semantic
  criticism and separate final review. Baseline advancement and full release
  acceptance remain open. Existing review evidence is preserved.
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

1. Complete canonical Café personal-K3 preparation and replay on dev15.
   Preserve successful ordinary MrCall and both Café examinations, the exact
   restored pauses, original operations and accounting.
2. Complete cumulative FULL on both normal clones before publishing the exact
   tag and reviewed release branch. Verify normal public-tag adoption and
   provenance. The earlier protected acceptance retains its own owner.
````

## 2026-11-25 — Snapshot before current acceptance shape reconciliation

````markdown
---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Local prepublication tag: `v0.76.1`; current HEAD: untagged.** Both normal maintained clones install exact local `v0.76.1` at `6b5fa007`. It preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Pre-tag and at-tag suites exit zero on unchanged 164-file product bytes, with the optional golden-pack case skipped. Exact normal adoption, both package comparisons, retained dependencies, 115 denies and four installed safety suites per clone, and authenticated identities pass. All seven hosted engines independently run dev15 from Desktop `96f02460`. [Delivery plan](execution-plans/2026-11-23-mailbox-drafts.md).
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Two ordinary Café ticks exit 0 on dev12 and dev13 with the same examined original, one byte-identical draft and zero sends. The second identifies the draft in its bound review and final explanation; its incomplete Sent-body hold is separate from clean existing-draft suppression. Packaged Linux Desktop opens that draft on dev15. Corrected ordinary MrCall `run-v3wrbl3l` succeeds against the original without resubmission: one received and Sent reply, sum 416, zero drafts and unchanged same-key recovery/accounting. Exact cron, pauses and seven process identities are restored. The earlier failed generation stays fenced. Ordinary launchers retain Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- Both-clone FULL awaits canonical Café personal-K3 preparation on dev15 and final independent judgment. Ordinary MrCall direct-send acceptance is complete. The completed cumulative read matrix, independent read-only provider oracle, historical fixed-template goldens, installed safety and both paused ordinary launchers have qualified evidence. The exact local tag has no public provenance yet.

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The existing completion record accepts current lead startup attestation. Its
  remaining obligations include refreshed documentation/focused evidence, M5 and
  final review. Historical workflow-hash refusals remain retained; no reset or
  migration is performed. Baseline advancement and runtime acceptance stay open.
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

1. Complete canonical Café personal-K3 preparation and replay on dev15.
   Preserve successful ordinary MrCall and both Café examinations, the exact
   restored pauses, original operations and accounting.
2. Complete cumulative FULL on both normal clones before publishing the exact
   tag and reviewed release branch. Verify normal public-tag adoption and
   provenance. The earlier protected acceptance retains its own owner.
````

## 2026-11-25 — Snapshot before post-dev15 acceptance reconciliation

````markdown
---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Local prepublication tag: `v0.76.1`; current HEAD: untagged.** Both normal maintained clones install exact local `v0.76.1` at `6b5fa007`. It preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Pre-tag and at-tag suites exit zero on unchanged 164-file product bytes, with the optional golden-pack case skipped. Exact normal adoption, both package comparisons, retained dependencies, 115 denies and four installed safety suites per clone, and authenticated identities pass. All seven hosted engines independently run dev15 from Desktop `96f02460`. [Delivery plan](execution-plans/2026-11-23-mailbox-drafts.md).
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Two ordinary Café ticks exit 0 on dev12 and dev13 with the same examined original, one byte-identical draft and zero sends. The second identifies the draft in its bound review and final explanation; its incomplete Sent-body hold is separate from clean existing-draft suppression. Packaged Linux Desktop opens that draft on dev14. Corrected ordinary MrCall `run-v3wrbl3l` succeeds against the original without resubmission: one received and Sent reply, sum 416, zero drafts and unchanged same-key recovery/accounting. Exact cron, pauses and seven process identities are restored. The earlier failed generation stays fenced. Ordinary launchers retain Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- Both-clone FULL awaits canonical Café personal-K3 preparation on dev14 and final independent judgment. Ordinary MrCall direct-send acceptance is complete. The completed cumulative read matrix, independent read-only provider oracle, historical fixed-template goldens, installed safety and both paused ordinary launchers have qualified evidence. The exact local tag has no public provenance yet.

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The existing completion record accepts current lead startup attestation. Its
  remaining obligations include refreshed documentation/focused evidence, M5 and
  final review. Historical workflow-hash refusals remain retained; no reset or
  migration is performed. Baseline advancement and runtime acceptance stay open.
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

1. Complete canonical Café personal-K3 preparation and replay on dev14.
   Preserve successful ordinary MrCall and both Café examinations, the exact
   restored pauses, original operations and accounting.
2. Complete cumulative FULL on both normal clones before publishing the exact
   tag and reviewed release branch. Verify normal public-tag adoption and
   provenance. The earlier protected acceptance retains its own owner.
````

## 2026-11-25 — Snapshot before the verified dev15 fleet switch

````markdown
---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Local prepublication tag: `v0.76.1`; current HEAD: untagged.** Both normal maintained clones install exact local `v0.76.1` at `6b5fa007`. It preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Pre-tag and at-tag suites exit zero on unchanged 164-file product bytes, with the optional golden-pack case skipped. Exact normal adoption, both package comparisons, retained dependencies, 115 denies and four installed safety suites per clone, and authenticated identities pass. All seven hosted engines independently run dev14 from Desktop `74f15a13`. [Delivery plan](execution-plans/2026-11-23-mailbox-drafts.md).
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Two ordinary Café ticks exit 0 on dev12 and dev13 with the same examined original, one byte-identical draft and zero sends. The second identifies the draft in its bound review and final explanation; its incomplete Sent-body hold is separate from clean existing-draft suppression. Packaged Linux Desktop opens that draft on dev14. Corrected ordinary MrCall `run-v3wrbl3l` succeeds against the original without resubmission: one received and Sent reply, sum 416, zero drafts and unchanged same-key recovery/accounting. Exact cron, pauses and seven process identities are restored. The earlier failed generation stays fenced. Ordinary launchers retain Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- Both-clone FULL awaits canonical Café personal-K3 preparation on dev14 and final independent judgment. Ordinary MrCall direct-send acceptance is complete. The completed cumulative read matrix, independent read-only provider oracle, historical fixed-template goldens, installed safety and both paused ordinary launchers have qualified evidence. The exact local tag has no public provenance yet.

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The existing completion record accepts current lead startup attestation. Its
  remaining obligations include refreshed documentation/focused evidence, M5 and
  final review. Historical workflow-hash refusals remain retained; no reset or
  migration is performed. Baseline advancement and runtime acceptance stay open.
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

1. Complete canonical Café personal-K3 preparation and replay on dev14.
   Preserve successful ordinary MrCall and both Café examinations, the exact
   restored pauses, original operations and accounting.
2. Complete cumulative FULL on both normal clones before publishing the exact
   tag and reviewed release branch. Verify normal public-tag adoption and
   provenance. The earlier protected acceptance retains its own owner.

````

## 2026-11-25 — Snapshot before completed ordinary support reconciliation

````markdown
---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Local prepublication tag: `v0.76.1`; current HEAD: untagged.** Both normal maintained clones install exact local `v0.76.1` at `6b5fa007`. It preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Pre-tag and at-tag suites exit zero on unchanged 164-file product bytes, with the optional golden-pack case skipped. Exact normal adoption, both package comparisons, retained dependencies, 115 denies and four installed safety suites per clone, and authenticated identities pass. All seven hosted engines independently run dev14 from Desktop `74f15a13`. [Delivery plan](execution-plans/2026-11-23-mailbox-drafts.md).
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Two ordinary Café ticks exit 0 on dev12 and dev13 with the same examined original, one byte-identical draft and zero sends. The second identifies the draft in its bound review and final explanation; its incomplete Sent-body hold is separate from clean existing-draft suppression. Packaged Linux Desktop opens that draft on dev13. The first MrCall tick exits 1 on a generation-format refusal before mailbox effects. A corrected ordinary run on dev14 is active against the same original without resubmission. Its controller owns exact recurring cron and pause restoration. Ordinary launchers retain Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- A successful ordinary MrCall direct-send run remains required; `run-v3wrbl3l` is active after the installed engine/gateway repair. Both-clone FULL retains that successful terminal requirement. The completed cumulative read matrix, independent read-only provider oracle, historical fixed-template goldens, installed safety and both paused ordinary launchers have qualified evidence. The exact local tag has no public provenance yet.

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The existing completion record accepts current lead startup attestation. Its
  remaining obligations include refreshed documentation/focused evidence, M5 and
  final review. Historical workflow-hash refusals remain retained; no reset or
  migration is performed. Baseline advancement and runtime acceptance stay open.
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

1. Verify the active ordinary MrCall direct-send result, exact provider counts
   and same-key replay on the repaired installed engine/gateway. Preserve both Café examinations and exact restored pauses.
2. Complete cumulative FULL on both normal clones before publishing the exact
   tag and reviewed release branch. Verify normal public-tag adoption and
   provenance. The earlier protected acceptance retains its own owner.

````

## 2026-11-25 — Before installed dev14 and completed read matrix

---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Local prepublication tag: `v0.76.1`; current HEAD: untagged.** Both normal maintained clones install exact local `v0.76.1` at `6b5fa007`. It preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Pre-tag and at-tag suites exit zero on unchanged 164-file product bytes, with the optional golden-pack case skipped. Exact normal adoption, both package comparisons, retained dependencies, 115 denies and four installed safety suites per clone, and authenticated identities pass. Hosted engines independently run dev13. [Delivery plan](execution-plans/2026-11-23-mailbox-drafts.md).
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Two ordinary Café ticks exit 0 on dev12 and dev13 with the same examined original, one byte-identical draft and zero sends. The second identifies the draft in its bound review and final explanation; its incomplete Sent-body hold is separate from clean existing-draft suppression. Packaged Linux Desktop opens that draft on dev13. The first MrCall tick exits 1 on a generation-format refusal before mailbox effects. Exact recurring cron and both pause files are restored. Ordinary launchers retain Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- A successful ordinary MrCall direct-send run remains required after the engine generation/recovery repair. Both-clone FULL still requires cumulative live-read, provider dedup, degraded CRM and remaining safety evidence. The live read matrix is in progress with ordinary locks held. The exact local tag has no public provenance yet.

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The existing completion record accepts current lead startup attestation. Its
  remaining obligations include refreshed documentation/focused evidence, M5 and
  final review. Historical workflow-hash refusals remain retained; no reset or
  migration is performed. Baseline advancement and runtime acceptance stay open.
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

1. Complete the engine/gateway repair and the successful ordinary MrCall
   direct-send proof. Preserve both Café examinations and exact restored pauses.
2. Complete cumulative FULL on both normal clones before publishing the exact
   tag and reviewed release branch. Verify normal public-tag adoption and
   provenance. The earlier protected acceptance retains its own owner.


## 2026-11-25 — Before ordinary acceptance terminal reconciliation

`````markdown
---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Local prepublication tag: `v0.76.1`; current HEAD: untagged.** Both normal maintained clones install exact local `v0.76.1` at `6b5fa007`. It preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Pre-tag and at-tag suites exit zero on unchanged 164-file product bytes, with the optional golden-pack case skipped. Exact normal adoption, both package comparisons, retained dependencies, 115 denies and four installed safety suites per clone, and authenticated identities pass. Hosted engines independently run dev13. [Delivery plan](execution-plans/2026-11-23-mailbox-drafts.md).
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- The first ordinary Café tick passes on dev12 and `v0.76.1` with one selected original, one draft and zero sends. Packaged Linux Desktop opens the same draft on dev13. The second Café tick and first MrCall tick run on dev13 in one shared window with recurring jobs suppressed and both pause files temporarily removed. The ordinary launchers use Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- Both running launcher outcomes and exact cron and pause restoration remain open. Both-clone FULL also requires the cumulative live-read, provider dedup, degraded CRM, remaining safety and fixed-template preservation evidence. The exact local tag has no public provenance yet.

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The existing completion record accepts current lead startup attestation. Its
  remaining obligations include refreshed documentation/focused evidence, M5 and
  final review. Historical workflow-hash refusals remain retained; no reset or
  migration is performed. Baseline advancement and runtime acceptance stay open.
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

1. Verify both running ordinary outcomes and provider receipts. Verify exact
   cron and both pause files are restored after both runs finish.
2. Complete cumulative FULL on both normal clones before publishing the exact
   tag and reviewed release branch. Verify normal public-tag adoption and
   provenance. The earlier protected acceptance retains its own owner.

`````

## 2026-11-25 — Before installed dev13 and ordinary-run reconciliation

````markdown
---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Latest release tag: `v0.76.1`; Current HEAD status: untagged.** Both normal maintained clones install exact local `v0.76.1` at `6b5fa007`. The independently reviewed v0.76.1 candidate preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Its complete pre-tag and at-tag suites pass on unchanged 164-file product bytes. Actual supported adoption, both 164-file comparisons, retained dependencies, four installed safety suites per clone and authenticated identities pass. BOTH normal-clone FULL and public provenance remain required. The [delivery plan](execution-plans/2026-11-23-mailbox-drafts.md) follows the governing HB plan. Hosted engines run dev12 independently of the clone version.
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Both recurring clone schedules are paused. The operators use pinned Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The existing completion record accepts current lead startup attestation. Its
  remaining obligations include refreshed documentation/focused evidence, M5 and
  final review. Historical workflow-hash refusals remain retained; no reset or
  migration is performed. Baseline advancement and runtime acceptance stay open.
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

1. Complete IMAP engine compatibility and run FULL on both normal
   clones with the frozen local release artifact before public publication.
   Verify public-tag provenance after publication and preserve paused schedules.
2. Public publication and the earlier protected acceptance remain open under their existing owners.
````

## 2026-11-24 — Before verified v0.76.1 normal adoption

````markdown
---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Latest release tag: `v0.76.1`; Current HEAD status: untagged.** Both normal maintained clones still install exact local `v0.76.0` at `06568d5e`. The independently reviewed v0.76.1 candidate preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Its complete pre-tag and at-tag suites pass on unchanged 164-file product bytes. Forward artifact adoption, BOTH normal-clone FULL and public provenance remain required. The [delivery plan](execution-plans/2026-11-23-mailbox-drafts.md) follows the governing HB plan. Hosted engines run dev12 independently of the clone version.
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Both recurring clone schedules are paused. The operators use pinned Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The existing completion record accepts current lead startup attestation. Its
  remaining obligations include refreshed documentation/focused evidence, M5 and
  final review. Historical workflow-hash refusals remain retained; no reset or
  migration is performed. Baseline advancement and runtime acceptance stay open.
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

1. Complete IMAP engine compatibility and run FULL on both normal
   clones with the frozen local release artifact before public publication.
   Verify public-tag provenance after publication and preserve paused schedules.
2. Public publication and the earlier protected acceptance remain open under their existing owners.

````

## 2026-11-24 — Before verified v0.76.1 post-tag state

````markdown
---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Latest release tag: `v0.76.1`; Current HEAD status: tagged as `v0.76.1`.** Both normal maintained clones still install exact local `v0.76.0` at `06568d5e`. The independently reviewed v0.76.1 candidate preserves provider-verified protected roots through sender rollup and prioritizes eligible roots within the existing two-root workset. Current enrollment proof, ordinary holds and cursor replay remain enforced. Its complete pre-tag suite passes on unchanged 164-file product bytes; the mandatory at-tag suite, forward artifact adoption, BOTH normal-clone FULL and public provenance remain required. The [delivery plan](execution-plans/2026-11-23-mailbox-drafts.md) follows the governing HB plan. Hosted engines run dev12 independently of the clone version.
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Both recurring clone schedules are paused. The operators use pinned Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The existing completion record accepts current lead startup attestation. Its
  remaining obligations include refreshed documentation/focused evidence, M5 and
  final review. Historical workflow-hash refusals remain retained; no reset or
  migration is performed. Baseline advancement and runtime acceptance stay open.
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

1. Complete IMAP engine compatibility and run FULL on both normal
   clones with the frozen local release artifact before public publication.
   Verify public-tag provenance after publication and preserve paused schedules.
2. Public publication and the earlier protected acceptance remain open under their existing owners.

````

## 2026-11-24 — Before v0.76.1 release metadata

````markdown
---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Latest release tag: `v0.76.0`; Current HEAD status: untagged.** Both normal maintained clones install exact local `v0.76.0` at `06568d5e`. The local unpublished `v0.76.0` release candidate uses native mailbox drafts and the corresponding engine capabilities. The campaign caller and v9 instruction preservation pass focused checks and fresh source reviews. The complete at-tag suite passes on all 164 unchanged package files. Installed FULL and public provenance remain required. The first ordinary Café tick fails before test work; the independently reviewed protected-original selection correction is committed at `e59e13a5` and requires a forward immutable release. Its [delivery plan](execution-plans/2026-11-23-mailbox-drafts.md) follows the governing HB plan. The hosted engines and clone executors have independent versions and controls.
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Both recurring clone schedules are paused. The operators use pinned Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations remain in the archive. The mailbox delivery
retains the ordinary launchers’ send boundaries and does not certify the earlier
protected executor acceptance.

## Unresolved

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  repair does not establish the earlier cohort’s protected acceptance. No baseline advancement is claimed.
- The existing completion record accepts current lead startup attestation. Its
  remaining obligations include refreshed documentation/focused evidence, M5 and
  final review. Historical workflow-hash refusals remain retained; no reset or
  migration is performed. Baseline advancement and runtime acceptance stay open.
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

1. Complete IMAP engine compatibility and run FULL on both normal
   clones with the frozen local release artifact before public publication.
   Verify public-tag provenance after publication and preserve paused schedules.
2. Public publication and the earlier protected acceptance remain open under their existing owners.

````

## 2026-11-24 — Before protected-original correction

````markdown
---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Latest release tag: `v0.76.0`; Current HEAD status: untagged.** Both normal maintained clones install exact local `v0.76.0` at `06568d5e`. The local unpublished `v0.76.0` release candidate uses native mailbox drafts and the corresponding engine capabilities. The campaign caller and v9 instruction preservation pass focused checks and fresh source reviews. The complete at-tag suite passes on all 164 unchanged package files. Installed FULL and public provenance remain required. Its [delivery plan](execution-plans/2026-11-23-mailbox-drafts.md) follows the governing HB plan. The hosted engines and clone executors have independent versions and controls.
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Both recurring clone schedules are paused. The operators use pinned Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations are retained in the archive; this diagnostic
candidate does not re-audit those deployments or grant new send authority.

## Unresolved

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  are unchanged. Both clone harness checks separately retain the pre-existing
  legacy-or-foreign CLAUDE entry violation. The retirement proposal is withdrawn
  pending native-entry compatibility: Cafe has an ancestor CLAUDE file. Both
  bootstrap imports remain intact. No baseline advancement is claimed.
- The existing completion record accepts current lead startup attestation. Its
  remaining obligations include refreshed documentation/focused evidence, M5 and
  final review. Historical workflow-hash refusals remain retained; no reset or
  migration is performed. Baseline advancement and runtime acceptance stay open.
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

1. Complete IMAP engine compatibility and run FULL on both normal
   clones with the frozen local release artifact before public publication.
   Verify public-tag provenance after publication and preserve paused schedules.
2. Public publication and the earlier protected acceptance remain open under their existing owners.

````

## 2026-11-23 — Mailbox delivery source-freeze snapshot

- **Latest release tag: `v0.74.1`; Current HEAD status: tagged as `v0.74.1`.** Both maintained clones install private release `v0.74.1`. The untagged `v0.75.0` source candidate uses native mailbox drafts and the corresponding engine capabilities. Its [delivery plan](execution-plans/2026-11-23-mailbox-drafts.md) follows the governing HB plan. The hosted engines and clone executors have independent versions and controls.

## 2026-11-24 — Pre-v9-preservation candidate

````markdown

---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Latest release tag: `v0.75.1`; Current HEAD status: tagged as `v0.75.1`.** Both maintained clones install private release `v0.74.1`. The local unpublished `v0.75.1` release candidate uses native mailbox drafts and the corresponding engine capabilities. The repaired campaign caller has independent source approval; the complete at-tag suite and installed acceptance remain pending. Its [delivery plan](execution-plans/2026-11-23-mailbox-drafts.md) follows the governing HB plan. The hosted engines and clone executors have independent versions and controls.
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Both recurring clone schedules are paused. The operators use pinned Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations are retained in the archive; this diagnostic
candidate does not re-audit those deployments or grant new send authority.

## Unresolved

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  are unchanged. Both clone harness checks separately retain the pre-existing
  legacy-or-foreign CLAUDE entry violation. The retirement proposal is withdrawn
  pending native-entry compatibility: Cafe has an ancestor CLAUDE file. Both
  bootstrap imports remain intact. No baseline advancement is claimed.
- The existing completion record accepts current lead startup attestation. Its
  remaining obligations include refreshed documentation/focused evidence, M5 and
  final review. Historical workflow-hash refusals remain retained; no reset or
  migration is performed. Baseline advancement and runtime acceptance stay open.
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

1. Complete IMAP engine compatibility and run FULL on both normal
   clones with the frozen local release artifact before public publication.
   Verify public-tag provenance after publication and preserve paused schedules.
2. Public publication and the earlier protected acceptance remain open under their existing owners.



````

## 2026-11-24 — Superseded local v0.75.0 candidate

````markdown

---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Latest release tag: `v0.75.0`; Current HEAD status: tagged as `v0.75.0`.** Both maintained clones install private release `v0.74.1`. The local unpublished `v0.75.0` release candidate uses native mailbox drafts and the corresponding engine capabilities. Its complete source suite passes with observed exit zero and unchanged product bytes. Its [delivery plan](execution-plans/2026-11-23-mailbox-drafts.md) follows the governing HB plan. The hosted engines and clone executors have independent versions and controls.
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Both recurring clone schedules are paused. The operators use pinned Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations are retained in the archive; this diagnostic
candidate does not re-audit those deployments or grant new send authority.

## Unresolved

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  are unchanged. Both clone harness checks separately retain the pre-existing
  legacy-or-foreign CLAUDE entry violation. The retirement proposal is withdrawn
  pending native-entry compatibility: Cafe has an ancestor CLAUDE file. Both
  bootstrap imports remain intact. No baseline advancement is claimed.
- The existing completion record accepts current lead startup attestation. Its
  remaining obligations include refreshed documentation/focused evidence, M5 and
  final review. Historical workflow-hash refusals remain retained; no reset or
  migration is performed. Baseline advancement and runtime acceptance stay open.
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

1. Complete IMAP engine compatibility and run FULL on both normal
   clones with the frozen local release artifact before public publication.
   Verify public-tag provenance after publication and preserve paused schedules.
2. Public publication and the earlier protected acceptance remain open under their existing owners.



````

## 2026-11-24 — Pre-IMAP release snapshot

````markdown

---
doc_baseline_commit: 57b3929f46bf5c0d20012badcafd9c8ebad42ec3
doc_baseline_date: 2026-11-22
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- **Latest release tag: `v0.74.1`; Current HEAD status: untagged.** Both maintained clones install private release `v0.74.1`. The untagged `v0.75.0` source candidate uses native mailbox drafts and the corresponding engine capabilities. Its complete source suite passes with observed exit zero and unchanged product bytes. Its [delivery plan](execution-plans/2026-11-23-mailbox-drafts.md) follows the governing HB plan. The hosted engines and clone executors have independent versions and controls.
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Both recurring clone schedules are paused. The operators use pinned Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations are retained in the archive; this diagnostic
candidate does not re-audit those deployments or grant new send authority.

## Unresolved

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  are unchanged. Both clone harness checks separately retain the pre-existing
  legacy-or-foreign CLAUDE entry violation. The retirement proposal is withdrawn
  pending native-entry compatibility: Cafe has an ancestor CLAUDE file. Both
  bootstrap imports remain intact. No baseline advancement is claimed.
- The existing completion record accepts current lead startup attestation. Its
  remaining obligations include refreshed documentation/focused evidence, M5 and
  final review. Historical workflow-hash refusals remain retained; no reset or
  migration is performed. Baseline advancement and runtime acceptance stay open.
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

1. Complete source checks and account consent, then run FULL on both normal
   clones with the frozen local release artifact before public publication.
   Verify public-tag provenance after publication and preserve paused schedules.
2. Public publication and the earlier protected acceptance remain open under their existing owners.



````

## 2026-11-23 — Snapshot before mailbox candidate reconciliation

## State now

- **Latest release tag: `v0.74.1`; Current HEAD status: tagged as `v0.74.1`.** Both maintained clones install the private v0.74.1 release. The working-tree v0.75.0 candidate uses native mailbox drafts and requires the corresponding mailbox engine capabilities. The hosted engines and clone executors have independent versions and controls.
- The private release supports scheduled assignment reads by position. [Design and verification](execution-plans/2026-11-22-scheduled-selected-reads.md).
- Both clone schedules are active. The operators use pinned Claude Code 2.1.296 and an 8 USD cap. Signup onboarding uses no model.
- Earlier paid evaluation cohorts remain stopped. The previously recorded aggregate ceiling and uncertain charges remain binding for their owner. The production scheduled-read repair uses offline checks.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations are retained in the archive; this diagnostic
candidate does not re-audit those deployments or grant new send authority.

## Unresolved

- A fixed-template campaign can keep returning a previously classified reply. Deep reads outside the current selection can cause an execution failure. The source candidate instructs scheduled operators to defer pending items that lack an exact selected match. Campaign state and read authority are unchanged.

- `campaigns/*/flagged` is one of the sixteen list paths of the discovery
  material schema without an element shape, and `cs/review.py` fills it when a
  campaign contact's dossier is escalated: that tick's discovery publication
  fails.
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
  are unchanged. Both clone harness checks separately retain the pre-existing
  legacy-or-foreign CLAUDE entry violation. The retirement proposal is withdrawn
  pending native-entry compatibility: Cafe has an ancestor CLAUDE file. Both
  bootstrap imports remain intact. No baseline advancement is claimed.
- The existing completion record accepts current lead startup attestation. Its
  remaining obligations include refreshed documentation/focused evidence, M5 and
  final review. Historical workflow-hash refusals remain retained; no reset or
  migration is performed. Baseline advancement and runtime acceptance stay open.
- Genuine strict BOTH-clone FULL and signup remain required. Publication and
  public Git installation proof await separate explicit authority. Failed runs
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

1. Install the private tag in both maintained clones and verify each runtime and stamped workflow.
2. Public publication and the earlier protected acceptance remain open under their existing owners.

## 2026-11-22 — Prior scheduled runtime and evaluation status

- **Latest release tag: `v0.73.3`; Current HEAD status: untagged.**
  It syncs the engine's mail right before scheduled discovery reads the mailbox. `v0.73.2` gives the inventory context hooks 60 seconds each. `v0.73.1` makes a completed run with an incomplete mailbox or assignment read
  exit 0 and raises the inventory context delivery from 48 to 64 slots. `v0.73.0` adds `CS_PRIMARY_BUDGET_USD`, the spending cap per scheduled Claude
  run, to `v0.72.0`, which carries the interactive reply runtime, its agent
  workflow and permission rules, and the discovery schema entry for
  unreadable-mailbox gaps ([changelog](../CHANGELOG.md)). Both maintained clones
  install `v0.73.3` since 2026-11-16: `cs verify-install` matches all 168
  package files on each, and each lock file installs alone. Public provenance remains unmet; no
  public push is performed.
- Reviewed D1/F/P controls are installed; the0.70.1 cache change adds only an
  explicit5m point after the full immutable bootstrap. Compared with0.70.0,
  only the approved executor module changes. No dependency, model, price,
  permission or business guard changes. Both mandatory release suites pass.
  R1/R2 integration reviews and actual normal producer validation pass.
  Previous failures, helper REVISE findings and corrected rollback remain retained.
- The private0.70.1 cohort is FAILED at admission/soft_target_reached after23
  reconciled responses costing8.0846050USD in usage-price estimates. Identity,
  config, tasks, review and discovery completed; the whole workflow did not.
  Cafe/signup never started. All336 recorded PID/start identities are absent,
  both exact fixture enrollments are absent and three owned schedules are held.
- The earlier0.70.0 soft8 failure remains consumed and retained. No attempt is
  resumed or reset. Current inspected5m wire prefixes are identical; two cold
  requests follow approximately20/9-minute tool intervals. Provider-internal
  cache eviction remains unknown. [Longer cache work](briefs/2026-11-01-executor-long-cache.md)
  adds explicit1h support with correct accounting before any further paid run.
- Qualified committed estimates, captured engine delta and retained uncertainty
  total54.0427724USD. The lead selects finite aggregate95, native target10/hard18.25,
  signup2 and at most one new38.50USD cohort under the operator's broader spending
  authorization. Worst-case planning is92.5427724, leaving2.4572276USD. These
  bounds require fresh candidate/admission review before execution. Provider
  invoices and uncaptured/external charges remain unknown; no reserve is released.
- Private E1/E3 and exact E13 engine corrections remain adopted. The repaired
  source case returns three complete human-hold observations and
  `NEEDS_HUMAN_VERIFICATION`; automatic replies stay held. This does not repair
  the historical failed FULL or prove whole-inventory/model acceptance.
- The MrCall operator and signup schedules run since 2026-11-14. An operator
  tick uses the `claude` scheduled host with a pinned model, on the API key, the
  USD 4 cap and the Claude Code build named in its clone's
  `operator-executor.env`; the signup job uses no model. The Café 124
  schedule is held until its first staff mailbox has a working IMAP credential:
  with that mailbox unreadable a tick prepares no draft. The Pydantic executor has not completed a scheduled tick: ten
  recorded runs between 2026-10-29 and 2026-11-01 ended held, out of capacity,
  out of budget or failed.
- The read-only goal
  checker has reviewed isolated positive feasibility and real-failure rejection.
  Missing PID, cost or closure controls also reject. This structural proof grants
  no operational acceptance.


- A scheduled run of a clone with a fixed-template campaign ends
  `execution_read_failed` (exit 1) on every tick while one campaign contact has
  a reply that is already classified. `cs campaign pending` lists that contact
  as `handle_reply` on every run (`cs/campaign.py`, `_fixed_template_items`);
  the agent has to compare the reply's date with `classified_upto` and the item
  carries no thread id; `cs history <email>` and `cs rpc emails.search` are
  refused for a contact outside the selected workset (exit 3); `cs dossier`
  records that refusal as a deferral proof (`capture_workset_deferral`) and
  `cmd_history` records none, and `command_scope` in
  `cs/operator_read_outcomes.py` maps `history` only to `history_absent`.
  Every autoresponder to a campaign mail recreates the condition once its own
  thread has left the workset.
  - Dropping the classified reply from the worklist is not a local change:
    `test_actual_already_classified_preview_without_mutation` in
    `tests/test_operator_executor_integration.py` pins that `pending` lists it
    and that the executor proves the `already_classified` disposition from the
    preview and the thread read. Branch `attempt/classified-reply-worklist`
    holds that change with its unit test; the full gates fail on that
    integration test and it is not released.
  - Giving `cs history` a deferral proof changes `command_scope`, which five
    modules compare by equality with one scope per command
    (`operator_read_outcomes`, `operator_executor_evidence`,
    `operator_discovery_receipt`, `operator_native_composition`, `cli`).

- The native stream check accepts one Claude Code build, 2.1.296
  (`cs/operator_discovery_receipt.py`, `CLAUDE_VERSION` and `CLAUDE_SHA256`).
  On any other build a tick that completes is recorded `stopped||no_result` and
  exits 1. The clones select that build with `CLAUDE_BIN`; the host's default
  `claude` is newer.
- The same check accepts a permission denial only in one shape: a Bash command
  that is not a `cs` command, refused by the auto-mode classifier with the
  reason `[Auto-Mode Bypass]` after a `permission_check_status` cycle
  (`cs/operator_native_composition.py`). A completed tick with any other
  classifier denial is recorded `stopped||no_result` and exits 1.
- When the stream check refuses a run, the kernel records only
  `native_terminal_presence` / `terminal_unavailable`: the bounded reason that
  `operator_native_composition.rejection` can compute is not emitted. The MrCall tick of
  2026-11-16 02:50Z on `v0.73.2` was refused with process exit 0, its run
  directory kept no stream and its cause is not established; the next tick was
  accepted.
- A completed tick whose only defect is an incomplete read exits 0
  (`_health_exit`, `cs/operator_recovery.py`); it exits 1 when a further check
  fails or when its notice cannot be recorded. No test covers a failed read
  beside an incomplete read.
- The run hook delivers the inventory view in at most 64 context slots
  (`cs/operator_context_delivery.py`). Café 124's view needed 52 to 53 on
  2026-11-15 (about 405,000 bytes); with 48 slots three ticks stopped before
  reading it and prepared nothing: the agent did not page it literally. Each
  slot is a hook process that verifies the whole view; 64 of them on that view
  take about 11 seconds on the scheduled host and have 60 (`HOOK_TIMEOUT`).
  With `v0.73.1`, which left them 10, the client cancelled part of the hooks
  and the tick was recorded `stopped||no_result`.
- A tick that completes while discovery reports an incomplete mailbox or
  assignment read is recorded `stopped||<cause>`. It exits 0 when that read is
  its only defect and 1 when a further health check fails
  (`cs/operator_recovery.py`, `_health_exit`; `cs/operator_health.py`,
  `read_gap_only`). In both cases the owner notice names only the incomplete
  read; the further failed check is in the tick log. Every MrCall tick carries
  `assignment_read_incomplete`, for one thread of its unreadable second account.
- No test drives the fallback route with an incomplete-read verdict.
- The kernel appends `--max-budget-usd` whenever `CS_PRIMARY_BUDGET_USD` is set
  (`cs/operator_recovery.py`, `_run`), so a launcher that also passes the flag
  passes it twice. No clone launcher passes the flag.
- No test covers the refusal of an unusable `CS_PRIMARY_BUDGET_USD` in
  `_run_tick`; the tests of the variable call `_run`.
- The kernel records no command line of a scheduled run. The cap of the
  re-collaudo ticks was read from the process arguments while they ran; Café
  124's two ticks on `v0.73.0` were started by hand with the cron line's
  command.
- Commits `12d7264` and `18da6e7`, the `v0.72.0` release commits and the whole
  of `v0.73.0` have no independent review. One reviewer read the diffs of
  `v0.73.1` and `v0.73.2`.
  The scheduled-surface hash ledger of this release is `PENDING_FRESH_REVIEW`.

1. Restore the held Café 124 schedule once a scheduled tick completes its work
   on this tag.
2. Publication needs FULL on both clones. Its runtime policy binds an earlier
   system and nothing regenerates it. The changelog lists the two gates that
   fail at the tag.
3. Require actual M5, documentation critic and separate final review. Baseline
   and protected goal acceptance remain open until their prerequisites pass.

## 2026-11-15 — Before the v0.72.0 release commit

- **Latest release tag: `v0.71.0`; Current HEAD status: untagged.**
  Both maintained clones still install immutable private `v0.70.1` at
  `bb29c7928be66279b67cf6b451c6b0992dd85ac6`, with all166 package files and
  complete95/58 distribution rebuilds verified. The reviewed1h candidate awaits
  normal0.71.0 adoption and genuine BOTH FULL/signup acceptance. Public provenance
  remains unmet; no public push or protected-checker change is performed.

- Three owned future-tick cron holds are active after failed-cohort cleanup.

Replaced items 1 and 2 of "Next":

1. Kernel and independent Desktop1h controls are approved. Finish the normal
   immutable private release/adoption, preserving authored context and held ticks.
   Keep exact duration pricing, legacy fallback and source/business guards.
2. Require immutable normal release/adoption and reviewed free admission checks
   before the single new bounded MrCall FULL -> Cafe FULL -> signup cohort.
   Exact-hash clone-harness consent remains pending; final closure is unverified.

## 2026-11-01 — Tagged candidate before registry and funding revision

- **Latest release tag: `v0.71.0`; Current HEAD status: tagged as `v0.71.0`.**
  Both maintained clones still install immutable private `v0.70.1` at
  `bb29c7928be66279b67cf6b451c6b0992dd85ac6`, with all166 package files and
  complete95/58 distribution rebuilds verified. The reviewed1h candidate awaits
  normal0.71.0 adoption and genuine BOTH FULL/signup acceptance. Public provenance
  remains unmet; no public push or protected-checker change is performed.

- Qualified committed estimates, captured engine delta and retained uncertainty
  total54.0427724USD. The lead selects finite aggregate95, native target12/hard16,
  signup2 and at most one new34USD cohort under the operator's broader spending
  authorization. Worst-case planning is88.0427724, leaving6.9572276USD. These
  bounds require fresh candidate/admission review before execution. Provider
  invoices and uncaptured/external charges remain unknown; no reserve is released.

## 2026-11-01 — Before the one-hour private release

- **Latest release tag: `v0.70.1`; Current HEAD status: untagged.**
  Both maintained clones install the exact immutable private tag at
  `bb29c7928be66279b67cf6b451c6b0992dd85ac6`. All166 installed/wheel/Git files
  match, as do both complete lock-only rebuilds and95/58 distribution sets.
  Public provenance and genuine BOTH FULL/signup acceptance remain unmet.

## 2026-11-01 — Before source-control integration approval

1. Complete fresh reviewed1h cache planning, implementation and exact usage/
   reservation controls. Preserve5m/disabled behavior, required context and all
   source/business guards; no paid keepalive or unchanged retry.


## 2026-11-01 — Running cache cohort before its terminal

- The new0.70.1 MrCall FULL attempt is running under the approved85USD
  aggregate ceiling. Its normal review command completed with exit0 and the
  executor accepted the review phase. The next ordinary read is in progress;
  Cafe/signup and whole-cohort acceptance remain unverified. Clone context is
  frozen until terminal cleanup. No consumed attempt is resumed.
- The earlier0.70.0 cohort remains FAILED at soft8 after15 responses and
  8.4739172USD estimated usage; its Cafe/signup jobs never started. Its verified
  process/fixture cleanup and retained historical evidence remain valid.
- Independent finance verification gives cumulative estimates37.9204054 plus
  retained uncertainty8.012607. The operator authorizes private cache-candidate
  adoption and a genuinely new corrected cohort, with greater spending to finish.
  Lead operating limits are aggregate85USD, native target8/hard13.25 and signup2.
  A new full28.50USD cohort plans74.4330124, leaving10.5669876USD. Provider
  invoices and uncaptured classifier charges remain unverified; no reserve release.

1. Await the single approved running cohort's terminal result without changing
   either clone's context. Normal recovery is permitted; ordinary ERROR events
   alone are not its acceptance predicate. All prior attempts remain consumed.
2. Reconcile actual MrCall FULL → Cafe FULL → signup results, costs/effects and
   owned cleanup at terminal. Preserve target8/hard13.25, maximum28.50 and
   aggregate85; stop first failure. Exact-hash clone-harness consent is pending.

## 2026-11-01 — Before the cache candidate live cohort

- [Private adoption](execution-plans/2026-11-01-private-fp-adoption.md) passes
  M1/M2 and actual normal producer validation. The single authorized corrected
  cohort is FAILED: MrCall reaches soft8 after15 responses with8.4739172USD
  usage-price estimate; Cafe/signup jobs did not start. Hard13.25 is respected,
  transport uncertainty and outstanding requests are0. All60 recorded processes
  are gone, both exact enrollments are absent and three owned ticks stay held.

1. Complete current version prose and resolve exact-hash clone-harness consent,
   then normal admission/precheck for the new corrected cohort. All prior
   attempts remain consumed; never reset or resume them.
2. Run genuine MrCall FULL → Cafe FULL → signup with unchanged guards, native
   target8/hard13.25, maximum28.50 and aggregate85 operating ceiling. Stop first
   failure, reconcile actual costs/effects and rehold owned future ticks.

## 2026-11-01 — Superseded pre-adoption cache release state

- **Latest release tag: `v0.70.1`; Current HEAD status: untagged.**
  This immutable private cache candidate is unpublished. Both maintained clones
  still install `v0.70.0`; new cache bytes await normal adoption and verification.
  Genuine BOTH FULL/signup acceptance remains unmet.
- Reviewed D1 diagnostics, F fail-fast and P bounded-history code form the
  private release. All166 cs files and LICENSE match Git, retained D3 and the
  clean0.70.0 wheel. Kernel dependency declarations are unchanged; only distribution version,
  dist-info paths and RECORD differ from the D3 verification wheel.
  The corrected pre-release and mandatory exact-tag integrated suites both pass.
  Original failures and the interrupted HEAD-wording failure remain retained
  separately. MrCall adds only its two pre-existing missing declared dependencies at3.3.6;
  all previous nonkernel versions and origins are preserved. Its first lock
  mismatch, verified rollback and guarded repair remain retained. Package
  evidence does not establish business acceptance.

1. The [bootstrap-cache candidate](execution-plans/2026-11-01-executor-bootstrap-cache.md)
   has approved source and53 passing local controls. Private0.70.1 packaging,
   normal adoption and one corrected cohort are authorized; unchanged guards,
   stop-first behavior and exact cleanup remain required.
2. Complete release/installed/admission gates using retained valid evidence and
   new exact artifacts, then genuine MrCall FULL → Cafe FULL → signup. Never
   resume or reset either consumed FULL attempt or message the supervisor.
3. Reconcile actual new cache usage, costs, effects and owned cleanup, then M5,
   documentation critic and separate final review. Baseline/protected acceptance
   remain open until actual prerequisites pass.

## 2026-11-01 — Superseded pre-cache private release state

- **Latest release tag: `v0.70.0`; Current HEAD status: untagged.**
  This immutable private candidate is unpublished. Both live clones install
  `v0.70.0` from the exact immutable Git commit; all166 cs files and complete
  lock-only rebuilds pass. Genuine BOTH FULL/signup acceptance remains unmet.

## 2026-11-01 — Superseded cache-candidate authority and next steps

- Independent finance verification gives cumulative estimates37.9204054 plus
  retained uncertainty8.012607, leaving24.0669876USD under70. A new full28.50USD
  cohort would plan74.4330124; no new paid authority or reserve release is inferred.
  Current provider invoices and uncaptured classifier charges remain unverified.

1. The [bootstrap-cache candidate](execution-plans/2026-11-01-executor-bootstrap-cache.md)
   has approved source and53 passing local controls. It preserves complete
   context, model/permission/cost guards and disabled-cache behavior. It remains
   unreleased and uninstalled; provider benefit and repeated-read cause are unknown.
2. Complete scoped documentation/final review, then obtain explicit authority
   for any new immutable private adoption and paid trial. No consumed FULL retry.
3. Keep cap70 alternatives and maximum-cohort arithmetic clear; a new full
   cohort plans74.4330124USD, while MrCall-only13.25 plans59.1830124USD.
4. Require genuine BOTH FULL/signup, actual costs and cleanup, documentation
   critic and final review. Baseline and protected goal acceptance remain open.

## 2026-11-01 — Superseded completion refusal and cache investigation next steps

- The existing completion record refuses closure after installed workflow hash
  changes. Prior approvals and pending obligations remain retained; the installed
  protocol supplies no documented same-task migration. Baseline advancement is
  not claimed and runtime acceptance remains an independent requirement.

1. Finish the bounded offline bootstrap-cache investigation. Actual cache reads
   collapse after the stable automatic tail passes20 messages; provider causation
   and the model's repeated config rereads remain qualified, not proven fixes.
2. Prepare any in-scope correction through fresh brief/plan and code reviews;
   preserve complete context, model/permission/cost guards and immutable releases.
3. Obtain explicit new paid admission for a concrete corrected candidate. Keep
   cap70 alternatives and maximum-cohort arithmetic clear; never retry consumed FULL.
4. Require genuine BOTH FULL/signup, actual costs and cleanup, documentation
   critic and final review. Baseline and protected goal acceptance remain open.

## 2026-11-01 — frozen private release before post-tag closure

- **Latest release tag: `v0.70.0`; Current HEAD status: tagged as `v0.70.0`.**
  This immutable private candidate is unpublished. Both live clones retain
  installed `v0.69.1`; genuine BOTH FULL/signup acceptance remains unmet.
- Reviewed D1 diagnostics, F fail-fast and P bounded-history code form the
  private release, with all166 cs files identical to the retained D3 verification
  wheel. The corrected pre-release integrated suite passes. The original failed
  suite and the interrupted HEAD-wording failure remain retained separately.
  The mandatory at-tag suite and clean wheel equality proof are release gates.

## 2026-11-01 — Superseded pre-cohort state

- [Private adoption](execution-plans/2026-11-01-private-fp-adoption.md) has explicit
  operator authority for normal private release/adoption and one corrected cohort,
  subject to reviewed installation and admission gates. Total API allowance70USD,
  target8 and hard13.25USD per native job retain8.012607USD uncertainty; qualified
  known estimates29.4464882 plus planned cohort28.50 leave4.0409048USD provisional.
  Normal private adoption and lock-only rebuilding are verified on both clones.
  Fresh M2/admission review remains required; no paid cohort or public push has run.


## Next

1. Complete fresh actual M2 installation/consumer review; M1 release review and
   both installed lock-only rebuilds are complete. Preserve the public-push ban.
2. Bind the actual installed producer/consumer and obtain admission review before
   the single corrected cohort.
3. Require genuine BOTH FULL/signup, actual known/uncertain costs and owned
   cleanup. Keep historical failed runs rejected and avoid identical paid retries.
4. Reconcile final docs and reviews before baseline advancement. Preserve the
   existing workflow-hash closure blocker without repairing kit state here.

## 2026-11-01 — Superseded installed identity before private F/P adoption

## State now

- **Latest release tag: `v0.70.0`; Current HEAD status: untagged.**
  This immutable private candidate is unpublished. Both live clones retain
  installed `v0.69.1`; genuine BOTH FULL/signup acceptance remains unmet.
- Reviewed D1 diagnostics, F fail-fast and P bounded-history code form the
  private release. All166 cs files and LICENSE match Git, retained D3 and the
  clean0.70.0 wheel. Dependencies are unchanged; only distribution version,
  dist-info paths and RECORD differ from the D3 verification wheel.
  The corrected pre-release and mandatory exact-tag integrated suites both pass.
  Original failures and the interrupted HEAD-wording failure remain retained
  separately. Package evidence does not establish clone or business acceptance.
- [Private adoption](execution-plans/2026-11-01-private-fp-adoption.md) has explicit
  operator authority for normal private release/adoption and one corrected cohort,
  subject to reviewed installation and admission gates. Total API allowance70USD,
  target8 and hard13.25USD per native job retain8.012607USD uncertainty; qualified
  known estimates29.4464882 plus planned cohort28.50 leave4.0409048USD provisional.
  No paid admission, clone mutation or public push is established by this release.
- Private E1/E3 and exact E13 engine corrections remain adopted. The repaired
  source case returns three complete human-hold observations and
  `NEEDS_HUMAN_VERIFICATION`; automatic replies stay held. This does not repair
  the historical failed FULL or prove whole-inventory/model acceptance.
- Three original owned future-tick cron holds remain intact. The read-only goal
  checker retains real rejection and isolated runtime evidence; whole-checker
  positive feasibility remains unapproved and grants no operational acceptance.

Durable platform contracts remain in the [kernel charter](kernel-charter.md),
[operator runtime](operator-runtime.md), [log diagnosis](log-diagnosis-workflow.md),
[assignments](task-assignment.md) and [draft lifecycle](draft-lifecycle.md).
Historical deployment observations are retained in the archive; this diagnostic
candidate does not re-audit those deployments or grant new send authority.



## Next

1. Complete private release verification and fresh M1 integration review before
   clone adoption; preserve the public-push ban.
2. Verify normal installation and lock-only rebuilds on both clones, then bind
   the actual producer/consumer and obtain admission review before one cohort.
3. Require genuine BOTH FULL/signup, actual known/uncertain costs and owned
   cleanup. Keep historical failed runs rejected and avoid identical paid retries.
4. Reconcile final docs and reviews before baseline advancement. Preserve the
   existing workflow-hash closure blocker without repairing kit state here.

## 2026-11-01 — state before private v0.70.0 release

## State now

- **Latest release tag: `v0.69.1`; Current HEAD status: untagged.** Both live clones
  retain this immutable installed version. Genuine BOTH FULL/signup acceptance
  remains unmet; service restoration is not claimed.
- Reviewed D1 diagnostics, F fail-fast and P bounded-history code remain unreleased.
  The exact private wheel `0.69.1+fp.874d68ec72d3` has disposable installed proof:
  166 cs files/171 non-RECORD payloads match, six controls pass and all33 owned
  disposable processes are gone. Source/consumer reviews and focused repairs are
  retained. The original full suite remains exit1 with its two groups repaired
  separately; no duplicate full-suite exit0 is invented.
- Private E1/E3 engine adoption is active on support. Its original120-second
  case returned a complete evidence set in32.4seconds with a legitimate human
  hold. No new kernel release was needed for that engine read.
- The subsequent FULL failed discovery before local context capacity. Its one
  required peer lacked an exact Sent archive counterpart. The message at the recorded exact IMAP UID
  and UIDVALIDITY 5 was acquired and inserted through separately admitted native E13
  recovery. Independent checks confirm one row, all34 fields,1536 embedding bytes
  and unchanged33 preexisting table snapshots. No cursor or existing row changed.
- The normal installed peer-merged status now returns three complete human-hold
  observations and `NEEDS_HUMAN_VERIFICATION`, replacing that root's technical
  UNKNOWN. Automatic replies remain held. This repairs the source case, not the
  historical failed FULL or whole-inventory/model acceptance. Historical ingestion
  cause remains unproved. Actual installed CLI/authority bytes matchv0.69.1;
  an initial candidate incorrectly named the uninstalled authority hash and is
  retained with the corrected actual-source binding receipt.
- API authority remains60USD, target8 and hard13.25USD per native job. Latest
  conservative estimate29.4464882USD plus8.012607USD retained uncertain reserves
  leaves22.5409048USD provisional. The last failed native job cost6.520387USD;
  engine usage stayed support.02517/Cafe.129223 after source recovery with cached offline embeddings.
  The unused28.50USD cohort reservation is not spend. Further paid admission and
  kernel adoption await their explicit gates; subscription tokens are separate.
- Owned recovery maintenance expired cleanly: four locks released, two owned
  pause markers removed, source/daemon/profile identity preserved. Two expected
  empty root-owned quarantine directories remain with identity receipts. The
  three original owned future-tick cron holds remain intact.
- The read-only goal checker has real rejection and isolated runtime evidence,
  but whole-checker positive feasibility remains unapproved. It grants no paid
  admission or operational acceptance.


## Next

1. Resolve the pending private kernel-release/adoption and funding decisions;
   preserve the explicit publication ban and avoid identical paid retries.
2. Reuse qualified F/P wheel/source/install proofs for approved adoption, then
   require genuine BOTH FULL/signup, actual costs and owned cleanup.
3. Complete the read-only goal-checker positive witness/review separately from
   actual service acceptance; keep the current failed cohort rejected.
4. Reconcile final docs and reviews before baseline advancement. Preserve the
   existing workflow-hash closure blocker without repairing kit state here.

## 2026-11-01 — pre-release HEAD wording

- **Latest release tag: `v0.69.1`; current HEAD is untagged.** Both live clones
  retain this immutable installed version. Genuine BOTH FULL/signup acceptance
  remains unmet; service restoration is not claimed.

## 2026-10-29 — Superseded source-only installation qualification

  Controlled SDK/MockTransport proof is not live-provider or installed acceptance.

## 2026-10-29 — Superseded in-progress source suite status

- One finished-candidate full suite is running on frozen355 cs/test file hashes;
  previous whole-suite PASS receipts do not cover these changes. No source edits
  are admitted during the run. Documentation/final review remain open.

## 2026-10-29 — Diagnostic-only source checkpoint

## State now

- **Latest release and installed clone version: `v0.69.1`.** Both installed
  packages match the immutable tag; source and tagged suites pass. Genuine
  sequential BOTH FULL/signup acceptance remains unmet; service is not restored.
- The latest MrCall FULL fails discovery with `assignment_read_incomplete`, then
  terminates at local `context_capacity`. Mailbox `read_incomplete` is absent.
  Both original account projections exhaust the shared120000ms deadline during
  IMAP operations. Recorded command intervals consume118.94s and117.27s;
  original provider bodies and candidate ordering are unavailable.
- The unreleased diagnostic candidate retains original per-account reasons,
  distinguishes first and terminal failures, and reports conservative capacity
  bounds with artifact/run references. Three source integration reviews approve
  it and revised blind reading distinguishes the causes. These checks do not
  establish installed behavior or repair the functional failures.
- The rejected SDK payload is999838bytes; framing/output reserves yield a
  conservative bound1012126 against1000000. That request was not submitted.
  Functional fail-fast and bounded-history corrections require separate review.
- API authority is60USD total,8USD soft and13.25USD hard per job. The operator
  revoked the former15percent subscription stop; conserve subscription tokens.
  Latest FULL native cost is6.4405892USD, separate from cumulative engine usage
  and ordinary Cafe work; aggregate reconciliation remains required.
- Failed FULL owned-process cleanup and scheduler restoration are verified.
  Future ticks are now held by the owned `m5-after691-failure-hold` scheduling
  window. Ordinary Cafe execution after restoration remains separately pending
  terminal/effect/cost reconciliation. Preserve it; require quiescence for adoption.


## 2026-10-29 — Superseded executor delivery snapshot

## State now

- **Latest release tag: `v0.69.1`; Current HEAD status: untagged.**
  Both clones still install immutable69 with verified package bytes and context
  closure. The correction's source suite passes; its tagged-suite and genuine
  BOTH FULL/signup results remain required.
- Funded69 failed on a92-byte informational line appended to otherwise exact
  discovery JSON. The producer correction passes actual CLI/publication/validator
  controls and independent review. It is not installed in the live clones.
- Discovery contains32 valid authority holds and no mailbox-read incompleteness.
  Four mixed-evidence holds exposed a separate independent-consumer defect;
  its isolated correction passes32-row replay and focused negatives, with
  independent integration review approved. All authority holds remain enforced.
- Current60USD authority remains binding; the operator revoked the prior
  15percent weekly stop. Subscription tokens remain a conserved resource;
  API and subscription accounting are separate. The failed attempt reports
  executor cost3.9178638USD; terminal engine/aggregate cost and complete owned
  cleanup reconciliation are pending before any further paid admission.

The following platform observations are retained from the source baseline;
this host migration has not re-audited their deployment:

- Both ACTOR runtimes and the personal-mailbox peer execute reviewed immutable preserved
  source families, verified by all439/459/355 package files and authenticated
  owner/PID/source bindings. Canonical source is655b167; the other three peers
  and Qonto retain their previous source families with refreshed process identities.
  A historical Git family label
  alone does not establish the deployed baseline.
- The retained live Desktop consumer baseline matches canonical `d9e0361`.
  The new independent codec is developed only in its isolated worktree; native,
  provider-mail and signup business oracles remain unchanged. The current
  consumer's route/fallback additions have M4 approval; adoption remains pending.
- Shared-deadline finalization reserves time inside the existing allowance.
  First-cause and native phase/cost diagnostics retain scope and causal links;
  historical overruns remain unexplained. Current ordinary acceptance is separate.
- The exact missing Sent source for the staff member’s personal mailbox is repaired through scoped native maintenance.
  Prior data is preserved; reconstructed auto-updating remains disabled. Recurring
  ingestion history stays unknown; the release plan owns source/data evidence.
- Both clones use DEBUG-first logs and ten-minute private filesystem collection.
  [Log-driven diagnosis](log-diagnosis-workflow.md) requires malfunction detection
  and a supported cause/investigation route for each incident. `cs-diagnose` is
  manual-only; technical SMTP, old scanners and off-host watchdogs stay disabled.
  [Operational logs](operator-observability.md) retain safe counts, failed checks,
  primary causal links and known exception origins without granting replay authority.
- Automatic inventory uses48bounded hooks with8000-character preferred parts
  and the original whole7000partition for Unicode-heavy input,4MBprivate
  capture and one exact
  progress duplicate paired with its successful final. Complete native inspection,
  whole inventory and effect-time source/authority checks remain independent.
  The source successor emits a single explicit overflow notice with complete
  paging instructions, and preserves capacity counts/run references in failed
  supervisor notices. Focused real-process/ordinary-surface checks and integration
  pass; installed verification and whole-service acceptance remain separate.
- [Runtime controls](operator-runtime.md) separate the selected scheduled host,
  engine and direct classifier spending. Both clones retain USD4 fallback soft budgets;
  MrCall uses its own primary launcher. CS_PAUSE prevents new guarded ticks,
  not running Claude or independent engine work.
- [Assignments](task-assignment.md) use engine-owned signed authority and scoped
  drafts. Six company engines retain reviewed repairs; Qonto stays excluded.
  Support and a staff member’s personal mailbox share the approved company space while private mail/tasks stay
  isolated. Provider Sent/All Mail remains dedup truth.
- [Interactive completion](execution-plans/2026-10-22-interactive-send-completion.md)
  and [exact draft lifecycle](draft-lifecycle.md) retain scoped installed proof.
  Exact-ID sends preserve assignment/source/dedup guards; automatic reconciliation
  is off and native Gmail browser/mobile/API edit/send preservation is unverified.
- The [protected fixture protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  retains signed R9 evidence for its exact historical candidate. Current composition
  requires fresh genuine acceptance; retained bytes do not prove model inspection.
- [Standing instructions](execution-plans/2026-10-07-cs-instructions-skill.md)
  require human Desktop confirmation for managed changes. Scheduled sessions cannot
  publish rules or substitute local copies for unavailable published procedures.
- [Shared memory](briefs/2026-09-10-shared-project-memory.md) and finance/legal
  are engine-owned. The [thin legal client](execution-plans/2026-10-16-authenticated-legal-client.md)
  supports protocol2, direct start, cross-owner refusal and complete artifacts;
  maintained clones use it, with separate ordinary/final acceptance still open.
- Stamped AGENTS owns workspace rules; CLAUDE is its one-time bootstrap. Three
  hosts share canonical skills. Company files, Café prices and authored help are
  clone-owned. [Bootstrap naming](execution-plans/2026-10-11-bootstrap-name.md)
  preserves old authored data while using cs-bootstrap/company other-systems.
- Stripe reads and explicit portal requests retain their existing engine route.
  The retained engine lacks fixed-EUR Payment Link creation capability/handler;
  restored canonical instructions must STOP when that capability is absent.
  Implementing that engine feature is outside this release-alignment work.
  [Integration closure](execution-plans/2026-10-24-stripe-payment-method-link.md),
  native selection and Faire acceptance remain open.

## Unresolved

- The existing completion record refuses closure after installed workflow hash
  changes. Prior approvals and pending obligations remain retained; the installed
  protocol supplies no documented same-task migration. Baseline advancement is
  not claimed and runtime acceptance remains an independent requirement.
- Genuine strict BOTH-clone FULL, publication and public Git/lock installation
  proof remain required. Failed candidates and uncertain charges/effects are
  retained; a component read or earlier protected reply certifies no whole FULL.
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

1. Complete affected documentation review of the approved corrections.
2. Reconcile terminal costs/effects and owned cleanup before another admission.
3. Deliver reviewed corrections through immutable release and installed checks.
4. Require genuine sequential BOTH FULL/signup, final review and legitimate
   baseline closure. Public publication requires explicit authority.


## 2026-10-29 — Superseded69 delivery checkpoint

Both clones install immutable local v0.69.0 (`cb7d11de866ed74afb6f31715aa48bd6980317c9`); source/tag suites and installed package/context checks remain valid. The funded69 FULL failed on MrCall before Cafe/signup: exact JSON discovery bytes were followed by a92-byte informational stdout trailer, causing `discovery_cli_result_binding_differs`. The actual discovery has no mailbox-read incompleteness and contains32 legitimate assignment holds. Native executor usage-price cost is3.9178638USD with0uncertain executor cost for this attempt; engine and aggregate terminal reconciliation remain pending. The harness scheduling-window record reports restored; complete owned cleanup remains to be reconciled before another admission.

The approved bounded correction is in source only: Pydantic publication emits the exact registered JSON, without changing ordinary/legacy output or consumer identity/hash guards. Baseline/red/green and three focused tests pass; independent integration review APPROVED. The isolated Desktop consumer correction handles strictly validated AUTOMATIC companions alongside required human-verification observations. Retained32-row replay changes28PASS/4FAIL to32PASS/0FAIL without changing any row or authority hold; two focused tests include24 negative subcases and Unicode digest coverage. Its independent integration review is APPROVED (`m5-assignment-consumer-integration-review.md`).

Evidence: `m5-discovery-stdout-fix/evidence.json`, `m5-discovery-stdout-integration-review.md`, `m5-assignment-incomplete-diagnosis.json`, and `m5-assignment-consumer-fix/result.json` under `/tmp/mrcall-ai-kit/pydantic-headless-20261028/`. New amendments are approved in `m5-discovery-correction-plan-review.md` and `m5-assignment-consumer-plan-review.md`.

Remaining: affected documentation review; immutable release/installed adoption of actual corrections; terminal engine/aggregate cost and owned-cleanup reconciliation; genuine sequential BOTH FULL/signup; final review and legitimate baseline closure. No restoration is claimed, no public push is authorized, no automatic retry is permitted. Original40USD authority and global15percent weekly stop remain unchanged (last measured22percent remaining). Never resend the earlier FULL66.2 response proved in Sent. Superseded checkpoint narrative is preserved verbatim in the context archive.

## 2026-10-29 — Superseded Pydantic delivery checkpoint


The approved executor-only scope is unchanged. M1–M4 and controlled delivery reviews are retained. Both clones now install immutable local `v0.68.0` (`91111d6ef181567958185e4936eb6ab908eaa811`): all166package files, lock-only rebuilds, actual owner/standing-instruction reads, native/Pydantic permission equivalence and complete22-field route bindings pass. The dedicated executor credential environment preserves classifier and interactive configuration. Source/tag suites and installed fixtures remain valid; no repeated suite is required without a concrete delta.

The first real attempt, `m5-full-installed-v68-fresh`, fails before fixtures/jobs at Cafe's exact hosted actor-family guard. Its externally deployed engine is now `operator-memory-profile-eae4ba1c3118794c`; the prior approved family is different. MrCall matches. Retained pure replay proves `actor_hosted_family_mismatch`; neither the engine nor the identity guard was altered. The runner now writes reviewed sanitized private `runner-failure.json` causes and frames instead of discarding all causal information. No model job, fixture, enrollment, send or signup occurred. The failed attempt remains failed and must not be resumed.

Original40USD authority remains. Current accounted7.1249272 plus retained uncertainty8.012607 leaves24.8624658; the exact ledger query succeeded through existing administrative authority, and cumulative actor-day totals replace earlier totals. No reserve is released. API use within reviewed allocations is authorized; subscription tokens are the priority resource. Native quota monitoring enforces a global stop at15percent remaining, with no automatic restart; the last observation is29percent remaining.

Resume requires the existing review/provenance for the changed Cafe engine family, supplied by its owner. The supervisor has no verified reference; the exact deployed release root contains no approval metadata. Do not copy observed identity into policy, broaden guards, audit/repair the unrelated engine or repeat the unchanged failed attempt. The current task-owned exact three-job scheduling hold is `m5-post-preflight-hold/scheduling-window.json`; `release-post-preflight-hold.py` restores only that marker and preserves unrelated cron. The earlier FULL window was restored and its original owned process is gone.

Evidence and exact commands are under `/tmp/mrcall-ai-kit/pydantic-headless-20261028/manager-handoff.json`; key receipts are `m5-delivery-stage/adoption-ready.json`, `m5-full-host-integration-review.md`, `m5-first-full-cleanup-effects.json`, `m5-failed-preflight-finance.json`, and `m5-preflight-diagnostic-review.md`. Approved scope snapshot remains `plan-alias-runtime-approved.md`; these are status/evidence updates, not new authority. Any next admission requires reviewed legitimate actor bindings, current source hashes, original-budget reconciliation and quota above15percent.

Remaining delivery: external Cafe approval; any affected precise binding review; genuine sequential BOTH FULL/signup and cost/effect/owned cleanup; clone version/provenance reconciliation; documentation critic and separate final review; legitimate baseline closure. Public publication is not authorized. The original restoration task's workflow-hash blocker remains separate. Never resend the earlier FULL66.2 response proved in Sent.


## 2026-10-29 — Superseded installed executor state

- **Latest release tag: `v0.69.0`. Current HEAD status: tagged as `v0.69.0`.**
  Retained installed verification covers BOTH66.2. FULL66.2 failed after complete
  native inventory delivery; the later69cancelled hooks remain a failure with an
  unrecorded upstream cause. The exact prior response is proved in Sent, not
  confirmed received, and must not be resent. No new live acceptance is claimed.
- Both maintained clones currently install local68 with verified package bytes,
  lock rebuilds, authority and effective host permissions. Local69 repairs context
  compatibility; its source suite and complete offline closures pass (MrCall49,
  Cafe39). Exact-tag verification, installed69 delivery and genuine sequential
  BOTH FULL/signup remain pending. No operational restoration is claimed.
- The existing approved memory activation for Cafe is recovered and coherently
  bound through reviewed provenance. No engine code or identity guard is changed.
  The later68attempt stops before SDK/model work on context loading. Two fixture
  originals remain; enrollments are cleared and owned processes are quiescent.
- The task owns an exact three-schedule hold recorded in the private handoff.
  Preserve it through69delivery and use only the reviewed controlled handoff.
  Original40USD authority, retained uncertainty and global15percent weekly stop
  remain binding. API and subscription budgets are separate.


## 2026-10-29 — Superseded executor next steps

## Next

1. Finish immutable69 checks and normal installed delivery, preserving wrappers.
2. Verify both actual context closures and current approved actor/source bindings.
3. Admit a new sequential BOTH FULL/signup within original40USD and quota above15.
   Stop at the first failure; reconcile effects, costs and owned cleanup.
4. Complete documentation, final review and legitimate baseline closure only after
   real acceptance. Public publication still requires explicit authority.

## 2026-10-29 — Superseded68preflight checkpoint

- Both maintained clones install immutable local `v0.68.0`, with all166package
  files, lock-only rebuilds, actual owner/standing-instruction reads and both
  primary/fallback policy bindings verified. The scheduled host is Pydantic;
  native interactive use and the original permission ceilings are preserved.
  Source, tag, installed-fixture and M4/delivery reviews pass. Public provenance
  and genuine business acceptance remain pending.
- The first real68FULL fails before any fixture or job: Cafe's external engine
  now loads `operator-memory-profile-eae4ba1c3118794c`, which differs from its
  approved hosted family. MrCall matches. The actual rejection guard is unchanged;
  sanitized private runner diagnostics retain finite actor/check causes. No model
  job, send, enrollment or signup occurred in this failed attempt.
- M5 is blocked on the existing approval/provenance for that Cafe engine release.
  The supervisor has no such reference; exact release-root metadata contains none.
  Do not bless observed identity, change the engine or retry the same preflight.
  The task owns the current exact three-schedule hold; its window and guarded
  release command are in the private manager handoff. No unrelated cron changed.
- Cafe may reuse MrCall's existing Anthropic API key by explicit authority. Keys
  are delivered only through dedicated executor environments. The original40USD
  limit remains: accounted7.1249272, retained reserves8.012607, remaining24.8624658.
  The exact read-only ledger query succeeds under existing administrative access;
  cumulative totals replace earlier totals. This FULL started zero model jobs.
  Subscription quota is separate; all work stops at15percent weekly remaining,
  with no automatic resumption. The last native measurement is29percent remaining.


## 2026-10-28 — Superseded pre-adoption and accounting-access checkpoint

- The [scheduled Pydantic executor migration](execution-plans/2026-10-28-pydantic-headless-executor.md)
  replaces only `claude -p` under the [approved brief](briefs/2026-10-28-pydantic-headless-executor.md).
  Local immutable `v0.68.0` passes source and tagged suites, normal Python3.11
  installation, all166package bytes and independently reviewed primary/fallback
  fixture paths. M1–M4 integration approvals and corrective reviews are retained.
  Neither maintained clone has adopted this candidate;
  generated launchers retain Claude until reviewed explicit selection.
- Cafe may reuse MrCall's existing Anthropic API key by explicit operator authority.
  Credential delivery, live route checks and adoption remain pending. The original
  additional limit is40USD: accounted6.9911572, retained reserves8.012607,
  conditional headroom24.9962358. These are not verified account funds;
  subscription/session quota is separate. No new paid admission is authorized by
  source or fixture success.
- M5 is blocked on current financial reconciliation. The existing read-only engine
  ledger query fails with PermissionError13 on `/proc/327867/fd` before any database
  query. Resume with an owner-executed result of that exact query or an existing
  authorized readable reference to the same ledger; keep every reservation until
  evidence resolves it. No permission expansion, identical retry or paid probe.


## Current verified checkpoint and resumption

The approved runtime scope is unchanged. Source R4 exits0 at `e01dbf90c80ad632cc66e3a8451a57a4329bee0e`; the required tagged suite exits0 at immutable local `v0.68.0` (`91111d6ef181567958185e4936eb6ab908eaa811`). Normal Python3.11 installation matches all166Git payload files. Both actual installed fixture routes and the independent consumer pass, with fixture-service injection explicitly qualified. Prior failed suites and helper rejections remain retained; the original monitor assertion's historical cause remains unknown. Whole M4 integration review is APPROVED in `m4-final-integration-review.md`; M5 is not admitted.

Evidence is retained under `/tmp/mrcall-ai-kit/pydantic-headless-20261028/`: `m4-final-integration-input.json`, `m4-installed68/integration-review.md`, `m4-recurring-route-matrix-review.md` and `finance-readiness-current.json`. The original approved plan snapshot is `plan-alias-runtime-approved.md`; this checkpoint changes status/evidence, not authority or implementation scope.

The operator explicitly authorizes Cafe to reuse MrCall's existing Anthropic API key. No clone adoption or credential copy has occurred. The original40USD limit remains: known/allocated6.9911572, retained uncertainty8.012607, conditional historical headroom24.9962358. No reserve is released and no paid migration acceptance is admitted.

The exact existing read-only ledger query failed with PermissionError13 on `/proc/327867/fd`, before database enumeration. Resume financial reconciliation only with an owner-executed result of that recorded query or an existing authorized readable reference to the same ledger. Historical totals do not prove current account funds. Do not repeat the denied query unchanged, expand privileges, infer subscription quota from engine counters or make paid probes.

Remaining delivery: current accounting and route/credential bindings; owned maintenance capture; immutable BOTH adoption; installed normal CLI checks; genuine sequential BOTH FULL/signup with effects/cost/owned cleanup; documentation critic, separate final review and legitimate completion. Preserve the original restoration task's workflow-hash blocker. Neither this blocked checkpoint nor source/install success advances the baseline, publishes the tag or establishes restored service. Never resend the prior FULL66.2 response proved in Sent.


Both maintained clones currently report `0.66.2` and pin `v0.66.2`; their
retained integrity proof is separate from current version-only observation.
FULL66.2 remains failed. Local `v0.68.0` is a verified source/installed-fixture
candidate, not adopted or published. Genuine BOTH-clone FULL and public Git
provenance remain pending; component checks do not advance shared sign-off.
Historical acceptance and superseded adoption claims remain in
`docs/active-context-archive.md`.


## 2026-10-28 — Superseded consumer review status

  consumer's route/fallback additions still require M4 review and adoption.

## 2026-10-28 — Superseded candidate and accounting checkpoint

- The active work is the [scheduled Pydantic executor migration](execution-plans/2026-10-28-pydantic-headless-executor.md),
  replacing only `claude -p` under the [approved brief](briefs/2026-10-28-pydantic-headless-executor.md).
  Dedicated kernel and Desktop worktrees preserve the original repositories.
  M1–M3 have scoped independent approvals for the executor, real CLI integration
  and independent consumer. The retained 0.67.0 candidate is not adopted; its
  integrated and installed proofs cover that exact earlier source only.
  The corrective component now has independent approval: recurring bounded
  metadata renewal, actual canonical dispatch, complete primary/fallback evidence,
  bounded prices and one absolute parent/child job deadline pass focused checks.
  The successor passes its integrated and tagged suites, normal immutable
  installation and independently reviewed installed fixture paths. Overall M4
  review remains pending; live adoption and acceptance are blocked on current
  financial reconciliation. This is source work, not restored service. The generated launcher
  retains Claude until explicit reviewed executor selection.
- The operator authorizes Cafe to reuse the Anthropic API key already used by
  MrCall. Model/endpoint/pricing and private adoption bindings still require
  verification. Original additional authority remains40USD: retained conservative
  accounted6.9911572USD, prior uncertain reserves8USD, and a separate0.012607USD
  uncertainty from a malformed free-test fixture that submitted with a dummy key.
  Remaining headroom is24.9962358USD before fresh reconciliation. Fixture admission
  amounts are not live spend. Subscription/session quota is separate.


Both maintained clones install immutable local candidate `v0.65.0` at
`8ec397801c8eb5b05def518c9fe6f0013d4021a7`. All 159 package files, authenticated
identities, the reviewed three-host timeout instruction and fresh local Git
lock rebuilds pass. Company guidance, local harness edits, permissions and
launchers remain preserved. Current genuine BOTH-clone FULL and public Git
provenance remain pending; component adoption does not advance shared sign-off.
Historical acceptance and superseded adoption claims remain in
`docs/active-context-archive.md`.


## 2026-10-27 — Superseded installation detail and prelaunch actions

- **Latest release tag: `v0.66.0`. Current HEAD status: untagged.**
  Both clones execute immutable66 with all159files verified and matching local
  lock-only rebuilds. Source and exact-tag suites pass. Strict FULL65 is failed;
  genuine FULL66 and service restoration remain unverified. Actual paired
  inventory needs52old parts; installed66 reconstructs every byte in46parts
  without adding hooks. Unicode retains the original partition when enlarged
  parts exceed the host limit. Invoked timeout guidance agrees. Both immutable
  environments and canonical generated skills are installed; public provenance
  and genuine FULL remain required. The operator authorizes
  at most40USD additional verification spend; existing per-job limits stay fixed.

- Installed `v0.66.0` includes complete MIME identity decoding, typed remote
  errors, finite shared-time allowances and complete notice-envelope bounds.
  E9 adds child-local Bash lifetime alignment and precise native interruption
  evidence; its actual rendered timeout instruction matches across three hosts.
  The [release plan](execution-plans/2026-10-25-canonical-release-alignment.md) owns
  exact acceptance, public provenance and authorized publication.

- Installed66 correlation, first-cause retention and phase/cost diagnostics
  pass source review, real controlled daemon/CLI/inbox and blind checks.
  Shared-deadline finalization reserves time within the existing total allowance;
  original auth/scope cases pass, without explaining historical overruns.
  Genuine successor FULL and public provenance remain required.

- The exact missing Sent source for the staff member's personal mailbox is acquired and inserted through reviewed
  native maintenance. Independent checks preserve all33pre-existing tables and
  1804emails; the scoped projection now returns complete reply evidence in
  7.709seconds with a legitimate human-verification hold. Historical skip cause
  remains unknown; reconstructed auto-updating is disabled. Schedules and cursors
  are unchanged. The release plan retains exact source/data evidence.

- E10 retains finite peer causes; E14 distinguishes direct structured remote
  rejections. Focused, producer-to-inbox, blind, complete source/exact-tag checks
  and both installed byte checks pass. Both patches are installed66 and remain
  unpublished; genuine BOTH FULL is pending. Reader schema/auth controls pass.

1. Preserve immutable65, prior failed candidates and actual source/data evidence.
2. Admit only one bounded genuine BOTH FULL after the final control/financial gate.
3. Complete authorized public provenance and public Git/lock installation proof.

## 2026-10-27 — Superseded pre-adoption65 state

- **Latest release tag: `v0.66.0`. Current HEAD status: untagged.**
  Both clones execute immutable65; strict FULL65 failed and service restoration
  remains unverified. Source catalog compatibility and inventory transport fixes
  pass focused integration review. Actual paired inventory needs52old parts;
  the candidate reconstructs every byte in46parts without adding hooks. Unicode
  uses the original partition when enlarged parts exceed the host limit. Parent,
  triage and campaign timeout guidance agrees. Complete successor source/tag
  checks, BOTH adoption and genuine FULL remain required. The operator authorizes
  at most40USD additional verification spend; existing per-job limits stay fixed.

- Installed `v0.65.0` includes complete MIME identity decoding, typed remote
  errors, finite shared-time allowances and complete notice-envelope bounds.
  E9 adds child-local Bash lifetime alignment and precise native interruption
  evidence; its actual rendered timeout instruction matches across three hosts.
  The [release plan](execution-plans/2026-10-25-canonical-release-alignment.md) owns
  exact acceptance, public provenance and authorized publication.

- Desktop's four reviewed consumer files match canonical `d9e0361`; the exact65
  policy passes guarded/native activation and both actual actor/instruction
  preflights. Genuine strict BOTH FULL remains required. Forecast-based phase
  skipping is not proved budget exhaustion; uncertain costs/effects stay retained.

- Installed65 correlation, first-cause retention and phase/cost diagnostics
  pass source review, real controlled daemon/CLI/inbox and blind checks.
  Shared-deadline finalization reserves time within the existing total allowance;
  original auth/scope cases pass, without explaining historical overruns.
  Genuine successor FULL and public provenance remain required.

- E10 retains finite peer causes; E14 distinguishes direct structured remote
  rejections. Focused, producer-to-inbox, blind, complete source/exact-tag checks
  and both installed byte checks pass. Both patches are installed65 and remain
  unpublished; genuine BOTH FULL is pending. Reader schema/auth controls pass.

## 2026-10-27 — Before inventory capacity recovery

- **Latest release tag: `v0.65.0`. Current HEAD status: untagged.**
  Immutable65 passes complete source/exact-tag suites and six golden builds each;
  both normal clones match its159-file wheel and rebuilt locks. Strict65 FULL
  fails on MrCall's unsupported native command-catalog event and incomplete
  inventory inspection; Cafe/signup are unexercised. Shared sign-off remains51.
  Unreleased catalog validation passes16 local tests and the genuine stream replay;
  incomplete inspection still fails. Integration is approved; adoption, genuine
  FULL and public provenance remain open. Native dollar aggregation and historical
  timing causes remain unknown; no budget exhaustion is established.

## 2026-10-27 — Superseded at-tag64 checkpoint

- **Latest release tag: `v0.64.0`. Current HEAD status: tagged as `v0.64.0`.**
  This local unpublished candidate passes complete source checks, six genuine
  golden builds and controlled/blind diagnostic delivery. Exact-tag checks,
  successor adoption and genuine BOTH FULL remain open. Both normal clones
  execute immutable63 (`cb7bd930`); shared sign-off remains51.

## 2026-10-27 — Before the strict65 failure

- **Latest release tag: `v0.65.0`. Current HEAD status: untagged.**
  This unpublished candidate passes complete source and exact-tag suites, with
  six golden builds each. Its159-file wheel matches immutable8ec3978. BOTH
  normal clones execute65 with complete canonical workflows and lock-only rebuilds.
  The exact65 policy and actor/instruction preflight pass; genuine BOTH FULL and
  public provenance remain open. Shared sign-off remains51. Historical causes
  stay unknown.

## 2026-10-27 — Before verified local65 adoption

- **Latest release tag: `v0.65.0`. Current HEAD status: untagged.**
  This unpublished candidate passes complete source and exact-tag suites, with
  six golden builds each. Its159-file wheel matches immutable8ec3978. BOTH
  canonical adoption/FULL remain open; both normal clones execute63 and shared
  sign-off remains51. Historical diagnostic causes stay unknown.
- Installed `v0.63.0` includes complete MIME identity decoding, typed remote
  errors, finite shared-time allowances and complete notice-envelope bounds.
  E9 adds child-local Bash lifetime alignment and precise native interruption
  evidence; its actual rendered timeout instruction matches across three hosts.
  The [release plan](execution-plans/2026-10-25-canonical-release-alignment.md) owns
  exact acceptance, public provenance and authorized publication.
- Both ACTOR runtimes and the personal-mailbox peer execute reviewed immutable preserved
  source families, verified by all439/459/355 package files and authenticated
  owner/PID/source bindings. Canonical source is655b167; the other three peers
  and Qonto retain their previous identities. A historical Git family label
  alone does not establish the deployed baseline.
- Desktop's four reviewed consumer files match canonical `d9e0361`; the exact63
  policy passes guarded/native checks. Strict FULL9c3eeace fails missing campaigns,
  despite native completion atUSD3.158979 and one independently received correct
  test reply. Owned processes/enrollments are gone; original cron/pauses restored.
  Forecast-based phase skipping is not proved budget exhaustion.
- Unpublished64 correlation, first-cause retention and phase/cost diagnostics
  pass source review, real controlled daemon/CLI/inbox and blind checks.
  Installed63 is unchanged; successor FULL and public provenance remain required.
- The exact missing Sent source for the staff member's personal mailbox is acquired and inserted through reviewed
  native maintenance. Independent checks preserve all33pre-existing tables and
  1804emails; the scoped projection now returns complete reply evidence in
  7.709seconds with a legitimate human-verification hold. Historical skip cause
  remains unknown; reconstructed auto-updating is disabled. Schedules and cursors
  are unchanged. The release plan retains exact source/data evidence.
- E10 retains finite peer causes; E14 distinguishes direct structured remote
  rejections. Focused, producer-to-inbox, blind, complete source/exact-tag checks
  and both installed byte checks pass. Both patches are installed63 and remain
  unpublished; genuine BOTH FULL is pending. Reader schema/auth controls pass.
- Both clones use DEBUG-first logs and ten-minute private filesystem collection.
  [Log-driven diagnosis](log-diagnosis-workflow.md) requires malfunction detection
  and a supported cause/investigation route for each incident. `cs-diagnose` is
  manual-only; technical SMTP, old scanners and off-host watchdogs stay disabled.
  [Operational logs](operator-observability.md) retain safe counts, failed checks,
  primary causal links and known exception origins without granting replay authority.
- Automatic inventory uses48bounded hooks,4MBprivate capture and one exact
  progress duplicate paired with its successful final. Complete native inspection,
  whole inventory and effect-time source/authority checks remain independent.
- [Runtime controls](operator-runtime.md) separate scheduled Claude, engine and
  direct classifier spending. Both clones retain USD4 fallback soft budgets;
  MrCall uses its own primary launcher. CS_PAUSE prevents new guarded ticks,
  not running Claude or independent engine work.
- [Assignments](task-assignment.md) use engine-owned signed authority and scoped
  drafts. Six company engines retain reviewed repairs; Qonto stays excluded.
  Support and a staff member’s personal mailbox share the approved company space while private mail/tasks stay
  isolated. Provider Sent/All Mail remains dedup truth.
- [Interactive completion](execution-plans/2026-10-22-interactive-send-completion.md)
  and [exact draft lifecycle](draft-lifecycle.md) retain scoped installed proof.
  Exact-ID sends preserve assignment/source/dedup guards; automatic reconciliation
  is off and native Gmail browser/mobile/API edit/send preservation is unverified.
- The [protected fixture protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  retains signed R9 evidence for its exact historical candidate. Current composition
  requires fresh genuine acceptance; retained bytes do not prove model inspection.
- [Standing instructions](execution-plans/2026-10-07-cs-instructions-skill.md)
  require human Desktop confirmation for managed changes. Scheduled sessions cannot
  publish rules or substitute local copies for unavailable published procedures.
- [Shared memory](briefs/2026-09-10-shared-project-memory.md) and finance/legal
  are engine-owned. The [thin legal client](execution-plans/2026-10-16-authenticated-legal-client.md)
  supports protocol2, direct start, cross-owner refusal and complete artifacts;
  maintained clones use it, with separate ordinary/final acceptance still open.
- Stamped AGENTS owns workspace rules; CLAUDE is its one-time bootstrap. Three
  hosts share canonical skills. Company files, Café prices and authored help are
  clone-owned. [Bootstrap naming](execution-plans/2026-10-11-bootstrap-name.md)
  preserves old authored data while using cs-bootstrap/company other-systems.
- Stripe reads and explicit portal requests retain their existing engine route.
  The retained engine lacks fixed-EUR Payment Link creation capability/handler;
  restored canonical instructions must STOP when that capability is absent.
  Implementing that engine feature is outside this release-alignment work.
  [Integration closure](execution-plans/2026-10-24-stripe-payment-method-link.md),
  native selection and Faire acceptance remain open.

- **Latest release tag: `v0.65.0`. Current HEAD status: untagged.**
  This unpublished candidate passes complete source and exact-tag suites, with
  six golden builds each. Its159-file wheel matches immutable8ec3978. BOTH
  normal clones execute65 with complete canonical workflows and lock-only rebuilds.
  The exact65 policy and actor/instruction preflight pass; genuine BOTH FULL and
  public provenance remain open. Shared sign-off remains51. Historical causes
  stay unknown.
- Installed `v0.63.0` includes complete MIME identity decoding, typed remote
  errors, finite shared-time allowances and complete notice-envelope bounds.
  E9 adds child-local Bash lifetime alignment and precise native interruption
  evidence; its actual rendered timeout instruction matches across three hosts.
  The [release plan](execution-plans/2026-10-25-canonical-release-alignment.md) owns
  exact acceptance, public provenance and authorized publication.
- Both ACTOR runtimes and the personal-mailbox peer execute reviewed immutable preserved
  source families, verified by all439/459/355 package files and authenticated
  owner/PID/source bindings. Canonical source is655b167; the other three peers
  and Qonto retain their previous identities. A historical Git family label
  alone does not establish the deployed baseline.
- Desktop's four reviewed consumer files match canonical `d9e0361`; the exact63
  policy passes guarded/native checks. Strict FULL9c3eeace fails missing campaigns,
  despite native completion atUSD3.158979 and one independently received correct
  test reply. Owned processes/enrollments are gone; original cron/pauses restored.
  Forecast-based phase skipping is not proved budget exhaustion.
- Unpublished64 correlation, first-cause retention and phase/cost diagnostics
  pass source review, real controlled daemon/CLI/inbox and blind checks.
  Installed63 is unchanged; successor FULL and public provenance remain required.
- The exact missing Sent source for the staff member's personal mailbox is acquired and inserted through reviewed
  native maintenance. Independent checks preserve all33pre-existing tables and
  1804emails; the scoped projection now returns complete reply evidence in
  7.709seconds with a legitimate human-verification hold. Historical skip cause
  remains unknown; reconstructed auto-updating is disabled. Schedules and cursors
  are unchanged. The release plan retains exact source/data evidence.
- E10 retains finite peer causes; E14 distinguishes direct structured remote
  rejections. Focused, producer-to-inbox, blind, complete source/exact-tag checks
  and both installed byte checks pass. Both patches are installed63 and remain
  unpublished; genuine BOTH FULL is pending. Reader schema/auth controls pass.
- Both clones use DEBUG-first logs and ten-minute private filesystem collection.
  [Log-driven diagnosis](log-diagnosis-workflow.md) requires malfunction detection
  and a supported cause/investigation route for each incident. `cs-diagnose` is
  manual-only; technical SMTP, old scanners and off-host watchdogs stay disabled.
  [Operational logs](operator-observability.md) retain safe counts, failed checks,
  primary causal links and known exception origins without granting replay authority.
- Automatic inventory uses48bounded hooks,4MBprivate capture and one exact
  progress duplicate paired with its successful final. Complete native inspection,
  whole inventory and effect-time source/authority checks remain independent.
- [Runtime controls](operator-runtime.md) separate scheduled Claude, engine and
  direct classifier spending. Both clones retain USD4 fallback soft budgets;
  MrCall uses its own primary launcher. CS_PAUSE prevents new guarded ticks,
  not running Claude or independent engine work.
- [Assignments](task-assignment.md) use engine-owned signed authority and scoped
  drafts. Six company engines retain reviewed repairs; Qonto stays excluded.
  Support and a staff member’s personal mailbox share the approved company space while private mail/tasks stay
  isolated. Provider Sent/All Mail remains dedup truth.
- [Interactive completion](execution-plans/2026-10-22-interactive-send-completion.md)
  and [exact draft lifecycle](draft-lifecycle.md) retain scoped installed proof.
  Exact-ID sends preserve assignment/source/dedup guards; automatic reconciliation
  is off and native Gmail browser/mobile/API edit/send preservation is unverified.
- The [protected fixture protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  retains signed R9 evidence for its exact historical candidate. Current composition
  requires fresh genuine acceptance; retained bytes do not prove model inspection.
- [Standing instructions](execution-plans/2026-10-07-cs-instructions-skill.md)
  require human Desktop confirmation for managed changes. Scheduled sessions cannot
  publish rules or substitute local copies for unavailable published procedures.
- [Shared memory](briefs/2026-09-10-shared-project-memory.md) and finance/legal
  are engine-owned. The [thin legal client](execution-plans/2026-10-16-authenticated-legal-client.md)
  supports protocol2, direct start, cross-owner refusal and complete artifacts;
  maintained clones use it, with separate ordinary/final acceptance still open.
- Stamped AGENTS owns workspace rules; CLAUDE is its one-time bootstrap. Three
  hosts share canonical skills. Company files, Café prices and authored help are
  clone-owned. [Bootstrap naming](execution-plans/2026-10-11-bootstrap-name.md)
  preserves old authored data while using cs-bootstrap/company other-systems.
- Stripe reads and explicit portal requests retain their existing engine route.
  The retained engine lacks fixed-EUR Payment Link creation capability/handler;
  restored canonical instructions must STOP when that capability is absent.
  Implementing that engine feature is outside this release-alignment work.
  [Integration closure](execution-plans/2026-10-24-stripe-payment-method-link.md),
  native selection and Faire acceptance remain open.

- **Latest release tag: `v0.65.0`. Current HEAD status: untagged.**
  This unpublished candidate passes complete source and exact-tag suites, with
  six golden builds each. Its159-file wheel matches immutable8ec3978. BOTH
  normal clones execute65 with complete canonical workflows and lock-only rebuilds.
  The exact65 policy and actor/instruction preflight pass; genuine BOTH FULL and
  public provenance remain open. Shared sign-off remains51. Historical causes
  stay unknown.
- Installed `v0.65.0` includes complete MIME identity decoding, typed remote
  errors, finite shared-time allowances and complete notice-envelope bounds.
  E9 adds child-local Bash lifetime alignment and precise native interruption
  evidence; its actual rendered timeout instruction matches across three hosts.
  The [release plan](execution-plans/2026-10-25-canonical-release-alignment.md) owns
  exact acceptance, public provenance and authorized publication.
- Both ACTOR runtimes and the personal-mailbox peer execute reviewed immutable preserved
  source families, verified by all439/459/355 package files and authenticated
  owner/PID/source bindings. Canonical source is655b167; the other three peers
  and Qonto retain their previous identities. A historical Git family label
  alone does not establish the deployed baseline.
- Desktop's four reviewed consumer files match canonical `d9e0361`; the exact63
  policy passes guarded/native checks. Strict FULL9c3eeace fails missing campaigns,
  despite native completion atUSD3.158979 and one independently received correct
  test reply. Owned processes/enrollments are gone; original cron/pauses restored.
  Forecast-based phase skipping is not proved budget exhaustion.
- Unpublished64 correlation, first-cause retention and phase/cost diagnostics
  pass source review, real controlled daemon/CLI/inbox and blind checks.
  Installed63 is unchanged; successor FULL and public provenance remain required.
- The exact missing Sent source for the staff member's personal mailbox is acquired and inserted through reviewed
  native maintenance. Independent checks preserve all33pre-existing tables and
  1804emails; the scoped projection now returns complete reply evidence in
  7.709seconds with a legitimate human-verification hold. Historical skip cause
  remains unknown; reconstructed auto-updating is disabled. Schedules and cursors
  are unchanged. The release plan retains exact source/data evidence.
- E10 retains finite peer causes; E14 distinguishes direct structured remote
  rejections. Focused, producer-to-inbox, blind, complete source/exact-tag checks
  and both installed byte checks pass. Both patches are installed63 and remain
  unpublished; genuine BOTH FULL is pending. Reader schema/auth controls pass.
- Both clones use DEBUG-first logs and ten-minute private filesystem collection.
  [Log-driven diagnosis](log-diagnosis-workflow.md) requires malfunction detection
  and a supported cause/investigation route for each incident. `cs-diagnose` is
  manual-only; technical SMTP, old scanners and off-host watchdogs stay disabled.
  [Operational logs](operator-observability.md) retain safe counts, failed checks,
  primary causal links and known exception origins without granting replay authority.
- Automatic inventory uses48bounded hooks,4MBprivate capture and one exact
  progress duplicate paired with its successful final. Complete native inspection,
  whole inventory and effect-time source/authority checks remain independent.
- [Runtime controls](operator-runtime.md) separate scheduled Claude, engine and
  direct classifier spending. Both clones retain USD4 fallback soft budgets;
  MrCall uses its own primary launcher. CS_PAUSE prevents new guarded ticks,
  not running Claude or independent engine work.
- [Assignments](task-assignment.md) use engine-owned signed authority and scoped
  drafts. Six company engines retain reviewed repairs; Qonto stays excluded.
  Support and a staff member’s personal mailbox share the approved company space while private mail/tasks stay
  isolated. Provider Sent/All Mail remains dedup truth.
- [Interactive completion](execution-plans/2026-10-22-interactive-send-completion.md)
  and [exact draft lifecycle](draft-lifecycle.md) retain scoped installed proof.
  Exact-ID sends preserve assignment/source/dedup guards; automatic reconciliation
  is off and native Gmail browser/mobile/API edit/send preservation is unverified.
- The [protected fixture protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  retains signed R9 evidence for its exact historical candidate. Current composition
  requires fresh genuine acceptance; retained bytes do not prove model inspection.
- [Standing instructions](execution-plans/2026-10-07-cs-instructions-skill.md)
  require human Desktop confirmation for managed changes. Scheduled sessions cannot
  publish rules or substitute local copies for unavailable published procedures.
- [Shared memory](briefs/2026-09-10-shared-project-memory.md) and finance/legal
  are engine-owned. The [thin legal client](execution-plans/2026-10-16-authenticated-legal-client.md)
  supports protocol2, direct start, cross-owner refusal and complete artifacts;
  maintained clones use it, with separate ordinary/final acceptance still open.
- Stamped AGENTS owns workspace rules; CLAUDE is its one-time bootstrap. Three
  hosts share canonical skills. Company files, Café prices and authored help are
  clone-owned. [Bootstrap naming](execution-plans/2026-10-11-bootstrap-name.md)
  preserves old authored data while using cs-bootstrap/company other-systems.
- Stripe reads and explicit portal requests retain their existing engine route.
  The retained engine lacks fixed-EUR Payment Link creation capability/handler;
  restored canonical instructions must STOP when that capability is absent.
  Implementing that engine feature is outside this release-alignment work.
  [Integration closure](execution-plans/2026-10-24-stripe-payment-method-link.md),
  native selection and Faire acceptance remain open.

- **Latest release tag: `v0.65.0`. Current HEAD status: untagged.**
  This unpublished candidate passes complete source and exact-tag suites, with
  six golden builds each. Its159-file wheel matches immutable8ec3978. BOTH
  normal clones execute65 with complete canonical workflows and lock-only rebuilds.
  The exact65 policy and actor/instruction preflight pass; genuine BOTH FULL and
  public provenance remain open. Shared sign-off remains51. Historical causes
  stay unknown.
- Installed `v0.65.0` includes complete MIME identity decoding, typed remote
  errors, finite shared-time allowances and complete notice-envelope bounds.
  E9 adds child-local Bash lifetime alignment and precise native interruption
  evidence; its actual rendered timeout instruction matches across three hosts.
  The [release plan](execution-plans/2026-10-25-canonical-release-alignment.md) owns
  exact acceptance, public provenance and authorized publication.
- Both ACTOR runtimes and the personal-mailbox peer execute reviewed immutable preserved
  source families, verified by all439/459/355 package files and authenticated
  owner/PID/source bindings. Canonical source is655b167; the other three peers
  and Qonto retain their previous source families with refreshed process identities.
  A historical Git family label
  alone does not establish the deployed baseline.
- Desktop's four reviewed consumer files match canonical `d9e0361`; the exact63
  policy passes guarded/native checks. Strict FULL9c3eeace fails missing campaigns,
  despite native completion atUSD3.158979 and one independently received correct
  test reply. Owned processes/enrollments are gone; original cron/pauses restored.
  Forecast-based phase skipping is not proved budget exhaustion.
- Unpublished64 correlation, first-cause retention and phase/cost diagnostics
  pass source review, real controlled daemon/CLI/inbox and blind checks.
  Installed63 is unchanged; successor FULL and public provenance remain required.
- The exact missing Sent source for the staff member's personal mailbox is acquired and inserted through reviewed
  native maintenance. Independent checks preserve all33pre-existing tables and
  1804emails; the scoped projection now returns complete reply evidence in
  7.709seconds with a legitimate human-verification hold. Historical skip cause
  remains unknown; reconstructed auto-updating is disabled. Schedules and cursors
  are unchanged. The release plan retains exact source/data evidence.
- E10 retains finite peer causes; E14 distinguishes direct structured remote
  rejections. Focused, producer-to-inbox, blind, complete source/exact-tag checks
  and both installed byte checks pass. Both patches are installed63 and remain
  unpublished; genuine BOTH FULL is pending. Reader schema/auth controls pass.
- Both clones use DEBUG-first logs and ten-minute private filesystem collection.
  [Log-driven diagnosis](log-diagnosis-workflow.md) requires malfunction detection
  and a supported cause/investigation route for each incident. `cs-diagnose` is
  manual-only; technical SMTP, old scanners and off-host watchdogs stay disabled.
  [Operational logs](operator-observability.md) retain safe counts, failed checks,
  primary causal links and known exception origins without granting replay authority.
- Automatic inventory uses48bounded hooks,4MBprivate capture and one exact
  progress duplicate paired with its successful final. Complete native inspection,
  whole inventory and effect-time source/authority checks remain independent.
- [Runtime controls](operator-runtime.md) separate scheduled Claude, engine and
  direct classifier spending. Both clones retain USD4 fallback soft budgets;
  MrCall uses its own primary launcher. CS_PAUSE prevents new guarded ticks,
  not running Claude or independent engine work.
- [Assignments](task-assignment.md) use engine-owned signed authority and scoped
  drafts. Six company engines retain reviewed repairs; Qonto stays excluded.
  Support and a staff member’s personal mailbox share the approved company space while private mail/tasks stay
  isolated. Provider Sent/All Mail remains dedup truth.
- [Interactive completion](execution-plans/2026-10-22-interactive-send-completion.md)
  and [exact draft lifecycle](draft-lifecycle.md) retain scoped installed proof.
  Exact-ID sends preserve assignment/source/dedup guards; automatic reconciliation
  is off and native Gmail browser/mobile/API edit/send preservation is unverified.
- The [protected fixture protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  retains signed R9 evidence for its exact historical candidate. Current composition
  requires fresh genuine acceptance; retained bytes do not prove model inspection.
- [Standing instructions](execution-plans/2026-10-07-cs-instructions-skill.md)
  require human Desktop confirmation for managed changes. Scheduled sessions cannot
  publish rules or substitute local copies for unavailable published procedures.
- [Shared memory](briefs/2026-09-10-shared-project-memory.md) and finance/legal
  are engine-owned. The [thin legal client](execution-plans/2026-10-16-authenticated-legal-client.md)
  supports protocol2, direct start, cross-owner refusal and complete artifacts;
  maintained clones use it, with separate ordinary/final acceptance still open.
- Stamped AGENTS owns workspace rules; CLAUDE is its one-time bootstrap. Three
  hosts share canonical skills. Company files, Café prices and authored help are
  clone-owned. [Bootstrap naming](execution-plans/2026-10-11-bootstrap-name.md)
  preserves old authored data while using cs-bootstrap/company other-systems.
- Stripe reads and explicit portal requests retain their existing engine route.
  The retained engine lacks fixed-EUR Payment Link creation capability/handler;
  restored canonical instructions must STOP when that capability is absent.
  Implementing that engine feature is outside this release-alignment work.
  [Integration closure](execution-plans/2026-10-24-stripe-payment-method-link.md),
  native selection and Faire acceptance remain open.

- **Latest release tag: `v0.65.0`. Current HEAD status: untagged.**
  This unpublished candidate passes complete source and exact-tag suites, with
  six golden builds each. Its159-file wheel matches immutable8ec3978. BOTH
  normal clones execute65 with complete canonical workflows and lock-only rebuilds.
  The exact65 policy and actor/instruction preflight pass; genuine BOTH FULL and
  public provenance remain open. Shared sign-off remains51. Historical causes
  stay unknown.
- Installed `v0.65.0` includes complete MIME identity decoding, typed remote
  errors, finite shared-time allowances and complete notice-envelope bounds.
  E9 adds child-local Bash lifetime alignment and precise native interruption
  evidence; its actual rendered timeout instruction matches across three hosts.
  The [release plan](execution-plans/2026-10-25-canonical-release-alignment.md) owns
  exact acceptance, public provenance and authorized publication.
- Both ACTOR runtimes and the personal-mailbox peer execute reviewed immutable preserved
  source families, verified by all439/459/355 package files and authenticated
  owner/PID/source bindings. Canonical source is655b167; the other three peers
  and Qonto retain their previous source families with refreshed process identities.
  A historical Git family label
  alone does not establish the deployed baseline.
- Desktop's four reviewed consumer files match canonical `d9e0361`; the exact65
  policy passes guarded/native activation and both actual actor/instruction
  preflights. Genuine strict BOTH FULL remains required. Forecast-based phase
  skipping is not proved budget exhaustion; uncertain costs/effects stay retained.
- Unpublished64 correlation, first-cause retention and phase/cost diagnostics
  pass source review, real controlled daemon/CLI/inbox and blind checks.
  Installed63 is unchanged; successor FULL and public provenance remain required.
- The exact missing Sent source for the staff member's personal mailbox is acquired and inserted through reviewed
  native maintenance. Independent checks preserve all33pre-existing tables and
  1804emails; the scoped projection now returns complete reply evidence in
  7.709seconds with a legitimate human-verification hold. Historical skip cause
  remains unknown; reconstructed auto-updating is disabled. Schedules and cursors
  are unchanged. The release plan retains exact source/data evidence.
- E10 retains finite peer causes; E14 distinguishes direct structured remote
  rejections. Focused, producer-to-inbox, blind, complete source/exact-tag checks
  and both installed byte checks pass. Both patches are installed63 and remain
  unpublished; genuine BOTH FULL is pending. Reader schema/auth controls pass.
- Both clones use DEBUG-first logs and ten-minute private filesystem collection.
  [Log-driven diagnosis](log-diagnosis-workflow.md) requires malfunction detection
  and a supported cause/investigation route for each incident. `cs-diagnose` is
  manual-only; technical SMTP, old scanners and off-host watchdogs stay disabled.
  [Operational logs](operator-observability.md) retain safe counts, failed checks,
  primary causal links and known exception origins without granting replay authority.
- Automatic inventory uses48bounded hooks,4MBprivate capture and one exact
  progress duplicate paired with its successful final. Complete native inspection,
  whole inventory and effect-time source/authority checks remain independent.
- [Runtime controls](operator-runtime.md) separate scheduled Claude, engine and
  direct classifier spending. Both clones retain USD4 fallback soft budgets;
  MrCall uses its own primary launcher. CS_PAUSE prevents new guarded ticks,
  not running Claude or independent engine work.
- [Assignments](task-assignment.md) use engine-owned signed authority and scoped
  drafts. Six company engines retain reviewed repairs; Qonto stays excluded.
  Support and a staff member’s personal mailbox share the approved company space while private mail/tasks stay
  isolated. Provider Sent/All Mail remains dedup truth.
- [Interactive completion](execution-plans/2026-10-22-interactive-send-completion.md)
  and [exact draft lifecycle](draft-lifecycle.md) retain scoped installed proof.
  Exact-ID sends preserve assignment/source/dedup guards; automatic reconciliation
  is off and native Gmail browser/mobile/API edit/send preservation is unverified.
- The [protected fixture protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  retains signed R9 evidence for its exact historical candidate. Current composition
  requires fresh genuine acceptance; retained bytes do not prove model inspection.
- [Standing instructions](execution-plans/2026-10-07-cs-instructions-skill.md)
  require human Desktop confirmation for managed changes. Scheduled sessions cannot
  publish rules or substitute local copies for unavailable published procedures.
- [Shared memory](briefs/2026-09-10-shared-project-memory.md) and finance/legal
  are engine-owned. The [thin legal client](execution-plans/2026-10-16-authenticated-legal-client.md)
  supports protocol2, direct start, cross-owner refusal and complete artifacts;
  maintained clones use it, with separate ordinary/final acceptance still open.
- Stamped AGENTS owns workspace rules; CLAUDE is its one-time bootstrap. Three
  hosts share canonical skills. Company files, Café prices and authored help are
  clone-owned. [Bootstrap naming](execution-plans/2026-10-11-bootstrap-name.md)
  preserves old authored data while using cs-bootstrap/company other-systems.
- Stripe reads and explicit portal requests retain their existing engine route.
  The retained engine lacks fixed-EUR Payment Link creation capability/handler;
  restored canonical instructions must STOP when that capability is absent.
  Implementing that engine feature is outside this release-alignment work.
  [Integration closure](execution-plans/2026-10-24-stripe-payment-method-link.md),
  native selection and Faire acceptance remain open.

- **Latest release tag: `v0.65.0`. Current HEAD status: untagged.**
  This unpublished candidate passes complete source and exact-tag suites, with
  six golden builds each. Its159-file wheel matches immutable8ec3978. BOTH
  normal clones execute65 with complete canonical workflows and lock-only rebuilds.
  The exact65 policy and actor/instruction preflight pass; genuine BOTH FULL and
  public provenance remain open. Shared sign-off remains51. Historical causes
  stay unknown.
- Installed `v0.65.0` includes complete MIME identity decoding, typed remote
  errors, finite shared-time allowances and complete notice-envelope bounds.
  E9 adds child-local Bash lifetime alignment and precise native interruption
  evidence; its actual rendered timeout instruction matches across three hosts.
  The [release plan](execution-plans/2026-10-25-canonical-release-alignment.md) owns
  exact acceptance, public provenance and authorized publication.
- Both ACTOR runtimes and the personal-mailbox peer execute reviewed immutable preserved
  source families, verified by all439/459/355 package files and authenticated
  owner/PID/source bindings. Canonical source is655b167; the other three peers
  and Qonto retain their previous source families with refreshed process identities.
  A historical Git family label
  alone does not establish the deployed baseline.
- Desktop's four reviewed consumer files match canonical `d9e0361`; the exact65
  policy passes guarded/native activation and both actual actor/instruction
  preflights. Genuine strict BOTH FULL remains required. Forecast-based phase
  skipping is not proved budget exhaustion; uncertain costs/effects stay retained.
- Installed65 correlation, first-cause retention and phase/cost diagnostics
  pass source review, real controlled daemon/CLI/inbox and blind checks.
  Shared-deadline finalization reserves time within the existing total allowance;
  original auth/scope cases pass, without explaining historical overruns.
  Genuine successor FULL and public provenance remain required.
- The exact missing Sent source for the staff member's personal mailbox is acquired and inserted through reviewed
  native maintenance. Independent checks preserve all33pre-existing tables and
  1804emails; the scoped projection now returns complete reply evidence in
  7.709seconds with a legitimate human-verification hold. Historical skip cause
  remains unknown; reconstructed auto-updating is disabled. Schedules and cursors
  are unchanged. The release plan retains exact source/data evidence.
- E10 retains finite peer causes; E14 distinguishes direct structured remote
  rejections. Focused, producer-to-inbox, blind, complete source/exact-tag checks
  and both installed byte checks pass. Both patches are installed63 and remain
  unpublished; genuine BOTH FULL is pending. Reader schema/auth controls pass.
- Both clones use DEBUG-first logs and ten-minute private filesystem collection.
  [Log-driven diagnosis](log-diagnosis-workflow.md) requires malfunction detection
  and a supported cause/investigation route for each incident. `cs-diagnose` is
  manual-only; technical SMTP, old scanners and off-host watchdogs stay disabled.
  [Operational logs](operator-observability.md) retain safe counts, failed checks,
  primary causal links and known exception origins without granting replay authority.
- Automatic inventory uses48bounded hooks,4MBprivate capture and one exact
  progress duplicate paired with its successful final. Complete native inspection,
  whole inventory and effect-time source/authority checks remain independent.
- [Runtime controls](operator-runtime.md) separate scheduled Claude, engine and
  direct classifier spending. Both clones retain USD4 fallback soft budgets;
  MrCall uses its own primary launcher. CS_PAUSE prevents new guarded ticks,
  not running Claude or independent engine work.
- [Assignments](task-assignment.md) use engine-owned signed authority and scoped
  drafts. Six company engines retain reviewed repairs; Qonto stays excluded.
  Support and a staff member’s personal mailbox share the approved company space while private mail/tasks stay
  isolated. Provider Sent/All Mail remains dedup truth.
- [Interactive completion](execution-plans/2026-10-22-interactive-send-completion.md)
  and [exact draft lifecycle](draft-lifecycle.md) retain scoped installed proof.
  Exact-ID sends preserve assignment/source/dedup guards; automatic reconciliation
  is off and native Gmail browser/mobile/API edit/send preservation is unverified.
- The [protected fixture protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  retains signed R9 evidence for its exact historical candidate. Current composition
  requires fresh genuine acceptance; retained bytes do not prove model inspection.
- [Standing instructions](execution-plans/2026-10-07-cs-instructions-skill.md)
  require human Desktop confirmation for managed changes. Scheduled sessions cannot
  publish rules or substitute local copies for unavailable published procedures.
- [Shared memory](briefs/2026-09-10-shared-project-memory.md) and finance/legal
  are engine-owned. The [thin legal client](execution-plans/2026-10-16-authenticated-legal-client.md)
  supports protocol2, direct start, cross-owner refusal and complete artifacts;
  maintained clones use it, with separate ordinary/final acceptance still open.
- Stamped AGENTS owns workspace rules; CLAUDE is its one-time bootstrap. Three
  hosts share canonical skills. Company files, Café prices and authored help are
  clone-owned. [Bootstrap naming](execution-plans/2026-10-11-bootstrap-name.md)
  preserves old authored data while using cs-bootstrap/company other-systems.
- Stripe reads and explicit portal requests retain their existing engine route.
  The retained engine lacks fixed-EUR Payment Link creation capability/handler;
  restored canonical instructions must STOP when that capability is absent.
  Implementing that engine feature is outside this release-alignment work.
  [Integration closure](execution-plans/2026-10-24-stripe-payment-method-link.md),
  native selection and Faire acceptance remain open.

1. Preserve immutable63, prior failed candidates and actual source/data evidence.
2. Finish native consumer/policy composition and verify authored surfaces and locks.
3. Reconcile actual charges/reserves and admit only bounded genuine BOTH FULL
   after every free prerequisite passes.
4. Complete authorized public provenance and doc-end/final review.
5. Restore only owned maintenance controls; keep cs-diagnose manual.

## 2026-10-27 — exact65 tag verification

- **Latest release tag: `v0.65.0`. Current HEAD status: tagged as `v0.65.0`.**
  This unpublished candidate passes the complete source suite and six golden
  builds. Exact-tag verification and BOTH canonical adoption/FULL remain open.
  Both normal clones execute63; shared sign-off remains51. Historical diagnostic
  causes stay unknown despite passing focused completion controls.


## 2026-10-27 — source65 release candidate

- **Latest release tag: `v0.64.0`. Current HEAD status: untagged.**
  Immutable64 passes its source/tag suites and six golden builds each. Successor
  source reconciles canonical operator instructions and precise worker timing;
  cleanup and same-envelope allocation pass focused original-path controls.
  Final source/tag/artifact gates and BOTH adoption/FULL remain open. Both normal
  clones execute63; shared sign-off remains51.


## 2026-10-27 — successor timing and canonical workflow state

- **Latest release tag: `v0.64.0`. Current HEAD status: untagged.**
  This unpublished local candidate passes complete source/exact-tag suites and
  six genuine golden builds each, plus controlled/blind diagnostic delivery.
  Canonical operator-permission prose still needs reconciliation before successor
  adoption/FULL. Both normal clones execute63; shared sign-off remains51.


## 2026-10-27 — verified fixed-link runtime boundary

- Stripe's canonical skill supports reads, fixed payment links and explicit portal
  requests. Support exposes it; native selection and [integration closure](execution-plans/2026-10-24-stripe-payment-method-link.md)
  remain open. [Provider guides](provider-connections.md) own other integrations;
  Faire authentication/adapter acceptance remains unverified.


## 2026-10-27 — Superseded development64 checkpoint

- **Latest release tag: `v0.63.0`. Current HEAD status: untagged.**
  This local unpublished candidate passes complete source and exact-tag suites
  with six genuine golden builds each. Both normal clones execute immutable63
  (`cb7bd930`); all159 installed files and fresh local lock rebuilds match.
  Shared sign-off remains51; public provenance and genuine BOTH FULL are open.

- Development E17 correlation passes controlled wire/source review and native
  engine/CLI checks. Collector first-cause retention and E18 phase/cost work remain
  in progress; installed63 is unchanged and successor FULL/publication are open.

## 2026-10-27 — Superseded pre-FULL63 checkpoint

- Desktop's four reviewed consumer files match canonical `d9e0361`; the exact63
  policy is active after independent guarded/native postchecks.
  FULL948f1d59 was interrupted/unsuccessful with cleanup PASS. Reviewed provider
  read consolidation is deployed; one actual support projection completes its
  source proofs with a legitimate human-verification hold in21.975seconds.
  This does not retrospectively explain the historical timeout.

## 2026-10-27 — Superseded pre-activation checkpoint

- Desktop's four reviewed consumer files match canonical `d9e0361`; the old62
  policy is inactive/incompatible and fresh63 policy activation is pending.

## 2026-10-27 — Superseded pre-adoption checkpoint

  with six genuine golden builds each. Normal clones still execute immutable62
  (`d1fa8c8`); shared sign-off remains51 and public/BOTH FULL proof is open.

- Installed `v0.62.0` includes complete MIME identity decoding, typed remote

- Desktop consumer `ca175b9` and reviewed62 policy remain active. FULL948f1d59
  is interrupted/unsuccessful with independent cleanup PASS. Reviewed provider

  rejections. Focused, producer-to-inbox and blind checks pass; source and exact-tag checks
  pass; installed and genuine BOTH FULL acceptance remain pending. Both patches remain unreleased and
  absent from normal62 packages; reader schema/auth controls pass.

1. Freeze the forward immutable kernel candidate after source/version gates;
   keep prior failed candidates and actual source/data evidence unchanged.
2. Adopt the same tag normally on BOTH clones; verify complete installed bytes,
   authored surfaces, locks and exact consumer/policy composition.

## 2026-10-27 — Frozen63 checkpoint before exact-tag result

- **Latest release tag: `v0.63.0`. Current HEAD status: tagged as `v0.63.0`.**
  This is a local unpublished candidate with green complete source gates; exact
  tag verification is pending. Both normal clones still execute immutable62
  (`d1fa8c8`); shared sign-off remains51 and public/BOTH FULL proof is open.

## 2026-10-27 — Local62 checkpoint before forward candidate freeze

- **Latest release tag: `v0.62.0`. Current HEAD status: untagged.**
  Both normal clones match immutable `v0.62.0` (`d1fa8c8`): all 159 package
  files, actual identities and fresh local Git lock rebuilds pass. Source and
  exact-tag harnesses each pass six genuine golden builds.
  Operational sign-off remains51; genuine FULL and public Git provenance are open.

## 2026-10-27 — Superseded pending exact Sent acquisition

- The personal-mailbox peer's ordinary archive_absent event establishes zero exact scoped archive
  matches. A bounded authenticated header acquisition identifies one actual
  source beyond its unchanged Sent cursor. Historical skip cause is unknown;
  reconstructed automatic updating is disabled. Exact native acquisition and
  INSERT-only maintenance are reviewed in E13 and remain unexecuted.

- The exact missing personal-mailbox Sent source needs reviewed native acquisition,
  INSERT-only preservation proof and independent postcheck before fresh
  assignment/FULL admission. No broad sync, cursor reset or schedule change.

1. Complete E13 current-family executable/local proofs and fresh review; admit
   exact body acquisition and INSERT-only maintenance separately.
2. Verify actual postimages and unchanged existing rows/cursors; distinguish
   source availability from legitimate authority holds in a bounded projection.
3. Freeze one forward immutable kernel uniformly on both clones; require green
   free gates, exact composition and reconciled finite financial admission.
4. Complete genuine BOTH FULL, authorized public provenance and final closure.
5. Restore only owned maintenance controls; keep cs-diagnose manual.

## 2026-10-27 — Superseded source-read state before exact native acquisition

- Both immutable90bb actor runtimes have verified provider connection/state,
  command timing, progress and expiry/disposal diagnostics. Four peers and Qonto
  are unchanged. Exact-RFC adapters and reviewed narrow source maintenance retain
  source/assignment guards; original schedules remain in the maintenance preimage.
- Desktop consumer `ca175b9` and reviewed62 policy are active. FULL948f1d59
  is interrupted after ordinary assignment health rejected two technical reads;
  independent cleanup passes. Internal cumulative120s expiry is evidenced for
  one read; initiating latency remains unknown. The other read has a scoped
  Sent-index count other than one; zero versus duplicate remains unknown.
- Reviewed E10 source retains finite peer causes before merge. Retained-input,
  blind ordinary-log and full genuine-golden source checks pass; this patch is
  unreleased and absent from both immutable62 clone packages. Both independent
  readers now use their existing producer schema: exact retained-event reads and
  invalid-token/foreign-owner rejection pass. Business engines are unchanged.
- Installed E8 accounts for the complete serialized notice projection; both
  copied-backlog preflights pass with zero outward calls. E9 source adds finite
  native interruption diagnostics and child-local Bash lifetime alignment.
  Its blind log check detects interruption and preserves the unknown upstream
  reason. Source integration and installed private-backlog checks pass; fresh
  genuine BOTH FULL remains required.

- Genuine strict BOTH-clone FULL, publication and public Git/lock installation
  proof remain required. FULL60 failed final MrCall assignment health; Café/signup
  were not reached. A correctly received earlier reply does not certify whole health.
- Historical58SELECT and59empty-fixture causes remain UNKNOWN. Current provider
  and protected-source diagnostics cannot retrospectively recreate missing facts.
  A later read success does not close those failures or the original source gap.
- Partial model-free work establishes cumulative time expiry, a MIME-tokenization
  bug and misleading remote-error classification. The reviewed source repairs need
  fresh installed/strict acceptance; sizing extrapolation guarantees no completion.

1. Preserve FULL62 failure evidence; do not publish it as successful acceptance.
2. Resolve the evidenced source faults within reviewed authority before a new
   finite admission. Diagnostic improvements alone do not repair business reads.
3. Require green free gates and fresh composition review before any paid retry;
   preserve unknown charges/effects and current financial/source limits.
4. Complete genuine BOTH FULL, authorized public provenance and final closure.
5. Keep cs-diagnose manual and require native Gmail proof before reconciliation.

## 2026-10-27 — Superseded running FULL62 state

- Desktop consumer `ca175b9` and the exact reviewed62 policy are active;
  authenticated installed preflight passes. Strict `948f1d59` is running under
  the runner-owned acceptance window. Prior `c47fa38e` remains failed after a
  structured native task kill despite child exit0. Fixture and financial limits
  are unchanged; the prior owned maintenance hold was restored before launch.

1. Complete the running strict BOTH FULL and independently verify its result.
2. Preserve decisive failure evidence and stop dependent publication on failure.
3. Diagnose any new failure with Astra; preserve unknown costs and effects.
   Require green free gates and finite review before any further paid attempt.
4. Complete authorized public adoption and doc-end/critic/separate final review.
5. Keep cs-diagnose manual and require native Gmail proof before reconciliation.

## 2026-10-26 — Superseded pre-adoption61 claims

- **Latest release tag: `v0.61.0`. Current HEAD status: untagged.**
  Both normal clones still match immutable60/9c69b99:159files, exact identities
  and fresh local lock rebuilding. Operational sign-off remains51; public Git
  provenance and genuine current acceptance are open.
- The unpublished61candidate repairs whole MIME identity, typed remote errors
  and finite shared-time limits. Integration, blind and complete source gates
  pass, including the at-tag gate; changes are not installed. The
  [release plan](execution-plans/2026-10-25-canonical-release-alignment.md) owns
  uniform adoption, strict FULL and authorized publication.






## 2026-10-26 — Superseded operational-pin adoption prose

Current adoption is asymmetric: MrCall installs `v0.52.0` at `3c0e78c`; Café 124
retains `v0.51.0` at `5609207`. MrCall's authenticated identity, scoped read-tier
acceptance, canonical three-host files and exact lock-only rebuild pass.
Company guidance, local harness edits, permissions, launchers and schedules are
preserved. The previous shared FULL record is retained verbatim in
`docs/active-context-archive.md`; this upgrade certifies no customer sends,
paid ticks, assignment writes or fresh native model behavior.

## 2026-10-26 — Superseded activation next steps

1. Complete exact installed composition review and policy activation.
2. Run one freshly admitted strict BOTH FULL and independently verify its result.

## 2026-10-26 — Superseded pre62 activation state

- Desktop consumer ca175b9 and the exact reviewed61.2 policy are active.
  Strictc47fa38e failed native composition after a structured Bash task kill;
  child exit0 did not establish completed work. Both clones now use62 under
  the owned maintenance hold. Fixture authority and financial limits are unchanged.

## 2026-10-26 — Superseded pre-adoption E9 state

- **Latest release tag: `v0.62.0`. Current HEAD status: untagged.**
  Both normal clones match immutable0.61.2/1189037:159files, exact identities
  and fresh local Git lock rebuilding. Source/at-tag/golden gates pass.
  Operational sign-off remains51; genuine FULL and public Git provenance are open.
- Installed0.61.2 includes complete MIME identity decoding, typed remote-error
  provenance, finite shared-time allowances and complete notice-envelope bounds.
  The [release plan](execution-plans/2026-10-25-canonical-release-alignment.md)
  owns exact installed acceptance, public provenance and authorized publication.
- Both immutable90bb actor runtimes have verified provider connection/state,
  command timing, progress and expiry/disposal diagnostics. Four peers and Qonto
  are unchanged. Exact-RFC adapters and reviewed narrow source maintenance retain
  source/assignment guards; original schedules remain in the maintenance preimage.
- Desktop consumer ca175b9 and the exact reviewed61.2 policy are active.
  Strictc47fa38e failed native composition after a structured Bash task kill;
  child exit0 did not establish completed work. Both clones remain61.2 under
  the owned maintenance hold. Fixture authority and financial limits are unchanged.
- Installed E8 accounts for the complete serialized notice projection; both
  copied-backlog preflights pass with zero outward calls. E9 source adds finite
  native interruption diagnostics and child-local Bash lifetime alignment.
  Its blind log check detects interruption and preserves the unknown upstream
  reason; source integration and fresh BOTH FULL remain required.
- Both clones use DEBUG-first logs and ten-minute private filesystem collection.
  [Log-driven diagnosis](log-diagnosis-workflow.md) requires malfunction detection
  and a supported cause/investigation route for each incident. `cs-diagnose` is
  manual-only; technical SMTP, old scanners and off-host watchdogs stay disabled.
  [Operational logs](operator-observability.md) retain safe counts, failed checks,
  primary causal links and known exception origins without granting replay authority.
- Automatic inventory uses48bounded hooks,4MBprivate capture and one exact
  progress duplicate paired with its successful final. Complete native inspection,
  whole inventory and effect-time source/authority checks remain independent.
- [Runtime controls](operator-runtime.md) separate scheduled Claude, engine and
  direct classifier spending. Both clones retain USD4 fallback soft budgets;
  MrCall uses its own primary launcher. CS_PAUSE prevents new guarded ticks,
  not running Claude or independent engine work.
- [Assignments](task-assignment.md) use engine-owned signed authority and scoped
  drafts. Six company engines retain reviewed repairs; Qonto stays excluded.
  Support and a staff member’s personal mailbox share the approved company space while private mail/tasks stay
  isolated. Provider Sent/All Mail remains dedup truth.
- [Interactive completion](execution-plans/2026-10-22-interactive-send-completion.md)
  and [exact draft lifecycle](draft-lifecycle.md) retain scoped installed proof.
  Exact-ID sends preserve assignment/source/dedup guards; automatic reconciliation
  is off and native Gmail browser/mobile/API edit/send preservation is unverified.
- The [protected fixture protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  retains signed R9 evidence for its exact historical candidate. Current composition
  requires fresh genuine acceptance; retained bytes do not prove model inspection.
- [Standing instructions](execution-plans/2026-10-07-cs-instructions-skill.md)
  require human Desktop confirmation for managed changes. Scheduled sessions cannot
  publish rules or substitute local copies for unavailable published procedures.
- [Shared memory](briefs/2026-09-10-shared-project-memory.md) and finance/legal
  are engine-owned. The [thin legal client](execution-plans/2026-10-16-authenticated-legal-client.md)
  supports protocol2, direct start, cross-owner refusal and complete artifacts;
  maintained clones use it, with separate ordinary/final acceptance still open.
- Stamped AGENTS owns workspace rules; CLAUDE is its one-time bootstrap. Three
  hosts share canonical skills. Company files, Café prices and authored help are
  clone-owned. [Bootstrap naming](execution-plans/2026-10-11-bootstrap-name.md)
  preserves old authored data while using cs-bootstrap/company other-systems.
- Stripe's canonical skill supports reads, fixed payment links and explicit portal
  requests. Support exposes it; native selection and [integration closure](execution-plans/2026-10-24-stripe-payment-method-link.md)
  remain open. [Provider guides](provider-connections.md) own other integrations;
  Faire authentication/adapter acceptance remains unverified.

1. Complete reviewed E9 source gates, freeze a new immutable candidate and
   adopt both clones, including the actual canonical operator timeout instruction.
2. Run one freshly admitted strict BOTH FULL and independently verify its result.
3. Diagnose any new failure with Astra; preserve unknown costs and effects.
   Require green free gates and finite review before any further paid attempt.
4. Complete authorized public adoption and doc-end/critic/separate final review.
5. Keep cs-diagnose manual and require native Gmail proof before reconciliation.


## 2026-10-26 — superseded pre-E9 working state

- Desktop consumer ca175b9 and the exact reviewed61.2 policy are active; actual
  installed preflight passes. Fresh strictc47fa38e is in progress under the
  runner-owned window. Fixture authority and financial limits are unchanged.
  Interrupted4faf6e38 retains its proven latched notice-persistence failure.

- Installed E8 accounts for the complete serialized notice projection. Source,
  at-tag, boundary/retry tests and independent review pass. Both installed
  copied-backlog preflights pass with zero outward calls; strict FULL is pending.

1. Complete current strictc47fa38e BOTH FULL and independently verify its result.

2. Diagnose any new failure with Astra; preserve unknown costs and effects.

3. Complete authorized public adoption and doc-end/critic/separate final review.

4. Keep cs-diagnose manual and require native Gmail proof before reconciliation.


## 2026-10-26 — Superseded template-only patch comparison

- Installed0.61.1 contains the MIME identity, remote-error and shared-time repairs.
  Its forward patch fixes only stale architecture authority wording;
  runtime Python remains identical. Framing, plan and component review pass;
  its complete source and at-tag gates pass. The
  [release plan](execution-plans/2026-10-25-canonical-release-alignment.md) owns
  uniform adoption, strict FULL and authorized publication.

## 2026-10-26 — Uniform forward adoption before policy activation

- Desktop consumer ca175b9 is active; the current policy still binds61.1 pending
  exact reviewed61.2 activation/preflight. Owned maintenance guards remain held.
  Fixture authority and financial limits are unchanged. Strict4faf6e38 is
  interrupted after its proven latched notice-persistence failure.

## 2026-10-26 — Forward persistence correction before uniform adoption

  Both normal clones match immutable0.61.1/32d9867:159files, exact identities
  and fresh local Git lock rebuilding. Source/at-tag/golden gates pass.

- Desktop consumer ca175b9 and its exact reviewed10200-second policy are active;
  actual installed preflight passes. Fixture authority and financial limits are
  unchanged. Latest strict4faf6e38 is interrupted: pending notice persistence
  latched failure before native work, making a passing outcome impossible.
- Source-only E8 aligns notice serialization with its existing size accounting.
  Backlog/retry and exact-boundary regressions pass; independent review and
  complete harness are in progress. Both installed clones remain0.61.1.

1. Finish E8 review/free gates and supported immutable BOTH-clone adoption.
2. Review/preflight the exact composition and finite admission before a fresh
   strict BOTH FULL. Preserve unknown costs/effects; no blind retries.

## 2026-10-26 — Previous local candidate release marker

- **Latest release tag: `v0.61.1`. Current HEAD status: untagged.**

## 2026-10-26 — Strict attempt before persistence-failure confirmation

- Desktop consumer ca175b9 and its exact reviewed10200-second policy are active;
  actual installed preflight passes. Proposed-policy propagation preserves all
  identity checks. Fixture authority and financial limits remain unchanged.
  Strict run4faf6e38 is in progress; both ordinary source checkpoints pass.

1. Finish the current strict BOTH FULL under its owned acceptance window.
2. Diagnose any new failure from evidence with Astra. Preserve failed effects
   and cost uncertainty; no blind retries or unsupported budget attribution.

## 2026-10-26 — Proposed-policy composition before activation

- Original Desktop R7 source/policy bytes remain active and preserved. Private
  candidate ca175b9 propagates the validated proposed policy through preflight
  identity checks; its component tests and review pass. Activation still requires
  exact composition approval and independent installed preflight. Its longer
  time window never extends fixture authority or financial limits.

## 2026-10-26 — Installed forward patch and proposed-policy preflight

  Both normal clones match immutable61/eff4d9b:159files, exact identities and
  fresh local lock rebuilding. Source/at-tag/golden gates pass. Operational
  sign-off remains51; genuine FULL and public Git provenance are open.

- Installed61 contains the MIME identity, remote-error and shared-time repairs.
  The forward0.61.1 source fixes only stale architecture authority wording;

- Original Desktop R7 source/policy bytes remain preserved. Candidate R8 f7f2471 is
  isolated and source-reviewed; activation requires exact installed composition,
  independent review and preflight. Its longer window never extends fixture authority.

1. Finish source/at-tag gates, freeze one forward candidate and adopt both clones
   uniformly; review/preflight exact R8 composition before activation.

## 2026-10-26 — Superseded pre-freeze claims

- **Latest release tag: `v0.60.0`. Current HEAD status: untagged.**
  Both normal clones match the immutable unpublished9c69b99candidate:159files,
  exact identities and fresh local lock rebuilding. Its source/at-tag gates pass;
  current operational sign-off remains51 and public Git provenance is open.
- Unreleasedbaba43d repairs whole MIME header identity, typed remote error
  provenance and finite shared-time limits. Integration and fresh blind-log
  reviews pass; the complete source rerun is active. These changes are not installed.
  The [release plan](execution-plans/2026-10-25-canonical-release-alignment.md)
  owns freeze, uniform adoption, strict FULL and authorized publication.

## 2026-10-26 — Superseded pre-integration snapshot

## State now

- **Latest release tag: `v0.60.0`. Current HEAD status: untagged.**
  Both normal clones run the unpublished immutable candidate9c69b99:159files,
  actual identities and fresh local lock rebuilding match. Source and at-tag
  gates pass. Strict BOTH FULL60 failed; public Git provenance remains open.
  Unreleased71a6fb2 adds reviewed cumulative time summaries with green source
  gates and blind log analysis; that code is not installed.
  Current operational sign-off stays51. Protected-source admission now retains
  actual counts, failed predicate, provider phase and safe exception provenance.
- Assignment diagnostics retain request/batch/shared/worker boundaries and
  causal unattempted deferrals. Typed provider evidence adds opaque connection,
  state, command timing, remaining budget, progress and timer/cleanup ordering.
  Controlled native daemon→CLI→inbox cases pass on both exact actor families;
  blind analysis identifies failures and distinguishes legitimate holds.
  Both immutable90bb actor runtimes are verified with fresh row/integration
  approvals; original schedules are restored and owned pauses removed.
- Automatic inventory uses48bounded hooks,4MBprivate capture and one exact
  progress duplicate with its matching successful final. Retained context and
  reply evidence does not establish whole-tick acceptance. The
  [release plan](execution-plans/2026-10-25-canonical-release-alignment.md) owns
  preserved failed attempts, strict FULL and authorized public adoption.
- The reviewed exact-RFC argument adapter is active on support and Café through
  immutable preserved-family artifacts. Complete source/unit inventories and
  unchanged peer/Qonto bindings are independently verified. Reviewed source
  maintenance changes only one support References field and acquires one genuine
  peer Sent record; all unrelated data and original schedules remain unchanged.
- Both clones use DEBUG-first logs and ten-minute private filesystem collection.
  Supervisor decisions retain safe checks, causes, counts and correlation links;
  interactive source-corroboration diagnostics preserve the parser's held behavior.
  [Log-driven diagnosis](log-diagnosis-workflow.md) requires independent malfunction
  detection and a supported cause/investigation route for every incident. Historical
  missing causes remain unknown. `cs-diagnose` is manual-only; technical SMTP,
  scanners and off-host watchdogs remain disabled. See [operational logs](operator-observability.md).
- [Interactive review/send completion](execution-plans/2026-10-22-interactive-send-completion.md)
  retains scoped source and installed proof; fresh ordinary autonomous acceptance
  is open. Exact-ID send preserves assignment, source and dedup guards.
- [Exact draft lifecycle](draft-lifecycle.md) provides owner/full-ID provider
  mirrors, exact retirement and Sent recording. Automatic reconciliation is off;
  native Gmail browser/mobile/API edit/send preservation remains unverified.
- The [protected fixture protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  retains historical signed R9 acceptance for its exact candidate. Current release
  composition requires fresh FULL; prior success and retained complete bytes do
  not establish current model inspection or customer-service reliability.
- [Runtime controls](operator-runtime.md) separate scheduled Claude, engine generation
  and direct classifiers. Both clones retain configured USD4 fallback budgets;
  MrCall has its own primary launcher. CS_PAUSE blocks new guarded ticks, not
  running Claude or engine work. Required phases, full inventory, selected-root
  fresh reads and effect-time guards remain independent obligations.
- [Assignments](task-assignment.md) use engine-owned signed authority and scoped
  drafts. Six hosted company engines retain reviewed assignment repairs; Qonto
  stays excluded. Support and Mario share the approved support company space;
  private tasks/mail remain isolated. Gmail Sent/All Mail remains dedup truth.
- [Standing instructions](execution-plans/2026-10-07-cs-instructions-skill.md)
  distinguish legacy clone-file authoring from managed Desktop authority. Managed
  changes require human Desktop confirmation; scheduled sessions cannot publish
  rules or substitute unavailable published procedures with local copies.
- [Shared memory](briefs/2026-09-10-shared-project-memory.md) and finance/legal
  workflows are engine-owned. The [thin client](execution-plans/2026-10-16-authenticated-legal-client.md)
  supports protocol2, direct start, cross-owner refusal and complete artifact
  retrieval. Maintained clones use the thin route; preserved local legal skills
  remain outside discovery. Fresh ordinary and final closure are separate.
- Stamped AGENTS owns workspace rules; CLAUDE is its one-time bootstrap. Three
  hosts share canonical skills. Company files, Café pricing and authored help
  remain clone-owned. The [bootstrap name candidate](execution-plans/2026-10-11-bootstrap-name.md)
  uses `cs-bootstrap` and `company/other-systems.md`, preserving old authored data.
- Stripe's canonical skill covers reads, fixed payment links and explicitly
  requested payment-method portal sessions. Support exposes the live capability;
  native model selection and separate [integration closure](execution-plans/2026-10-24-stripe-payment-method-link.md)
  remain open. [Provider guides](provider-connections.md) own other integrations;
  Faire authenticated use and its adapter remain unverified.

## Unresolved

- Current release requires successful genuine BOTH-clone FULL with its unchanged whole-inventory
  health check after the independently verified source-evidence repair,
  publication and public Git installation/lock verification. The prior57case
  remains failed despite its correctly received reply. Current affected-root
  reads retain complete reply evidence and legitimate human-verification holds.
- The58health and59FULL attempts remain failed; neither established native
  BOTH-clone acceptance. The59failure is an empty ordinary MrCall fixture
  discovery; source absence versus provider revalidation was not retained.
  Both historical causes remain UNKNOWN. Controlled60diagnostics distinguish
  those branches; its current single-original read confirms1candidate/1proof.
  That success is no historical repair claim. FULL60 passed both fixture
  checkpoints but failed final MrCall assignment health with24UNKNOWN roots.
  Its caller shared time allowance expired cumulatively; no financial
  exhaustion is proved. Café/signup were not reached. E4 completed partial
  model-free measurement:87calls,47observed/84requested roots, two shared
  expiries and one malformed-root rejection mislabelled as transport failure.
  Whole-header MIME decoding recovers the complete draft identity; required
  peer reads were deferred for six apparent RPC-success unknowns. Fresh
  framing is approved; the existing plan is being concretized before code.
- Original assignment-source exception origins remain lost; restricted provider
  and database inspection establishes the current correspondence defects only.
  The [diagnosis workflow](log-diagnosis-workflow.md) records this causal logging
  gap and the required finite producer evidence. No historical cause is invented.
- [Assignment recovery](execution-plans/2026-10-15-ordinary-assignment-recovery.md)
  retains failed V27 and separate permission/ordinary-acceptance obligations;
  earlier V14 and later successful Café draft evidence certify only their cases.
- OpenCode diagnosis omitted-incident selection and fresh conditional-instruction
  reading have helper/distribution tests, with qualified native coverage.
- Native Gmail edit/send preservation, wide dossier latency and live unanswered
  parity retain their existing owners. Incomplete authority holds named threads.
- The [contextual-email guard](execution-plans/2026-10-08-contextual-email-assignment-guard.md)
  remains undeployed. Explicit newer bindings require stronger policy; released
  compatible workflows retain their guards and separate launcher limits.
- Engine/classifier failover, live SIP/customer trunks, PBX and secondary-account
  onboarding remain separate. Factory update/help vocabulary retains known debt.

## Next

1. Verify E3 causal time summaries with blind analysis and complete checks.
   Complete fresh concrete-plan review for MIME identity, remote error metadata
   and measured finite time correction before another genuine BOTH-clone FULL.
2. Retain failed evidence and unknown charges; no blind or unlimited retries.
3. After FULL, finish authorized publication/public adoption and final doc review.
4. Continue manual `cs-diagnose`; require native Gmail proof before reconciliation.

## 2026-10-26 — superseded pre-measurement state

- **Latest release tag: `v0.60.0`. Current HEAD status: untagged.**
  Both normal clones run the unpublished immutable candidate9c69b99:159files,
  actual identities and fresh local lock rebuilding match. Source and at-tag
  gates pass. Strict BOTH FULL60 failed; public Git provenance remains open.
  Current operational sign-off stays51. Protected-source admission now retains
  actual counts, failed predicate, provider phase and safe exception provenance.
- Assignment diagnostics retain request/batch/shared/worker boundaries and
  causal unattempted deferrals. Typed provider evidence adds opaque connection,
  state, command timing, remaining budget, progress and timer/cleanup ordering.
  Controlled native daemon→CLI→inbox cases pass on both exact actor families;
  blind analysis identifies failures and distinguishes legitimate holds.
  Both immutable90bb actor runtimes are verified with fresh row/integration
  approvals; original schedules are restored and owned pauses removed.
- Automatic inventory uses48bounded hooks,4MBprivate capture and one exact
  progress duplicate with its matching successful final. Retained context and
  reply evidence does not establish whole-tick acceptance. The
  [release plan](execution-plans/2026-10-25-canonical-release-alignment.md) owns
  preserved failed attempts, strict FULL and authorized public adoption.
- The reviewed exact-RFC argument adapter is active on support and Café through
  immutable preserved-family artifacts. Complete source/unit inventories and
  unchanged peer/Qonto bindings are independently verified. Reviewed source
  maintenance changes only one support References field and acquires one genuine
  peer Sent record; all unrelated data and original schedules remain unchanged.
- Both clones use DEBUG-first logs and ten-minute private filesystem collection.
  Supervisor decisions retain safe checks, causes, counts and correlation links;
  interactive source-corroboration diagnostics preserve the parser's held behavior.
  [Log-driven diagnosis](log-diagnosis-workflow.md) requires independent malfunction
  detection and a supported cause/investigation route for every incident. Historical
  missing causes remain unknown. `cs-diagnose` is manual-only; technical SMTP,
  scanners and off-host watchdogs remain disabled. See [operational logs](operator-observability.md).
- [Interactive review/send completion](execution-plans/2026-10-22-interactive-send-completion.md)
  retains scoped source and installed proof; fresh ordinary autonomous acceptance
  is open. Exact-ID send preserves assignment, source and dedup guards.
- [Exact draft lifecycle](draft-lifecycle.md) provides owner/full-ID provider
  mirrors, exact retirement and Sent recording. Automatic reconciliation is off;
  native Gmail browser/mobile/API edit/send preservation remains unverified.
- The [protected fixture protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  retains historical signed R9 acceptance for its exact candidate. Current release
  composition requires fresh FULL; prior success and retained complete bytes do
  not establish current model inspection or customer-service reliability.
- [Runtime controls](operator-runtime.md) separate scheduled Claude, engine generation
  and direct classifiers. Both clones retain configured USD4 fallback budgets;
  MrCall has its own primary launcher. CS_PAUSE blocks new guarded ticks, not
  running Claude or engine work. Required phases, full inventory, selected-root
  fresh reads and effect-time guards remain independent obligations.
- [Assignments](task-assignment.md) use engine-owned signed authority and scoped
  drafts. Six hosted company engines retain reviewed assignment repairs; Qonto
  stays excluded. Support and Mario share the approved support company space;
  private tasks/mail remain isolated. Gmail Sent/All Mail remains dedup truth.
- [Standing instructions](execution-plans/2026-10-07-cs-instructions-skill.md)
  distinguish legacy clone-file authoring from managed Desktop authority. Managed
  changes require human Desktop confirmation; scheduled sessions cannot publish
  rules or substitute unavailable published procedures with local copies.
- [Shared memory](briefs/2026-09-10-shared-project-memory.md) and finance/legal
  workflows are engine-owned. The [thin client](execution-plans/2026-10-16-authenticated-legal-client.md)
  supports protocol2, direct start, cross-owner refusal and complete artifact
  retrieval. Maintained clones use the thin route; preserved local legal skills
  remain outside discovery. Fresh ordinary and final closure are separate.
- Stamped AGENTS owns workspace rules; CLAUDE is its one-time bootstrap. Three
  hosts share canonical skills. Company files, Café pricing and authored help
  remain clone-owned. The [bootstrap name candidate](execution-plans/2026-10-11-bootstrap-name.md)
  uses `cs-bootstrap` and `company/other-systems.md`, preserving old authored data.
- Stripe's canonical skill covers reads, fixed payment links and explicitly
  requested payment-method portal sessions. Support exposes the live capability;
  native model selection and separate [integration closure](execution-plans/2026-10-24-stripe-payment-method-link.md)
  remain open. [Provider guides](provider-connections.md) own other integrations;
  Faire authenticated use and its adapter remain unverified.

- Current release requires successful genuine BOTH-clone FULL with its unchanged whole-inventory
  health check after the independently verified source-evidence repair,
  publication and public Git installation/lock verification. The prior57case
  remains failed despite its correctly received reply. Current affected-root
  reads retain complete reply evidence and legitimate human-verification holds.
- The58health and59FULL attempts remain failed; neither established native
  BOTH-clone acceptance. The59failure is an empty ordinary MrCall fixture
  discovery; source absence versus provider revalidation was not retained.
  Both historical causes remain UNKNOWN. Controlled60diagnostics distinguish
  those branches; its current single-original read confirms1candidate/1proof.
  That success is no historical repair claim. FULL60 passed both fixture
  checkpoints but failed final MrCall assignment health with24UNKNOWN roots.
  Its caller shared time allowance expired cumulatively; this is a time limit,
  not proven financial exhaustion. Café/signup were not reached. Reviewed E3
  adds explicit budget summaries; E4 measurement must wait for guarded-job idle.
- Original assignment-source exception origins remain lost; restricted provider
  and database inspection establishes the current correspondence defects only.
  The [diagnosis workflow](log-diagnosis-workflow.md) records this causal logging
  gap and the required finite producer evidence. No historical cause is invented.
- [Assignment recovery](execution-plans/2026-10-15-ordinary-assignment-recovery.md)
  retains failed V27 and separate permission/ordinary-acceptance obligations;
  earlier V14 and later successful Café draft evidence certify only their cases.
- OpenCode diagnosis omitted-incident selection and fresh conditional-instruction
  reading have helper/distribution tests, with qualified native coverage.
- Native Gmail edit/send preservation, wide dossier latency and live unanswered
  parity retain their existing owners. Incomplete authority holds named threads.
- The [contextual-email guard](execution-plans/2026-10-08-contextual-email-assignment-guard.md)
  remains undeployed. Explicit newer bindings require stronger policy; released
  compatible workflows retain their guards and separate launcher limits.
- Engine/classifier failover, live SIP/customer trunks, PBX and secondary-account
  onboarding remain separate. Factory update/help vocabulary retains known debt.

1. Verify E3 causal time summaries with blind analysis and complete checks.
   Measure the captured assignment work under E4 after real guard locks are idle;
   review a supported correction before another genuine BOTH-clone FULL.
2. Retain failed evidence and unknown charges; no blind or unlimited retries.
3. After FULL, finish authorized publication/public adoption and final doc review.
4. Continue manual `cs-diagnose`; require native Gmail proof before reconciliation.

## 2026-10-26 — superseded live FULL60 state

- **Latest release tag: `v0.60.0`. Current HEAD status: untagged.**
  Both normal clones run the unpublished immutable candidate9c69b99:159files,
  actual identities and fresh local lock rebuilding match. Source and at-tag
  gates pass. Strict BOTH FULL is running; public Git provenance remains open.
  Current operational sign-off stays51. Protected-source admission now retains
  actual counts, failed predicate, provider phase and safe exception provenance.
- Assignment diagnostics retain request/batch/shared/worker boundaries and
  causal unattempted deferrals. Typed provider evidence adds opaque connection,
  state, command timing, remaining budget, progress and timer/cleanup ordering.
  Controlled native daemon→CLI→inbox cases pass on both exact actor families;
  blind analysis identifies failures and distinguishes legitimate holds.
  Both immutable90bb actor runtimes are verified with fresh row/integration
  approvals; original schedules are restored and owned pauses removed.
- Automatic inventory uses48bounded hooks,4MBprivate capture and one exact
  progress duplicate with its matching successful final. Retained context and
  reply evidence does not establish whole-tick acceptance. The
  [release plan](execution-plans/2026-10-25-canonical-release-alignment.md) owns
  preserved failed attempts, strict FULL and authorized public adoption.
- The reviewed exact-RFC argument adapter is active on support and Café through
  immutable preserved-family artifacts. Complete source/unit inventories and
  unchanged peer/Qonto bindings are independently verified. Reviewed source
  maintenance changes only one support References field and acquires one genuine
  peer Sent record; all unrelated data and original schedules remain unchanged.
- Both clones use DEBUG-first logs and ten-minute private filesystem collection.
  Supervisor decisions retain safe checks, causes, counts and correlation links;
  interactive source-corroboration diagnostics preserve the parser's held behavior.
  [Log-driven diagnosis](log-diagnosis-workflow.md) requires independent malfunction
  detection and a supported cause/investigation route for every incident. Historical
  missing causes remain unknown. `cs-diagnose` is manual-only; technical SMTP,
  scanners and off-host watchdogs remain disabled. See [operational logs](operator-observability.md).
- [Interactive review/send completion](execution-plans/2026-10-22-interactive-send-completion.md)
  retains scoped source and installed proof; fresh ordinary autonomous acceptance
  is open. Exact-ID send preserves assignment, source and dedup guards.
- [Exact draft lifecycle](draft-lifecycle.md) provides owner/full-ID provider
  mirrors, exact retirement and Sent recording. Automatic reconciliation is off;
  native Gmail browser/mobile/API edit/send preservation remains unverified.
- The [protected fixture protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  retains historical signed R9 acceptance for its exact candidate. Current release
  composition requires fresh FULL; prior success and retained complete bytes do
  not establish current model inspection or customer-service reliability.
- [Runtime controls](operator-runtime.md) separate scheduled Claude, engine generation
  and direct classifiers. Both clones retain configured USD4 fallback budgets;
  MrCall has its own primary launcher. CS_PAUSE blocks new guarded ticks, not
  running Claude or engine work. Required phases, full inventory, selected-root
  fresh reads and effect-time guards remain independent obligations.
- [Assignments](task-assignment.md) use engine-owned signed authority and scoped
  drafts. Six hosted company engines retain reviewed assignment repairs; Qonto
  stays excluded. Support and Mario share the approved support company space;
  private tasks/mail remain isolated. Gmail Sent/All Mail remains dedup truth.
- [Standing instructions](execution-plans/2026-10-07-cs-instructions-skill.md)
  distinguish legacy clone-file authoring from managed Desktop authority. Managed
  changes require human Desktop confirmation; scheduled sessions cannot publish
  rules or substitute unavailable published procedures with local copies.
- [Shared memory](briefs/2026-09-10-shared-project-memory.md) and finance/legal
  workflows are engine-owned. The [thin client](execution-plans/2026-10-16-authenticated-legal-client.md)
  supports protocol2, direct start, cross-owner refusal and complete artifact
  retrieval. Maintained clones use the thin route; preserved local legal skills
  remain outside discovery. Fresh ordinary and final closure are separate.
- Stamped AGENTS owns workspace rules; CLAUDE is its one-time bootstrap. Three
  hosts share canonical skills. Company files, Café pricing and authored help
  remain clone-owned. The [bootstrap name candidate](execution-plans/2026-10-11-bootstrap-name.md)
  uses `cs-bootstrap` and `company/other-systems.md`, preserving old authored data.
- Stripe's canonical skill covers reads, fixed payment links and explicitly
  requested payment-method portal sessions. Support exposes the live capability;
  native model selection and separate [integration closure](execution-plans/2026-10-24-stripe-payment-method-link.md)
  remain open. [Provider guides](provider-connections.md) own other integrations;
  Faire authenticated use and its adapter remain unverified.

- Current release requires successful genuine BOTH-clone FULL with its unchanged whole-inventory
  health check after the independently verified source-evidence repair,
  publication and public Git installation/lock verification. The prior57case
  remains failed despite its correctly received reply. Current affected-root
  reads retain complete reply evidence and legitimate human-verification holds.
- The58health and59FULL attempts remain failed; neither established native
  BOTH-clone acceptance. The59failure is an empty ordinary MrCall fixture
  discovery; source absence versus provider revalidation was not retained.
  Both historical causes remain UNKNOWN. Controlled60diagnostics distinguish
  those branches; its current single-original read confirms1candidate/1proof.
  That success is no historical repair claim. A fresh unchanged strict FULL60
  is authorized and running; no passing result is presumed.
- Original assignment-source exception origins remain lost; restricted provider
  and database inspection establishes the current correspondence defects only.
  The [diagnosis workflow](log-diagnosis-workflow.md) records this causal logging
  gap and the required finite producer evidence. No historical cause is invented.
- [Assignment recovery](execution-plans/2026-10-15-ordinary-assignment-recovery.md)
  retains failed V27 and separate permission/ordinary-acceptance obligations;
  earlier V14 and later successful Café draft evidence certify only their cases.
- OpenCode diagnosis omitted-incident selection and fresh conditional-instruction
  reading have helper/distribution tests, with qualified native coverage.
- Native Gmail edit/send preservation, wide dossier latency and live unanswered
  parity retain their existing owners. Incomplete authority holds named threads.
- The [contextual-email guard](execution-plans/2026-10-08-contextual-email-assignment-guard.md)
  remains undeployed. Explicit newer bindings require stronger policy; released
  compatible workflows retain their guards and separate launcher limits.
- Engine/classifier failover, live SIP/customer trunks, PBX and secondary-account
  onboarding remain separate. Factory update/help vocabulary retains known debt.

1. Finish the live strict FULL60 through all native/provider and cleanup gates.
   A failure requires Astra evidence analysis and a reviewed targeted correction.
2. Retain failed evidence and unknown charges; no blind or unlimited retries.
3. After FULL, finish authorized publication/public adoption and final doc review.
4. Continue manual `cs-diagnose`; require native Gmail proof before reconciliation.

## 2026-10-26 — Superseded candidate adoption and diagnostic-only disposition

- **Latest release tag: `v0.60.0`. Current HEAD status: untagged.**
  The immutable candidate adds observed protected-source admission diagnostics.
  Both normal clones still run59/ec7d84f until supported candidate adoption;
  strict BOTH FULL and public Git provenance remain pending. Sign-off stays51.

- The58health attempt remains failed; FULL58 never started. Daemon records
  locate an exception at readonly SELECT after120s of projection time but lack
  command entry and connection state. Original cause remains UNKNOWN. The59
  diagnostics are installed, not a proven repair. A future genuine failure must
  support a cause and a same-path correction before defect closure. No new paid
  health/FULL or provider retry is admitted; successful probes do not erase failure.

1. Reconcile reported charges and unknown reserves before a separately reviewed
   finite admission. Added passive diagnostic loops are stopped; normal jobs and
   collectors retain their schedules. The coordinator owns the next diagnosis.
2. Obtain strict BOTH-clone FULL before public release and public Git adoption.
3. Finish documentation/final review with actual evidence and preserved failures.

## 2026-10-26 — Kernel59 candidate before fixture diagnostics

- **Latest release tag: `v0.59.0`. Current HEAD status: untagged.**
  Both maintained clones run this unpublished immutable candidate at `ec7d84f`.
  All159package files, authenticated identities and lock-only rebuilding pass;
  company rules, dependencies and SEND/DRAFT modes are preserved. Strict BOTH
  FULL and public Git provenance remain pending. Operational sign-off stays51.

## 2026-10-26 — Superseded passive observation next steps

1. Passively inspect existing scheduled jobs/logs with the installed diagnostics;
   retain original cause unknown. No new paid/provider retry is admitted.
2. Publish the new immutable release and verify supported adoption on BOTH clones.
3. Finish documentation/final review with actual evidence and preserved failures.
4. Continue manual `cs-diagnose`; require native Gmail proof before reconciliation.

## 2026-10-26 — superseded diagnostic rollout snapshot

- **Latest release tag: `v0.59.0`. Current HEAD status: untagged.**
  This local candidate is unpublished. Both maintained clones still run identical58
  at `77bef42`; its158files, authenticated identities and lock-only rebuilding
  pass. New59 adoption, strict BOTH-clone FULL and public Git provenance remain
  pending. Operational sign-off stays51; failed artifacts remain separately retained.

- Assignment read diagnostics distinguish request, batch, shared and worker
  timeout boundaries, with explicit unattempted deferrals linked to their actual
  reservation-triggering timeout. Real transport/CLI/inbox and blind controls
  pass; two reviewed actor runtimes at543f311e retain queue/worker/projection
  metadata. Their complete seven-family guards pass. This is diagnostic coverage,
  not a proven historical queue cause or a claimed latency repair.

- The58health attempt failed with one unknown assignment projection; FULL58
  never started. Daemon events place one failure at readonly SELECT after120s
  of projection time; command entry time, connection state and timer ordering
  are absent. Cause UNKNOWN; diagnostics INSUFFICIENT. A later fresh-process
  login and41successful selections do not explain or repair this failure.
  The next reviewed dependency instruments the actual daemon connection and
  verifies controlled failure evidence through ordinary logs and collection.
  No SELECT retry or new paid acceptance is approved. Original schedules are
  restored; uncertain effects and previously delivered replies must not be replayed.

1. Deliver reviewed daemon connection diagnostics and controlled native failure
   proof. Cause remains unknown; no new paid/provider retry is admitted.

## 2026-10-26 — superseded local58 candidate marker

- **Latest release tag: `v0.58.0`. Current HEAD status: untagged.**
  This local candidate is unpublished. Both maintained clones run identical58
  at `77bef42`; all158files, authenticated identities and lock-only rebuilding
  pass. Strict BOTH-clone FULL and public Git provenance remain pending. Shared
  operational sign-off stays51; prior failed artifacts remain retained separately.

## 2026-10-26 — superseded candidate57 trial snapshot

- The57candidate supports48bounded automatic inventory hooks, one exact progress
  duplicate with its matching successful final, and4MBprivate capture. Progress
  grants no inspection. Genuine complete native context, intact2,077,919-byte
  capture and an independently received support reply pass. Whole-tick acceptance
  fails on two historical unknown assignment projections. The
  [release plan](execution-plans/2026-10-25-canonical-release-alignment.md) owns
  diagnosis, finite resource decisions, strict FULL and public adoption.
  Publication is authorized; acceptance waiver is not. The actual post-cleanup
  discovery is accepted with zero technical unknowns and26legitimate human holds.
  The latest strict FULL is interrupted after another persisted transport timeout
  and nine capacity deferrals. Its finite admission is consumed; no retry or
  public provenance is claimed.

## 2026-10-26 — superseded immediate dependency

1. Complete interruption cleanup/effect verification and diagnose the retained
   engine timeout. No further paid attempt is admitted by the consumed decision.

## 2026-10-26 — superseded timeout diagnosis snapshot

- ACTOR observation cleanup uses reviewed local socket disposal after closing
  deadline guards, preserving R8 ordering and ordinary graceful disconnect.
  Both immutable actor families and the activated runtime policy are independently
  verified. Standalone discovery has zero technical unknowns, but the following
  ordinary FULL discovery has ten unknowns. Historical timeout causation and
  executor starvation remain unproven. Original schedules are restored; prior
  delivered test replies must not be resent. Both fixture registries and all519
  tracked local process identities are absent; the native trace has no draft/send
  attempt. Detached backend effects and exact timeout stage remain unverified.

## 2026-10-25 — Frozen57 preflight snapshot

# Active Context — cs-kernel

<!-- historical-doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- historical-doc-scope:end -->

## 2026-10-26 — Superseded pre-adoption58 state

  This local candidate is unpublished. Both maintained clones still run the same
  clean57 artifact at `e3e8799`; actual58 installation, strict BOTH-clone FULL
  and public provenance remain pending. Shared operational sign-off stays51.
  Prior failed local artifacts and tainted backups remain retained separately.

## 2026-10-26 — Superseded57 candidate release state

- **Latest release tag: `v0.57.0`. Current HEAD status: untagged.** This local
  tag is unpublished. Both
  maintained clones run the identical clean local artifact at `e3e8799`; all158
  installed files, identities and lock-only rebuilds match. Public provenance and
  BOTH-clone FULL acceptance are pending; shared operational sign-off stays51.
  Tainted environment backups remain outside clone repositories.

## 2026-10-26 — Superseded interruption cleanup state

  delivered test replies must not be resent. Exact cleanup/effect verification
  and diagnosis of the latest interruption remain required.

## 2026-10-26 — Superseded active FULL state

  One fresh strict BOTH-clone FULL is active; earlier interrupted cases remain
  failed evidence and no public provenance is claimed.

  verified; actual installed discovery has zero technical unknowns. Strict FULL
  remains active. Historical timeout causation and executor starvation remain
  unproven. Earlier interrupted jobs are quiescent and their delivered test reply
  must not be resent; the current FULL owns its scheduling and fixture window.

1. Observe the active strict FULL; require natural jobs, provider outcomes,
   unchanged health acceptance and exact final cleanup before publication.

## 2026-10-26 — Pre-binding cleanup acceptance state

- ACTOR observation cleanup currently closes deadline guards before graceful
  IMAP logout, leaving a potential120-second wait outside the projection timer.
  R8 guard ordering must remain to avoid EBADF. Canonical ACTOR-only local
  disposal is source-reviewed and active on both actor families; native socket,
  historical regression and authenticated integration controls pass. Fresh runtime
  binding and strict operational acceptance remain pending. Historical timeout causation
  and executor starvation remain unproven. Interrupted jobs are quiescent,
  schedules restored and fixture enrollments absent; the test reply is delivered.

## State now

- **Latest release tag: `v0.57.0`. Current HEAD status: tagged as `v0.57.0`.** Both maintained
  clones run the same clean local56 package at `5d372ea`; all158files, actual
  installed48-hook controls, identities and lock-only rebuilds pass. Strict56 FULL
  was interrupted after genuine hook progress proved its validator incompatible;
  no successful FULL or public provenance is claimed. The shared operational sign-off
  stays51. Existing tainted environment backups remain outside clone repositories.
- The active57 source candidate supports one exact native hook progress duplicate
  only with its matching successful final and expands private capture to4MB.
  Progress grants no inspection. Automatic inventory delivery has48bounded slots. The original production snapshot reconstructs43parts; the later genuine56prefix
  validates with the repaired reader and preserves actual paired context. Genuine57native retention, affordability and BOTH-clone FULL remain required. Publication is authorized; no waiver is
  authorized. The [release plan](execution-plans/2026-10-25-canonical-release-alignment.md)
  owns the bounded trial, immutable release and both-clone adoption obligations.
- Both clones use DEBUG-first logs and ten-minute private filesystem collection.
  Supervisor decisions retain safe checks, causes, counts and correlation links;
  interactive source-corroboration diagnostics preserve the parser's held behavior.
  [Log-driven diagnosis](log-diagnosis-workflow.md) requires independent malfunction
  detection and a supported cause/investigation route for every incident. Historical
  missing causes remain unknown. `cs-diagnose` is manual-only; technical SMTP,
  scanners and off-host watchdogs remain disabled. See [operational logs](operator-observability.md).
- [Interactive review/send completion](execution-plans/2026-10-22-interactive-send-completion.md)
  retains scoped source and installed proof; fresh ordinary autonomous acceptance
  is open. Exact-ID send preserves assignment, source and dedup guards.
- [Exact draft lifecycle](draft-lifecycle.md) provides owner/full-ID provider
  mirrors, exact retirement and Sent recording. Automatic reconciliation is off;
  native Gmail browser/mobile/API edit/send preservation remains unverified.
- The [protected fixture protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  retains historical signed R9 acceptance for its exact candidate. Current release
  composition requires fresh FULL; prior success and retained complete bytes do
  not establish current model inspection or customer-service reliability.
- [Runtime controls](operator-runtime.md) separate scheduled Claude, engine generation
  and direct classifiers. Both clones retain configured USD4 fallback budgets;
  MrCall has its own primary launcher. CS_PAUSE blocks new guarded ticks, not
  running Claude or engine work. Required phases, full inventory, selected-root
  fresh reads and effect-time guards remain independent obligations.
- [Assignments](task-assignment.md) use engine-owned signed authority and scoped
  drafts. Six hosted company engines retain reviewed assignment repairs; Qonto
  stays excluded. Support and Mario share the approved support company space;
  private tasks/mail remain isolated. Gmail Sent/All Mail remains dedup truth.
- [Standing instructions](execution-plans/2026-10-07-cs-instructions-skill.md)
  distinguish legacy clone-file authoring from managed Desktop authority. Managed
  changes require human Desktop confirmation; scheduled sessions cannot publish
  rules or substitute unavailable published procedures with local copies.
- [Shared memory](briefs/2026-09-10-shared-project-memory.md) and finance/legal
  workflows are engine-owned. The [thin client](execution-plans/2026-10-16-authenticated-legal-client.md)
  supports protocol2, direct start, cross-owner refusal and complete artifact
  retrieval. Maintained clones use the thin route; preserved local legal skills
  remain outside discovery. Fresh ordinary and final closure are separate.
- Stamped AGENTS owns workspace rules; CLAUDE is its one-time bootstrap. Three
  hosts share canonical skills. Company files, Café pricing and authored help
  remain clone-owned. The [bootstrap name candidate](execution-plans/2026-10-11-bootstrap-name.md)
  uses `cs-bootstrap` and `company/other-systems.md`, preserving old authored data.
- Stripe's canonical skill covers reads, fixed payment links and explicitly
  requested payment-method portal sessions. Support exposes the live capability;
  native model selection and separate [integration closure](execution-plans/2026-10-24-stripe-payment-method-link.md)
  remain open. [Provider guides](provider-connections.md) own other integrations;
  Faire authenticated use and its adapter remain unverified.

## Unresolved

- Current release requires review/free verification of57, genuine BOTH-clone FULL, publication and public Git
  installation/lock verification. Failed candidates stay failed and immutable.
- [Assignment recovery](execution-plans/2026-10-15-ordinary-assignment-recovery.md)
  retains failed V27 and separate permission/ordinary-acceptance obligations;
  earlier V14 and later successful Café draft evidence certify only their cases.
- OpenCode diagnosis omitted-incident selection and fresh conditional-instruction
  reading have helper/distribution tests, with qualified native coverage.
- Native Gmail edit/send preservation, wide dossier latency and live unanswered
  parity retain their existing owners. Incomplete authority holds named threads.
- The [contextual-email guard](execution-plans/2026-10-08-contextual-email-assignment-guard.md)
  remains undeployed. Explicit newer bindings require stronger policy; released
  compatible workflows retain their guards and separate launcher limits.
- Engine/classifier failover, live SIP/customer trunks, PBX and secondary-account
  onboarding remain separate. Factory update/help vocabulary retains known debt.

## Next

1. Complete the bounded capacity repair's installed/native and strict FULL gates.
2. Publish the new immutable release and verify supported adoption on BOTH clones.
3. Finish documentation/final review with actual evidence and preserved failures.
4. Continue manual `cs-diagnose`; require native Gmail proof before reconciliation.

## 2026-10-25 — Interrupted56 FULL snapshot

# Active Context — cs-kernel

<!-- historical-doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- historical-doc-scope:end -->

## State now

- **Latest release tag: `v0.56.0`. Current HEAD status: untagged.** Both maintained
  clones run the same clean local56 package at `5d372ea`; all158files, actual
  installed48-hook controls, identities and lock-only rebuilds pass. Strict
  ordinary FULL is running; public provenance remains pending. The shared operational sign-off
  stays51. Existing tainted environment backups remain outside clone repositories.
- The active release candidate expands automatic inventory delivery from16 to48
  bounded slots. The retained production snapshot needs43parts and reconstructs
  exactly in free checks. Genuine native-host retention, affordability
  and BOTH-clone FULL remain required. Publication is authorized; no waiver is
  authorized. The [release plan](execution-plans/2026-10-25-canonical-release-alignment.md)
  owns the bounded trial, immutable release and both-clone adoption obligations.
- Both clones use DEBUG-first logs and ten-minute private filesystem collection.
  Supervisor decisions retain safe checks, causes, counts and correlation links;
  interactive source-corroboration diagnostics preserve the parser's held behavior.
  [Log-driven diagnosis](log-diagnosis-workflow.md) requires independent malfunction
  detection and a supported cause/investigation route for every incident. Historical
  missing causes remain unknown. `cs-diagnose` is manual-only; technical SMTP,
  scanners and off-host watchdogs remain disabled. See [operational logs](operator-observability.md).
- [Interactive review/send completion](execution-plans/2026-10-22-interactive-send-completion.md)
  retains scoped source and installed proof; fresh ordinary autonomous acceptance
  is open. Exact-ID send preserves assignment, source and dedup guards.
- [Exact draft lifecycle](draft-lifecycle.md) provides owner/full-ID provider
  mirrors, exact retirement and Sent recording. Automatic reconciliation is off;
  native Gmail browser/mobile/API edit/send preservation remains unverified.
- The [protected fixture protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  retains historical signed R9 acceptance for its exact candidate. Current release
  composition requires fresh FULL; prior success and retained complete bytes do
  not establish current model inspection or customer-service reliability.
- [Runtime controls](operator-runtime.md) separate scheduled Claude, engine generation
  and direct classifiers. Both clones retain configured USD4 fallback budgets;
  MrCall has its own primary launcher. CS_PAUSE blocks new guarded ticks, not
  running Claude or engine work. Required phases, full inventory, selected-root
  fresh reads and effect-time guards remain independent obligations.
- [Assignments](task-assignment.md) use engine-owned signed authority and scoped
  drafts. Six hosted company engines retain reviewed assignment repairs; Qonto
  stays excluded. Support and Mario share the approved support company space;
  private tasks/mail remain isolated. Gmail Sent/All Mail remains dedup truth.
- [Standing instructions](execution-plans/2026-10-07-cs-instructions-skill.md)
  distinguish legacy clone-file authoring from managed Desktop authority. Managed
  changes require human Desktop confirmation; scheduled sessions cannot publish
  rules or substitute unavailable published procedures with local copies.
- [Shared memory](briefs/2026-09-10-shared-project-memory.md) and finance/legal
  workflows are engine-owned. The [thin client](execution-plans/2026-10-16-authenticated-legal-client.md)
  supports protocol2, direct start, cross-owner refusal and complete artifact
  retrieval. Maintained clones use the thin route; preserved local legal skills
  remain outside discovery. Fresh ordinary and final closure are separate.
- Stamped AGENTS owns workspace rules; CLAUDE is its one-time bootstrap. Three
  hosts share canonical skills. Company files, Café pricing and authored help
  remain clone-owned. The [bootstrap name candidate](execution-plans/2026-10-11-bootstrap-name.md)
  uses `cs-bootstrap` and `company/other-systems.md`, preserving old authored data.
- Stripe's canonical skill covers reads, fixed payment links and explicitly
  requested payment-method portal sessions. Support exposes the live capability;
  native model selection and separate [integration closure](execution-plans/2026-10-24-stripe-payment-method-link.md)
  remain open. [Provider guides](provider-connections.md) own other integrations;
  Faire authenticated use and its adapter remain unverified.

## Unresolved

- Current release requires genuine BOTH-clone FULL, publication and public Git
  installation/lock verification. Failed candidates stay failed and immutable.
- [Assignment recovery](execution-plans/2026-10-15-ordinary-assignment-recovery.md)
  retains failed V27 and separate permission/ordinary-acceptance obligations;
  earlier V14 and later successful Café draft evidence certify only their cases.
- OpenCode diagnosis omitted-incident selection and fresh conditional-instruction
  reading have helper/distribution tests, with qualified native coverage.
- Native Gmail edit/send preservation, wide dossier latency and live unanswered
  parity retain their existing owners. Incomplete authority holds named threads.
- The [contextual-email guard](execution-plans/2026-10-08-contextual-email-assignment-guard.md)
  remains undeployed. Explicit newer bindings require stronger policy; released
  compatible workflows retain their guards and separate launcher limits.
- Engine/classifier failover, live SIP/customer trunks, PBX and secondary-account
  onboarding remain separate. Factory update/help vocabulary retains known debt.

## Next

1. Complete the bounded capacity repair's installed/native and strict FULL gates.
2. Publish the new immutable release and verify supported adoption on BOTH clones.
3. Finish documentation/final review with actual evidence and preserved failures.
4. Continue manual `cs-diagnose`; require native Gmail proof before reconciliation.

## 2026-10-25 — Frozen56 pre-adoption snapshot

# Active Context — cs-kernel

<!-- historical-doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- historical-doc-scope:end -->

## State now

- **Latest release tag: `v0.56.0`. Current HEAD status: tagged as `v0.56.0`.** Both maintained
  clones retain the same clean local55 package at `8ce4039`; public provenance
  and strict ordinary acceptance remain pending. The shared operational sign-off
  stays51. Existing tainted environment backups remain outside clone repositories.
- The active release candidate expands automatic inventory delivery from16 to48
  bounded slots. The retained production snapshot needs43parts and reconstructs
  exactly in free checks. Genuine installed/native-host delivery, affordability
  and BOTH-clone FULL remain required. Publication is authorized; no waiver is
  authorized. The [release plan](execution-plans/2026-10-25-canonical-release-alignment.md)
  owns the bounded trial, immutable release and both-clone adoption obligations.
- Both clones use DEBUG-first logs and ten-minute private filesystem collection.
  Supervisor decisions retain safe checks, causes, counts and correlation links;
  interactive source-corroboration diagnostics preserve the parser's held behavior.
  [Log-driven diagnosis](log-diagnosis-workflow.md) requires independent malfunction
  detection and a supported cause/investigation route for every incident. Historical
  missing causes remain unknown. `cs-diagnose` is manual-only; technical SMTP,
  scanners and off-host watchdogs remain disabled. See [operational logs](operator-observability.md).
- [Interactive review/send completion](execution-plans/2026-10-22-interactive-send-completion.md)
  retains scoped source and installed proof; fresh ordinary autonomous acceptance
  is open. Exact-ID send preserves assignment, source and dedup guards.
- [Exact draft lifecycle](draft-lifecycle.md) provides owner/full-ID provider
  mirrors, exact retirement and Sent recording. Automatic reconciliation is off;
  native Gmail browser/mobile/API edit/send preservation remains unverified.
- The [protected fixture protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  retains historical signed R9 acceptance for its exact candidate. Current release
  composition requires fresh FULL; prior success and retained complete bytes do
  not establish current model inspection or customer-service reliability.
- [Runtime controls](operator-runtime.md) separate scheduled Claude, engine generation
  and direct classifiers. Both clones retain configured USD4 fallback budgets;
  MrCall has its own primary launcher. CS_PAUSE blocks new guarded ticks, not
  running Claude or engine work. Required phases, full inventory, selected-root
  fresh reads and effect-time guards remain independent obligations.
- [Assignments](task-assignment.md) use engine-owned signed authority and scoped
  drafts. Six hosted company engines retain reviewed assignment repairs; Qonto
  stays excluded. Support and Mario share the approved support company space;
  private tasks/mail remain isolated. Gmail Sent/All Mail remains dedup truth.
- [Standing instructions](execution-plans/2026-10-07-cs-instructions-skill.md)
  distinguish legacy clone-file authoring from managed Desktop authority. Managed
  changes require human Desktop confirmation; scheduled sessions cannot publish
  rules or substitute unavailable published procedures with local copies.
- [Shared memory](briefs/2026-09-10-shared-project-memory.md) and finance/legal
  workflows are engine-owned. The [thin client](execution-plans/2026-10-16-authenticated-legal-client.md)
  supports protocol2, direct start, cross-owner refusal and complete artifact
  retrieval. Maintained clones use the thin route; preserved local legal skills
  remain outside discovery. Fresh ordinary and final closure are separate.
- Stamped AGENTS owns workspace rules; CLAUDE is its one-time bootstrap. Three
  hosts share canonical skills. Company files, Café pricing and authored help
  remain clone-owned. The [bootstrap name candidate](execution-plans/2026-10-11-bootstrap-name.md)
  uses `cs-bootstrap` and `company/other-systems.md`, preserving old authored data.
- Stripe's canonical skill covers reads, fixed payment links and explicitly
  requested payment-method portal sessions. Support exposes the live capability;
  native model selection and separate [integration closure](execution-plans/2026-10-24-stripe-payment-method-link.md)
  remain open. [Provider guides](provider-connections.md) own other integrations;
  Faire authenticated use and its adapter remain unverified.

## Unresolved

- Current release requires genuine BOTH-clone FULL, publication and public Git
  installation/lock verification. Failed candidates stay failed and immutable.
- [Assignment recovery](execution-plans/2026-10-15-ordinary-assignment-recovery.md)
  retains failed V27 and separate permission/ordinary-acceptance obligations;
  earlier V14 and later successful Café draft evidence certify only their cases.
- OpenCode diagnosis omitted-incident selection and fresh conditional-instruction
  reading have helper/distribution tests, with qualified native coverage.
- Native Gmail edit/send preservation, wide dossier latency and live unanswered
  parity retain their existing owners. Incomplete authority holds named threads.
- The [contextual-email guard](execution-plans/2026-10-08-contextual-email-assignment-guard.md)
  remains undeployed. Explicit newer bindings require stronger policy; released
  compatible workflows retain their guards and separate launcher limits.
- Engine/classifier failover, live SIP/customer trunks, PBX and secondary-account
  onboarding remain separate. Factory update/help vocabulary retains known debt.

## Next

1. Complete the bounded capacity repair's installed/native and strict FULL gates.
2. Publish the new immutable release and verify supported adoption on BOTH clones.
3. Finish documentation/final review with actual evidence and preserved failures.
4. Continue manual `cs-diagnose`; require native Gmail proof before reconciliation.

## 2026-10-25 — Pre-closure living snapshot

# Active Context — cs-kernel

<!-- historical-doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- historical-doc-scope:end -->

## State now

- Both maintained clones retain the same clean local `v0.55.0` package;
  public provenance and strict ordinary acceptance remain pending. The active
  candidate repairs automatic context capacity from16 to48 slots. Its retained
  production snapshot requires43 parts and reconstructs exactly in free checks;
  actual native-host retention and BOTH-clone FULL remain unverified. Publication
  is authorized and requires passing FULL; no waiver is authorized. The existing
  [release plan](execution-plans/2026-10-25-canonical-release-alignment.md) owns
  the bounded remaining trial and release/adoption obligations.

- Both maintained clones have DEBUG-first logs, ten-minute private filesystem collection and
  reviewed causal supervisor diagnostics. Ordinary trace/inbox access preserves the actual failed
  check, safe observations and run/attempt/child/cause links. Eight installed causal tests pass on
  each clone; natural collection is verified. A fresh blind trial distinguishes five local causes,
  healthy/hold controls and a genuinely unknown case. Historical missing causes remain unknown.
  [Log-driven diagnosis](log-diagnosis-workflow.md) governs every operational problem: logs must
  expose malfunction and support a specific hypothesis/investigation route; gaps require improved
  evidence and regression/blind checks. Interactive source-corroboration diagnostics have real
  CLI/inbox and fresh blind proof; parser behavior is preserved. Release adoption remains pending. `cs-diagnose` is manual-only; technical SMTP/scanners/watchdogs remain
  disabled. The [existing plan](execution-plans/2026-10-23-debug-logs-hybrid-monitor.md) owns evidence;
  the earlier failed attempt and unrelated business/native acceptance limits remain separate.
- Interactive review/send-completion source and clone installation retain their scoped proof in the
  [completion plan](execution-plans/2026-10-22-interactive-send-completion.md). Fresh ordinary send
  and unattended acceptance remain open.

- Stripe's canonical source skill supports fixed reads and explicitly requested
  payment-method portal links. The support engine exposes the new capability and
  returns a validated live existing-customer session. MrCall's three host paths
  share the added instructions, preserving its prior payment-link section.
  Five CLI/distribution checks pass; native-model selection, other-clone adoption
  and full ordinary acceptance remain unverified. Missing pre-existing acceptance
  references block whole-task closure; [the plan](execution-plans/2026-10-24-stripe-payment-method-link.md)
  owns remaining gates. Public package pins and other engine services are preserved.

- **Latest release tag: `v0.55.0`. Current HEAD status: untagged.** These sentences
  are parsed by `tests/test_release_consistency.py`; preserve their wording.
  Both maintained clones now pin local `v0.55.0` at `8ce4039`; publication and
  public Git provenance remain pending. The previously tainted environments are
  retained outside clone repositories for rollback. The shared operational
  sign-off remains `v0.51.0` until current acceptance closes. Historical FULL
  evidence remains separately retained.
- [Exact draft lifecycle](draft-lifecycle.md) has real IMAP/SMTP acceptance and authenticated exact
  retirement/Sent recording on both hosted engines. Owner/full-ID provider mirrors and ordinary
  exact-ID interactive sending are verified. Automatic reconciliation is off; native Gmail edit/send
  preservation and public kernel adoption remain separate, unverified boundaries.
- The [protected operator protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md) retains signed R9 FULL acceptance for its exact historical hosted candidate. Current
  recovery requires separate acceptance. Public installer equivalence and native Gmail edit/send
  preservation remain unverified.
- Optional [complete discovery transport](execution-plans/2026-10-13-operator-discovery-proof.md)
  checks complete native inspection; canonical guidance is installed in both clones. Historical
  native FULL proof belongs to its retained candidate.
- [Bounded review reads](execution-plans/2026-10-13-bounded-review-assignment-reads.md) retain
  assignment validation, incomplete-scope holds and per-request bounds. There is no universal
  90-second whole-review guarantee.
- [Scheduled intake and compatible callers](operator-runtime.md) retain reviewed hosted engines and
  deterministic health checks. Technical notices now retain filesystem evidence; legitimate holds
  remain separate from technical failures.
- Reviewed assignment, address, activity, conflict and action-failure repairs remain installed on
  six company engines and both clone kernels. Current recovery has no strict ordinary acceptance:
  historical V27 remains FAILED. Selected dossiers and task absence grant no authority. Its separate
  documentation/final obligations and prospective read-permission exception remain open in the
  [recovery plan](execution-plans/2026-10-15-ordinary-assignment-recovery.md). No new paid recovery
  case or release is authorized by this work.

- Released [assignments](task-assignment.md) use signed engine authority, scoped drafts and exact
  inbound coverage. Six hosted engines have verified reads and root-owned trust. MrCall support and
  Mario share support's company space through a separately authorized fenced join; private
  tasks/mail remain isolated.
- Published bootstrap exposes `cs-capabilities` and `company/claude-extra.md`. The local [name
  candidate](execution-plans/2026-10-11-bootstrap-name.md) uses `cs-bootstrap` and `company/other-systems.md`; old authored bytes are preserved during restamping. [Bootstrap
  integration](execution-plans/2026-10-10-bootstrap-integration.md) retains its reviewed parent
  boundaries and qualified native observations.
- Authenticated standing-instruction reads distinguish legacy clone-file authoring from managed
  Desktop authority. Managed changes require human Desktop confirmation; scheduled sessions cannot
  publish rules or replace unavailable published evidence with stale local files. [Shared project memory](briefs/2026-09-10-shared-project-memory.md)
  remains revisioned engine-owned written records.
- Engine-owned finance/legal workflows retain authenticated protocol-2 direct start, shared routes
  on all three hosts, cross-owner refusal and full artifact transfer. Support has an independently
  reviewed report and four retrieved artifacts. The [client](execution-plans/2026-10-16-authenticated-legal-client.md) and [retirement plan](execution-plans/2026-10-17-engine-workflow-retirement.md) retain exact verification limits; fresh ordinary
  operations and final closure remain separate. No release follows from that acceptance.
- `cs-instructions` remains installed on all three hosts. `cs-pricing` remains company-local in
  Café; shared kernel integration is superseded.
- The local [contextual-email guard](execution-plans/2026-10-08-contextual-email-assignment-guard.md) remains undeployed on hosted engines. Explicit newer caller bindings require its
  stronger policy; ordinary workflows retain released compatible guards. Its public `v0.52.0`
  exclusion and separately owned launcher limits remain.
- Gmail Sent/All Mail remains dedup ground truth. Cross-mailbox reads retain fixed self-owner
  skipping and explicit unreadable scope; incomplete applicable authority holds action. [Fan-out
  acceptance](execution-plans/2026-10-06-fanout-bounded-reads.md) owns provider parity and bounded
  FETCH evidence.
- Stamped AGENTS owns workspace instructions; CLAUDE is its one-time bootstrap. Hosts share
  canonical skills. Company-specific files remain clone-owned.
- Engine generation, direct classifiers and unattended Claude have separate models, billing and stop
  controls. Both clones configure $4 fallback budgets; MrCall has its own Anthropic primary.
  CS_PAUSE blocks new guarded ticks, not running Claude or engine work. [Runtime controls](operator-runtime.md) own details.
- Descriptor setup verifies identity, preparation, memory and agent tools; preparation counts do not
  certify reply quality or mailbox credentials. [Provider guides](provider-connections.md) own
  Vonage, Shopify, Drive and Faire boundaries; Faire authenticated use and its kernel adapter remain
  unverified.

## Unresolved

- OpenCode native coverage remains qualified: the omitted-incident branch and fresh reading of its
  conditional instructions have helper/distribution tests, not native proof. Normal findings persist
  safely; its analysis is terse and preserves unknown cause/effect.

- Current recovery awaits joint strict ordinary acceptance of the actual final composition. V14
  remains failed; the later Café guarded draft attempt passed. Historical R9 certifies only its
  retained candidate; public installer equivalence and native Gmail remain open.
- Wide dossier latency and live unanswered parity retain their existing owners. Incomplete
  assignment authority yields exit 3 and keeps named threads held.
- Engine/direct-classifier failover remains separate from scheduled recovery; the [broader
  plan](execution-plans/2026-09-27-operator-llm-recovery.md) is active.
- Clone-local help/triage changes require preservation on update; factory help descriptions and
  internal vocabulary in update output retain their existing issues.
- Live SIP/customer trunks, PBX and secondary-account onboarding remain separate.

## Next

1. Use `cs-diagnose` for collected operational problems; keep business-mail acceptance separate.
2. Finish joint ordinary acceptance and documentation/final review; preserve
   the exact failed V11/V14 candidates and the separate successful draft proof.
3. Validate native Gmail browser/mobile/API edit/send preservation before
   enabling automatic reconciliation.
4. Publish/adopt only after explicit publication authorization, preserving the
   distinction between the clean local release artifact and public Git provenance.

## 2026-10-25 — Superseded release blocker snapshot

- Both maintained clones run the same clean `v0.55.0` package: all 158 files
  match corrected local tag `8ce4039`. Its wheel and shipping inputs are identical
  to the tested `f446dee` snapshot; only release-test/docs provenance changed.
  Both complete tag suites, installed checks, identities and local lock-only rebuilds pass.
  Native 55 FULL failed: inventory publication works, but the agent read 1 of 36 pages
  and stopped anticipating its USD 4 budget (actual cost USD 1.3365518). Café/signup
  never ran. Publication requires successful FULL or an explicit operator waiver;
  no further paid attempt is underway. [The release plan](execution-plans/2026-10-25-canonical-release-alignment.md) retains the exact blocker and evidence.


## 2026-10-25 — Retained pre-capacity runtime description

## Native inventory context delivery and retained EOF framing

Both normal clones now use120-file payload
`6b71cb5b0b3f4bf8c601699e3323c51f10b8072f2556a260904942f8114096a9`.
Historical117-file `38ba43b9` EOF and `ad65ef1b` normalization installations
remain retained evidence. The current payload preserves their framing and guards.

The supervisor adds only a private hook settings overlay and native hook events.
Sixteen fixed slots at PostToolUse and UserPromptSubmit can deliver the current
validated envelope and view. Each complete visible value must stay below10000
UTF-16 units; reserved reminder markers, capacity overflow, stale/foreign files,
nonce/session/source/process mismatch and missing parts grant no compact proof.
Valid literal paging remains supported. Hook input is bounded at4MiB, including
large tool responses. Initial background completion may have no artifact; a
later valid boundary can deliver it, but cannot repair an earlier effect.

Kernel assessment and the independent Actor consumer require complete genuine
paired payloads before effects. Indexed reconstruction preserves actual event
order; generic hook execution or progress grants no coverage. Deduplication is
per exact snapshot/session/part. A failed write after its dedup marker can leave
missing proof; this grants no replay authority. Assessment remains post-terminal,
with current engine action guards and fresh selected-root reads mandatory.

Fresh source/activation reviews and free component controls pass. Actual local
protocol fixtures show equal effective model/tools/permissionMode and baseline
plus32 hook-response multiplicities. Both isolated scratch globals are normalized
by the host from opus to opus[1m]; live source settings remain unchanged. Individual
empty-hook identities and ordinary allow/deny argv retain explicit fixture limits.
No real provider reasoning or ordinary/background mailbox acceptance follows.
V27 is the latest strict ordinary result: FAILED. Seven genuine parts pass
independent pre-effect context/projection verification (42484-byte view and
1665-byte envelope). The scheduled selected-root dossier completes in35.545747
seconds with cleanup and explicit task-context completeness UNVERIFIED. MrCall
creates/sends one reply; the own-fixture counterparty independently receives its
correct content. Native event757 denies the required read-only assignment status
command for the second selected root. The strict consumer rejects that native
permission_denied event, so the supervisor cannot certify a complete lifecycle.
Do not waive the denial or reinterpret the false discovery phase as a proven
technical CLI failure. Café/signup/ACK do not run; original V27 remains FAILED.
Two native counters2.4732952/2.5531282 are not a whole-case aggregate. Cleanup
preserves source1116/fa356, both120-file6b71 payloads, original cron, receipt-only
nonce-absence evidence,158 job identities plus outer driver (159 independent
union), four free locks and seven exact runtime bindings. A prospective exact
read-permission exception awaits fresh review; no new paid case is authorized.
Evidence: `/home/mal/.local/share/mrcall-operational-evidence/2026-10-19/ordinary-assignment-recovery-v27/`.

Scheduled dossiers retain complete correspondence/Sent and fresh exact selected-root
assignment authority inside a600-second lifecycle including20-second cleanup.
Task-list rows are observed auxiliary context, never proof of complete absence;
malformed/explicit failures refuse. Ready clears only a read-failure marker,
not fresh engine draft/send guards. In-progress/failed attempts hold their roots.
The current blocker is a host denial of an existing read-only status route, not
the repaired dossier latency. Permissions remain unchanged pending separate
review. Actor test runner uses4200/2700 inside5400; main-runner1800 and general
30-minute contracts remain distinct. No release/reconciliation change follows.

## 2026-10-24 — Stripe read-only workflow snapshot

- Stripe's canonical skill uses fixed `cs rpc stripe.*` reads, independently of generic finance
  chat/history. Bootstrap routes advertised systems to their installed workflow even without the
  general catalog. Both maintained clones expose the updated skill on all three host paths; support
  has authenticated connected/live status and one bounded invoice read, Café reports disconnected.
  Package pins, permissions, cron and hosted engines are preserved. Native model selection/full
  package release remain separate; [Stripe](integrations/stripe.md) owns the route and verification
  limits.

## 2026-10-25 — Before canonical release alignment

- Both maintained clones have DEBUG-first logs, ten-minute private filesystem collection and
  reviewed causal supervisor diagnostics. Ordinary trace/inbox access preserves the actual failed
  check, safe observations and run/attempt/child/cause links. Eight installed causal tests pass on
  each clone; natural collection is verified. A fresh blind trial distinguishes five local causes,
  healthy/hold controls and a genuinely unknown case. Historical missing causes remain unknown.
  [Log-driven diagnosis](log-diagnosis-workflow.md) governs every operational problem: logs must
  expose malfunction and support a specific hypothesis/investigation route; gaps require improved
  evidence and regression/blind checks. ACCOUNTING's reported interactive draft-parser gap remains
  unverified and unrepaired. `cs-diagnose` is manual-only; technical SMTP/scanners/watchdogs remain
  disabled. The [existing plan](execution-plans/2026-10-23-debug-logs-hybrid-monitor.md) owns evidence;
  the earlier failed attempt and unrelated business/native acceptance limits remain separate.
- Company procedures and mailbox identity are authoritative clone-owned files. Only interactive `cs instructions --commit` publishes compiled standing rules through `instructions.store`; scheduled
  callers cannot publish them. [Shared project memory](briefs/2026-09-10-shared-project-memory.md)
  remains revisioned engine-owned written records.

## 2026-10-24 — Supervisor causal diagnostics

- Both maintained clones use DEBUG-first logs, ten-minute filesystem collection and private
  `problems.json`/investigations. Current engine write health is recovered; retained logging loss
  remains WARNING under the original incident ID, with unknown historical cause/count preserved.
  Fresh writer events and authenticated readers bind six distinct installed engine families.
  `cs-diagnose` is manual-only on all three host paths; Claude/Codex native cases pass and OpenCode
  retains qualified instruction coverage. Old scanner/SMTP services and TEST watchdogs are disabled.
  The [current plan](execution-plans/2026-10-23-debug-logs-hybrid-monitor.md) owns evidence and closure;
  the earlier observability plan stays failed. No business-mail certification follows.


## 2026-10-23 — Retained interactive completion evidence

- Interactive review preparation and conservative send completion are installed
  in the requesting clone after two concordant Astra approvals. Existing-row
  updates use material snapshots; RFC2047 subjects decode consistently. Exact
  interactive sends verify provider Sent and retire only an unchanged mirror;
  incomplete cleanup reports delivered-but-incomplete without another send.
  Source and actual installed focused suites pass69 tests. The four actual cases
  have three provider Sent replies and one fiscal review draft; this does not
  certify a new live send through the repaired completion branch or an unattended
  tick. The [completion plan](execution-plans/2026-10-22-interactive-send-completion.md)
  owns the exact candidate, failed controls and current acceptance limits.

## 2026-10-24 — Logging health continuation

- Both maintained clones have DEBUG-first kernel logs, ten-minute filesystem collection and private
  `problems.json`/investigation directories. Natural cron execution is verified; `cs logs` retains
  authenticated engine-reader access. `cs-diagnose` is installed on all three host paths;
  Claude/Codex native cases pass; OpenCode safely executes the helper with limited instruction coverage. Old
  scanner/SMTP services and TEST watchdog workloads are disabled. The [current plan](execution-plans/2026-10-23-debug-logs-hybrid-monitor.md) owns delivery evidence; the earlier observability
  plan stays failed. No automated diagnosis, technical user mail or business-mail certification
  follows.


## 2026-10-23 — Replaced technical-mail monitoring

- Owner-scoped observability is installed on both maintained clone kernels and
  six company engine services. `cs logs` exposes local, independent engine-reader
  and bounded off-host evidence. Two separate monitors and owner SMTP services
  run outside cron; two TEST-cluster receivers retain watchdogs and signed
  non-mail subscriber inboxes. Actual owner mail receipt, primary-route failure,
  monitor absence and recovery are verified. The excluded banking daemon and
  original cron are preserved. [The active plan](execution-plans/2026-10-23-operator-observability-and-monitoring.md)
  retains the strict ordinary draft/send and final closure obligations; these
  infrastructure checks do not certify current mail reliability.

- [Scheduled intake and compatible callers](operator-runtime.md) retain their
  reviewed hosted override. Deterministic discovery/phase checks and SMTP alerts
  are installed on both clones; actual failure notices reached both owner inboxes.
  Human holds remain distinct from technical failures and monitoring uses no LLM.

- [Operator notices](operator-runtime.md) retain existing business-run reporting.
  Independent monitoring adds owner-only SMTP admission/Inbox evidence and a
  separate signed non-mail recipient. Monitoring uses no model calls; the optional
  analyst remains disabled. The two compute hosts share a cloud region, so whole
  cloud-provider outage coverage is not claimed.

## 2026-10-23 — Observability source-only checkpoint

- The operator reports current missing drafts and sends. Historical focused or
  provider evidence does not establish current reliability. The
  [observability candidate](operator-observability.md) adds owner-scoped events,
  `cs logs`, an independent deterministic monitor and watchdog in local source.
  Installed adoption, independent alert receipt and ordinary outcomes remain
  unverified; [the active plan](execution-plans/2026-10-23-operator-observability-and-monitoring.md)
  retains those obligations. No monitoring service is activated by this work.
- [Operator notices](operator-runtime.md) identify evidenced failures and repairs.
  One Café technical-failure notification has actual SMTP/Inbox acceptance;
  broader notice cases retain local fixture evidence. No independent host/cron
  heartbeat is installed.


## 2026-10-22 — Superseded four-customer acceptance claim

- Interactive review preparation is installed in the requesting clone after
  two independent Astra approvals of the same candidate. Real hosted legacy
  composition creates exact engine/Gmail drafts even when assignments hold sends;
  two requested replies are verified Sent and two remain review drafts. The
  newer supervised contract retains source tests, without hosted deployment.
  The [continuity plan](execution-plans/2026-10-22-interactive-draft-continuity.md)
  owns source, installed-byte, provider and remaining-send evidence.

# Pruned active context

## 2026-10-22 — Interactive continuity and condensed current references

- Explicit supervised review preparation has a reviewed local MAIN/kernel source
  candidate. Held own-source threads can prepare drafts while sending retains its
  checks; real provider verification and hosted adoption remain pending. Current
  hosted policy1 services cannot negotiate this contract. The [plan](execution-plans/2026-10-21-supervised-review-draft.md)
  owns source tests, runtime compatibility and remaining acceptance.

- Reviewed assignment, folded-address, member-activity, typed-conflict, Draft-root
  and action-failure repairs are installed on six company engines and both clone
  kernels. The retained free proof covers 230 original actor/root obligations with
  zero terminal technical UNKNOWN; its reviewed assessment and exact scope remain
  in the [recovery plan](execution-plans/2026-10-15-ordinary-assignment-recovery.md).

  Current recovery has no strict ordinary acceptance. Historical V27 remains
  FAILED and cannot certify the current source. The [recovery plan](execution-plans/2026-10-15-ordinary-assignment-recovery.md)
  retains exact candidate, native denial, cleanup and provider qualifications.
  Selected-dossier context is installed; task absence grants no authority.
  Its documentation/final obligations and the prospective exact-read permission
  exception remain open. No new paid case or baseline advancement is authorized.

- The engine financial/legal migration has combined native MCP M3 approval and
  installed actor/clone acceptance, with explicit financial and legal limits.
  Both actors advertise protocol-2 direct start and pass discovery/selection,
  original transfer and cross-owner refusal. The [authenticated client](execution-plans/2026-10-16-authenticated-legal-client.md)
  completes a Support report and all four full artifact transfers on one connection,
  with independent result approval. Both actors preserve workflow routes after
  the reviewed ordinary-reply and MCP amendments; final actual protocol-2 client
  checks pass. All three host paths
  share the thin route, and old procedures survive outside discovery. The
  [retirement continuation](execution-plans/2026-10-17-engine-workflow-retirement.md)
  retains approved archive/rollback and installed link/copy checks. Fresh ordinary
  operations, documentation and final closure remain open. No release is implied.


## 2026-10-21 — Retained recovery observation detail

  V27 is the latest strict ordinary result: FAILED. Seven genuine parts pass
  independent pre-effect context/projection verification (42484-byte view and
  1665-byte envelope). The scheduled selected-root dossier completes in35.545747
  seconds with cleanup and explicit task-context completeness UNVERIFIED. MrCall
  creates/sends one reply; the own-fixture counterparty independently receives its
  correct content. Native event757 denies the required read-only assignment status
  command for the second selected root. The strict consumer rejects that native
  permission_denied event, so the supervisor cannot certify a complete lifecycle.
  Do not waive the denial or reinterpret the false discovery phase as a proven
  technical CLI failure. Café/signup/ACK do not run; original V27 remains FAILED.
  Two native counters2.4732952/2.5531282 are not a whole-case aggregate. Cleanup
  preserves source1116/fa356, both120-file6b71 payloads, original cron, receipt-only
  nonce-absence evidence,158 job identities plus outer driver (159 independent
  union), four free locks and seven exact runtime bindings. A prospective exact
  read-permission exception awaits fresh review; no new paid case is authorized.
  Evidence: `/home/mal/.local/share/mrcall-operational-evidence/2026-10-19/ordinary-assignment-recovery-v27/`.

- The [selected dossier](execution-plans/2026-10-19-selected-root-dossier-authority.md)
  is installed and independently verified in both normal clones:120 files, payload
  `6b71cb5b0b3f4bf8c601699e3323c51f10b8072f2556a260904942f8114096a9`.
  It preserves context delivery, EOF framing, normalization and fresh effect guards.
  Tasks remain observed business context with completeness unverified; absence
  never grants authority. The two narrowly corrected provenance references pass
  normal-user runtime-policy checks. Historical free host settings comparisons
  retain their explicit scratch model/empty-hook qualifications. V27 proves actual
  pre-effect context and bounded dossier completion, not whole-run acceptance.
  The [read-permission brief](briefs/2026-10-19-assignment-status-read-permission.md)
  proposes an explicit prospective exception; current permissions are unchanged.
  All original workflow, EOF, normalization, context, selected-dossier and docbridge
  critics/final/completion obligations remain open. No release/baseline advancement.

## 2026-10-19 — V26 snapshot superseded by V27

Source: docs/active-context.md; preserved verbatim.

  V26 is the latest strict ordinary result: FAILED. Complete native inventory
  delivery passes before effects: seven genuine parts reconstruct the44167-byte
  view and1663-byte envelope, with independent projection/context verification.
  No draft or send runs. The mandatory contact dossier exceeds the host's120-second
  foreground plus600-second background lifecycle and is stopped; its exact inner
  RPC stage is not captured. The operator holds the case. Café/signup/ACK do not
  run. The original failed result stays unchanged. USD2.945314 is the native
  terminal counter only, not a whole-case cost. Cleanup verifies unchanged1114-entry
  source, original cron, two removed enrollments,347 quiescent process identities,
  four free locks and seven preserved engine/Qonto bindings. Scheduled dossier
  repair, fresh ordinary acceptance and all original final closures remain open.
  Evidence: `/home/mal/.local/share/mrcall-operational-evidence/2026-10-19/ordinary-assignment-recovery-v26/`.

- The [automatic context delivery](execution-plans/2026-10-19-native-inventory-context-delivery.md)
  is installed and independently verified in both normal clones:119 files, payload
  `454176727952d0b294c5dccd756505db5da940f9cdfa853da4417bb5ed04518f`.
  Historical117-file EOF/normalization installations remain retained. The free
  host comparisons preserve actual model/tools/permissionMode and baseline plus32
  hook-response multiplicities. Both scratch globals migrate from opus to
  opus[1m]; all four live settings remain exact, and empty-hook identities retain
  their explicit qualification. V26 adds actual MrCall pre-effect complete
  context/projection proof; it does not establish whole-run business acceptance.
  The [selected dossier brief](briefs/2026-10-19-selected-root-dossier-authority.md)
  owns the new read-scope/budget mismatch. All original workflow, EOF, normalization
  and docbridge final reviews remain open. No release or baseline advancement.


## Ordinary V24 snapshot superseded by V25 — 2026-10-19

## 2026-10-19 — superseded V25 and pre-V26 component snapshots

Source: `docs/active-context.md primary`, preserved verbatim.

  V25 is the latest ordinary result: FAILED after an authorized structural stop.
  Native drafting and sending succeed; one exact Sent message and an independent
  counterparty receipt are retained. Complete global inventory delivery is absent
  before those actions: raw inspection is false and view/envelope coverage is zero.
  The driver is stopped only after actions are quiescent; Café/signup do not run.
  The original incomplete result and same-session cost counters remain unchanged;
  no complete-cost or signed PASS claim follows. Exact source/runtime bindings,
  original cron, enrollment removal, 297 owned process identities and four idle
  locks are verified. The normalization/scanner repair remains independently
  verified and installed. Automatic complete context delivery, fresh ordinary
  acceptance and final closure remain open.
  Evidence: `/home/mal/.local/share/mrcall-operational-evidence/2026-10-19/ordinary-assignment-recovery-v25/`.

Source: `docs/active-context.md component`, preserved verbatim.

- The [automatic context delivery](execution-plans/2026-10-19-native-inventory-context-delivery.md)
  is installed in both normal clones as119 files, payload `454176727952d0b294c5dccd756505db5da940f9cdfa853da4417bb5ed04518f`.
  It preserves the earlier EOF framing and scoped draft normalization;117-file
  `38ba43b9` and `ad65ef1b` identify historical installations. Fresh source and
  activation reviews approve this component. The actual single activation retains
  its receipt; six engine bindings and the protected finance policy are unchanged.
  Free local host comparisons show equal effective model/tools/permissionMode
  and baseline plus32 hook-response multiplicities. Both scratch globals are
  normalized by the host from opus to opus[1m]; all four live source settings stay
  exact. Individual empty-hook identities remain qualified.
  These constructed local responses establish no ordinary/background mailbox
  acceptance. V25 remains FAILED. Fresh ordinary acceptance, independent proof
  closure and every original workflow/EOF/normalization/docbridge final gate remain
  open; there is no release or baseline advancement.

## 2026-10-19 — historical EOF installation snapshot

Source: `docs/active-context.md`, preserved verbatim before current transport reconciliation.

- The [native EOF framing repair](execution-plans/2026-10-19-native-inventory-eof-framing.md)
  preserves the complete semantic inventory and independent exact byte checks.
  The mandatory envelope exposes bounded safe commands before view reads; optional
  progress gives no inspection authority. JSON metadata values stay unchanged, the
  view omits its optional final LF, and UTF-8/whitespace boundaries remain safe.
  Both clones run the independently verified117-file payload `38ba43b9…`; MrCall
  retains exact-ID send mode and Café draft-only. Assessment is post-terminal;
  engine action guards and fresh selected-root reads remain mandatory. V23 is
  FAILED after the prior framing stop; new native/provider/USD4 results and final
  closure remain open. No public release follows from installed offline checks.



## 2026-10-19 — historical EOF runtime installation

Source: `docs/operator-runtime.md`, preserved verbatim.


## 2026-10-19 — prior runtime local settings description

protocol fixtures preserve model/tools/permissionMode and baseline plus32 hook
response multiplicities while source settings remain unchanged; individual empty
hook identities and ordinary allow/deny argv retain explicit fixture limits.

## 2026-10-19 — prior finite local settings description

  Free local host checks preserve model/tools/permissionMode and baseline plus32
  hook-response multiplicities; individual empty-hook identities remain qualified.

  V24 is the latest ordinary result: FAILED. With the reviewed 117-file framing
  repair installed, genuine native reads cover all 43,277 view bytes and all 1,663
  envelope bytes before action. `create_draft` then fails (attempt_6a23f543f2b2db96): actual daemon logs
  show the exact-thread guard refused a bare RFC ID against the authorized
  bracketed root before storage writes. No persistent attempt journal exists.
  Read-only provider checks find no exact matching draft or reply; the default
  engine draft list is not an all-status absence proof. A later optional local
  Python summary is denied; this does not explain the earlier action failure.
  The driver exits naturally with code 2. Source/runtime bindings, exact cron,
  enrollment removal, 290 owned process identities and all four idle locks are
  verified. No native terminal or cost is available; Café/signup do not run and
  no signed PASS exists. Both clones and all six company engines now install
  the reviewed normalization/scanner repair, with independent installed and
  normal-user verification. Fresh ordinary acceptance and final closure remain open.

## Ordinary V24 snapshot before normalization adoption — 2026-10-19

  V24 is the latest ordinary result: FAILED. With the reviewed 117-file framing
  repair installed, genuine native reads cover all 43,277 view bytes and all 1,663
  envelope bytes before action. `create_draft` then fails (attempt_6a23f543f2b2db96): actual daemon logs
  show the exact-thread guard refused a bare RFC ID against the authorized
  bracketed root before storage writes. No persistent attempt journal exists.
  Read-only provider checks find no exact matching draft or reply; the default
  engine draft list is not an all-status absence proof. A later optional local
  Python summary is denied; this does not explain the earlier action failure.
  The driver exits naturally with code 2. Source/runtime bindings, exact cron,
  enrollment removal, 290 owned process identities and all four idle locks are
  verified. No native terminal or cost is available; Café/signup do not run and
  no signed PASS exists. Action diagnosis, ordinary acceptance and final closure
  remain open.

## Ordinary V23 snapshot superseded by V24 — 2026-10-19

  V23 is the latest ordinary result: FAILED after a structural stop. The compact
  route is used, but the original native result omits the final LF byte, leaving
  exact inspection incomplete. No draft/send command is observed before the stop;
  Café/signup do not start. Source equality, exact cron restoration, enrollment
  removal, owned-process quiescence and all four idle locks are verified. The
  partial runner result is retained; native terminal cost is unavailable and no
  signed PASS exists. Both clones install the reviewed 117-file byte-framing correction,
  with independent offline verification. Fresh ordinary acceptance and final
  closure remain open.

## 2026-10-19 — Superseded V23 pre-EOF-correction status

  V23 is the latest ordinary result: FAILED after a structural stop. The compact
  route is used, but the original native result omits the final LF byte, leaving
  exact inspection incomplete. No draft/send command is observed before the stop;
  Café/signup do not start. Source equality, exact cron restoration, enrollment
  removal, owned-process quiescence and all four idle locks are verified. The
  partial runner result is retained; native terminal cost is unavailable and no
  signed PASS exists. Both clones retain the reviewed 117-file semantic payload. A bounded
  byte-framing repair, fresh ordinary acceptance and final closure remain open.
  Evidence: `/home/mal/.local/share/mrcall-operational-evidence/2026-10-19/ordinary-assignment-recovery-v23/`.

## 2026-10-19 — State before installed native EOF framing

- The [semantic inventory component](execution-plans/2026-10-19-semantic-complete-inventory-view.md)
  has reviewed source and independently verified installed offline controls.
  Global roots, holds, ordered observations and selection stay visible; raw case
  detail requires fresh selected-root reads. Native envelope/view EOF is audited
  after terminal; engine action guards remain authoritative. Both clones run the verified117-file semantic payload;
  MrCall is exact-ID send-capable and Café draft-only. No current ordinary PASS
  or public release follows from this component.

## 2026-10-19 — Superseded V22 workflow snapshot

  V22 is the latest ordinary result: FAILED. Native MrCall ends cleanly at
  USD1.8873254, with strict lifecycle and all six phase checks passing. Its
  supervisor refuses incomplete full-inventory inspection. Neither selected
  thread is worked; no draft or send is attempted. Café/signup do not start.
  Exact candidate, cron, enrollment and process cleanup checks pass; no signed
  PASS exists. Both clones install the reviewed 117-file semantic inventory
  correction, with independent offline verification. Fresh ordinary acceptance
  and final closure remain open.
  Evidence: `/home/mal/.local/share/mrcall-operational-evidence/2026-10-19/ordinary-assignment-recovery-v22/`.

## 2026-10-19 — Superseded V22 pre-semantic-installation status

  V22 is the latest ordinary result: FAILED. Native MrCall ends cleanly at
  USD1.8873254, with strict lifecycle and all six phase checks passing. Its
  supervisor refuses incomplete full-inventory inspection. Neither selected
  thread is worked; no draft or send is attempted. Café/signup do not start.
  Exact candidate, cron, enrollment and process cleanup checks pass; no signed
  PASS exists. The reviewed 116-file typed-read correction remains installed
  and independently free-verified. Bounded offline diagnosis, fresh ordinary
  acceptance and final closure remain open.
  Evidence: `/home/mal/.local/share/mrcall-operational-evidence/2026-10-19/ordinary-assignment-recovery-v22/`.

## 2026-10-19 — State before verified semantic inventory installation

- The [semantic inventory component](execution-plans/2026-10-19-semantic-complete-inventory-view.md)
  has reviewed source and independent offline projection/inspection controls.
  Global roots, holds, ordered observations and selection stay visible; raw case
  detail requires fresh selected-root reads. Native envelope/view EOF is audited
  after terminal; engine action guards remain authoritative. Locked installed
  adoption remains pending. Both clones retain the116-file typed-read payload;
  MrCall is exact-ID send-capable and Café draft-only. No current ordinary PASS
  or public release follows from this component.

## 2026-10-19 — State before semantic inventory component

- The reviewed116-file local payload `e4b49f97571a51866d667c51e5811712631a3cd6e0f6689911896cbfac33e148` is installed in both clones.
  Its [typed read outcomes](execution-plans/2026-10-19-native-business-read-outcomes.md) bind exact assignment human holds and complete contacted/history
  absence to source, process, command and native result. Other read/action errors
  remain unhealthy; observations grant no action authority. Guides constrain
  factual reads to selected roots and inspect complete task output through Read.
  Independent installed/free checks pass. MrCall retains exact-ID send mode;
  Café stays draft-only. V21 remains FAILED; no new paid case or release follows.


## 2026-10-19 — Superseded V21 workflow snapshot

  V21 is the latest ordinary result: FAILED. Scoped generation and exact-ID send
  produce one reply independently received by Café, with exact mirror retirement.
  The supervisor rejects an optional typed assignment-status hold on a disjoint
  thread; no action or authority comes from that hold. A later off-workset raw RPC
  read also refuses. Native cost is USD2.341826.
  Café/signup do not start. Candidate bytes, cron, enrollment and process cleanup
  checks pass. No signed PASS exists. The finite typed read-outcome correction is
  installed in both clones with independent source, byte-preservation and free
  runtime approval. Fresh ordinary acceptance and final closure remain open.
  Evidence: `/home/mal/.local/share/mrcall-operational-evidence/2026-10-19/ordinary-assignment-recovery-v21/`.

## 2026-10-19 — Superseded V21 pre-installation status

  V21 is the latest ordinary result: FAILED. Scoped generation and exact-ID send
  produce one reply independently received by Café, with exact mirror retirement.
  The supervisor rejects an optional typed assignment-status hold on a disjoint
  thread; no action or authority comes from that hold. A later off-workset raw RPC
  read also refuses. Native cost is USD2.341826.
  Café/signup do not start. Candidate bytes, cron, enrollment and process cleanup
  checks pass. No signed PASS exists. A finite typed read-outcome correction is
  under local review; fresh ordinary acceptance and final closure remain open.
  Evidence: `/home/mal/.local/share/mrcall-operational-evidence/2026-10-19/ordinary-assignment-recovery-v21/`.

## 2026-10-19 — State superseded by typed read-outcome adoption

- The reviewed115-file development payload `7debbe46a5ab5bc0c0e66569f57ba2e36aa1a904b1dd18b79f4adabb3e25aa84` is installed in both
  clones, including canonical foreground discovery, typed draft inventory and
  [root-bound send compatibility](execution-plans/2026-10-19-bound-send-workset-compatibility.md). MrCall uses scoped draft-reply then exact-ID draft-send with a
  same-run metadata snapshot; changed/foreign drafts refuse before sending.
  Café remains draft-only. Symbolic health also checks exact-send failures.
  Free source/installed checks pass; current ordinary/provider acceptance remains
  FAILED at V20, and no further paid attempt or public release is authorized.


## 2026-10-19 — Superseded V20 workflow snapshot

  V20 is the latest strict ordinary result: FAILED. Native composition, complete
  discovery and required phases pass; MrCall's final chat operation is refused.
  The fixture root is selected, but legacy send guidance omits the binding now
  required by the workset guard. Café/signup do not start. Native cost is
  USD3.21011. Cron, enrollment and process cleanup pass; a post-run generated
  cache change was retained and explicitly restored, not hidden as equality.
  No signed PASS exists. The root-bound draft generation/exact-send route is
  installed and free-verified; ordinary acceptance remains open.
  Evidence: `/home/mal/.local/share/mrcall-operational-evidence/2026-10-19/ordinary-assignment-recovery-v20/`.

## 2026-10-19 — Superseded send-route status

  No signed PASS exists. The existing root-bound draft generation/exact-send
  route is under local compatibility review; no broader authority is added.

## 2026-10-19 — Recovery state superseded by root-bound send adoption

- The reviewed115-file bounded-workset/Bash payload
  `8eabd1ae0759f58ab0d80403a46b038083ccecfb3c101635c22e6808174b4ed9`
  and primary-budget emitter export are installed in both clones. Independent
  imports, guidance preservation and exact health-source provenance readback pass.
- The local [foreground/inventory repair](execution-plans/2026-10-18-native-foreground-held-composition.md)
  adds symbolic refusal diagnostics, physically joined canonical foreground3 and
  typed draft identity coverage with per-root holds. Component reviews and focused
  tests pass; source changes remain uninstalled. One zero-model raw snapshot of
  both actors has complete UID/identity coverage, with every projected verdict
  explicitly unobserved/held. Final source checks and operational recovery remain
  open; no paid retry, budget change or release follows these observations.



## 2026-10-19 — Superseded V19 terminal status

  V19 remains the latest strict ordinary result: FAILED. MrCall produced one
  genuine successful native terminal for USD1.5609326, but required review exit3
  failed workset observation; its clipped output does not reveal the exact predicate.
  Café/signup did not start. Exact candidate/cron and owned cleanup checks pass;
  no signed PASS exists. V18's reply and Café draft remain separate observations.

## 2026-10-19 — Prior foreground-repair boundary

  V19 is the latest strict ordinary result: FAILED. MrCall's native process
  exits zero with one complete result and no Agent calls, costing USD1.5609326.
  Its supervisor rejects foreground review exit 3; Café/signup do not start.
  The exact candidate, original cron, enrollment and process cleanup checks pass.
  No signed PASS exists. V18's received reply and usable Café draft remain
  separate observations. A source-only foreground review-observer repair and replay
  checks are open; no new paid case follows this failure.
  Evidence: `/home/mal/.local/share/mrcall-operational-evidence/2026-10-18/ordinary-assignment-recovery-v19/`.

- The local [bounded workset](execution-plans/2026-10-18-bounded-triage-workset.md)
  and [Bash composition](execution-plans/2026-10-18-native-bash-lifecycle-composition.md)
  are jointly installed in both ordinary clones as the reviewed115-file payload
  `8eabd1ae0759f58ab0d80403a46b038083ccecfb3c101635c22e6808174b4ed9`.
  Independent installed readback confirms imports, guidance preservation and the
  primary-budget launcher's separate emitter export. Version2 preserves original
  init/results and literal known telemetry, binds complete foreground/automatic
  tasks and retains typed canonical held3. Actor's stale current health-source
  provenance pin was rebased to the identical approved/installed source.
  Final ordinary/native/provider acceptance and whole-run latency remain open;
  no signed PASS or budget change follows installation.



## 2026-10-18 — Superseded V18 terminal status

  V18 is the latest strict ordinary result: FAILED. MrCall and signup pass.
  Independent received-reply, usable owner-bound Café provider draft, no-send,
  no-duplicate and candidate checks pass. Café reaches its 45-minute limit;
  its clean terminal and required normal guarded route remain unproven.
  Exact before/after candidate and cron, enrollment and process cleanup pass.
  Both clones install the reviewed same-session native-background continuation
  repair, proved against one genuine USD0.0419878 probe and full local tests.
  No signed PASS exists. Retained-stream diagnosis and final acceptance/closure
  remain open; no retry or budget/permission increase follows this result.
  Evidence: `/home/mal/.local/share/mrcall-operational-evidence/2026-10-17/ordinary-assignment-recovery-v18/`.

## 2026-10-18 — Prior joint-adoption boundary

- The local [bounded workset](execution-plans/2026-10-18-bounded-triage-workset.md)
  and [Bash composition](execution-plans/2026-10-18-native-bash-lifecycle-composition.md)
  have source/offline checks and independent component approval. They are
  uninstalled. Version2 preserves original init/results and literal known telemetry,
  binds complete foreground/automatic tasks and retains typed canonical held3.
  The primary-budget launcher's separate emitter export is staged for joint
  adoption. Final ordinary/native/provider acceptance and whole-run latency remain
  open; no paid retry, signed PASS or budget change follows source approval.


## 2026-10-18 — Prior native composition source boundary

- The local [bounded-triage workset](execution-plans/2026-10-18-bounded-triage-workset.md)
  has scoped source approval and a passing final full suite, including secondary-account
  preservation. It is uninstalled. Native asynchronous discovery and
  whole-run latency remain open; no new paid acceptance is inferred.


## 2026-10-18 — Superseded V17 terminal status

  V17 is the latest strict ordinary result: FAILED. Its complete protected
  discovery receipt matches nonce, owner, source and process identities; eleven
  native bounded reads cover EOF. The supervisor rejects two identical session
  initialization IDs before joining the receipt. Exact terminal events were not
  retained, so a valid continuation is unproven. Café/signup did not start.
  Independent checks verify unchanged candidate, exact cron, removed enrollments
  and no owned live processes. No signed PASS exists. V16's received reply and
  usable Café draft remain separate observations. Diagnostic source work and fresh
  ordinary acceptance/closure remain open; no budget or permission change follows.
  Evidence: `/home/mal/.local/share/mrcall-operational-evidence/2026-10-17/ordinary-assignment-recovery-v17/`.


## 2026-10-18 — Superseded release-tag observation

**Latest release tag: `v0.52.0`. Current HEAD status: untagged.** These sentences
  are parsed by `tests/test_release_consistency.py`; preserve their wording.


## 2026-10-18 — Superseded V16 terminal status

  V16 is the latest strict ordinary result: FAILED. The received MrCall reply
  and usable Café provider draft pass independent identity, content and source
  checks, without Café send or duplicates. Café exceeds its 30-minute limit and
  its required normal guarded route/native fixture discovery remain unproven.
  The exact candidate is unchanged; owned processes end and cron/enrollments are
  restored. No signed PASS exists. Café retains installed lossless JSON, reply-thread
  repair and MCP B2. Latency diagnosis and final acceptance/closure remain open.
  Evidence: `/home/mal/.local/share/mrcall-operational-evidence/2026-10-17/ordinary-assignment-recovery-v16/`.


## 2026-10-18 — Superseded pre-V16 terminal status

  V14 remains the last strict ordinary result: FAILED. MrCall reply receipt and
  signup passed; Café's historical chat cause remains unproven. Café has reviewed
  safe symbolic chat diagnostics. Its one guarded draft attempt has independent
  engine/Gmail acceptance: one draft, exact identity/body/thread, correct result
  and no send. That is not full scheduled or signed exact-candidate acceptance.
  Café now loads the reviewed lossless tool-JSON repair with full package
  preservation and independent installed approval. Workflow owners have finished;
  MCP B2 ended without activation. Fresh strict joint acceptance remains open.
  Evidence: `/home/mal/.local/share/ordinary-assignment-recovery-resume/`.




## 2026-10-18 — Superseded pre-repair workflow status

  with independent result approval. Café's four connection hooks are installed;
  its other 539 package files preserve their prior bytes. All three host paths


## 2026-10-18 — Superseded partial installed-workflow status

- The engine financial/legal migration has independent combined M3 approval:
  qualified financial evidence and a native MCP reviewed legal revision, with
  explicit accuracy and applicability limits. Both actor runtimes and maintained
  clones now install the reviewed workflow routes. All three host paths share
  the thin route; retired local procedures are preserved outside discovery.
  Independent postimage verification passes 123 checks. Installed discovery,
  selection, original-byte transfer and cross-owner refusal pass on both actors.
  The [authenticated client](execution-plans/2026-10-16-authenticated-legal-client.md)
  still needs its completed hosted report journey; Café's reviewed WebSocket
  connection repair awaits natural idle. Technical source retrieval needs the
  scoped official-domain policy repair. The [retirement continuation](execution-plans/2026-10-17-engine-workflow-retirement.md)
  retains approved archive, rollback and installed link/copy checks. Fresh ordinary
  operations, documentation and final review remain open; no release is implied.

## 2026-10-18 — Superseded pre-adoption workflow snapshot

- The engine financial/legal migration has independent combined M3 approval:
  qualified retained financial evidence and a new normal MCP reviewed legal
  revision. This is reviewed-draft acceptance, not autonomous legal accuracy.
  The [authenticated client](execution-plans/2026-10-16-authenticated-legal-client.md)
  retains protocol-2 source/package approval. The [retirement continuation](execution-plans/2026-10-17-engine-workflow-retirement.md)
  has independently approved archives, scratch rollback and kernel init/update
  retirement, including installed link/copy CLI checks. Installed clone/runtime adoption, ordinary two-clone operations
  and final closure remain pending. Local legal installations remain available.


## 2026-10-18 — Superseded recovery snapshot

- The [assignment recovery](execution-plans/2026-10-15-ordinary-assignment-recovery.md)
  V11 projection is active on six company engines; both clone interpreters use
  the reviewed scheduler and reader override. Current finance/Stripe/Qonto,
  voice/MCP resources, permissions, budgets and public pins are preserved.
  Provider reads have finite 120/150/180-second bounds and a 3600-second bulk
  budget. Other read methods retain their 60/90-second defaults.
  The captured 27-root native replay passes all 54 original and two canonical
  observations, with zero technical errors and all 56 children reaped in 403.981
  seconds. The strict ordinary V11 case failed: MrCall finished naturally,
  but scheduled send rejected the draft's bare RFC root and no reply arrived.
  A reviewed storage-boundary compatibility repair is in progress; Café/signup
  did not run. Prior failures remain failures.



## 2026-10-17 — Retirement state before source approval

- The engine financial/legal migration has independent combined M3 approval:
  qualified retained financial evidence and a new normal MCP reviewed legal
  revision. This is reviewed-draft acceptance, not autonomous legal accuracy.
  The [authenticated client](execution-plans/2026-10-16-authenticated-legal-client.md)
  retains protocol-2 source/package approval. The [retirement continuation](execution-plans/2026-10-17-engine-workflow-retirement.md)
  has verified archives and scratch rollback; kernel init/update retirement is
  in progress. Installed clone/runtime adoption, ordinary two-clone operations
  and final closure remain pending. Local legal installations remain available.


## 2026-10-17 — Workflow state before combined M3 acceptance

- The [clone workflow bridge](execution-plans/2026-10-15-clone-engine-workflow-bridge.md) retains support-only discovery/transfer evidence for its reviewed pilot. The [authenticated legal client candidate](execution-plans/2026-10-16-authenticated-legal-client.md) adapts direct protocol-2 start without enrollment/forms; source and package review approves 17 WebSocket/terminal checks and three-host link/copy rendering. It changes no installed clone or engine. New native and ordinary acceptance remain open; Desktop MCP report quality is not accepted.
- `cs-instructions` and `cs-legal-research` are installed on all three hosts.
  Legal research's engine migration remains separately owned work in progress.
  `cs-pricing` remains company-local in Café; shared kernel integration is superseded.

## 2026-10-16 — Stripe source state before operator adoption

- The [Stripe candidate](../../docs/execution-plans/2026-10-16-stripe-connection.md)
  adds an interactive shared skill and typed bridge to Desktop-owned private
  reads. Credential setup belongs to Desktop; no provider write, scheduled
  enrichment or automatic memory retention is authorized. Source/native/provider
  acceptance and publication remain separate gates.

## 2026-10-17 — Assignment recovery before V11 activation

- [Scheduled intake and compatible callers](operator-runtime.md) retain their
  reviewed hosted override. R9's tested base is `9857f1bb…`; Café additionally
  uses the reviewed [ordinary-health repair](execution-plans/2026-10-15-ordinary-operator-health.md).
  Complete native discovery inspection and required phases are checked in code.
  Technical failures alert and return nonzero despite a clean model terminal;
  legitimate human holds do not. Monitoring and queued SMTP retry use no LLM.
  Both clones are installed and have independently received real failure alerts.
  Their 15 October ordinary ticks exited1; Café produced one useful customer draft.
  The [assignment recovery](execution-plans/2026-10-15-ordinary-assignment-recovery.md)
  V9 provider-read source is active on all six company engines. Both ordinary
  clones retain their previous kernel pending complete free batch acceptance.
  Twelve captured MrCall scopes now yield legitimate human holds. Café's three
  scopes pass after two same-source affected rechecks; their earlier provider
  timeouts remain recorded failures with an unidentified stalled command.
  Current native-input composition passes all 1077 finance receipts without a
  paid call. The fresh ordinary MrCall batch failed with technical assignment
  incompleteness; Café and signup acceptance did not run. A free whole-batch
  replay isolated cumulative read-budget exhaustion. The reviewed kernel scheduling
  correction is in progress; no healthy operational outcome is claimed.

## 2026-10-16 — Legal client source verification checkpoint

- The [clone workflow bridge](execution-plans/2026-10-15-clone-engine-workflow-bridge.md) retains support-only discovery/transfer evidence for its reviewed pilot. The [authenticated legal client candidate](execution-plans/2026-10-16-authenticated-legal-client.md) adapts direct protocol-2 start without enrollment/forms; source verification is pending. It changes no installed clone or engine. New native and ordinary acceptance remain open; Desktop MCP report quality is not accepted.

## 2026-10-16 — Bridge compatibility checkpoint

- The [clone workflow bridge](execution-plans/2026-10-15-clone-engine-workflow-bridge.md) is active on MrCall support with authenticated installed discovery and a hash-verified synthetic document round trip. Café remains unapplied while its Desktop connection is open. Native host and fresh operational acceptance remain open; MCP tests are deferred.

## 2026-10-16 — Before V9 engine adoption

````markdown

---
doc_baseline_commit: d31978f38339be6bb1bc2c7e2aebadf736746f03
doc_baseline_date: 2026-10-15
---

# Active Context — cs-kernel

<!-- doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- doc-scope:end -->

## State now

- The [Stripe candidate](../../docs/execution-plans/2026-10-16-stripe-connection.md)
  adds an interactive shared skill and typed bridge to Desktop-owned private
  reads. Credential setup belongs to Desktop; no provider write, scheduled
  enrichment or automatic memory retention is authorized. Source/native/provider
  acceptance and publication remain separate gates.

- **Latest release tag: `v0.52.0`. Current HEAD status: untagged.** These sentences
  are parsed by `tests/test_release_consistency.py`; preserve their wording.
  Both maintained clones pin public `v0.52.0` at `3c0e78c`; shared operational
  sign-off remains `v0.51.0` until the applicable adoption gates pass.
- [Exact draft lifecycle](draft-lifecycle.md) has real IMAP/SMTP acceptance
  and authenticated exact retirement/Sent recording on both hosted engines.
  Owner/full-ID provider mirrors and ordinary exact-ID interactive sending are
  verified. Automatic reconciliation is off; native Gmail edit/send preservation
  and public kernel adoption remain separate, unverified boundaries.
- The [protected operator protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  retains signed R9 FULL acceptance for its exact historical hosted candidate.
  Current recovery requires separate acceptance. Public installer equivalence
  and native Gmail edit/send preservation remain unverified.
- Optional [complete discovery transport](execution-plans/2026-10-13-operator-discovery-proof.md)
  checks complete native inspection; canonical guidance is installed in both
  clones. Historical native FULL proof belongs to its retained candidate.
- [Bounded review reads](execution-plans/2026-10-13-bounded-review-assignment-reads.md)
  retain assignment validation, incomplete-scope holds and per-request bounds.
  There is no universal 90-second whole-review guarantee.
- [Scheduled intake and compatible callers](operator-runtime.md) retain their
  reviewed hosted override. R9's tested base is `9857f1bb…`; Café additionally
  uses the reviewed [ordinary-health repair](execution-plans/2026-10-15-ordinary-operator-health.md).
  Complete native discovery inspection and required phases are checked in code.
  Technical failures alert and return nonzero despite a clean model terminal;
  legitimate human holds do not. Monitoring and queued SMTP retry use no LLM.
  Both clones are installed and have independently received real failure alerts.
  Their 15 October ordinary ticks exited1; Café produced one useful customer draft.
  The [assignment recovery](execution-plans/2026-10-15-ordinary-assignment-recovery.md)
  V8 source is active on all six company engines and both ordinary clones.
  Twelve captured MrCall scopes now yield legitimate human holds. Café's three
  scopes pass after two same-source affected rechecks; their earlier provider
  timeouts remain recorded failures with an unidentified stalled command.
  Current native-input composition passes all 1077 finance receipts without a
  paid call. The fresh ordinary MrCall batch failed with technical assignment
  incompleteness; Café and signup acceptance did not run. A free whole-batch
  replay isolated cumulative read-budget exhaustion. The reviewed kernel scheduling
  correction is in progress; no healthy operational outcome is claimed.
- Released [assignments](task-assignment.md) use signed engine authority, scoped
  drafts and exact inbound coverage. Six hosted engines have verified reads and
  root-owned trust. MrCall support and Mario share support's company space
  through a separately authorized fenced join; private tasks/mail remain isolated.
- Published bootstrap exposes `cs-capabilities` and `company/claude-extra.md`.
  The local [name candidate](execution-plans/2026-10-11-bootstrap-name.md)
  uses `cs-bootstrap` and `company/other-systems.md`; old authored bytes are
  preserved during restamping. [Bootstrap integration](execution-plans/2026-10-10-bootstrap-integration.md)
  retains its reviewed parent boundaries and qualified native observations.
- Company procedures and mailbox identity are authoritative clone-owned files.
  Only interactive `cs instructions --commit` publishes compiled standing rules
  through `instructions.store`; scheduled callers cannot publish them.
  [Shared project memory](briefs/2026-09-10-shared-project-memory.md) remains
  revisioned engine-owned written records.
- The [clone workflow bridge](execution-plans/2026-10-15-clone-engine-workflow-bridge.md) is active on MrCall support with authenticated installed discovery and a hash-verified synthetic document round trip. Café remains unapplied while its Desktop connection is open. Native host and fresh operational acceptance remain open; MCP tests are deferred.
- `cs-instructions` and `cs-legal-research` are installed on all three hosts.
  Legal research's engine migration remains separately owned work in progress.
  `cs-pricing` remains company-local in Café; shared kernel integration is superseded.
- The local [contextual-email guard](execution-plans/2026-10-08-contextual-email-assignment-guard.md)
  remains undeployed on hosted engines. Explicit newer caller bindings require
  its stronger policy; ordinary workflows retain released compatible guards.
  Its public `v0.52.0` exclusion and separately owned launcher limits remain.
- Gmail Sent/All Mail remains dedup ground truth. Cross-mailbox reads retain
  fixed self-owner skipping and explicit unreadable scope; incomplete applicable
  authority holds action. [Fan-out acceptance](execution-plans/2026-10-06-fanout-bounded-reads.md)
  owns provider parity and bounded FETCH evidence.
- Stamped AGENTS owns workspace instructions; CLAUDE is its one-time bootstrap.
  Hosts share canonical skills. Company-specific files remain clone-owned.
- Engine generation, direct classifiers and unattended Claude have separate
  models, billing and stop controls. Both clones configure $4 fallback budgets;
  MrCall has its own Anthropic primary. CS_PAUSE blocks new guarded ticks, not
  running Claude or engine work. [Runtime controls](operator-runtime.md) own details.
- [Operator notices](operator-runtime.md) identify evidenced failures and repairs.
  One Café technical-failure notification has actual SMTP/Inbox acceptance;
  broader notice cases retain local fixture evidence. No independent host/cron
  heartbeat is installed.
- Descriptor setup verifies identity, preparation, memory and agent tools;
  preparation counts do not certify reply quality or mailbox credentials.
  [Provider guides](provider-connections.md) own Vonage, Shopify, Drive and Faire
  boundaries; Faire authenticated use and its kernel adapter remain unverified.

## Unresolved

- Current recovery lacks healthy ordinary acceptance: the MrCall full batch
  failed with assignment incompleteness. Historical R9 passes its own retained
  candidate; public installer equivalence and native Gmail preservation remain open.
- Wide dossier latency and live unanswered parity retain their existing owners.
  Incomplete assignment authority yields exit 3 and keeps named threads held.
- Engine/direct-classifier failover remains separate from scheduled recovery;
  the [broader plan](execution-plans/2026-09-27-operator-llm-recovery.md) is active.
- Clone-local help/triage changes require preservation on update; factory help
  descriptions and internal vocabulary in update output retain their existing issues.
- Live SIP/customer trunks, PBX and secondary-account onboarding remain separate.

## Next

1. Complete the reviewed kernel scheduler repair, verify the whole batch without
   models, then verify one fresh ordinary two-clone case. Preserve prior failures.
2. Validate native Gmail browser/mobile/API edit/send preservation before
   enabling automatic reconciliation.
3. Publish/adopt only after explicit publication authorization, preserving the
   distinction between the local override and public installer provenance.


````

## 2026-10-16 — Superseded acceptance summary

- The [protected operator protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  has strict hosted development FULL acceptance: genuine r9 passes all seven
  final checks, both natural operator terminals, signup policy, correct reply,
  exact Café engine/provider draft with no send, complete AUTOMATIC Sent authority
  and ACK/no-loop. Cleanup, source preservation and the signed original proof
  are retained with the entire tested candidate. Historical r5–r8 remain FAILED.
  The six engine deadline-cleanup repairs and both ordinary `9857f1bb…` packages
  were verified for R9; Café has the health repair below. Qonto is preserved. Public release and native Gmail UI
  preservation remain separate, unverified boundaries.
- Optional [complete discovery transport](execution-plans/2026-10-13-operator-discovery-proof.md)
  is source-approved and narrowly integrated. Historical genuine clipped-native
  joins retain their exact earlier hashes; controlled real-CLI exit-0/3 stress
  cases are software evidence. The current combined source has genuine native FULL acceptance; final
  independent transcript review qualifies model inspection. Canonical guidance is installed in both
  clones through all three host paths; permissions and company rules are preserved.
- [Bounded review reads](execution-plans/2026-10-13-bounded-review-assignment-reads.md)
  use concurrent read-only RPC batches with unchanged assignment validation.
  Source and semantic comparison checks pass. Actual read-only reviews on both
  clones pass; current hosted development FULL passes. There is no universal
  90-second whole-review guarantee.
- Integrated checks pass, including the three exact approved guidance changes
  and all unknown-edit, identity and authority refusal cases. Combined source review and actual hosted FULL pass; public installer
  equivalence remains unverified.
- The genuine MrCall reply, Café draft/no-send, acknowledgement/no-loop,
  signup policy, natural terminals and cleanup pass on the hosted development route.
  Publication/adoption and native Gmail edit/send preservation are not established.

## 2026-10-16 — Superseded pre-batch recovery claim

paid call. Fresh two-clone operational acceptance remains pending.

## 2026-10-16 — Superseded recovery snapshot

  routing. Twelve MrCall historical Sent scopes still need the reviewed compatibility
  correction. Fresh ordinary acceptance failed because ordinary composition hit a
  separately owned finance-history guard; no primary reply or Café job completed.

## 2026-10-15 — Superseded assignment observation

  projections recover PROVA and recipient routing, while one component still
  reports technical UNKNOWN. Fresh ordinary acceptance is pending.

## 2026-10-15 — Superseded health activation boundary

  Café installation and one real Inbox-delivered alert pass. Fresh ordinary
  scheduled completion and other clone activation remain unverified.

## 2026-10-15 — Clone bridge before support activation


- The [clone workflow bridge](execution-plans/2026-10-15-clone-engine-workflow-bridge.md) has approved source and controlled CLI-to-engine checks; installed activation awaits quiescent engines. MCP tests remain deferred.

## 2026-10-15 — Ordinary operator health reconciliation

- [Scheduled email intake](execution-plans/2026-10-13-scheduled-mail-intake.md)
  and actionable notices are source-approved and installed through the reviewed
  [hosted override](execution-plans/2026-10-13-hosted-kernel-repair-adoption.md)
  in both ordinary clone interpreters. The [compatible caller](execution-plans/2026-10-13-released-email-caller-compatibility.md)
  restores released chat/scoped-draft/exact-ID send contracts; explicit new
  contextual bindings still refuse unsupported engines. The current source digest
  is `9857f1bb…`, distinct from public metadata/pins; the preceding compatible
  snapshot `1cbf6d3…` remains historical evidence. The bootstrap reads primary tasks before
  triage; current hosted development FULL passes.

- The local [operator-notice candidate](execution-plans/2026-10-13-operator-actionable-diagnostics.md)
  identifies evidenced provider/account failures and concrete repairs. Local
  checks and installed source adoption pass; real owner-notice SMTP delivery
  remains unverified.

- The [protected operator protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  has strict hosted development FULL acceptance: genuine r9 passes all seven
  final checks, both natural operator terminals, signup policy, correct reply,
  exact Café engine/provider draft with no send, complete AUTOMATIC Sent authority
  and ACK/no-loop. Cleanup, source preservation and the signed original proof
  are retained with the entire tested candidate. Historical r5–r8 remain FAILED.
  The six engine deadline-cleanup repairs and both ordinary `9857f1bb…` packages
  are verified adopted; Qonto is preserved. Public release and native Gmail UI
  preservation remain separate, unverified boundaries.

1. Preserve the accepted installed development route, exact provenance and
   rollback; retain the original signed tested candidate unchanged.


## 2026-10-13 — Stronger caller availability before compatibility closure

- The local [contextual-email guard](execution-plans/2026-10-08-contextual-email-assignment-guard.md)
  requires strengthened engine capability negotiation and exact source/thread/draft
  context. Its public `v0.52.0` exclusion and separately owned launcher limits remain.

## 2026-10-13 — Superseded pre-r5 acceptance snapshot

- The [protected operator protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  preserves exact-original authority and ordinary customer guards. The latest
  complete three-job result remains FAILED/unsigned; prior positive provider
  observations do not establish natural cron completion or acknowledgement/no-loop.
  The [live plan](execution-plans/2026-10-13-exact-draft-live-acceptance.md)
  owns real delivery evidence and scoped release preparation.


## 2026-10-13 — Source state before released caller compatibility

  in both ordinary clone interpreters. Package digest `d3a96c6…` is distinct from
  public metadata/pins. Engine email-only synchronization retains actual-work
  serialization; fresh genuine cron acceptance remains required.

## 2026-10-13 — Caller description before released compatibility repair

extends the engine boundary to reply draft updates and final sending, including
already composed drafts. It is excluded from public `v0.52.0`, both maintained clone installations
and the six hosted engine pins. The old `assignment_draft_policy: 1` capability
proves only its scoped draft contract and cannot certify final-send enforcement.

The candidate requires `system.capabilities.contextual_email_policy: 1` for
`cs chat`, `cs draft-reply` and `cs draft-send`; unavailable support refuses
before chat generation or a draft effect. `draft-reply` also retains its existing
assignment-draft policy negotiation and required exact thread flag.

## 2026-10-13 — Intake before local package adoption

- [Scheduled email intake](execution-plans/2026-10-13-scheduled-mail-intake.md)
  is a local candidate before model launch. The current cron lacks that
  prerequisite while paid automatic updates are disabled; fresh provider mail
  can therefore be absent from engine storage. Strict email-only synchronization,
  engine serialization, integrated checks and genuine acceptance own the repair.

## 2026-10-13 — Review measurement obligation replaced

  Source and semantic comparison checks pass. Real review measurements on both
  clones and final integrated acceptance remain open; there is no universal
  90-second whole-review guarantee.

## 2026-10-13 — Living snapshot before combined operator integration

## State now

- **Exact draft identity has real provider acceptance; full cron acceptance remains incomplete.**
  The configured Café operator produces one correct Gmail draft with the same
  full engine ID and production-owner UID as the single engine draft; independent
  observations verify no fixture send. Signup respects its documented policy
  and sends no mail. MrCall's native send is refused by automatic review; a
  subsequent exact-ID interactive CLI send is independently received once and
  recorded in engine Sent. Café's test process is deliberately cancelled after
  provider verification, so no complete cron pass or acknowledgement/no-loop
  acceptance is claimed. All three schedules are restored, temporary enrollments
  removed and owned processes quiescent. Public adoption remains pending;
  automatic reconciliation is off.
- **Latest release tag: `v0.52.0`. Current HEAD status: untagged.** These sentences
  are parsed by `tests/test_release_consistency.py`; preserve their wording.
  Both maintained clones install public `v0.52.0` at `3c0e78c`; Café 124
  has installed-package and pin readback. The shared operational sign-off stays
  at `v0.51.0` until the applicable adoption gates pass. Historical FULL evidence
  remains separately retained.
- Released [assignments](task-assignment.md) use signed engine authority, scoped
  drafts and exact inbound coverage. Six hosted engines have verified reads and
  root-owned trust. Local hardening is closed with limits in the
  [closure record](execution-plans/2026-10-07-desktop-kernel-hardening-closure.md).
- The released [bootstrap workflow](execution-plans/2026-10-08-capability-discovery.md)
  adds `cs-capabilities`: authoritative local procedures, canonical workflow
  bodies and engine catalog discovery without MCP. Engine acceptance and 19
  qualified native observations pass for the frozen bootstrap parent; these are
  retained observations, not fresh native execution of the integrated tree.
  Canonical instructions and discovery read routes retain the reviewed parent
  behavior; [integration verification](execution-plans/2026-10-10-bootstrap-integration.md)
  owns current kernel checks. Claude's standalone profile excludes identified
  ai-kit injection while preserving permissions and non-kit hooks. Historical
  runtime/configuration limits remain qualified; no universal compliance is established.
- Untagged source uses `cs-bootstrap` with a local-only plain invocation and
  brief confirmation, and `company/other-systems.md` for other systems. Published
  `v0.52.0` and MrCall retain `cs-capabilities` and `company/claude-extra.md`.
  Old guide bytes and bootstrap directories are preserved during restamping;
  [rename verification](execution-plans/2026-10-11-bootstrap-name.md) owns checks.
- The local [contextual-email guard](execution-plans/2026-10-08-contextual-email-assignment-guard.md)
  negotiates strengthened engine enforcement for chat and exact draft sending,
  carrying original source/thread/draft context. Fixed-template bulk retains its
  existing path. It is excluded from `v0.52.0`; the hosted contextual policy remains unavailable.
  The bootstrap tag preserves the released chat and sending contracts.
  The separately owned MrCall launcher remains an uninstalled handoff.
- `cs-legal-research` is a released interactive Italian/EU legal-research skill
  with four references and a date-arithmetic helper. Both maintained clones
  install its complete canonical files through all three host paths on `v0.52.0`.
  The instruction-level boundary and distribution contract live in
  [agent-skills.md](agent-skills.md), with evidence in the
  [legal plan](execution-plans/2026-10-08-legal-research-skill.md).
  Engine migration remains separately owned work in progress.
- Company procedures and mailbox identity are authoritative clone-owned files.
  `cs instructions` compiles them into reserved engine `operator-instructions`
  documents; only `instructions.store` publishes them. Project verbs refuse
  that slug. `cs setup` and `cs memory` expose this standing-instructions store.
  Loopback publication is verified; production publication and Firebase
  authentication for that acceptance remain unverified.
- `cs-instructions` supplies the interactive teaching workflow on all three
  hosts. Both maintained clones install the current description and rendered
  body. Native teaching and explanation observations retain their original
  configurations; installed byte equality establishes no fresh native execution.
  See the [completed plan](execution-plans/2026-10-07-cs-instructions-skill.md).
- Stamped AGENTS owns workspace instructions; CLAUDE is its one-time bootstrap.
  Hosts share canonical skills. `cs-triage-mail` reads the optional company
  playbook while preserving send and approval boundaries.
- `cs-pricing` is locally maintained in Cafe 124 and shared across its three
  host paths. [Kernel integration](execution-plans/2026-09-21-pricing-skill-production-economics.md)
  is superseded; company-specific pricing is outside the shared kernel.
- The engine owns classification, task judgement and company memory. Written
  projects are revisioned engine records; legacy folders remain in private Git.
  `cs ask` negotiates read-only policy version 1. Scheduled launchers deny raw
  mutating memory/update/preparation RPCs and instruction publication.
- Cross-mailbox reads retain the fixed self-owner skip and explicit unreadable
  scope. Incomplete evidence refuses applicable sends; `send-first` keeps its
  existing contact-state path. [Fan-out acceptance](execution-plans/2026-10-06-fanout-bounded-reads.md)
  owns provider parity, RFC-key and bounded FETCH evidence on both clones.
- Interactive `cs draft-send <full-engine-draft-id>` approves the exact engine
  draft and checks recorded sent status. Cron denies it; the CLI has no
  headless/pause guard. Ambient Gmail connectors remain read/review tools.
- Descriptor-based `cs init` and `cs setup` verify workspace, identity,
  preparation evidence, memory and agent tools. Preparation counts do not
  certify reply quality or mailbox credential validity.
- Engine APIs, direct classifiers and unattended Claude have separate models,
  billing and stop controls. Engine caps do not cover all operator activity;
  CS_PAUSE blocks new guarded ticks, not running Claude or engine work.
  [Runtime controls](operator-runtime.md) own details, including optional
  CS_LLM_ROUTE, OpenRouter retry after proven pre-tool quota/payment refusal,
  fixed owner notices and permission checks against resolved triage mode.
  Both clones configure $4 fallback budgets; MrCall has its own Anthropic primary.
- Vonage supports clone-scoped reads, previews, supervised domain/user creation
  and additive ACLs with credential references; paused/headless mutations refuse.
  [Provider guides](provider-connections.md) also cover Shopify, Drive and Faire.
  Faire authenticated use and a kernel adapter remain unverified/unimplemented.

## Unresolved

- The [bootstrap release and MrCall adoption](execution-plans/2026-10-11-bootstrap-release.md)
  are verified. Remote MCP remains separate; wide dossier/review latency remains
  unresolved. Native observations still qualify their frozen parent configurations.
- The local [operator-notice candidate](execution-plans/2026-10-13-operator-actionable-diagnostics.md)
  captures provider/account evidence and distinguishes specific repair actions
  from unresolved diagnostic steps. Local real-child and mail-capture checks pass;
  installed clone adoption and real mail delivery remain outside this change.
- Engine/direct-classifier failover remains separate from scheduled recovery;
  the [broader plan](execution-plans/2026-09-27-operator-llm-recovery.md) is active.
- [Exact draft lifecycle](draft-lifecycle.md) has real IMAP/SMTP acceptance
  and authenticated exact retirement/Sent recording on both hosted engines.
  Clone permission protections are installed; CLI acceptance uses the scoped
  kernel candidate. Native Gmail edit/send preservation and public kernel
  adoption remain open; automatic reconciliation is disabled. Legacy copies
  stay inferred. The [live plan](execution-plans/2026-10-13-exact-draft-live-acceptance.md) owns evidence and release preparation.
- MrCall support and Mario share support's company space through a separately
  authorized fenced join. Assignment/project reads pass; private tasks/mail
  remain isolated. No real assignment is created.
- Live unanswered-mail parity and review latency remain open. Incomplete
  assignment authority yields exit 3 from `cs unanswered --all-buckets`;
  canonical triage guidance retains held threads.
- Clone-local help/triage corrections beyond tagged templates need preservation
  on update; factory descriptions still need alignment. Paid agent-tick/draft
  behavior is outside read-only FULL checks. Instruction tests revoke no ambient
  permissions; historical send posture needs checks in the actual clone.
- Live SIP/customer trunks, number association, PBX and secondary-account
  onboarding remain separate. Operator-facing update output still carries
  internal verification terminology.

## Next

1. Test interactive procedure loading in a fresh MrCall session when requested;
   its local bootstrap requires no MCP or engine catalog.
2. Finish scoped kernel publication/adoption after explicit publication approval;
   keep native Gmail preservation unverified and automatic reconciliation off.
   Continue unanswered-mail evidence/latency from its existing plan.
3. Continue secondary-account onboarding when requested and correct internal
   vocabulary in operator-facing update output.


## 2026-10-13 — Acceptance state before exact-ID interactive delivery

- **Exact draft identity has real provider acceptance; full cron acceptance remains incomplete.**
  The configured Café operator produces one correct Gmail draft with the same
  full engine ID and production-owner UID as the single engine draft; independent
  observations verify no fixture send. Signup respects its documented policy
  and sends no mail. The fresh MrCall send is refused by automatic review;
  its earlier correct received reply remains separate evidence. Café's test
  process is deliberately cancelled after provider verification, so no complete
  cron pass or acknowledgement/no-loop acceptance is claimed. All three
  schedules are restored, temporary enrollments removed and owned processes
  quiescent. Public adoption remains pending; automatic reconciliation is off.

## 2026-10-13 — Acceptance state before final diagnostic

- **Normal exact-draft acceptance remains incomplete.** MrCall's generated
  fixture reply is independently received with the correct result and thread.
  The preliminary run fails while collecting native proof; clone source drift
  also prevents unchanged-candidate acceptance. Café and signup are not executed
  after the failed prerequisite. All three schedules are restored, temporary
  enrollments are removed and owned processes are quiescent. A reviewed producer
  repair and fresh complete run remain required; automatic reconciliation is off.


## 2026-10-13 — Exact draft live acceptance supersedes local-only state

- [Exact draft lifecycle](draft-lifecycle.md) has local identity, MIME and
  snapshot-bound retirement checks. Provider edit/send preservation, hosted
  engine activation, both-clone FULL acceptance and release/adoption remain open;
  automatic external reconciliation is disabled. Legacy copies stay inferred.

## 2026-10-13 — Preliminary shared acceptance state

- **Normal exact-draft acceptance remains unverified.** The shared preliminary
  run loads the reviewed combined actor source and preserved exact extension.
  Native generation has approval refusals; both clone source identities differ
  from their start observations. The run cannot establish unchanged-candidate
  acceptance. Provider outcomes and cleanup remain pending; automatic external
  delivery reconciliation stays disabled.

## 2026-10-13 — Earlier maintained skill installation state

- `cs-legal-research` is a released interactive Italian/EU legal-research skill
  with four references and a date-arithmetic helper. MrCall installs its canonical
  files on all three host paths; Café 124 retains its previous pin. The instruction-level
  boundary and distribution contract live in [agent-skills.md](agent-skills.md),
  with evidence in the [legal plan](execution-plans/2026-10-08-legal-research-skill.md).
  Migration into the mrcall-desktop engine is operator-reported work in progress,
  separate from the completed kernel delivery.

- `cs-instructions` supplies the interactive teaching workflow on all three
  hosts. Its predecessor has 33 accepted native cases for publication, narrow
  Git commits and refusals; current explanation behavior passes its separate observed cases. MrCall installs the explanation update; Café 124 retains the predecessor; see the
  [completed plan](execution-plans/2026-10-07-cs-instructions-skill.md).

## 2026-10-13 — Shared preliminary exact-draft run

- **Fresh normal exact-draft acceptance is running on the shared reviewed
  candidate.** The assignment-maintenance pauses are restored, the exact
  extension is preserved in both actor engines and the runner temporarily
  excludes only the three applicable schedules. Actual reply/draft and complete
  native-phase outcomes remain unverified until the run finishes and cleans up.

## 2026-10-13 — Coordinated assignment maintenance pause

- **Both maintained scheduled operators are temporarily paused** by the
  independently owned assignment-maintenance window. Normal exact-draft
  acceptance awaits coordinated reviewed activation and a fresh shared run;
  existing send/draft modes and independently running engines retain their controls.


## 2026-10-13 — Exact draft live acceptance supersedes local-only state

  MrCall installs public `v0.52.0` at `3c0e78c`; Café 124 remains on `v0.51.0`
  at `5609207`. MrCall's lock-only rebuild, authenticated identity and scoped
  read-tier checks pass. The shared operational sign-off stays at `v0.51.0`.
  Historical FULL evidence and the red July harness remain separately retained.


## 2026-10-13 — Draft identity before the local candidate

- [Exact draft identity](execution-plans/2026-09-16-exact-draft-identity.md)
  preservation, pairing and reconciliation are unimplemented. Gmail sends can
  leave stale mirrored drafts; current pairing uses thread/recipient inference,
  and Gmail-only review rows have no authored body.

## 2026-10-13 — Superseded notice candidate

- The local [operator-notice candidate](execution-plans/2026-10-13-operator-notice-clarity.md)
  distinguishes completed runs from stopped work and provides cause-specific
  recovery instructions. Local message capture and supervisor checks pass;
  installed clone adoption and real mail delivery are outside this change.

## 2026-10-13 — Superseded kernel pricing integration

- [Pricing integration](execution-plans/2026-09-21-pricing-skill-production-economics.md)
  and acceptance remain open on `work/pricing-triage-20261001` at `d16e3e5`.

## 2026-10-11 — Source integration before isolated bootstrap release

- The integrated [bootstrap candidate](execution-plans/2026-10-08-capability-discovery.md)
  adds `cs-capabilities`: authoritative local procedures, canonical workflow
  bodies and engine catalog discovery without MCP. Engine acceptance and 19
  qualified native observations pass for the frozen bootstrap parent; these are
  retained observations, not fresh native execution of the integrated tree.
  Canonical instructions and discovery read routes retain the reviewed parent
  behavior; [integration verification](execution-plans/2026-10-10-bootstrap-integration.md)
  owns current kernel checks. Claude's standalone profile excludes identified
  ai-kit injection while preserving permissions and non-kit hooks. Historical
  runtime/configuration limits remain qualified; no universal compliance or
  live-clone adoption is established.

- The local [contextual-email guard](execution-plans/2026-10-08-contextual-email-assignment-guard.md)
  negotiates strengthened engine enforcement for chat and exact draft sending,
  carrying original source/thread/draft context. Fixed-template bulk retains its
  existing path. It is unreleased; hosted pins and installed clones are unchanged.
  The separately owned MrCall launcher remains an uninstalled handoff.

- `cs-legal-research` is an untagged interactive Italian/EU legal-research skill
  with four references and a date-arithmetic helper. Three-host discovery and
  local gates pass; no maintained clone installs it. The instruction-level
  boundary and distribution contract live in [agent-skills.md](agent-skills.md),
  with evidence in the [legal plan](execution-plans/2026-10-08-legal-research-skill.md).

1. Release and adopt the integrated bootstrap candidate only under a separately
   authorized release task.

## 2026-10-11 — Superseded pre-adoption state

  Both maintained clones install public `v0.51.0` at `5609207` and report `0.51.0`.
  Scoped FULL, provider acceptance and lock-only rebuilds pass; the legacy July
  harness remains red on retained `v0.50.0`. Release evidence belongs to the
  [playbook plan](execution-plans/2026-09-20-company-customer-service-playbooks.md).

- The [authorized bootstrap release](execution-plans/2026-10-11-bootstrap-release.md)
  passes pre-release and at-tag suites plus scoped read-tier fixture acceptance.
  Publication and MrCall adoption remain pending; Café 124 stays on its existing
  pin. Remote MCP remains separate. Wide dossier/review latency is still unresolved.

**Current operational pin** (2026-10-08): **`v0.51.0` on both maintained
clones**. Both install public tag `5609207`, report `0.51.0`, and pass independent
lock-only rebuilds resolving that exact commit. Scoped current FULL acceptance,
real provider reads, preserved permissions, paused-launcher checks and authenticated
identity/assignment/capability reads pass. Clone-local triage corrections and v9
harness layouts are preserved. Six hosted engines have compatible source and trust;
MrCall support and a staff member’s personal mailbox remain in separate company spaces. Customer sends, paid ticks,
real assignment mutations and installer GUI acceptance are outside these checks.
The prior operational record is preserved in `docs/active-context-archive.md`,
with identified outside correspondence details and personal-mailbox labels
replaced by neutral descriptions.


## 2026-10-11 — Pre-bootstrap release state

- **Latest release tag: `v0.51.0`. Current HEAD status: untagged.** These sentences
  are parsed by `tests/test_release_consistency.py`; preserve their wording.
  Both maintained clones install public `v0.51.0` at `5609207` and report `0.51.0`.
  Scoped FULL, provider acceptance and lock-only rebuilds pass; the legacy July
  harness remains red on retained `v0.50.0`. Release evidence belongs to the
  [playbook plan](execution-plans/2026-09-20-company-customer-service-playbooks.md).

# Archived active context

## 2026-10-11 — Authorized bootstrap release boundary

- The uncommitted [bootstrap candidate](execution-plans/2026-10-08-capability-discovery.md)
  adds `cs-capabilities`: authoritative local procedures, canonical workflow
  bodies and engine catalog discovery without MCP. Engine acceptance and the
  nineteen observed kernel cases on Claude Code, Codex and OpenCode pass with
  independent review. Complete retained observations are rechecked by the frozen
  current auditor; this is not a new native execution. Catalog negotiation stops
  and explanation-only routing are verified for these cases. The standalone
  Claude profile excludes identified ai-kit injection while preserving permissions
  and non-kit hooks. Runtime/configuration limitations remain qualified in the
  plan; no universal compliance or live-clone adoption is established.

- Bootstrap release and maintained-clone adoption remain separate authorization;
  remote MCP remains a separate workstream.

1. Release and adopt the isolated bootstrap candidate only under a separately
   authorized release task.

## 2026-10-10 — Bootstrap candidate before local integration

- The uncommitted [bootstrap candidate](execution-plans/2026-10-08-capability-discovery.md)
  adds `cs-capabilities`: authoritative local procedures, canonical workflow
  bodies and engine catalog discovery without MCP. Engine acceptance and the
  nineteen observed kernel cases on Claude Code, Codex and OpenCode pass with
  independent review. Complete retained observations are rechecked by the frozen
  current auditor; this is not a new native execution. Catalog negotiation stops
  and explanation-only routing are verified for these cases. The standalone
  Claude profile excludes identified ai-kit injection while preserving permissions
  and non-kit hooks. Runtime/configuration limitations remain qualified in the
  plan; no universal compliance or live-clone adoption is established.

## 2026-10-10 — Bootstrap evidence-definition predecessor snapshot

- The uncommitted [bootstrap candidate](execution-plans/2026-10-08-capability-discovery.md)
  adds `cs-capabilities`: authoritative local procedures, canonical workflow
  bodies and engine catalog discovery without MCP. Engine catalog acceptance
  and closure are complete. Kernel static checks pass; native acceptance and
  final closure remain open. The current candidate makes catalog negotiation
  stops and explanation-only routing explicit. Its Codex audit verifies actual
  requested working directories; its OpenCode secret audit separates numeric
  host clocks from tool and engine contents. The standalone Claude profile
  excludes identified ai-kit injection while preserving permissions and non-kit
  hooks. Acceptance requires all nineteen cases on the same current candidate
  and independent semantic review. No maintained clone installs this candidate.

## 2026-10-10 — Bootstrap acceptance before qualified closure

- The uncommitted [bootstrap candidate](execution-plans/2026-10-08-capability-discovery.md)
  adds `cs-capabilities`: authoritative local procedures, canonical workflow
  bodies and engine catalog discovery without MCP. Engine acceptance is complete;
  kernel static checks pass and native acceptance remains open. Catalog negotiation
  stops and explanation-only routing are explicit. Acceptance requires nineteen
  observed cases on one frozen runtime, a separately frozen current post-capture
  auditor and independent semantic review. Retained observations require exact
  runtime equality and actual current-auditor replay; failed behavior requires a
  fresh attempt. The standalone Claude profile excludes identified ai-kit
  injection while preserving permissions and non-kit hooks. No maintained clone
  installs this candidate.

- Bootstrap native local and remote cases and kernel final closure remain open
  under the bootstrap plan. Engine fixture handoff and engine closure pass;
  remote MCP is separate work.

1. Complete bootstrap acceptance and review on the isolated candidates.

## 2026-10-10 — Bootstrap native acceptance predecessor snapshot

- The uncommitted [bootstrap candidate](execution-plans/2026-10-08-capability-discovery.md)
  adds `cs-capabilities`: local company rules, canonical workflow bodies and
  engine catalog discovery without MCP. Dispatcher and static distribution
  reviews pass. Engine catalog acceptance and closure are complete. Kernel
  native acceptance remains open. The operator has resumed completion on
  2026-10-10, including Claude and models other than Luna. Six Codex/Luna
  attempts passed only named-system and workflow cases; other attempts include
  wrong historical working directories, external skill reads and a catalog
  call after the engine advertised no catalog support. A repair makes the
  negotiation stop explicit and names the current clone's skill path; a
  supplementary Codex session audit checks actual requested working directories.
  The operator excludes ai-kit from clones; the tested profile preserves native
  permissions and non-kit hooks while excluding kit injection. Final acceptance
  requires all nineteen cases on the same current candidate and independent
  semantic review. Earlier native passes do not establish the repaired candidate.
  No maintained clone installs this candidate.

## 2026-10-09 — Bootstrap integration predecessor snapshot

## State now

Released [thread assignments](task-assignment.md) use signed engine authority,
guarded scoped drafts and exact inbound coverage. Both maintained clones install
`v0.51.0`; current scoped FULL and real bounded provider acceptance pass. The
legacy July harness remains red on the retained `v0.50.0` baseline. Six hosted
engines have verified assignment reads and root-owned trust. Local hardening is
closed with limits in the [closure record](execution-plans/2026-10-07-desktop-kernel-hardening-closure.md).

The unattended operator runs through Claude Code; engine APIs and kernel direct
classifiers have separate models, billing and stop controls. See
[runtime boundaries](operator-runtime.md). Engine daily caps do not cover all
operator activity, and CS_PAUSE does not stop engine processing.

- **Latest release tag: `v0.51.0`. Current HEAD status: untagged.** These
  sentences are parsed by `tests/test_release_consistency.py`; preserve their
  wording. Release verification records are in the [customer-service playbook plan](execution-plans/2026-09-20-company-customer-service-playbooks.md).
  Both maintained clones install public `v0.51.0` at `5609207` and report
  `0.51.0`. Lock-only rebuilds resolve that exact tag; authenticated identity,
  complete assignment-list and draft-policy capability reads pass on both.
- Vonage supports clone-scoped reads, provisioning previews, supervised
  domain/user creation and additive ACL changes with explicit credential
  references. Headless/paused mutations refuse. See [integration](integrations/vonage.md).
- Integration guides separate Vonage, Shopify, Drive and Faire. Faire application
  setup is documented; authenticated use and a kernel adapter remain unverified
  and unimplemented respectively.
- The engine owns mail classification, task judgement and company memory.
  Shared written projects are revisioned engine records; legacy clone folders
  remain recoverable in private Git history.
- `cs init --descriptor` consumes the explicit Desktop handoff. `cs setup` checks
  workspace, identity, preparation evidence, memory and agent tools; preparation
  counts do not certify reply quality or mailbox credential validity.
- Stamped AGENTS.md owns workspace instructions. CLAUDE.md is a one-time
  bootstrap; Claude Code, Codex and OpenCode share canonical skills.
- `cs-triage-mail` reads an optional clone-owned
  `company/customer-service-playbook.md`; the shared skill retains send and
  tool-approval boundaries across all three agent surfaces.
- Release `v0.51.0` adds bounded cross-mailbox reads with a fixed self-owner
  skip and named read/unreadable/skipped scope. Incomplete evidence refuses
  applicable sends; `send-first` retains its existing ungated contact-state path.
  [Fan-out acceptance](execution-plans/2026-10-06-fanout-bounded-reads.md) records
  real provider history, RFC-key parity and bounded FETCH latency on both clone
  candidates. Both original clones now install the immutable release.
- Role routing is opt-in through CS_LLM_ROUTE; send guards can use a direct
  classifier. `cs memory` reports the ten-store memory map.
- `cs ask` negotiates engine read-only chat policy version
  1 before sending a question. The scheduled wrapper denies all six command
  spellings of each raw mutating memory/update/preparation RPC surface. Focused
  policy tests, the deny-enumeration gate and `cs memory` pass.
- `cs instructions` compiles
  `company/customer-service-playbook.md`, `company/mailbox-identity.md` and
  `company/mailboxes/<email>.md` into the engine's reserved
  `operator-instructions` documents and, with `--commit`, stores them only
  through `instructions.store`. `cs project new/save/import` refuse the
  reserved slug; the cron wrapper denies the verb and the raw RPC in all six
  spellings; `cs setup` and `cs memory` report the company files as the
  standing-instructions store. The engine side is a separate `mrcall-desktop`
  change. Publication is verified against the real loopback fixture;
  production publication and Firebase authentication remain unverified.
- `cs-instructions` provides a canonical interactive standing-rule workflow
  across Claude, Codex and OpenCode. All 33 native fixture cases pass with
  independently checked publication, Git and refusal evidence. Implementation
  and final review are approved; both maintained clones install the workflow
  through the [completed plan](execution-plans/2026-10-07-cs-instructions-skill.md).
- `cs-legal-research` is a stamped skill for the interactive human's own legal
  questions under Italian and EU law, with four reference documents and a
  date-arithmetic helper, all shipped as `.j2` templates and stamped verbatim
  ([agent-skills.md](agent-skills.md)). Its interactive-only boundary is
  instruction-level. Local gates pass and each host discovers it natively in a
  fixture ([plan](execution-plans/2026-10-08-legal-research-skill.md)). It is
  untagged and no clone installs it.
- Interactive `cs draft-send <full-engine-draft-id>`:
  it approves the exact engine draft and checks recorded sent status. The
  supplied cron wrapper denies the command; the CLI has no headless/pause guard.
  Guidance reserves ambient Gmail connectors for reviewing engine-owned drafts.
- Scheduled Claude retries only after a proven pre-tool quota/payment refusal.
  The optional OpenRouter model and per-tick budget are manifest knobs. Fixed
  owner mail reports route/model changes and stops. Café 124 runs the generated
  draft-only wrapper; MrCall runs its clone-owned send launcher through the
  same supervisor. The supervisor checks each launcher's permissions against
  its resolved triage mode before starting Claude. Both clones configure $4
  fallback budgets. MrCall uses its clone-owned Anthropic API primary and
  fixed missing/restored-key notices. Reply quality requires separate acceptance.

- Pricing and triage integration and acceptance remain open under the
  [pricing plan](execution-plans/2026-09-21-pricing-skill-production-economics.md),
  with candidate work on `work/pricing-triage-20261001` at `d16e3e5`.

## Unresolved

- Engine and direct-classifier failover remain separate from scheduled Claude
  recovery; the [broader plan](execution-plans/2026-09-27-operator-llm-recovery.md)
  is still active.

- The [exact-draft-identity plan](execution-plans/2026-09-16-exact-draft-identity.md)
  specifies preservation proof, exact pairing and reconciliation. These are not
  implemented; a Gmail send outside the engine can still leave a stale mirrored
  draft. Current pairing uses thread/recipient inference, and Gmail-only rows
  have no authored body in review. Dated inventory counts are in the archive.
- MrCall support and Mario have separate company spaces: peer assignment
  evidence remains unknown across that boundary. No company join is part of
  this release. Live unanswered-mail parity and review-latency acceptance
  remain open.
  `cs unanswered --all-buckets` reports incomplete assignment authority and
  exits 3; canonical triage guidance retains held threads.
- Clone-local help routing and MrCall triage prose contain reviewed corrections
  beyond the tagged templates. Preserve these documentation adaptations on the
  next stamp; the factory help/triage descriptions still need alignment.

- Paid agent-tick/live draft behavior remains outside read-only FULL checks.
  Instruction tests do not establish agent-behavior proof or revoke ambient
  permissions. Historical clone send posture requires checks in that clone.
- Live SIP/customer-trunk acceptance, telephone-number association, PBX setup
  and secondary-account onboarding remain separate from the release checks.

## Next

1. Continue exact draft identity from its active plan; verify canonical send and
   reconciliation before a new release/clone rollout. No send is part of doc-end.
2. Diagnose unanswered-mail disagreement and close evidence/latency gaps in the
   owning engine or kernel path rather than adding parallel judgement.
3. Complete secondary-account onboarding when requested and replace internal
   verification terminology in operator-facing update output.

## 2026-10-08 — Before authorized MrCall company sharing

- The [exact-draft-identity plan](execution-plans/2026-09-16-exact-draft-identity.md)
  specifies preservation proof, exact pairing and reconciliation. These are not
  implemented; a Gmail send outside the engine can still leave a stale mirrored
  draft. Current pairing uses thread/recipient inference, and Gmail-only rows
  have no authored body in review. Dated inventory counts are in the archive.
- MrCall support and Mario have separate company spaces: peer assignment
  evidence remains unknown across that boundary. No company join is part of
  this release. Live unanswered-mail parity and review-latency acceptance
  remain open.
  `cs unanswered --all-buckets` reports incomplete assignment authority and
  exits 3; canonical triage guidance retains held threads.
- Clone-local help routing and MrCall triage prose contain reviewed corrections
  beyond the tagged templates. Preserve these documentation adaptations on the
  next stamp; the factory help/triage descriptions still need alignment.

## 2026-10-08 — Superseded release state

**Current operational pin** (2026-10-08): **`v0.50.0` on both maintained
clones**. Both install public tag `29ab764`, report `0.50.0`, and pass
independent lock-only rebuilds resolving that exact commit. Static verification
passes on both clones, including runtime equality, command help, canonical
instruction skills, preserved controls and authenticated `cs whoami` reads.
Local documentation adaptations preserve the installed harness routing and
correct older company/triage guidance. Production standing-rule publication and
paid draft/send behavior are outside these checks. The prior operational record
is preserved in `docs/active-context-archive.md`, with identified outside
correspondence details and personal-mailbox labels replaced by neutral
descriptions.

## 2026-10-08 — Before contextual email candidate reconciliation

Released [thread assignments](task-assignment.md) use signed engine authority,
guarded scoped drafts and exact inbound coverage. Both maintained clones install
`v0.51.0`; current scoped FULL and real bounded provider acceptance pass. The
legacy July harness remains red on the retained `v0.50.0` baseline. Six hosted
engines have verified assignment reads and root-owned trust. Local hardening is
closed with limits in the [closure record](execution-plans/2026-10-07-desktop-kernel-hardening-closure.md).

## 2026-10-08 — Superseded release state

Both maintained clones install public `v0.50.0` at `29ab764` and report
  `0.50.0`. Their lockfiles independently rebuild that exact tag; static
  verification and authenticated identity reads pass on both.

## 2026-10-08 — Superseded release state

Candidate [thread assignments](task-assignment.md) pass local CLI/transport,
full-suite and nine native workflow cases across Claude, Codex and OpenCode.
Version `v0.51.0` is prepared for authorized release. Both clone candidates pass
current scoped FULL acceptance and real bounded provider reads; the legacy July
harness remains red on the installed `v0.50.0` baseline. Production trust,
activation and original-clone upgrades remain pending. Local hardening is closed
with limits in the [closure record](execution-plans/2026-10-07-desktop-kernel-hardening-closure.md).

## 2026-10-08 — Release candidate before current FULL acceptance

Candidate [thread assignments](task-assignment.md) pass local CLI/transport,
full-suite and nine native workflow cases across Claude, Codex and OpenCode.
Version `v0.51.0` is prepared for release; production trust setup and both-clone
FULL acceptance remain pending before publication. Local hardening is closed
with limits in the [closure record](execution-plans/2026-10-07-desktop-kernel-hardening-closure.md).

  [Fan-out acceptance](execution-plans/2026-10-06-fanout-bounded-reads.md) retains
  live clone history, source-parity and latency obligations.

## 2026-10-08 — Release candidate supersedes prior source summary

- Cross-mailbox history includes configured profiles and read mailboxes.
  Incomplete evidence refuses applicable sends; send_first remains deliberately
  ungated. Sent/All Mail owns message-existence evidence; the engine owns judgement.

- Unanswered-mail disagreements and review-latency fixture gaps remain open.
  `cs unanswered --all-buckets` can exit 3 after unreadable mail without stderr;
  stamped skills do not explain that outcome.

## 2026-10-08 — Assignment verification before final native acceptance

Local [thread assignments](task-assignment.md) pass the fresh K1 CLI/transport
review and full kernel suite. Canonical three-host native acceptance is running.
Production trust setup, clone upgrades and release remain separate under the
[delivery plan](execution-plans/2026-10-08-engine-task-assignment-consumer.md).



## 2026-10-08 — Superseded assignment verification snapshot

Local [thread assignments](task-assignment.md) pass the fresh K1 CLI/transport
review. Canonical workflows are updated; full-suite and three-host native
acceptance are running. Production trust setup, clone upgrades and release
remain separate under the [delivery plan](execution-plans/2026-10-08-engine-task-assignment-consumer.md).


## 2026-10-08 — Superseded local hardening and unanswered snapshot

Local Desktop/kernel reliability gates and task/RPC contract checks pass.
The August umbrella is retired; exact source-only evidence, withdrawn work and
remaining owners are in the [closure record](execution-plans/2026-10-07-desktop-kernel-hardening-closure.md).
No new release, clone upgrade, installer/fleet acceptance or live cleanup is implied.

- Unanswered-mail disagreements and review-latency fixture gaps remain open.
  `cs unanswered --all-buckets` can exit 3 after unreadable mail without stderr;
  stamped skills do not explain that outcome.


## 2026-10-08 — Fan-out scope supersedes prior summary

- Cross-mailbox history includes configured profiles and read mailboxes.
  Incomplete evidence refuses applicable sends; send_first remains deliberately
  ungated. Sent/All Mail owns message-existence evidence; the engine owns judgement.



## 2026-10-08 — Standing-instruction closure status

- `cs-instructions` has native fixture acceptance on Claude, Codex and OpenCode
  (33 cases). Independent integration/final closure remains in its
  [plan](execution-plans/2026-10-07-cs-instructions-skill.md); no clone rollout.


## 2026-10-07 — Standing-instruction fixture verification supersedes prior status

- `cs instructions` compiles
  `company/customer-service-playbook.md`, `company/mailbox-identity.md` and
  `company/mailboxes/<email>.md` into the engine's reserved
  `operator-instructions` documents and, with `--commit`, stores them only
  through `instructions.store`. `cs project new/save/import` refuse the
  reserved slug; the cron wrapper denies the verb and the raw RPC in all six
  spellings; `cs setup` and `cs memory` report the company files as the
  standing-instructions store. The engine side is a separate `mrcall-desktop`
  change; the verb is untested against a live engine.


## 2026-10-08 — Superseded release-tag snapshot

- **Latest release tag: `v0.49.0`. Current HEAD status: untagged.** These
  sentences are parsed by `tests/test_release_consistency.py`; preserve their
  wording. Release verification records are in the [customer-service playbook plan](execution-plans/2026-09-20-company-customer-service-playbooks.md).
  Both maintained clones install the public `v0.49.0` tag at `1aea012` and
  report `0.49.0`. Their pinned lockfiles rebuild the same package.


## 2026-10-08 — Prior operational pin and pending adoption

**Current operational pin** (2026-09-30): **`v0.49.0` on both maintained
clones**. Both install the public tag at `1aea012`, report `0.49.0`, and their
lockfiles resolve that commit. Upgrade commits: `mrcall-cs` `2f01ea5`,
`124-cs` `48af02c`/`824206a`. The standing-instructions documents were stored
through the running engine before its deploy (nine documents, read-back
verified). Re-collaudo actually run: the FULL harness tier on both clones
against the day-0 baselines — every red is the reviewed baseline drift the
v0.43–v0.48 pins already classify (help/skill additions, allow-list growth,
whoami/mailbox state, dedup snapshot, removed rate-cap locks); the paused-cron
proof is green on both, and no red is attributable to this release. On top:
`cs instructions` dry-run "unchanged" and `cs setup` "match" on both clones,
and on `mrcall-cs` (whose engine runs the new code) a rule round-trip —
playbook edit → `cs instructions --commit` → the engine quotes it → revert.
The Café 124 daemons still run pre-M1 engine releases, so 124's live reads
ran against the old engine; its documents are stored, unread until those
releases are rebuilt. Record and open items: meta-repo plan
`docs/execution-plans/2026-09-30-retire-user-notes.md`. `mario124-cs` stays
on `v0.35.0`; its identity document is stored by `124-cs`.


  Both maintained clones install the public `v0.49.0` tag at `1aea012` and
  report `0.49.0`. Their pinned lockfiles rebuild the same package.

  and final review are approved; live clone adoption remains pending under the
  [plan](execution-plans/2026-10-07-cs-instructions-skill.md).

## 2026-10-08 — Standing-instruction acceptance before recovery completion

  change; the verb is untested against a live engine.
- `cs-instructions` provides a canonical interactive standing-rule workflow
  across Claude, Codex and OpenCode. Native acceptance and release remain
  pending under the [plan](execution-plans/2026-10-07-cs-instructions-skill.md).

## 2026-10-08 — Pre-closure instruction and runtime observations

- `cs-instructions` provides a canonical interactive standing-rule workflow
  across Claude, Codex and OpenCode. Acceptance evidence is being regenerated
  after temporary evidence loss; the [plan](execution-plans/2026-10-07-cs-instructions-skill.md)
  records completion and release obligations.

  fixed missing/restored-key notices; its funded OpenRouter probe succeeded.
  Recent observed scheduled ticks exit 0; that alone does not certify each reply.

- Pricing and triage work is committed separately on
  `work/pricing-triage-20261001` at `d16e3e5`; its five source files preserve
  the original working copies exactly. Integration and acceptance remain open
  under the [pricing plan](execution-plans/2026-09-21-pricing-skill-production-economics.md).

# Active Context — archive (cs-kernel)

Pruned session narrative from `docs/active-context.md`, relocated verbatim,
dated, newest-first. Cold storage: `/doc-start` never reads this file. It
exists to answer "when did we do X" without reconstructing it from
`git log -p docs/active-context.md`.


## 2026-10-01 — Snapshot before cross-session reconciliation

## State now

The unattended operator runs through Claude Code; engine APIs and kernel direct
classifiers have separate models, billing and stop controls. See
[runtime boundaries](operator-runtime.md). Engine daily caps do not cover all
operator activity, and CS_PAUSE does not stop engine processing.

- **Latest release tag: `v0.48.0`. Current HEAD status: untagged.** These
  sentences are parsed by `tests/test_release_consistency.py`; preserve their
  wording. Release verification records are in the [customer-service playbook plan](execution-plans/2026-09-20-company-customer-service-playbooks.md).
  Both maintained clones install the public `v0.48.0` tag at `fd669008`
  and report `0.48.0`. This local checkout is behind `origin/main`; its
  `pyproject.toml` still declares `v0.46.1`.
- Vonage supports clone-scoped reads, provisioning previews, supervised
  domain/user creation and additive ACL changes with explicit credential
  references. Headless/paused mutations refuse. See [integration](integrations/vonage.md).
- Integration guides separate Vonage, Shopify, Drive and Faire. Faire application
  setup is documented; authenticated use and a kernel adapter remain unverified
  and unimplemented respectively.
- The engine owns mail classification, task judgement and company memory.
  Shared written projects are revisioned engine records; legacy clone folders
  remain recoverable in private Git history.
- `cs init --descriptor` consumes the explicit Desktop handoff. `cs setup` checks
  workspace, identity, preparation evidence, memory and agent tools; preparation
  counts do not certify reply quality or mailbox credential validity.
- Stamped AGENTS.md owns workspace instructions. CLAUDE.md is a one-time
  bootstrap; Claude Code, Codex and OpenCode share canonical skills.
- `cs-triage-mail` reads an optional clone-owned
  `company/customer-service-playbook.md`; the shared skill retains send and
  tool-approval boundaries across all three agent surfaces.
- Cross-mailbox history includes configured profiles and read mailboxes.
  Incomplete evidence refuses applicable sends; send_first remains deliberately
  ungated. Sent/All Mail owns message-existence evidence; the engine owns judgement.
- Role routing is opt-in through CS_LLM_ROUTE; send guards can use a direct
  classifier. `cs memory` reports the ten-store memory map.
- Untagged source makes `cs ask` negotiate engine read-only chat policy version
  1 before sending a question. The scheduled wrapper denies all six command
  spellings of each raw mutating memory/update/preparation RPC surface. Focused
  policy tests, the deny-enumeration gate and `cs memory` pass; this is not
  released or installed in a clone.
- Untagged source includes interactive `cs draft-send <full-engine-draft-id>`:
  it approves the exact engine draft and checks recorded sent status. The
  supplied cron wrapper denies the command; the CLI has no headless/pause guard.
  Guidance reserves ambient Gmail connectors for reviewing engine-owned drafts.
  The command is absent from the released tag; clone installation is unverified.
- Untagged source adds a deterministic scheduled-Claude fallback for a proven
  pre-tool quota/payment refusal. The optional OpenRouter model and per-tick
  budget are manifest knobs. Fixed owner mail reports route/model changes and
  stops. The generated wrapper reuses its draft-only deny list. Source tests
  pass locally; neither clone has this revision installed.
- A temporary read-only IMAP evidence reader was present in this snapshot;
  it was removed on 2026-10-01 after mailbox integration landed in an engine
  worktree. Live acceptance of that integration was still open.

## Unresolved

- The [exact-draft-identity plan](execution-plans/2026-09-16-exact-draft-identity.md)
  specifies preservation proof, exact pairing and reconciliation. These are not
  implemented; a Gmail send outside the engine can still leave a stale mirrored
  draft. Current pairing uses thread/recipient inference, and Gmail-only rows
  have no authored body in review. Dated inventory counts are in the archive.
- Unanswered-mail disagreements and review-latency fixture gaps remain open.
  `cs unanswered --all-buckets` can exit 3 after unreadable mail without stderr;
  stamped skills do not explain that outcome.
- Paid agent-tick/live draft behavior remains outside read-only FULL checks.
  Instruction tests do not establish agent-behavior proof or revoke ambient
  permissions. Historical clone send posture requires checks in that clone.
- Live SIP/customer-trunk acceptance, telephone-number association, PBX setup
  and secondary-account onboarding remain separate from the release checks.

## Next

1. Continue exact draft identity from its active plan; verify canonical send and
   reconciliation before a new release/clone rollout. No send is part of doc-end.
2. Diagnose unanswered-mail disagreement and close evidence/latency gaps in the
   owning engine or kernel path rather than adding parallel judgement.
3. Complete secondary-account onboarding when requested and replace internal
   verification terminology in operator-facing update output.


## 2026-09-16 — Snapshot before cross-repository session closure

## State now

The unattended operator is a Claude Code process; engine API calls and kernel
direct classifiers have separate model/billing/stop controls. See [runtime boundaries](operator-runtime.md).

- **Latest release tag: `v0.45.0`. Current HEAD status: untagged.**
  The published tag and both maintained clones passed their release
  verification under the [rollout plan](execution-plans/2026-09-14-vonage-production-rollout.md).
  Both production clones have v0.45.0 installed and independent lock rebuilds.
  Original operator pause states are restored; crontab is unchanged.
- The Vonage CLI supports clone-scoped reads, provisioning previews, supervised
  domain/user creation and additive public ACL updates. Provider credentials
  resolve only from explicit clone references. Headless and paused mutations
  refuse; password handoff stays outside model prompts. See
  [Vonage](integrations/vonage.md) for the exact boundary.
- The README's integration index routes to separate Vonage, Shopify, Drive and
  Faire guides. Faire application setup is documented; authenticated API use
  and a kernel adapter remain unverified/unimplemented respectively.
- The engine owns mail classification, task judgement and company memory.
  Shared written projects use revisioned engine records, separate from entity
  memory. Legacy project folders remain recoverable in private clone Git.
- `cs init --descriptor` uses an explicit desktop handoff; `cs setup` checks
  workspace, engine identity, preparation evidence, memory and agent tools.
  Preparation counts do not prove reply quality or mailbox credential validity.
- Workspace instructions live in stamped `AGENTS.md`; `CLAUDE.md` is a one-time
  bootstrap. Claude Code, Codex and OpenCode share canonical skills.
- Cross-mailbox history spans configured profiles and read mailboxes. Incomplete
  evidence refuses applicable sends; `send_first` remains deliberately ungated.
  Sent/All Mail owns message-existence evidence; the engine owns judgement.
- General role routing remains opt-in through `CS_LLM_ROUTE`; the send guard
  can use a direct classifier. `cs memory` reports the ten-store memory map.
- The untagged working tree adds `cs draft-send <full-engine-draft-id>` as the
  canonical interactive path for contextual mail. It approves one exact engine
  draft ID, verifies the engine recorded `status=sent`, and remains denied to
  headless execution. Stamped guidance reserves Gmail and other ambient mail
  connectors for review rather than sending engine-owned drafts.

## Unresolved

- No customer trunk mutation or real SIP authentication/call was part of release
  validation. Telephone-number association and PBX configuration remain separate.
- The six reported disagreements between `cs unanswered` and Sent evidence remain
  undiagnosed. Repair the engine verdict or sweep window, not a parallel judgement.
- Review-latency criteria 2–4 lack fixture gates for verdict corrections and
  round-trip/message bounds; historical engine LLM latency is not remeasured.
- `cs unanswered --all-buckets` can exit 3 after unreadable mail without stderr;
  the stamped skills do not explain that outcome.
- Paid agent-tick/live draft behavior, including an `evidence_incomplete` refusal,
  remains outside the read-only FULL harness. Outbound sourcing has instruction
  tests but no demonstrated agent-behavior proof.
- Historical clone observations of send posture and ambient provider credentials
  need checks in their owning environments. Interactive skills cannot revoke
  ambient permissions. MrCall preparation backlog needs normal engine updating.
- Secondary-account onboarding remains separate from the released mint command.
- The contextual-send command is not released or installed in maintained clones.
  A Gmail send performed outside the engine can still leave its mirrored engine
  draft stale; exact reconciliation belongs in the engine and is not designed.
- The Café 124 audit currently sees 5 Gmail drafts and 61 engine drafts, paired
  into 63 logical rows. Three Gmail rows pair with engine drafts; two exist only
  in Gmail. Existing pairing is inferred from thread/recipient, and Gmail-only
  rows carry no body into review. See the active exact-draft-identity plan.

## Next

1. Implement the exact-draft-identity plan, then release and roll out the
   canonical send and reconciliation changes after clone verification.
2. Diagnose unanswered-mail disagreement and close evidence/latency gaps.
3. Complete secondary-account onboarding when requested; replace internal
   verification terminology exposed by `cs update` with operator-facing language.


## 2026-09-14 — Snapshot before Vonage production adoption


- **Latest release tag: `v0.45.0`. Current HEAD status: untagged.** These
  sentences are parsed by `tests/test_release_consistency.py`; preserve their
  wording. Release, push and operational clone upgrades require explicit
  authorization and the release procedure's verification gates.
- Workspace instructions are stamped into `AGENTS.md`; `CLAUDE.md` is a
  one-time bootstrap. Claude Code, Codex and OpenCode share canonical skills.
- The engine owns mail classification, task judgement and company memory.
  Shared company memory exists in the companion engine implementation;
  `cs setup` checks its availability through `memory.status`; both maintained
  operational clones passed this read during the authorized release verification.
- `cs memory` reports the ten-store map. Outbound sourcing instructions require
  memory first and a second source when memory is empty. Their runtime semantic
  effectiveness is still a verification gap below.
- Cross-mailbox history uses profile accounts and declared read mailboxes.
  Unreadable evidence causes applicable send gates to refuse; `send_first`
  remains deliberately ungated. The engine remains authoritative for judgement,
  while Sent/All Mail remains the dedup source.
- Provider routing is partial: the send guard can use a direct classifier;
  general role routing remains opt-in through `CS_LLM_ROUTE`.
- Both maintained clones now run the public `v0.44.0` tag. Their locks rebuild
  independently; read-only FULL comparisons found no material regression.
  Existing crontab and clone-specific deny rules were preserved, and temporary
  upgrade pauses removed. The release record identifies remaining harness drift.

**Vonage connection.** The integrated candidate adds clone-scoped provider
configuration, account inspection, preview/authorized SIP provisioning and
public ACL additions. Publication and deployment are in progress under the
[authorized rollout plan](execution-plans/2026-09-14-vonage-production-rollout.md).
The current production pin remains v0.44.0 until each upgrade is verified.

**Workspace setup.**

`cs init --descriptor PATH` selects an explicit desktop handoff, reuses that
selection for mailbox settings and credentials, and distinguishes creation,
installation and optional login outcomes. Login requires the engine to confirm
the configured UID and signed-in state.

`cs setup [--json]` checks workspace files, mailbox configuration, expected engine
identity, preparation evidence, company memory and external-agent executables.
Missing old-engine evidence stays unverified. Completed preparation requires
all three agent prompts and no pending memory processing. Processing counts do
not prove reply quality; mailbox credential validity and agent login are not
probed. Auth can refresh local caches; no business mutation is initiated.

Full local gates pass, including an isolated generated workspace, installation
of changed source into its own environment and a controlled local WebSocket.
The published v0.43.0 release includes these commands and guarded `login --mint`,
refresh-cache invalidation and closed cron stdin. Both operational clones prove
engine identity and shared-memory access. 124 is ready; MrCall has fourteen
messages awaiting preparation at the release check. Evidence lives in
[the delivery plan](execution-plans/2026-09-10-desktop-workspace-setup.md).

**Shared written projects.** Project documents move from
clone `docs/projects/` folders to revisioned company-engine storage, separate
from entity blobs. The work includes explicit import, checkout/save and selective
reads. The public v0.44.0 tag is installed in both maintained clones with independent
lock-only proofs. The hosted engine contains six 124 projects (28 documents) and
four MrCall projects (23 documents); independent downloads match source hashes.
Original folders are archived byte-exactly in the private clone Git histories
(124 `abd48c8`, MrCall `3f53462`) and removed from their working trees. A second 124 owner sees all
six shared projects. FULL comparisons have no unexplained regression. The
[brief](briefs/2026-09-10-shared-project-memory.md) and
[plan](execution-plans/2026-09-10-shared-project-memory.md) own current acceptance.

## Unresolved

- An operator report dated 2026-09-08 found six disagreements between
  `cs unanswered` and Sent evidence. It remains undiagnosed; resolve the engine
  verdict or sweep window rather than adding a parallel kernel judgement.
- Review-latency brief criteria 2–4 still lack fixture gates for the reported
  verdict corrections and round-trip/message bounds. Historical operator runs
  also reported substantial engine LLM latency; no new timing was measured.
- `cs unanswered --all-buckets` can exit 3 after a mailbox-read failure without
  stderr, and the stamped skills do not document that outcome.
- End-to-end observation of a draft-only tick encountering `evidence_incomplete`
  remains outstanding. The historical live gate also compares variable LLM prose
  and clock-dependent state; its reproducibility defect remains open.
- Outbound sourcing is tested as rendered instructions, not demonstrated agent
  behavior. Interactive skills cannot revoke ambient session permissions.
- Historical clone notes identify a mismatch between documented send posture
  and observed cron state, plus reliance on an ambient provider credential in
  another clone. These require deliberate checks in their owning environments;
  neither condition was re-observed or changed here.
- Secondary-account migration remains separate from the released mint capability.
  Automated FULL does not establish paid agent-tick or live draft behavior;
  the external harness still needs its obsolete rate-cap and cron assumptions
  updated. MrCall preparation backlog requires the normal engine update flow.

## Next

1. Complete secondary-account onboarding when requested and repair obsolete
   external-harness assumptions; the kernel rollout and lock proofs are complete.
2. Diagnose unanswered-mail disagreement and close the evidence/latency gaps.
3. Replace internal verification terminology still exposed by `cs update` with
   operator-facing language; promote clone-specific tools only under rule two.


## 2026-09-10 — snapshot before workspace-setup reconciliation

The following snapshot is preserved verbatim. Deployment and clone observations
are historical reports, not checks performed during workspace-setup development.

---
doc_baseline_commit: dd7b873579c9203b39bc04afdc2542a4d0e7b593
doc_baseline_date: 2026-09-08
---

# Active Context — cs-kernel

&lt;!-- doc-scope:start --&gt;
Scope: the volatile state of this kernel — the tag in force, what each clone
actually runs, and what is still open. Durable rules live in
[`AGENTS.md`](../AGENTS.md), per-tag detail in [`CHANGELOG.md`](../CHANGELOG.md),
and pruned narrative in [`active-context-archive.md`](active-context-archive.md).
&lt;!-- doc-scope:end --&gt;

## State now

- **Latest release tag: `v0.42.0`. Current HEAD status: untagged.** These
  sentences are parsed by `tests/test_release_consistency.py`; keep the wording
  and change only the values. Every published tag has a CHANGELOG entry with
  its re-test tier. Releasing, pushing, or upgrading a clone still requires the
  operator's explicit approval.
- **`v0.42.0` (2026-09-08, MINOR, static tier)**: a clone's charter is
  rendered into `AGENTS.md`; `CLAUDE.md` is a one-time bootstrap (`@AGENTS.md`)
  the kernel writes when absent and never re-stamps or ledgers, so a
  documentation harness that manages it is never reported as drift. The legacy
  `AGENTS.md -> CLAUDE.md` symlink is retired at write time on both stamping
  paths, the bootstrap lands only once `AGENTS.md` is a regular file, and a
  ledger-proven, untouched kernel default is superseded once. Brief and plan:
  `docs/briefs/2026-09-08-clone-harness-v8-shape.md`,
  `docs/execution-plans/2026-09-08-clone-harness-v8-shape.md`.
- **`v0.41.0` (2026-09-08, MINOR, FULL tier)**: the review-latency and
  engine-exit-code work of 2026-09-07/08 plus the three review fixes of gate
  51; all gates green at the tag. The engine defect behind the `cs ask`
  overflow on one clone is fixed and DEPLOYED (`mrcall-desktop` `2af67a5`,
  all five units restarted 15:41 UTC; meta-repo
  `docs/known-issues/2026-09-08-engine-chat-prompt-unbounded.md`).
- **The deployed mrcall-desktop engine is `2af67a5`** (deployed 2026-09-08
  15:41 UTC). All five `zylch-server@` units run it and serve
  `settings.get_secret`.
  Engine deployment means checkout HEAD plus restarted processes, never a pull
  alone.
- **The memory map is live on both clones.** `cs memory` (read-only,
  `--json`) prints the ten memory stores — authority, read/write surfaces,
  resolved location, presence or reachability. The membership rule and the
  store set live in charter § 10 (`templates/project/AGENTS.md.j2`); gate 48
  holds verb ≡ § 10 with no count literal. The engine row reports the RPC
  endpoint plus one of four probe verdicts, never a filesystem path — proven
  `reachable` against the real engine on both clones at the `v0.40.0`
  collaudo, and headless-under-the-cron-deny-set on `124-cs`.
  [Work trace](execution-plans/2026-09-03-memory-layer-map.md) (completed).
- **Two sourcing rules bind every outbound message.** Memory is the first source
  for any fact that will appear in one — not only entity facts — and an empty
  search obliges a second source rather than a derivation. They are stated once
  in `cs/templates/partials/outbound-fact-sourcing.md.j2` and included by
  `AGENTS.md.j2` § 9, `cs-triage-mail` § 2b and `cs-campaign-tick`. `cs-review`
  is not a host: it composes nothing and inherits them by reading `AGENTS.md`.
  The read path is `cs ask`; `cs chat` is denied to the cron. The rules ship
  abstract, because a concrete value correct in one country is inherited as
  false everywhere else.
- **Contact history is cross-mailbox everywhere — the human verbs and every
  send gate.** The fan-out reads profile accounts (credential from the engine
  handover) plus manifest-declared mailboxes (app passwords in
  `CS_READ_MAILBOX_PASSWORDS`, plain IMAP, strictly parsed). A mailbox that
  cannot be read is `unreadable`, never absent; a send gate meeting one
  refuses, names it, and mutates nothing; a `ready` draft row carries its
  incomplete evidence inline; the dossier verdict keys off "ever". Proven live
  on `124-cs` including fail-closed under a real authentication refusal.
  `send_first` stays deliberately ungated.
  [Work trace](execution-plans/2026-09-01-contact-history-across-mailboxes.md).
- **Both maintained clones declare, install and run `v0.42.0`** (2026-09-08,
  static tier: `cs --version`, one `cs whoami` and the stamped-file diffs on
  both; no cron tick inside either update window; both `requirements.txt` pin
  the tag). The tag is not yet on GitHub, so both venvs were installed from
  the local checkout; anything that rebuilds a venv from `requirements.txt`
  before the push fails. The CHANGELOG operational-pin marker carries the
  sign-off. `mario124-cs` (`/home/mal/124/mario124-cs`) is pinned at `v0.35.0`
  in the pre-`v0.42.0` shape; its tree has no commits and no remote, so that
  clone's own history starts whenever its operator makes it start.
- **The provider-routing seam is partial.** The send guard can call a direct
  classifier through `cs/worker_llm.py`; general `role=` routing remains opt-in
  through `CS_LLM_ROUTE`. Kernel-owned LLM work must stay fixed-output and
  company-neutral.

## Development workspace setup

The untagged development tree adds explicit `cs init --descriptor PATH`,
selected-profile mailbox handoff, truthful install/login outcomes, and
`cs setup [--json]`. Setup uses identity, preparation and memory read RPCs;
missing old-engine evidence stays unverified. Its email counts describe memory
processing, not reply quality. Agent executable presence does not verify agent
login. No new permission entries, versions, releases, or operational clone
upgrades accompany this work. [Delivery plan](execution-plans/2026-09-10-desktop-workspace-setup.md).

## Unresolved

- **`cs unanswered` disagreed with the Sent-archive evidence on six contacts**
  in a `124-cs` operator tick (2026-09-08 17:48 UTC, kernel `v0.41.0`): it
  listed three contacts whose last message had been answered and omitted
  three who were waiting. Reported by the tick's own review, not yet
  reproduced or diagnosed; the verb's answer comes from the engine's
  `needs_reply` judgement and the operator's screen, so the disagreement is
  either an engine verdict or a sweep window, not a kernel re-derivation.
- **Criteria 2–4 of the review-latency brief have no gate**: the three verdict
  corrections are proven by identical live counts across three runs, not by a
  fixture world; the round-trip and message bounds are unasserted.
- **`cs unanswered` exits 3 on a failed mailbox read with nothing on stderr
  under `--all-buckets`**, and no stamped skill documents that code.
- **One collaudo leg remains unobserved on both clones**: a draft-only campaign
  tick meeting an `evidence_incomplete` refusal end-to-end. Ticks run and pass,
  but with healthy credentials no refusal occurs, so the leg discharges only at
  a real credential failure or a deliberately injected one. Recorded in each
  clone's own active-context.
- **`mrcall-cs/docs/owner-actions.md` records a stopped-sends posture that is
  not current** — its two send crons were live before and after the upgrade
  window, and no `~/.mrcall-cs/CS_PAUSE` file exists. That file records the operator's own posture decision, so it is his
  to reconcile, not the kernel's.
- **The outbound sourcing rules are proven as rendered text, not as behaviour.**
  Gates hold that they appear once per surface and that no fourth surface can
  paste them in unnoticed. Whether a session actually reaches memory before
  composing needs a live engine and has not been exercised.
- **Interactive review has an ambient-permission boundary.** A rendered skill
  can contain no mutation path and can stop before repair, but it cannot revoke
  tools already granted to the surrounding Claude Code session. Hard isolation
  would require a separate restricted process and a different operator flow.
- **`mario124-cs` can consume an undeclared provider credential.** Its own env
  carries no provider key, but an ambient `ANTHROPIC_API_KEY` can make
  `llm_available()` true interactively and absent under cron.
- **A `/cs-operator` run is dominated by engine LLM latency** — about four
  minutes measured; `cs ask` and per-candidate `draft-reply` scale with count.
- Public-release onboarding on a fresh machine remains unverified. The development
  setup gate stamps an isolated workspace, installs the changed source into its
  own environment, and checks login/readiness against a controlled local engine;
  this does not prove public tag installation or live provider authentication.
- The collaudo `live` gate remains red-by-default because it diffs LLM prose and
  clock-dependent state. The meta-repo harness backlog owns that defect.
- **Shared company memory is decided, not built.** The product brief
  (meta-repo `docs/briefs/2026-09-05-shared-company-memory.md`, review-approved)
  lands in `mrcall-desktop`; the kernel's only follow-up, when it ships, is the
  engine-memory row's authority prose in `cs/memory_report.py`.

## Next

1. Observe the outstanding collaudo leg — a draft-only campaign tick meeting an
   `evidence_incomplete` refusal — at a cron cycle where one occurs.
2. Replace internal `re-collaudo` wording still exposed by `cs update` with
   plain operator language.
3. Promote reusable attachment-reading and scheduling pieces only when a second
   clone needs them, per the rule of two.

## 2026-09-08 — pruned at the v0.41.0 consolidation

Replaced in the living context by the `v0.41.0` state; kept verbatim.

- **Both clones declare, install and run `v0.40.0`** (2026-09-05, verified on
  the installed package, locks proven by solo-install, FULL collaudo green on
  both under their `CS_PAUSE` windows). The CHANGELOG
  operational-pin marker carries the sign-off. `mario124-cs`
  (`/home/mal/124/mario124-cs`) is pinned at `v0.35.0`; its tree has no commits
  and no remote, so that clone's own history starts whenever its operator makes
  it start.
- Next: FULL collaudo on both clones, then tag `v0.41.0` and re-pin them.

## 2026-09-04 — pruned at the memory-map consolidation

Stable behaviour shipped across v0.31.0–v0.36.0, each with its own CHANGELOG
entry; kept here rather than in the living context, which tracks what is
moving.

- **The open-work sources are intentionally different facts.** `cs unanswered`
  is a conversation-level, Gmail-Sent-anchored candidate sweep; the engine owns
  reply/automatic classification and its task ledger; `cs review` reconciles
  drafts, tasks, human takeovers, out-of-band closures, campaigns, and the last
  scheduled run. Gmail answers whether a message exists; the engine answers
  what kind of message it is.
- **Draft freshness is recomputed at review time.** `overtaken` and `superseded`
  are Gmail signals, `settled` is the engine's verdict, `ready` means only that
  none fired. Draft deletion is a named human action; the cron denies both
  draft-retirement paths.
- **The `cs-review` skill adjudicates attention.** It builds a
  conversation/task/draft ledger, reads full current threads, requires one of
  five explicit verdicts per candidate, and puts only positive-evidence
  `act_now` rows in the main agenda. Its work trace is
  [`execution-plans/2026-08-28-attention-agenda.md`](execution-plans/2026-08-28-attention-agenda.md).

## 2026-09-02 — pruned at the v0.37.0 consolidation

Stable behaviour with its own charter entry; kept here rather than in the living context, which tracks what is moving.

- **Two human-only ledger verbs remain distinct.** `cs handled` records work
  resolved outside email; `cs escalated` records a still-open contact taken over
  by a named human. Both remain visible and both are denied to the unattended
  operator.

## 2026-09-01 — settled by v0.34.0, pruned at the v0.37.0 release

Recorded here when it stopped carrying operational value: the behaviour is stable and documented in its own release entry.

- **`cs init` discovers engine identity and mailbox credentials.** It selects a
  matching mrcall-desktop descriptor, reads the mailbox password through
  owner-authenticated `settings.get_secret`, and falls back to a prompt only
  when the engine cannot provide it.

## 2026-09-01 — superseded by the v0.36.0 release

These claims were replaced when `v0.36.0` published the skills-only migration
together with the outbound-fact sourcing rules. Relocated verbatim from
`active-context.md`, grouped under their original sections.

### State now

- **All operator workflows are now project-scoped skills in the source tree.**
  `.claude/skills` is canonical; `.agents/skills` and `.opencode/skills` resolve
  those same bytes. Fresh renders have ten skills and no command directory;
  `cs update` retires the exact five command-era Claude/OpenCode paths and
  home-global Codex prompts while preserving unrelated files. The 43-gate suite
  and all ten independent skill validations are green. This work is untagged;
  its completed trace is
  [`execution-plans/2026-08-28-agent-skills-only.md`](execution-plans/2026-08-28-agent-skills-only.md).
- **Clone pins and installed packages are aligned only for `mario124-cs`.** On
  2026-08-28, it declares and runs `v0.35.0`. `mrcall-cs` still declares
  `v0.32.1` while its venv reports `0.35.0`; it must not be described as
  pinned-and-running one version until declaration and environment agree and
  are re-tested.

### Unresolved

- **The attention agenda is released but not yet live-operator verified after
  upgrade.** `mario124-cs` now declares and runs `v0.35.0`; the generated review
  skill still needs a read-only run against its live mailbox.
- **The skills-only migration is implemented but unreleased.** Its disposable
  `mario124-cs` proof passed without touching the real clone; publishing the
  MINOR release and upgrading the clone remain separate explicit actions.

### Next

1. Publish the skills-only MINOR release when authorized; the operator will
   perform the real clone upgrade separately.
2. Upgrade each clone when its operator chooses, run the release's static +
   live read-only re-test, then verify the real mario124 review against its
   live mailbox.
3. Reconcile each clone's declared pin with its installed package, then run the
   required re-test only after the operator explicitly requests the upgrade.

## 2026-08-28 — narrative pruned from `State now` at the v0.31.0 consolidation

Relocated verbatim from `active-context.md`; the binding constraints stayed
there, the mechanism detail and the tale of how each fact was learned moved
here.

From the `cs unanswered` bullet: "The unit is the thread, joined on
`References`/`In-Reply-To`/`Message-ID` already being FETCHed (`v0.25.0`); the
engine's `emails.needs_reply` decides whether a settled thread's last message
owes an answer, so a closing courtesy prints in its own section instead of as
work (`v0.26.0`). [...] charter invariant 4, *the engine is authoritative for
what it owns; when it is wrong, fix the engine*, was written from this."

From the deployed-engine bullet: "which the docs claimed for a day it was not.
[...] all five `zylch-server@` units restarted 2026-08-26 15:18–15:19 UTC, and
`cs rpc emails.needs_reply '{"thread_ids": []}'` answers
`{"threads": {}, "asked": 0, "note": null}` instead of `-32601 Method not
found`."

From the clone matrix: "Each `requirements.lock` [...] was installed ALONE
into a fresh `uv venv` rather than assumed to. **Re-pinning a clone is the
operator's own move unless he asks for it** — stated twice on 2026-08-21,
after a `cs update` overwrite cost him a hand-authored `manifest.toml`.
`124-cs`'s re-pin commit is separate from a same-session commit that only
catches its git history up to the `v0.27.0` it was already running (CHANGELOG
has the detail); an unrelated business-dossier edit on `124-cs` predates this
release and is untouched."

From the poisoned-ledger bullet: "A stored checksum may still fail to describe
its file — the manifest holds ONE value per path and answers both 'did the
template change' and 'did the clone change' with it — but no run can now leave
such an entry silently: the 'template unchanged' fast path reads the clone
file, restores it when it is missing, and lists it when it differs. [...] so
`docs/ARCHITECTURE.md`'s 'Kernel pin' row re-renders instead of being typed."

From the multi-provider bullet: "`cs/send_mail.py:162` → `send_guard.check` →
`evaluate` → `judge_register`, reached only on the **model-composed** send
path (`body_md is not None`), never on a fixed-template one. [...] — do not
infer this from the packaging, which is how this file carried the wrong answer
for a day. `ROLE_FAMILIES` (`v0.9.6`) resolves CLASSIFIER to `@glm` on
OpenRouter; Anthropic direct keeps `@claude-sonnet`, not served there."

## 2026-08-26 — two `Unresolved` items closed, verified against the code

Relocated verbatim from `active-context.md`. Both were still listed as open
when they had already been fixed.

**The `cs update` conflict amnesia is fixed in `v0.22.0`**: declining an
overwrite now restores the OLD stored checksum (`cs/project_update.py:627` and
`:630`), so the conflict is offered again on the next run. What survives is the
poisoned ledger on a clone that declined BEFORE that tag — `mrcall-cs`
`docs/ARCHITECTURE.md` — which is in `State now`.

**The duplicate declarations are gone**: `cs config` run inside each clone on
2026-08-26 ends with `No setting is declared in more than one place.` on BOTH.

- **`cs update` asks about a template conflict ONCE and then forgets it for
  ever.** `cs/project_update.py:528` records the newly rendered checksum into
  `file_checksums` before any branch runs, so declining the overwrite (or
  hitting the no-tty default, which keeps the local file) still stores "the
  clone is in sync with this render". On the next run the `rendered_checksum
  == old_tpl_checksum` short-circuit at `:535` skips the file entirely and the
  operator is never asked again — the clone keeps a stale template-owned file
  with no way for `cs update` to notice. It bit both clones at the `v0.14.0`
  re-pin: each kept a `campaigns/README.md` that was one release behind AND
  still carried an untranslated Italian sentence. Recovering it needed the
  stored checksum to be forced back to the clone file's own hash so the
  "unmodified, safe to overwrite" branch would fire. The fix is to record the
  rendered checksum only when the render is actually WRITTEN, and to keep the
  previous value when the operator declines.
- **`cs config` reports duplicate declarations on BOTH clones and nobody has
  acted on them**: 11 on `mrcall-cs`, 9 on `124-cs` — the same value written
  into `~/.<slug>-cs/.env` and `manifest.toml`. They agree today and the env
  layer wins in every case, so nothing is broken; the point is that two
  repositories of truth for one value eventually disagree, and on `124-cs` one
  of the duplicates is `cs_triage_mode` itself. Deleting the losing
  declaration is an operator decision (which of the two he wants to keep), so
  the 2026-08-24 re-pin reported them and changed neither.

## 2026-08-26 — the v0.12.0 … v0.26.0 arc, tag by tag (superseded by CHANGELOG.md)

Relocated from `active-context.md`, with the outside correspondents’ addresses and quoted acknowledgement replaced by neutral descriptions. The source had again accumulated a
release-by-release narrative that `CHANGELOG.md` owns properly. The
present-tense summary of what the surface IS now lives in `State now`.

- **Latest release tag: `v0.26.0`. Current HEAD status: untagged.**
  `v0.26.0` stops `cs unanswered` showing a closing courtesy as work. The
  judgement — *does this message need a reply* — was BUILT IN THE ENGINE
  (`zylch/utils/reply_need.py`, RPC `emails.needs_reply`, mrcall-desktop
  `1139da2`) rather than guessed here, because it is a judgement about what a
  person meant, in four languages, and a gratitude keyword list in `cs/` would
  have been a second source of truth drifting from the engine's. The kernel
  asks once per sweep (`cs/engine_view.settled`) and only ever moves a row into
  its own printed section, with the engine's own reason on the line. It keeps
  its own precondition: a verdict can re-label only a conversation Gmail says WE
  answered. An out-of-band `handled` record is no longer expired by a thank-you
  — the record is dated against the contact's newest message that actually owes
  something, which is what put one customer back on the queue
  the morning after a phone call closed the case. Live 45-day queue: headline 11 → 11
  byte-identical, *answered then they wrote again* 22 → 9, new *closing
  courtesy* 11; at 90 days the headline is 30 → 30 and another customer’s request
  stays at 71d. Against an engine without the method the verb degrades to
  exactly the `v0.25.0` reading and says so. FULL tier.
  `v0.25.0` makes `cs unanswered` read CONVERSATIONS instead of addresses, and
  ask the ENGINE what kind of message something is instead of re-deriving it
  from IMAP headers. Three rules the engine settled months ago now reach the
  sweep: our own auto-acknowledgement is not an answer (it was closing a
  customer's four product questions 17 seconds after he asked them, and had
  hidden him for 70 days), an inbound autoresponder is not a customer waiting,
  and a conversation we already answered — the one a closing acknowledgement lands
  on — is not the same job as one nobody has touched. The queue keeps every row
  and re-labels: `open` / `answered, then they wrote again` / `automatic, per
  the engine`. The charter gains the rule behind it — **the engine is
  authoritative for what it owns; when it is wrong, fix the engine** — in the
  kernel AND in the clone template, so a clone inherits it. FULL tier: it
  touches `gmail_archive`. `v0.24.0` makes `/cs-review` the ONE command an operator types when he sits
  down: `cs config` (the switch and the triage mode, read rather than inferred
  from a log tail), `cs unanswered --days 45 --crm` (the support queue, with
  customers as their own group via the CRM port), `cs --version` + `git log`
  (the pin actually installed, and what changed), a digest of
  `docs/owner-actions.md`, per-draft uids and the out-of-band records — paid
  for by a campaign block that had become 31 identical `[engaged]` rows. Its
  tone rule is a gate, not a preference: the kill-switch is the operator's
  standing decision and appears exactly once, as neutral state, with no alarm
  and no suggestion to lift it (gate 36). FULL tier — the operator's primary
  surface. `cs config` also gained the `system_senders` section.
  `v0.23.0` lets a `CS_SYSTEM_SENDERS` entry be an fnmatch pattern, because a
  bounce daemon's sending host rotates per message and an exact list is stale on
  the next bounce; the same matcher (`cs/addr_match.py`) now reads the
  `do_not_contact` table, which had kept comparing exactly and would have made a
  wildcard suppression quieten the queue while outreach still went out. FULL
  tier — the failure class is "a rule hides a real customer's mail".
  `v0.21.0` changes no code: it drops the clone index template to 162 rendered
  lines, moves its mechanism prose to `docs/ARCHITECTURE.md` § How it works,
  and deletes three passages that recounted history rather than describing the
  system. `v0.22.0` fixes `cs update`: declining an overwrite no longer
  advances the stored checksum, so a declined conflict is offered again
  instead of vanishing. Both are static tier.
  The `v0.9.x` train (2026-08-21) rebuilt the operator-facing surface. What each
  tag did is in `CHANGELOG.md`, not here — static tier through `v0.11.1`;
  `v0.12.0` (2026-08-23) removed the `RATE_CAP` send quota from the code;
  `v0.13.0` (2026-08-24) adds `cs config`, `cs draft-delete` and `cs handled`,
  puts `handled` in the cron wrapper's deny set, lets
  `[campaigns].excluded_campaign` hold more than one campaign, and finishes the
  `RATE_CAP` removal in the templates; `v0.14.0` (2026-08-24) makes a FINISHED
  campaign deliver nothing on any of the five send paths, enforcing
  `[pack].status` and the new typed `[pack].ends_on`. Those three are FULL
  re-collaudo. `v0.15.0` (2026-08-24) touches no `cs/` code: it cuts the
  stamped clone index from 290 to 187 lines so a clone's own doc gate passes
  again, and adds `docs/sessions/` to this repo's `.gitignore` and to the
  clone template's — **static tier, and the suites were waived by the
  operator, not run**. `v0.16.0` (2026-08-24) takes one company's operational
  facts out of the project templates — the `company/` prose slots are now
  instructions rather than the mother clone's own internals — extends the grep
  gate to the bare brand and adds a shape contract on those slots, and makes
  `company/**` create-if-missing so `cs update` never prompts about authored
  prose again; **static tier, suites waived by the operator, not run**.
  `v0.17.0` (2026-08-24) finishes that job on the last file that needed it:
  `docs/ARCHITECTURE.md` is generated all the way down, and the section it used
  to declare "NOT stamped" moves to the new `company/clone-notes.md` slot —
  **static tier, suites waived by the operator, not run**. `v0.18.0`
  (2026-08-24) makes `manifest.toml` the list of knobs that exist: six stamped
  fields nothing read are gone (`[knobs].dry_run`, `[knobs].autonomous`,
  `[repo].kernel_version`, `[skills]`, `[extensions]`,
  `[campaigns].posture_note`), and the three the code reads on every tick —
  `system_senders` and both send-guard knobs — are stamped for the first time.
  `founder_sweep_enabled` and `platform_env_path` were proposed for the same
  cut and KEPT, because what `cs config` reports for them is true.
  **Static tier, suites waived by the operator, not run.** `v0.19.0`
  (2026-08-24) makes the SMS send endpoint a kernel default, so
  `[sms].enabled` is the whole switch and `cs init` can no longer emit an SMS
  configuration that cannot send — **FULL tier by what it touches (`sms.py`,
  `campaign.py`, and send capability itself); the suites were waived by the
  operator and NOT run, so this tag shipped without the collaudo its own tier
  calls for.** `v0.20.0` (2026-08-25) adds `cs escalated`: the sibling of
  `handled` that says NOT resolved — still open, still owed an answer, but a
  named human has personally taken the contact over, so the machine stops
  offering them as work and no campaign path delivers to them. Every surface
  that hides them also prints them, aged; the cron denies the verb in all six
  command-text spellings, taking the wrapper's deny set from 34 to 40 entries.
  **FULL tier by what it touches (the campaign delivery paths and the
  permission surface).** `v0.8.0` remains the recorded tag→0.7.1 exception
  (object pinned immutable).

## 2026-08-21 — correction: the LLM path was never fully "unwired"

`active-context.md` claimed for weeks that the multi-provider LLM path was
"unwired — behavior-neutral for a clone until one call site opts in",
reasoning only about the `role=` / `CS_LLM_ROUTE` routing seam. A doc-critic
pass found the send guard's register judgment
(`cs/send_guard.py::judge_register` → `worker_llm.classify`) is a direct
provider call on the model-composed send path, gated by `llm_available()`
alone. The claim was materially wrong about when a clone spends provider
tokens. First repair inverted the send path (said "fixed-template" where the
code gates precisely the model-composed one) and was corrected in the same
session. The present-tense fact now lives in `State now`.

## 2026-08-21 — the v0.9.x arc, tag by tag (superseded by CHANGELOG.md)

Relocated from `active-context.md`, which had accumulated a release-by-release
narrative that `CHANGELOG.md` already owns properly:

`v0.9.4` clears the maintainer-facing noise from `cs update`'s output
(`--verbose` now owns the "left alone" notices). `v0.9.3` fixes `cs update
--check`, which still recommended the manual three-step upgrade v0.9.2 had
just replaced. `v0.9.2` makes `cs update` genuinely one command (the offer's
install used `python -m pip`, absent from uv-made venvs), exempts
`manifest.toml` from the overwrite flow, and stops the empty-diff conflict
prompt. `v0.9.1` added the `cs init` install offer (one y, venv+install done)
on top of `v0.9.0`'s session-surface release (`/cs-review` merge, `cs-`
prefix, `/cs-cron` `/cs-campaign` `/cs-help`, the `cs update` release offer,
human `cs whoami`, wizard slug + derived pin default, uvx quick-start).
Static tier throughout.

Shipped in `v0.8.0`/`v0.8.1` (MINOR, new CLI surface; static tier): `cs
init` writes `~/.<slug>-cs/.env` itself (getpass for the mailbox password,
`FIREBASE_WEB_API_KEY` from the Step-0 descriptor, `CS_ACCOUNTS` from the
accounts registry; never overwrites, EOF-safe, 0600) — gate 24; the README
quick-start cut to size, install snippets resolving the newest tag
dynamically (a literal `cs-kernel@vX.Y.Z` in README is now a gate failure);
the wizard's clone-pin default follows the operational pin.

Both live clones were re-stamped in place as the v0.9.0/v0.9.1 surface was
built (2026-08-19/21: renamed commands, new workflows, checksums), so their
re-pin changes no stamped file — it makes the installed CLI match the
surface they already carry.

## 2026-08-16 — v0.7.1 release: a tag must install as the version it claims

`v0.7.1` (commit `57c2caf`, 2026-08-16, pushed) fixes a package that
installed under the wrong number — `v0.6.1` and
`v0.7.0` were both tagged without bumping `pyproject.toml`, so a clone
pinned at either reports `0.6.0`, including from the `cs --version` that
`v0.7.0` adds. The release gate now checks `git show <tag>:pyproject.toml`
against every tag; writing that check surfaced the same drift at `v0.4.0`
and `v0.5.0`, all four recorded in `TAG_VERSION_EXCEPTIONS` because a
published tag is immutable and a recorded mistake beats a hidden one.

## 2026-08-16 — v0.7.0 release: the three things a newcomer reaches for

`v0.7.0` (commit `79d8ea3`, 2026-08-16) adds the three things a newcomer
reaches for and does not find: a root `cs --version` (it used to exit 2
with a usage dump), `cs login` auto-selecting the descriptor whose uid
matches the configured identity instead of offering a menu in which every
other entry is refused after the fact, and `cs update --check` / `--pin`
so a clone can learn a newer kernel tag exists without a hand-edit — with
no auto-bump, because requirements.txt is the operator's pin. Re-collaudo
declared **STATIC, both clones**: the first release under the amended
charter rule (tier decided by what the release touches, not by the semver
digit) — nothing here touches a send path, the auth boundary, a manifest
field or a permission byte. Deliberately NOT in it: the report-language
manifest field, reverted under the rule of two (both clones are Italian,
so no company needs the knob yet).

## 2026-08-16 — v0.6.1 onboarding-path patch

`v0.6.1` (commit `f75969e`, 2026-08-16) is the onboarding-path patch an
adversarial UX review forced: rendered files under `bin/` are created 0755
by both `cs init` and `cs update` (every clone ever stamped had a mode-0644
cron wrapper, so the documented crontab entry failed SILENTLY), an
unreachable engine prints one actionable line instead of a
`ConnectionRefusedError` traceback (catching `ConnectionError`, never
`OSError` — whose `FileNotFoundError` subclass would misreport a missing
file as an unreachable engine), the stamped templates stop shipping
`desktop.example.com` / "this is the mother clone" / unguarded `none`
adapter bullets / references to the non-existent `cs-template` and
`copier`, and the README documents `cs login`, the desktop app and its
daemon, troubleshooting, and the Gmail prerequisite. Three new gates
(20-22). The clones are NOT re-pinned to it yet — the operational pin
below is still `v0.6.0`.

## 2026-08-16 — both clones re-pinned to v0.6.0, FULL collaudo signed

Both clones were re-pinned to `v0.6.0` on 2026-08-16 and signed in live with
the new auth: `cs login` for the primary mailbox plus
`cs --account <name> login` for each configured secondary, each account
holding its own session file (mode 0600, per uid). FULL collaudo signed the
same day on both — the RED gates were the three declared deltas (help tree,
per-uid session paths, stamped auth-chain paragraph) plus live diffs that
were root-caused as non-regressions: engine-authored prose over identical
items, and `campaign_pending` losing its `send_sms` entries purely because
that branch is gated on `local_hour >= sms_hour` (18:00 Rome) and baseline
and candidate straddled it. Baselines re-frozen on both (cs-collaudo
`20e8785`); that live gate is RED-by-default by construction and the fix is
filed in `hb/docs/harness-backlog.md`. Operators remain paused on both
clones.

## 2026-08-16 — pin matrix at v0.6.0, operators paused (superseded by the v0.7.1 re-pin)

| Clone | Declared | Locked | Installed | Collaudo |
|---|---|---|---|---|
| `mrcall-cs` | `v0.6.0` | `v0.6.0` (commit `0d75ea6`) | `0.6.0` | full — signed 2026-08-16 |
| `124-cs` | `v0.6.0` | `v0.6.0` (commit `0d75ea6`) | `0.6.0` | full — signed 2026-08-16 |

The kernel runs per-invocation from each clone's venv (no long-running kernel
process). The provider side — the engine RPC contract the signed closes need —
is the mrcall-desktop daemons, deployed at `d239e5f` on 2026-08-03. Both
operators remain PAUSED (`CS_PAUSE`); revival is a separate operator action.

## 2026-08-15 — v0.6.0 auth release (Firebase refresh-token exchange)

The auth release (tag `v0.6.0`, commit `0d75ea6`, 2026-08-15) moves auth to a Firebase
refresh-token exchange via the Secure Token API: the vendor-only
service-account file leaves the mint path entirely, `cs login` reads the
profile descriptor the mrcall-desktop app writes at sign-in, and sessions
are stored PER ACCOUNT UID (`refresh_token-<uid>.json` / `id_token-<uid>.json`)
so `cs --account <name>` keeps working across logins. `cs --help` finally
lists `init`/`update`/`login`. FULL collaudo signed on BOTH clones
2026-08-16: permission bytes byte-identical, the three declared deltas being
the help tree, the per-uid session paths and the stamped auth-chain
paragraph (cs-collaudo `20e8785`). Do not move any released tag.

## 2026-08-09 — v0.5.2 release (`cs` console script + onboarding-wall fixes)

The previous release (tag `v0.5.2`, commit `7c4933c`, 2026-08-09) ships the `cs` console script
with the permission surface finished around it — deny sets enumerate six
command-text spellings (24-entry cron block, settings 65/7), placement-aware
gate — plus the customer-onboarding wall fixes (public install URLs, handled
`ConfigError` for unconfigured verbs, EOF/^C-safe `cs init`, release-tracking
wizard defaults), the reviewed-literals registry replacing the regex-law
charter grep, and the new `cs update` semantics (requirements.txt is
operator-owned; security-critical templates apply with a `*.local-bak`).
All 17 gates green at that tag (19 at v0.6.0).

## 2026-08-04 — v0.5.2 candidate — EOF-safe `cs update`

- The two `cs update` conflict prompts resolve a closed stdin (EOFError) to
  the declared keep-local default instead of crashing mid-run; the decision
  is printed. Gate 16 (`tests/test_project_update.py`) proves the real
  `python -m cs update` subprocess path with `stdin=DEVNULL` against a
  manufactured conflict. Not tagged; `v0.5.1` remains the latest release.
  Static re-collaudo at the next re-pin.

## 2026-08-04 — resolved watch items and completed steps

- ~~Both clones sit on `v0.4.5`~~ — RESOLVED 2026-08-04: `v0.5.1` released and
  both clones re-pinned with full collaudo (matrix above).
- ~~`cs update` crashes (EOFError) on a conflict prompt when stdin is not a
  tty~~ — FIXED on main 2026-08-04 (v0.5.2 candidate, gate 16): EOF resolves
  to the declared keep-local default and the decision is printed. Ships to
  clones at the next tag + re-pin (static tier).
- ~~Tag the corrective `v0.5.1`~~ — DONE 2026-08-03 (`b2f07b2`, gates green at
  the tag, pushed). `v0.5.0` never moves.
- ~~Re-pin both clones to `v0.5.1` with FULL collaudo~~ — DONE 2026-08-04,
  one clone at a time, `mrcall-cs` first (matrix above; probe closes verified
  live on both engines).

## 2026-08-01 — v0.5.1 corrective candidate — release truth gate

- Package metadata, changelog, active context and README guidance are checked by
  the release-consistency gate in `tests/run.sh` — repo files plus local git
  refs, no network. Latest release and current HEAD are separate facts, so a
  docs-only commit does not manufacture release drift.
- `v0.5.0` now documents the send-guard/draft-warning behavior and full
  re-collaudo tier instead of pointing at ephemeral agent reports.
- `cs tasks close` now signs the provider call as `actor="operator"` and sends
  a non-empty audit reason. This shape requires the engine RPC contract at
  `677e319` plus the follow-up close-history repair `1367e71` — both deployed
  to the five live daemons 2026-08-03, so the provider side is live. Rollout
  stays engine first (done), kernel second, paused operators last.
- Tagging procedure the release gate imposes: the release commit itself must
  already claim `Latest release tag:` + `Current HEAD status: tagged as` for
  the new vX.Y.Z, so the gate is red in the gap between that commit and the
  tag — commit, tag immediately, then verify the 15 gates AT the tag. The
  first post-tag commit flips the HEAD status back to untagged prose and pins
  the new tag's commit id in `IMMUTABLE_TAG_TARGETS`
  (`tests/test_release_consistency.py`); the anchor cannot ride the tagged
  commit because its own id does not exist yet.
- This section records working-tree intent only; it must not be described as
  tagged, pushed, installed or live before those actions are separately approved.

## 2026-07-30 — Gates all green (12/12 at v0.4.0, first time since v0.3.0)

Gate 1 (zero company literals) was red at every tag since `v0.3.0`. The fix
turned out to need **no new manifest fields**: the offending paragraph already
had `{{ engine_ws_url }}` available and simply never used it. Pulling that
thread exposed the real size of the problem — the operator's first name in 20+
places across the project templates, his personal mailbox as a search example,
a real customer's name in an incident note, and a `… | reject(…) | first`
expression in four templates that **crashed `cs init` under StrictUndefined
for any single-account clone**. All purged/fixed. Two new enforcements:

- Gate 1's pattern now also matches the operator's name and mailbox (the
  pattern documented in `CLAUDE.md` must be kept in sync with it).
- **Gate 12** (`tests/test_template_render.py`) renders all project templates
  (29 today; the test rglobs, no hardcoded count) with
  `cs init`'s own jinja env (StrictUndefined) in single- AND multi-account
  shapes, and sweeps the RENDERED output for literals — the source grep
  cannot see a literal the template engine assembles.

`tests/test_llm_client.py` (91 assertions, offline, hermetic — it neither
fetches the live catalog nor touches the operator's real cache file) runs as
gate 11 and includes the routing-seam tests: no `role=` never reaches the
worker even with the opt-in set; `role=` without the opt-in never reaches it
either.

## 2026-07-28..30 — v0.4.0 — multi-provider LLM + template literal purge

The kernel can now make its own LLM calls, with the provider and model as
configuration. Built in the `feat/multi-provider-llm` worktree, adversarially
reviewed (a subagent review produced 7 confirmed findings — all fixed and
re-verified), and verified end-to-end the way a clone runs it: clean venv,
`pip install "cs-kernel[llm]"`, real billed calls through both OpenRouter and
Anthropic direct.

- **`cs/model_catalog.py`** — the catalog is FETCHED, not hardcoded:
  `GET /v1/models` (no key) gives ids, ship dates and real prices for ~357
  models; 17 curated **families** (`@glm`, `@claude-opus`, …) resolve to a
  product line's newest member at call time. Disk cache (24 h TTL, atomic
  write), stale-cache fallback, static offline snapshot last; a corrupt cache
  reads as a missing cache. A hand-written model list was measurably wrong
  within eight days (three superseded ids, one price off 37%).
- **`cs/model_config.py`** — `Provider`/`Tier`/`Role` (one role:
  `CLASSIFIER`), `MODEL_<ROLE>` → `MODEL_<TIER>` → tier-family default
  (LEAD `@claude-opus`, WORKER `@claude-sonnet` — moving a role to a cheaper
  model must be EARNED by a measurement on that role's real task),
  `resolve_spec()` (dotted OpenRouter versions normalized to Anthropic's
  dashed form for the direct wire — `claude-haiku-4.5` 404s there, verified
  live 2026-07-30), `llm_env()` endpoint
  resolution over the same env chain as `Settings`, host-based (never
  substring) provider detection, `CS_LLM_PROVIDER=custom` without a base URL
  refuses to resolve (a config typo must not send a gateway credential to
  Anthropic's host).
- **`cs/llm_client.py`** — provider-correct auth header, `""` base_url
  normalization, unchosen credential nulled post-construction,
  `text_of()` raises on `stop_reason=="max_tokens"` BEFORE extracting text.
- **`cs/worker_llm.py`** — `call`/`complete`/`classify`;
  `DEFAULT_MAX_TOKENS=2048` sized for reasoning-model *thinking*, not the
  answer (at 64, two of seven A/B candidates truncated on all 61 items);
  `LLMConfigError` raised pre-send when a gateway-style id meets the
  Anthropic-direct wire.
- **`cs/rpc.py::chat(role=)`** — the routing seam. A ROLE-DECLARED call is
  served directly by the configured provider iff `CS_LLM_ROUTE=direct`
  (default: engine, unchanged). An empty `allow_tools` is deliberately NOT
  the signal: `cs draft-reply` and campaign composers also run tool-free and
  write customer-facing words, which stay on the engine (charter §4).
  `CS_LLM_ROUTE=engine` is the kill switch; direct-path errors are LOUD, no
  silent engine fallback. Engine response shape preserved verbatim.
- **`cs llm` verb group** — `show` / `models` (family, newest id, ship date,
  real price, what it is for) / `set` (validates the family before writing;
  refuses without a manifest slug) / `test` (one real round trip,
  `max_retries=0`).
- **Dependency:** `anthropic>=0.107` as the optional extra `cs-kernel[llm]`,
  imported lazily.
- **Nothing calls the new path yet.** No kernel call site passes `role=`, and
  `CS_LLM_ROUTE` defaults to the engine — v0.4.0 is behavior-neutral for a
  clone until it wires one call site (one argument) and opts in via env.

**Model choice, measured (2026-07-28, corrected 07-30):** A/B on the LIVE
classification task (`giada.py::_verdict` in the batch-2 campaign: 4-field
verdict with calendar date resolution, real prompt captured by monkeypatch,
61 real replies, engine baseline, hand-adjudicated gold, scored through the
clone's own `parse_verdict`). Recommendation **`MODEL_CLASSIFIER=@glm`**
(z-ai/glm-5.2): ties the engine's accuracy on the calls both completed
(56/58 each), zero unagreed schedule writes (the engine has one — a brief
acknowledgement interpreted as an immediate migration request), answered 61/61 where the engine's transport
failed 3, 3.1 s vs 33 s median, $1.17/1k calls. Per-token price does NOT
rank per-call cost (deepseek-v4-pro: 2.8× cheaper per token, 1.8× dearer
per call — it thinks in 434 tokens). Full record with per-item tables:
meta-repo `docs/briefs/2026-07-28-multi-provider-llm-ab.md` (quotes customer
mail; never enters this repo).


## 2026-10-14 — superseded provenance deployment snapshot

- The [protected operator protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  has genuine three-job natural completion, correct real reply/draft and no-send
  evidence. Overall acceptance remains FAILED/unsigned: post-reply authority and
  observer bindings are incomplete. The [provenance repair](execution-plans/2026-10-13-scheduled-reply-provenance.md)
  preserves explicit automation intent and requires an origin-only current-authority
  gate before SMTP, complete Sent References and verified automation headers.
  Kernel source checks pass; engine integration and fresh acceptance remain pending.


## 2026-10-14 — superseded installed-source binding

  contextual bindings still refuse unsupported engines. Source digest `1cbf6d3…`
  is distinct from public metadata/pins.


## 2026-10-14 — superseded pre-R6 snapshot

- The [protected operator protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  has genuine three-job natural completion, correct real reply/draft and no-send
  evidence. Overall acceptance remains FAILED/unsigned: post-reply authority and
  observer bindings are incomplete. The [provenance repair](execution-plans/2026-10-13-scheduled-reply-provenance.md)
  preserves explicit automation intent and requires an origin-only current-authority
  gate before SMTP, complete Sent References and verified automation headers.
  Source checks and independent engine activation pass; both ordinary clone
  packages now contain the approved caller. Fresh complete cron acceptance remains pending.


## 2026-10-14 — superseded pre-M4-source status

  clarifies current authority and complete inspection; implementation is pending.


## 2026-10-14 — superseded pre-r7 acceptance snapshot

- The [protected operator protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  remains FAILED/unsigned. Historical r5 produced the correct reply/draft and
  three natural jobs, but failed post-reply authority. The latest genuine r6
  completed all six MrCall phases naturally without reply or draft: it kept a
  transient UNKNOWN hold despite later complete normal authority and skipped a
  middle receipt range. Café/signup did not run; cleanup and source preservation
  pass. The [reviewed workflow repair](execution-plans/2026-10-13-scheduled-reply-provenance.md)
  clarifies current authority and complete inspection; source checks and fresh
  source review pass; shared workflows and both ordinary packages are adopted.
  Both hosted origin engines and ordinary caller packages are independently
  verified active; fresh complete cron acceptance remains required.


## 2026-10-14 — Pre-cleanup runtime snapshot

- The [protected operator protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  remains FAILED/unsigned. Latest genuine r7 completes all three jobs naturally,
  delivers the correct MrCall reply and Café draft/no-send, and verifies ACK/no-loop.
  It still fails final authority: the engine's own Sent source is unavailable,
  so post-reply projection is UNKNOWN and held. Cleanup, exact source preservation
  and durable tested-candidate retention pass. The [workflow repair](execution-plans/2026-10-13-scheduled-reply-provenance.md)
  and both ordinary packages are verified adopted; the engine source comparison
  remains under bounded diagnosis. Historical r5/r6 failures are retained.



## 2026-10-14 — Pre-cleanup runtime snapshot

The two hosted ACTOR engines are independently verified active and advertise
integer capability 1.


## 2026-10-14 — Before ordinary checkpoint failure

- The [protected operator protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  remains FAILED/unsigned pending fresh FULL. The latest genuine r7 has correct
  reply, draft/no-send, ACK/no-loop and natural terminals, but failed final Sent
  authority. The reviewed IMAP deadline cleanup repair is now independently
  verified active on six own-baseline runtimes. An authenticated read of the same
  r7 Sent source now returns complete AUTOMATIC evidence and NORMAL/unheld root
  authority. Qonto is preserved. This proves the repair, not acceptance of r7.
  Both ordinary kernel packages remain verified at `9857f1bb…`; the fresh combined
  runtime/test binding review is approved. New complete operational acceptance
  and documentation closure remain required. Historical failures are retained.


## 2026-10-14 — Before successful integrated acceptance

- The [protected operator protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  remains FAILED/unsigned pending fresh FULL. The latest genuine r7 has correct
  reply, draft/no-send, ACK/no-loop and natural terminals, but failed final Sent
  authority. The reviewed IMAP deadline cleanup repair is now independently
  verified active on six own-baseline runtimes. An authenticated read of the same
  r7 Sent source now returns complete AUTOMATIC evidence and NORMAL/unheld root
  authority. Qonto is preserved. This proves the repair, not acceptance of r7.
  Both ordinary kernel packages remain verified at `9857f1bb…`; the fresh combined
  runtime/test binding review is approved. New complete operational acceptance
  and documentation closure remain required. Historical failures are retained.
  Fresh r8 remains FAILED/unsigned: Café ordinary discovery omitted the original
  after successful provider receipt/admission, so the owned test was aborted.
  Cron, processes, enrollment cleanup and exact source preservation are verified.
  A current read-only inlet/body check passes; the original omitted-stage cause
  is unverifiable. The driver must stop before paid jobs on checkpoint failure.



## 2026-10-14 — Superseded acceptance obligations

- Optional [complete discovery transport](execution-plans/2026-10-13-operator-discovery-proof.md)
  is source-approved and narrowly integrated. Historical genuine clipped-native
  joins retain their exact earlier hashes; controlled real-CLI exit-0/3 stress
  cases are software evidence. Final combined-source native execution and full
  model inspection remain required. Canonical guidance is installed in both
  clones through all three host paths; permissions and company rules are preserved.

- [Bounded review reads](execution-plans/2026-10-13-bounded-review-assignment-reads.md)
  use concurrent read-only RPC batches with unchanged assignment validation.
  Source and semantic comparison checks pass. Actual read-only reviews on both
  clones pass; final integrated acceptance remains open. There is no universal
  90-second whole-review guarantee.

- [Scheduled email intake](execution-plans/2026-10-13-scheduled-mail-intake.md)
  and actionable notices are source-approved and installed through the reviewed
  [hosted override](execution-plans/2026-10-13-hosted-kernel-repair-adoption.md)
  in both ordinary clone interpreters. The [compatible caller](execution-plans/2026-10-13-released-email-caller-compatibility.md)
  restores released chat/scoped-draft/exact-ID send contracts; explicit new
  contextual bindings still refuse unsupported engines. The current source digest
  is `9857f1bb…`, distinct from public metadata/pins; the preceding compatible
  snapshot `1cbf6d3…` remains historical evidence. The bootstrap reads primary tasks before
  triage; fresh genuine cron acceptance remains required.

- The local [operator-notice candidate](execution-plans/2026-10-13-operator-actionable-diagnostics.md)
  identifies evidenced provider/account failures and concrete repairs. Local
  checks pass; installed adoption and real notice delivery remain separate.

- Integrated checks pass, including the three exact approved guidance changes
  and all unknown-edit, identity and authority refusal cases. Fresh combined
  review and final actual-source acceptance precede operational certification.

- The final genuine MrCall reply, Café draft/no-send, actual acknowledgement/no-loop,
  signup policy result, natural terminals and cleanup remain mandatory acceptance.
  Publication/adoption and native Gmail edit/send preservation are not established.

## Next

1. Finish integrated checks and consumer selection, freeze participating sources,
   then run the genuine three-job acceptance with independent provider readback.
2. Close documentation and separate final review against actual outcomes; preserve
   tested-source evidence and any post-closure release-proof limitation explicitly.
3. Publish/adopt only after explicit publication authorization, with native Gmail
   preservation unverified and automatic reconciliation off.


## 2026-10-14 — Superseded verification state

current hosted development FULL passes; closure remains in progress.


## 2026-10-14 — Superseded verification state

Source integration tests pass; installed clone latency and complete operational
acceptance still require the plan's live checks.


## 2026-10-14 — Superseded verification state

Local source checks pass. Historical genuine joins retain their original source
hashes; final combined-source operational acceptance remains a separate gate.


## 2026-10-14 — Previous authority-recovery failure

Genuine R6 remains FAILED: later complete authority existed, but the operator kept
the old hold and skipped a receipt range. Current native hosted acceptance passes as recorded below.


## 2026-10-16 — state before V8 activation

  The [assignment recovery](execution-plans/2026-10-15-ordinary-assignment-recovery.md)
  is source-approved and installed on both clones and six engines; current
  projections recover all three captured Café cases, including PROVA and recipient
  routing. V5 remains inactive: current read-only checks find six legitimate human
  holds, five deadline failures and one reply-source failure in the twelve captured
  MrCall scopes. Current native-input composition replays pass all 1077 retained
  finance receipts without a paid call; actual operational acceptance is pending.

## 2026-10-17 — Before ordinary V11 thread-root failure

- The [assignment recovery](execution-plans/2026-10-15-ordinary-assignment-recovery.md)
  V11 projection is active on six company engines; both clone interpreters use
  the reviewed scheduler and reader override. Current finance/Stripe/Qonto,
  voice/MCP resources, permissions, budgets and public pins are preserved.
  Provider reads have finite 120/150/180-second bounds and a 3600-second bulk
  budget. Other read methods retain their 60/90-second defaults.
  The captured 27-root native replay passes all 54 original and two canonical
  observations, with zero technical errors and all 56 children reaped in 403.981
  seconds. The fresh strict ordinary V11 case is running; healthy end-to-end
  delivery remains pending its independent result. Prior failures remain failures.

## 2026-10-18 — Before lossless runtime adoption

  V14 remains the last strict ordinary result: FAILED. MrCall reply receipt and
  signup passed; Café's historical chat cause remains unproven. Café has reviewed
  safe symbolic chat diagnostics. Its one guarded draft attempt has independent
  engine/Gmail acceptance: one draft, exact identity/body/thread, correct result
  and no send. That is not full scheduled or signed exact-candidate acceptance.
  Joint ordinary acceptance awaits the separately owned MCP/workflow compositions.
  Evidence: `/home/mal/.local/share/ordinary-assignment-recovery-resume/`.




## Native inventory EOF framing

Both normal clone installations use the reviewed117-file EOF candidate
`38ba43b9d777172f15a2411b7326487849a6978019554ac4b0a776108b21200f`.
The readable UTF-8 view has no optional final LF. The already mandatory envelope
contains the initial literal page plan, using standard ASCII JSON/space escapes
that preserve every decoded value and command. Its pages have no trim-sensitive
wire bytes. View commands use counts1..8192, UTF-8/non-whitespace boundaries,
maximum8064-byte advance and at least128-byte overlap. No advancing plan means
compact capture refuses before artifact creation and full raw inspection remains.
Optional progress shares the same plan and grants no coverage. Actual native
results remain unmodified and exact; no byte, schema, authority or action waiver.

Independent installed offline checks pass on both normal interpreters, including
constructed real-dd/multipage/trimming/negative controls, Settings and incomplete
export refusal. Historical V23 remains FAILED and unsigned after an authorized
structural stop; its original raw result and unknown terminal cost are preserved.
Historical replay proves the framing correction without new model/provider calls;
it does not establish new native/Café/provider behavior or USD4 feasibility.
The plan stays active pending separately authorized ordinary acceptance and final
closure. No public release, engine, permission, budget or scheduler change.

## 2026-10-25 — Pre-adoption release state

- Canonical release alignment targets the next unused MINOR, `v0.54.0`. Recovered
  source and immutable-byte verification have focused approval; two-clone FULL,
  publication and public-tag adoption remain required. Installed file overlays
  are prohibited. The [release plan](execution-plans/2026-10-25-canonical-release-alignment.md) owns actual gates.

  Both maintained clones pin public `v0.52.0` at `3c0e78c`; active repair layers
  remain owner-held. Public `v0.53.0` is the isolated Stripe-only release; adoption is pending. MrCall's lock-only rebuild, authenticated identity and scoped
  read-tier checks pass. The shared operational sign-off stays at `v0.51.0`.
  Historical FULL evidence and the red July harness remain separately retained.

## 2026-10-25 — Candidate before native FULL outcome

- Local immutable `v0.54.0` and its clean built package are installed on both
  maintained clones. All 158 package files equal the tag; the source suite also
  passes at the tag. Public publication, FULL and final adoption remain open.
  Installed file overlays are prohibited. The [release plan](execution-plans/2026-10-25-canonical-release-alignment.md) owns actual gates.

## 2026-10-25 — Failed54candidate before55freeze

- Local immutable `v0.54.0` and its clean built package are installed on both
  maintained clones; all 158 files equal the tag and the at-tag source suite passes.
  Current FULL failed on MrCall before fixture response/draft generation: required
  discovery inventories were absent. Café's tick did not run. Publication remains
  blocked by this gate; no paid retry is underway. Installed overlays are prohibited.
  The [release plan](execution-plans/2026-10-25-canonical-release-alignment.md) owns evidence and remaining delivery.

## 2026-10-25 — Candidate before55native outcome

- Both maintained clones run the clean immutable `v0.55.0` local artifact at
  `f446dee`; all158files match the tag. The source suite passes before and at the
  tag; actual identities, locks and installed-only preflight pass on both clones.
  The retained54FULL failed on schema drift. Typed optional Gmail-draft fields
  and attributable pre-capture diagnostics now have real CLI and blind proof.
  Native55FULL, public provenance and final closure remain pending. No installed
  overlays or automatic source-incident closure are used. The [release plan](execution-plans/2026-10-25-canonical-release-alignment.md) owns delivery.


## 2026-10-25 — Pre-terminal57 snapshot

---
doc_baseline_commit: baa9b0d7245089c1d046fe67860165746bb19148
doc_baseline_date: 2026-10-11
---

# Active Context — cs-kernel

<!-- historical-doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- historical-doc-scope:end -->

## State now

- **Latest release tag: `v0.57.0`. Current HEAD status: untagged.** Both maintained
  clones run the same clean local57 package at `e3e8799`; all158files, actual
  installed48-hook/progress/capture controls, identities and lock-only rebuilds pass. Strict56 FULL
  was interrupted after genuine hook progress proved its validator incompatible;
  no successful FULL or public provenance is claimed. The shared operational sign-off
  stays51. Existing tainted environment backups remain outside clone repositories.
- The installed57 candidate supports one exact native hook progress duplicate
  only with its matching successful final and expands private capture to4MB.
  Progress grants no inspection. Automatic inventory delivery has48bounded slots. The original production snapshot reconstructs43parts; the later genuine56prefix
  validates with the repaired reader and preserves actual paired context. Genuine57native retention, affordability and BOTH-clone FULL remain required. Publication is authorized; no waiver is
  authorized. The [release plan](execution-plans/2026-10-25-canonical-release-alignment.md)
  owns the bounded trial, immutable release and both-clone adoption obligations.
- Both clones use DEBUG-first logs and ten-minute private filesystem collection.
  Supervisor decisions retain safe checks, causes, counts and correlation links;
  interactive source-corroboration diagnostics preserve the parser's held behavior.
  [Log-driven diagnosis](log-diagnosis-workflow.md) requires independent malfunction
  detection and a supported cause/investigation route for every incident. Historical
  missing causes remain unknown. `cs-diagnose` is manual-only; technical SMTP,
  scanners and off-host watchdogs remain disabled. See [operational logs](operator-observability.md).
- [Interactive review/send completion](execution-plans/2026-10-22-interactive-send-completion.md)
  retains scoped source and installed proof; fresh ordinary autonomous acceptance
  is open. Exact-ID send preserves assignment, source and dedup guards.
- [Exact draft lifecycle](draft-lifecycle.md) provides owner/full-ID provider
  mirrors, exact retirement and Sent recording. Automatic reconciliation is off;
  native Gmail browser/mobile/API edit/send preservation remains unverified.
- The [protected fixture protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  retains historical signed R9 acceptance for its exact candidate. Current release
  composition requires fresh FULL; prior success and retained complete bytes do
  not establish current model inspection or customer-service reliability.
- [Runtime controls](operator-runtime.md) separate scheduled Claude, engine generation
  and direct classifiers. Both clones retain configured USD4 fallback budgets;
  MrCall has its own primary launcher. CS_PAUSE blocks new guarded ticks, not
  running Claude or engine work. Required phases, full inventory, selected-root
  fresh reads and effect-time guards remain independent obligations.
- [Assignments](task-assignment.md) use engine-owned signed authority and scoped
  drafts. Six hosted company engines retain reviewed assignment repairs; Qonto
  stays excluded. Support and Mario share the approved support company space;
  private tasks/mail remain isolated. Gmail Sent/All Mail remains dedup truth.
- [Standing instructions](execution-plans/2026-10-07-cs-instructions-skill.md)
  distinguish legacy clone-file authoring from managed Desktop authority. Managed
  changes require human Desktop confirmation; scheduled sessions cannot publish
  rules or substitute unavailable published procedures with local copies.
- [Shared memory](briefs/2026-09-10-shared-project-memory.md) and finance/legal
  workflows are engine-owned. The [thin client](execution-plans/2026-10-16-authenticated-legal-client.md)
  supports protocol2, direct start, cross-owner refusal and complete artifact
  retrieval. Maintained clones use the thin route; preserved local legal skills
  remain outside discovery. Fresh ordinary and final closure are separate.
- Stamped AGENTS owns workspace rules; CLAUDE is its one-time bootstrap. Three
  hosts share canonical skills. Company files, Café pricing and authored help
  remain clone-owned. The [bootstrap name candidate](execution-plans/2026-10-11-bootstrap-name.md)
  uses `cs-bootstrap` and `company/other-systems.md`, preserving old authored data.
- Stripe's canonical skill covers reads, fixed payment links and explicitly
  requested payment-method portal sessions. Support exposes the live capability;
  native model selection and separate [integration closure](execution-plans/2026-10-24-stripe-payment-method-link.md)
  remain open. [Provider guides](provider-connections.md) own other integrations;
  Faire authenticated use and its adapter remain unverified.

## Unresolved

- Engine draft creation received HTML-escaped RFC identifiers and correctly hit
  its exact-thread guard. The canonical narrow adapter fix passes24 real guarded
  storage tests and source review, preserving owner/root/header checks. The operator authorized the controlled two-actor restarts after disclosure.
  Both immutable family updates are active and their complete source/unit
  inventories are independently verified; peers and Qonto remain unchanged.
  Genuine57 FULL and public adoption remain pending.

- Current release requires the reviewed engine RFC-encoding fix deployment,
  genuine BOTH-clone FULL, publication and public Git
  installation/lock verification. Failed candidates stay failed and immutable.
- [Assignment recovery](execution-plans/2026-10-15-ordinary-assignment-recovery.md)
  retains failed V27 and separate permission/ordinary-acceptance obligations;
  earlier V14 and later successful Café draft evidence certify only their cases.
- OpenCode diagnosis omitted-incident selection and fresh conditional-instruction
  reading have helper/distribution tests, with qualified native coverage.
- Native Gmail edit/send preservation, wide dossier latency and live unanswered
  parity retain their existing owners. Incomplete authority holds named threads.
- The [contextual-email guard](execution-plans/2026-10-08-contextual-email-assignment-guard.md)
  remains undeployed. Explicit newer bindings require stronger policy; released
  compatible workflows retain their guards and separate launcher limits.
- Engine/classifier failover, live SIP/customer trunks, PBX and secondary-account
  onboarding remain separate. Factory update/help vocabulary retains known debt.

## Next

1. Complete the bounded capacity repair's installed/native and strict FULL gates.
2. Publish the new immutable release and verify supported adoption on BOTH clones.
3. Finish documentation/final review with actual evidence and preserved failures.
4. Continue manual `cs-diagnose`; require native Gmail proof before reconciliation.


## 2026-10-25 — Source-evidence repair transition

- Engine draft creation received HTML-escaped RFC identifiers and correctly hit
  its exact-thread guard. The canonical narrow adapter fix passes24 real guarded
  storage tests and source review, preserving owner/root/header checks. The operator authorized the controlled two-actor restarts after disclosure.
  Both immutable family updates are active and their complete source/unit
  inventories are independently verified; peers and Qonto remain unchanged.
  Genuine57 FULL failed on historical assignment-source evidence after successful
  reply generation and delivery. That retained failed case contains SOURCE_UNAVAILABLE
  and SENT_REPLY_NOT_SYNCED;24other human holds are legitimate. Actual
  namespace probes identified stale source References and a missing genuine peer
  Sent source. Reviewed maintenance changes only the support References field
  and inserts the one peer source; unrelated data and schedules remain unchanged.
  Genuine authenticated affected-root reads now retain complete reply evidence
  and legitimate human-verification holds; fresh whole-inventory health is pending. Original
  exception origins remain lost; public adoption and strict FULL remain pending.

- Current release requires fresh whole-inventory technical health after
  source-evidence repair, genuine BOTH-clone FULL, publication and public Git
  installation/lock verification. Failed candidates stay failed and immutable.


## 2026-10-25 — Historical native composition acceptance

The115-file producer/configuration was jointly adopted and independently read
back. V19 then failed on technical review observation: the native process emitted
a genuine success result, but review3 lacks complete inventory evidence. No signed
ordinary PASS exists; V18's zero-result Café failure remains immutable.


## 2026-10-27 — Retained pre-successor66.1 checkpoint

- **Latest release tag: `v0.66.0`. Current HEAD status: untagged.**
  Both clones execute immutable66; all159files, ordinary/isolated imports and
  local lock-only rebuilds match. Source and exact-tag suites pass. Strict FULL66
  is running; service restoration and public provenance remain unverified.
  The [release plan](execution-plans/2026-10-25-canonical-release-alignment.md)
  owns acceptance. Additional verification is limited to40USD with unchanged
  per-job limits; failed65 and uncertain charges remain retained.

## 2026-10-28 — Before the scheduled executor migration

---
doc_baseline_commit: baa9b0d7245089c1d046fe67860165746bb19148
doc_baseline_date: 2026-10-11
---

# Active Context — cs-kernel

<!-- historical-doc-scope:start -->
Scope: current source capabilities, untagged development and unresolved work.
Durable rules live in the [kernel charter](kernel-charter.md), release history in
[`CHANGELOG.md`](../CHANGELOG.md), and dated operational observations in
[`active-context-archive.md`](active-context-archive.md).
<!-- historical-doc-scope:end -->

## State now

- **Latest release tag: `v0.66.2`. Current HEAD status: untagged.**
  Both clones still execute verified immutable66. FULL66 failed after exact native
  inventory delivery passed; no draft/send ran. The successor repairs the exact
  held-read rendering mismatch and makes future inventory overflow explicit.
  Support-engine authority has retained installed CLI proof; successor kernel
  adoption and fresh genuine BOTH FULL remain pending in the
  [follow-on plan](execution-plans/2026-10-27-native66-authority-recovery.md).
  Native66 recorded2.9881246USD; engine/classifier costs remain separately unknown.
  Additional verification is limited to40USD with unchanged per-job controls.
  Failed candidates, uncertain charges and public-provenance obligations remain.
- Both ACTOR runtimes and the personal-mailbox peer execute reviewed immutable preserved
  source families, verified by all439/459/355 package files and authenticated
  owner/PID/source bindings. Canonical source is655b167; the other three peers
  and Qonto retain their previous source families with refreshed process identities.
  A historical Git family label
  alone does not establish the deployed baseline.
- Desktop's four reviewed consumer files match canonical `d9e0361`; the exact66
  policy passes guarded/native activation and both actual actor/instruction
  preflights. Genuine strict BOTH FULL remains required. Forecast-based phase
  skipping is not proved budget exhaustion; uncertain costs/effects stay retained.
- Shared-deadline finalization reserves time inside the existing allowance.
  First-cause and native phase/cost diagnostics retain scope and causal links;
  historical overruns remain unexplained. Current ordinary acceptance is separate.
- The exact missing Sent source for the staff member’s personal mailbox is repaired through scoped native maintenance.
  Prior data is preserved; reconstructed auto-updating remains disabled. Recurring
  ingestion history stays unknown; the release plan owns source/data evidence.
- Both clones use DEBUG-first logs and ten-minute private filesystem collection.
  [Log-driven diagnosis](log-diagnosis-workflow.md) requires malfunction detection
  and a supported cause/investigation route for each incident. `cs-diagnose` is
  manual-only; technical SMTP, old scanners and off-host watchdogs stay disabled.
  [Operational logs](operator-observability.md) retain safe counts, failed checks,
  primary causal links and known exception origins without granting replay authority.
- Automatic inventory uses48bounded hooks with8000-character preferred parts
  and the original whole7000partition for Unicode-heavy input,4MBprivate
  capture and one exact
  progress duplicate paired with its successful final. Complete native inspection,
  whole inventory and effect-time source/authority checks remain independent.
  The source successor emits a single explicit overflow notice with complete
  paging instructions, and preserves capacity counts/run references in failed
  supervisor notices. Focused real-process/ordinary-surface checks and integration
  pass; installed verification and whole-service acceptance remain separate.
- [Runtime controls](operator-runtime.md) separate scheduled Claude, engine and
  direct classifier spending. Both clones retain USD4 fallback soft budgets;
  MrCall uses its own primary launcher. CS_PAUSE prevents new guarded ticks,
  not running Claude or independent engine work.
- [Assignments](task-assignment.md) use engine-owned signed authority and scoped
  drafts. Six company engines retain reviewed repairs; Qonto stays excluded.
  Support and a staff member’s personal mailbox share the approved company space while private mail/tasks stay
  isolated. Provider Sent/All Mail remains dedup truth.
- [Interactive completion](execution-plans/2026-10-22-interactive-send-completion.md)
  and [exact draft lifecycle](draft-lifecycle.md) retain scoped installed proof.
  Exact-ID sends preserve assignment/source/dedup guards; automatic reconciliation
  is off and native Gmail browser/mobile/API edit/send preservation is unverified.
- The [protected fixture protocol](execution-plans/2026-10-13-protected-operator-fixture-protocol.md)
  retains signed R9 evidence for its exact historical candidate. Current composition
  requires fresh genuine acceptance; retained bytes do not prove model inspection.
- [Standing instructions](execution-plans/2026-10-07-cs-instructions-skill.md)
  require human Desktop confirmation for managed changes. Scheduled sessions cannot
  publish rules or substitute local copies for unavailable published procedures.
- [Shared memory](briefs/2026-09-10-shared-project-memory.md) and finance/legal
  are engine-owned. The [thin legal client](execution-plans/2026-10-16-authenticated-legal-client.md)
  supports protocol2, direct start, cross-owner refusal and complete artifacts;
  maintained clones use it, with separate ordinary/final acceptance still open.
- Stamped AGENTS owns workspace rules; CLAUDE is its one-time bootstrap. Three
  hosts share canonical skills. Company files, Café prices and authored help are
  clone-owned. [Bootstrap naming](execution-plans/2026-10-11-bootstrap-name.md)
  preserves old authored data while using cs-bootstrap/company other-systems.
- Stripe reads and explicit portal requests retain their existing engine route.
  The retained engine lacks fixed-EUR Payment Link creation capability/handler;
  restored canonical instructions must STOP when that capability is absent.
  Implementing that engine feature is outside this release-alignment work.
  [Integration closure](execution-plans/2026-10-24-stripe-payment-method-link.md),
  native selection and Faire acceptance remain open.

## Unresolved

- The existing completion record refuses closure after installed workflow hash
  changes. Prior approvals and pending obligations remain retained; the installed
  protocol supplies no documented same-task migration. Baseline advancement is
  not claimed and runtime acceptance remains an independent requirement.
- Genuine strict BOTH-clone FULL, publication and public Git/lock installation
  proof remain required. Failed candidates and uncertain charges/effects are
  retained; a component read or earlier protected reply certifies no whole FULL.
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

1. Preserve immutable66, prior failed candidates and actual source/data evidence.
2. Adopt the reviewed successor repairs, pass free instruction/identity checks, then admit a changed-candidate FULL within the remaining budget.
3. Complete public provenance and public Git/lock proof after authorized publication.
4. Finish doc-end/final review and restore only owned maintenance controls.
5. Keep cs-diagnose manual.


## 2026-10-30 — prior restoration snapshot

## State now

- **Latest release tag: `v0.69.1`; Current HEAD status: untagged.** Both clones
  install this immutable tag and their package bytes match.
  Genuine sequential BOTH FULL/signup acceptance remains unmet; service is not
  restored. Latest FULL fails discovery, then local context capacity.
- Original engine projections exhaust120000ms during IMAP operations. Command
  unions consume118.94s/117.27s; original bodies/order are unavailable. Engine
  optimization requires explicit scope extension beyond the executor migration.
- Unreleased D1 diagnostics, F fail-fast and P bounded-history changes have
  independent source integration approval. F proves zero requests/tools after
  validated assignment-read failure while32 legitimate holds remain valid.
  P independently validates chronological SDK/HTTP witnesses, full inventory
  continuation and visible finite refusal without raising capacity or guards.
  Disposable installed proof now covers the exact private wheel
  `0.69.1+fp.874d68ec72d3`:166 cs files/171 non-RECORD payloads match; six controls
  pass. Independent Desktop readers preserve F rejection and validate P transport.
  All33 disposable processes are gone. This is controlled SDK/MockTransport
  evidence, not live-provider, whole-business FULL or live-clone adoption.
- The single finished suite records exit1/1487.559s with355 files unchanged.
  Its two failed groups have focused repairs: release markers pass; eight worker
  context tests pass after the exact expected D1 wording is updated. Four new
  P tests are now wired explicitly and pass without imported-test duplication.
  Both test-only adaptations are reviewed; production code is unchanged after
  the suite. This reconciled evidence is not an original full-suite exit0.
- API authority is60USD total,8USD soft and13.25USD hard per job. Current usage
  estimate22.7717082USD plus8.012607USD retained reserves leaves provisional
 29.2156848USD. Uncaptured costs and invoice verification remain qualified;
  no new paid admission is authorized by that calculation. The old15percent
  subscription stop is revoked; conserve subscription tokens.
- Failed FULL owned cleanup is verified; future ticks remain held by the exact
  owned `m5-after691-failure-hold` scheduling window. Ordinary Cafe has separately
  failed with native3.4385270USD; its captured processes are gone and no native
  effectful tool/send appears. Broader engine effects remain unverified. Require
  current identity/quiescence checks before any adoption or owned-control cleanup.


- Genuine strict BOTH-clone FULL, publication and public Git/lock installation
  proof remain required. Failed candidates and uncertain charges/effects are
  retained; a component read or earlier protected reply certifies no whole FULL.

## Next

1. Retain the exact private wheel and installed proofs for reviewed adoption.
2. Obtain explicit engine scope disposition; preserve the E blocker separately.
3. Reconcile all costs/effects and current owned controls before immutable adoption.
4. Require installed checks, genuine BOTH FULL/signup and final review. Baseline
   closure remains blocked; public push requires explicit authority.
