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

- **Latest release tag: `v0.78.2`; Current HEAD status: untagged.** The `v0.79.0` workset candidate passes focused source regressions and retained-inventory replay; the fresh-environment gate stops at dependency retrieval in the restricted sandbox. The tag, clone installation and ordinary cron acceptance remain pending. Both
  maintained clones pin and install the public tag at
  `a2906edb80f4c633f298e41e8742e1217524fe14` since 2026-12-24 23:51 UTC.
  Main also contains nine independent embedded Desktop modules, covered by the
  [integration plan](execution-plans/2026-11-25-mailbox-main-integration.md).
- All seven hosted engines run `0.1.57.dev92` from the `mrcall-desktop` commit
  `a1014486bc7427059694c40fb7a5e111bc970f82` since 2026-12-25 02:44 UTC.
  A person can answer the selected mail from any mailbox of the profile. The draft
  stays in the primary mailbox. `cs draft-reply` needs `person_reply: 1` and compares
  nothing with Gmail. Upgrade the engine first and roll it back last.
  [Draft contract](draft-lifecycle.md).
- The engine closes a task because its conversation is answered only in the
  step after mail sync. It requires a verified later reply and leaves the task
  open whenever closure is uncertain. An unsent draft closes nothing.
- Both clones have live draft acceptance. Support has proof between our own addresses
  as of 2026-12-25 00:21 UTC. The Outlook-format mail has a reply prepared with
  `cs draft-reply`, sent with `cs draft-send`, verified in Sent and received. The task
  closes at the next sync at 00:19:54 UTC. Evidence is in `mrcall-desktop`, main commit
  `e0d809f0`, `docs/execution-plans/2026-12-24-draft-not-sent.md`.
- A refused or failed scheduled read is a notice in `read-notices.json` with its
  reason and conversation when known. An effect on that conversation without a
  proven read fails the run. An effect with an unresolved target can also fail it.
  Required discovery, inventory and other checks still apply. Scheduled replies require
  `--source-id`. [Runtime contract](operator-runtime.md#source-bound-business-read-outcomes).
- Each clone's scheduled operator uses its own reviewed Claude Code 2.1.296 copy
  and the settings written by the kernel.
  [Build and settings contract](operator-runtime.md#the-scheduled-run-build-settings-and-engine-methods).
- The `124-cs` scheduled operator runs on the Claude subscription at 06:00 UTC
  daily, in draft mode, until 30 December. A one-time cron entry at 06:45 UTC on
  30 December runs `scripts/after_reset_124.sh` in the `hb` repository. It restores
  the schedule every two hours from 06:00 to 18:00 UTC and installs the mail
  analysis job on the subscription.
- The `mrcall-cs` Support operator is enabled since 2026-12-25 00:26 UTC. Cron
  starts it at 06:50, 10:50, 14:50 and 18:50 UTC. It runs in draft mode on an API
  key with a cap of USD 8 per run. All campaigns are excluded. The signup cron
  line remains commented out.
- The first cron-started ticks on 25 December examine two conversations each and create zero drafts; 23 Café and 11 Support conversations are deferred.
  The [workset delivery plan](execution-plans/2026-12-25-more-customers-per-run.md) owns the candidate and next installed acceptance.
- The ten-minute problem collector writes the inbox on both clones. The engine log
  backlog can delay engine problems, reported as `collector-lag`.
  [Monitoring contract](operator-observability.md).

## Unresolved

- Scheduled drafting across two mailboxes needs a scope marker in the kernel's
  calls and a later engine release, after 30 December. The owner is the
  `mrcall-desktop` brief `docs/briefs/2026-12-24-scheduled-mailbox-scope.md`.
  Scheduled operators hold these conversations. The daily watch mail names them.
  A person can answer them.
  `cs unanswered --json` exits 3 when assignment authority is incomplete and lists
  held work under `human_work` in `--all-buckets`.
- The signup and win-back scripts `ext/signup_outreach.py` and `ext/winback_outreach.py`
  in `mrcall-cs` import a module removed in kernel `v0.75.0`. Both fail and are off.
  The clone's harness backlog owns their repair and the missing human-takeover check.
- Support's automatic mail analysis is off.
- The [reply delivery plan](execution-plans/2026-12-23-person-reply-never-refused.md)
  still records a pending final review and first-day engine spending check.
  Real certified-mail preparation remains unverified.
- The [harness backlog](harness-backlog.md) owns log retention, collector gaps,
  read receipt authentication, idle-run detection, permissions and inventory gaps.
  A fixed-template campaign can still return a previously classified reply.
  The inventory delivery hook has 64 slots and a 60-second timeout. Coverage is incomplete
  for fallback with incomplete reads, conflicting budget flags and invalid startup budgets.
- Neither clone selects the Pydantic executor. Its OpenRouter cache accounting can
  fail with `wire_usage_bucket_binding_differs`. [Private adoption](execution-plans/2026-11-01-private-fp-adoption.md)
  and [long-cache acceptance](execution-plans/2026-11-01-executor-long-cache.md) are open,
  including full acceptance on both clones, signup and publication. The external checker cannot accept the reviewed 1-hour cache and USD 95 ceiling.
  Protected inspect exceeds its 4 MiB bound. The earlier generation token is stale.
  Prior paid cohorts remain stopped.
- The [mailbox delivery](execution-plans/2026-11-23-mailbox-drafts.md) retains
  acceptance limits for uninterrupted Gmail recipient editing through SMTP, recipient
  readback of its original ordinary send, and native Mac/Windows execution and independent
  Mac signature inspection for public Desktop `v0.1.57`. The Apple agreement prevents notarization.
- The [assignment recovery plan](execution-plans/2026-10-15-ordinary-assignment-recovery.md)
  retains ordinary and permission acceptance. The [contextual-email guard](execution-plans/2026-10-08-contextual-email-assignment-guard.md)
  remains undeployed. Recurring peer evidence, native Gmail edits, wide dossier latency,
  live unanswered parity, engine and classifier failover, SIP and PBX, secondary-account
  onboarding and factory update/help debt retain their separate owners.

## Next

- Verify the next cron-started runs of both clones after reviewed v0.79.0 installation.
- Repair log retention and the outreach scripts under their owning backlogs.
- On 30 December verify the restored `124-cs` schedule and mail analysis job.
  After that, verify scheduled cross-mailbox drafting with the marked calls and
  the engine release that reads them before releasing those holds.
