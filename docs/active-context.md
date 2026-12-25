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

- **Latest release tag: `v0.80.0`; Current HEAD status: untagged.** Both
  maintained clones pin and install the public tag at
  `1373773fbfdb72d396aa799ebb6bad1c53ac720a`. Both set
  `operator_workset_limit = 4`; FULL acceptance of the candidate passes on both
  with the documented assignment-read qualification. Ordinary cron acceptance is
  pending. With engine dev95 the scheduled pass of a clone that reads two engine
  accounts takes about 36 minutes, inside its limits. This tree prepares `v0.81.0`
  with bounded parallel assignment reads and an exact colleague-address roster.
  Timing and colleague-answer acceptance await the matching engine dev96.
  Main also contains nine independent embedded Desktop modules, covered by the
  [integration plan](execution-plans/2026-11-25-mailbox-main-integration.md).
- Four hosted engines, among them the two that the clones use, run `0.1.57.dev95`
  from the `mrcall-desktop` commit `4a4346b151c27fa1ac41ed7ad19d2736f91942f8` and
  roll back to dev94. The other three run dev94 and go to the next engine release
  directly. The way back passes on a throwaway engine.
  A person can answer the selected mail from any mailbox of the profile. The draft
  stays in the primary mailbox. `cs draft-reply` needs `person_reply: 1` and compares
  nothing with Gmail. Upgrade the engine first and roll it back last.
  [Draft contract](draft-lifecycle.md).
- The engine closes a task because its conversation is answered only in the
  step after mail sync. It requires a verified later reply and leaves the task
  open whenever closure is uncertain. An unsent draft closes nothing.
- Both clones pass live draft acceptance and real exchanges between controlled
  addresses with a foreign Reply-To, one from another sender and one from the
  clone's own mailbox: the draft, delivery and task closure pass. Outlook mail, an older participant and supplied text with Cc pass
  independent draft readback and Trash checks. [Acceptance](execution-plans/2026-12-23-person-reply-never-refused.md).
- A refused or failed scheduled read is a notice in `read-notices.json` with its
  reason and conversation when known. An effect on that conversation without a
  proven read fails the run. An effect with an unresolved target can also fail it.
  Required discovery, inventory and other checks still apply. Scheduled replies require
  `--source-id`. [Runtime contract](operator-runtime.md#source-bound-business-read-outcomes).
- Each clone's scheduled operator uses its own reviewed Claude Code 2.1.296 copy
  and the settings written by the kernel.
  [Build and settings contract](operator-runtime.md#the-scheduled-run-build-settings-and-engine-methods).
- One maintained clone runs on the Claude subscription at 06:00 UTC daily, in
  draft mode, until 30 December. A one-time cron entry at 06:45 UTC on 30 December
  restores its schedule every two hours from 06:00 to 18:00 UTC and installs
  subscription mail analysis.
- The other maintained clone runs at 06:50, 10:50, 14:50 and 18:50 UTC in draft
  mode on an API key with a cap of USD 8 per run. All campaigns are excluded.
  The signup cron line remains commented out.
- The [workset delivery plan](execution-plans/2026-12-25-more-customers-per-run.md)
  owns the first ordinary runs on the installed four-place workset: 14:50 UTC
  on 25 December and 06:00 UTC on 26 December. Neither has a verdict yet.
- The ten-minute problem collector writes the inbox on both clones. The engine log
  backlog can delay engine problems, reported as `collector-lag`.
  [Monitoring contract](operator-observability.md).

## Unresolved

- Scheduled drafting across two mailboxes uses marked reads. The joined candidate
  needs measured acceptance of independent-root projection concurrency and exact
  colleague-answer discovery on both installed clones. Human handling and watch
  reporting remain available for unresolved conversations.
  `cs unanswered --json` exits 3 when assignment authority is incomplete and lists
  held work under `human_work` in `--all-buckets`.
- The signup and win-back scripts `ext/signup_outreach.py` and `ext/winback_outreach.py`
  in the four-run clone import a module removed in kernel `v0.75.0`. Both fail and are off.
  The clone's harness backlog owns their repair and the missing human-takeover check.
- Automatic mail analysis is off on that clone.
- The [reply delivery](execution-plans/2026-12-23-person-reply-never-refused.md) is
  complete. Real certified-mail preparation remains unverified.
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

- Judge the first ordinary cron-started runs of both clones on v0.80.0.
- Time the paired dev96 and v0.81.0 candidate, verify the mirrored colleague
  roster, and judge ordinary cron acceptance after release.
- Repair log retention and the outreach scripts under their owning backlogs.
- On 30 December verify the restored two-hourly schedule and mail analysis job.
