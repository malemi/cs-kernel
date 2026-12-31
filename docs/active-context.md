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

- **Latest release tag: `v0.81.0`; Current HEAD status: untagged.** Both
  maintained clones pin and install the public tag at
  `9993c0551670e88689dabd9b10c1b026b1f5fbe2`. Both set
  `operator_workset_limit = 4`; FULL candidate acceptance on both with engine
  dev96 and installed identity and printed-step acceptance pass with the
  documented assignment-read qualification. The subscription clone has two roster entries mirrored to both engine accounts. The API-key clone has an empty roster.
  The kernel rollback target is `v0.80.0` (`1373773fbfdb72d396aa799ebb6bad1c53ac720a`).
  Pause and clear the roster before rollback. Use the cohort installer rollback.
  Main also contains nine independent embedded Desktop modules, covered by the
  [integration plan](execution-plans/2026-11-25-mailbox-main-integration.md).
- The first ordinary runs on v0.81.0 and dev96 (31 December) exit 0 in 26m40s
  and 13m08s respectively. Both examine four conversations. The subscription
  clone defers 41 and holds 30 roots plus two unrooted records. The API-key
  clone defers 11 and holds 20 roots plus five unrooted records.
  Review/unanswered preparation falls from 2336/1255s to 529/347s and from
  1522/491s to 144/57s respectively.
  Acceptance remains qualified ([release evidence](../CHANGELOG.md#v0810-acceptance-2026-12-31)).
  - Exact-root coverage — one answer is recognized and one conversation enters colleague review. Four original cases lack attributed answers. The observed review projection omits the recognized answer's attribution.
  - False settlement — the sole recognized answer is newer than its customer's latest recorded inbound.
  - Later mail — a later same-root message from another correspondent stays open. Same-sender reopening is unexercised.
  - Drafts and tasks — all 30 pre-roster open tasks and six identical ready drafts survive in the subscription clone; two tasks and two drafts are added. The API-key clone preserves all 45 earlier tasks and nine identical drafts and adds one draft. Its full primary Sent inventory is unchanged across the drafting run; the subscription clone lacks paired full Sent evidence.
  - Colleague sources — neither roster address is a workset customer or selected recipient. Three ordinary drafts are confirmed, but a roster-source refusal at the final guard remains unexercised.
  - Daily watch — both last-mail dates are 31 December in the watch state. The watch now renders colleague-review rows. Its first daily mail with the repair is due on 1 January. Content and receipt remain unverified. The empty-roster comparison shows no attributable change.
- All seven hosted engines run `0.1.57.dev96`
  from the `mrcall-desktop` commit `9262a788ef1166880cbf8487096f082610339899`.
  Dev96 passes operational acceptance on 31 December and is the predecessor for the next engine release. The verified historical rollback scripts target dev95 for four engines and dev94 for three. Dev95 no longer needs retention for this delivery.
  A person can answer the selected mail from any mailbox of the profile. The draft
  stays in the primary mailbox. `cs draft-reply` needs `person_reply: 1` and compares
  nothing with Gmail. Upgrade the engine first and roll it back last.
  [Draft contract](draft-lifecycle.md).
- The post-sync task closure checks for a verified later reply from the profile's
  own addresses and holds uncertain cases. Paid task reanalysis can also close
  a task on its model's decision that the conversation is answered.
  Colleague-answer discovery preserves tasks and drafts. An unsent draft alone closes nothing.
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
- One maintained clone runs on the Claude subscription every two hours from
  06:00 to 18:00 UTC in draft mode. Subscription mail analysis has a separate lock and does not honor `CS_PAUSE` or the operator lock. Its ten-minute schedule is suspended from 31 December at 11:48 UTC because failed task reanalysis repeats without a bound. The repair belongs to the engine.
- The other maintained clone runs at 06:50, 10:50, 14:50 and 18:50 UTC in draft
  mode on an API key with a cap of USD 8 per run. All campaigns are excluded.
  The signup cron line remains commented out.
- The [workset delivery plan](execution-plans/2026-12-25-more-customers-per-run.md)
  owns acceptance of the four-place workset. The first subscription run uses four earlier reservations. Three early-ticket tasks receive places in the 08:00 run; two yield drafts and one needs a human decision. The fourth waiting task remains deferred after its earlier selection on 28 December. The API-key clone creates one draft in the 10:50 run. All five ordinary runs exit 0. Three drafts are confirmed by readback. One needs correction or confirmation of a promise before sending. Full acceptance remains open for all named dispositions, research, preservation and no-effect proof, outstanding questions delivered to people, and the unreleased instruction change.
- The ten-minute problem collector writes the inbox on both clones. The engine log
  backlog can delay engine problems, reported as `collector-lag`.
  [Monitoring contract](operator-observability.md).

## Unresolved

- Scheduled drafting across two mailboxes uses marked reads. The faster
  preparation and observed colleague recognition pass, but full ordinary
  acceptance remains open. Human handling and watch reporting remain available
  for unresolved conversations. `cs unanswered --json` exits 3 on both clones
  with incomplete assignment authority. The subscription clone has two bounded-read
  classification failures and two `CONFLICTING_RFC_ANCESTRY` conflicts.
  The API-key clone has `REPLY_SOURCE_UNAVAILABLE` on two accounts.
  `--all-buckets` lists held work under `human_work`.
- The approved useful-partial-draft instruction change is unreleased and
  absent from v0.81.0. Release awaits the clone owner's agreement.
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

- Judge further ordinary runs for useful drafts, exact-root coverage and
  preserved tasks and drafts. Repair the technical holds in a subsequent delivery.
- Release the useful-partial-draft instruction change after owner agreement.
- Repair log retention and the outreach scripts under their owning backlogs.
