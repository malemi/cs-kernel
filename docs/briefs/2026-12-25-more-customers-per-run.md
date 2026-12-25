---
status: draft
created: 2026-12-25
---
# More waiting customers reached per scheduled run

## Intent

The scheduled operators of both clones reach more waiting customers within their existing budget and draft-only authority. The owner asks whether cron reads
mail and expects automation to reach customers.

## Evidence on v0.78.2

The first cron runs on 25 December examine two conversations each and create zero drafts; 23 Café 124 and 11 Support conversations are deferred. The morning
diagnosis (`why.answer.md`, 25 December, review scratchpad) identifies a fixed cost of USD 1.7–3.0 per run and USD 0.14–0.68 per additional held conversation.
Four places amortize discovery and bootstrap; successful drafting may cost more. The October bounded-triage brief explains the original two-place limit after a
45-minute, USD 4.0856 trial. The existing soft spending cap and deadline still apply.

## Scope

1. `[knobs] operator_workset_limit` in `manifest.toml` is a strict integer from 1 through 8, default 4. Eight bounds deep reads and receipt size, while four
  leaves substantial budget headroom at the measured marginal cost. One validated Settings value binds the entire run, including failed discovery, selection,
  reads, review and health. New and existing clones share the default; both maintained clones explicitly choose four.
2. A task whose authoritative `action_required` is boolean false belongs to its program. Exclude it before root resolution, candidate merging and
  held/missing-identifier counts. Retain the complete raw task inventory and its completeness proof. Missing or invalid flags grant no exclusion; a real mail or
  actionable task sharing its address/root remains eligible. The 28 signup rows on Support illustrate this rule.
3. Verified human handling or ownership covering a conversation holds it before selection, including task-only and draft-derived candidates. Use owner-bound
  assignment evidence and interactive ledgers with their established exact-root/contact scopes. A later inbound expires dated resolution and reopens its
  revision; new inbound is reconsidered, but active ownership remains held until independently released. Report both current human holds
  and handling history. Uncertain or stale resolution grants no suppression or permission to answer; incomplete authority still holds work.

## Queue and interruption

Keep the full inventory. At four places, resume never-worked reservations first in order, then choose the first eligible ordinary root in service-turn order before priority
work. At most one remaining place goes to a verified protected fixture and one to the newest changed revision; fill spare places by service-turn order. Assign
monotonic age and service-turn tickets per exact root: carry both across metadata changes and superseding inbound until proven disposition. One place uses
service-turn order alone. Every attempted root, including failed attempts, moves to the back of the service-turn queue while retaining unresolved age;
new arrivals join its tail, so two failing roots cannot alternate ahead of a third. Priority cannot bypass the fair place; exact root breaks ties.

Reservation never means completion. Durably record the exact root/revision attempt start before its first substantive operation; abort if recording fails.
Record each independently proven disposition before evidence retention. A draft/task is an effect, never human handling. Preserve effects and receipts. At the USD 8
cap, deadline, kill or incomplete result, unstarted places keep their ticket and precede priority work. A persisted start without outcome counts as attempted; roots
rotate through all eligible work, remain pending and retain age. Reconcile from fresh inventory and authenticated receipts atomically/idempotently; re-read
authority before effects. With recurring ticks, available service and finite older work, every eligible root gets a turn. Persistent holds and runs that can
work on nothing remain visible failures.

## Constraints and acceptance

- Preserve standing instructions, engine assignment and source authority, exact dedup, fixture authorization, permissions, campaign and send checks. Keep
  draft-only launches, schedules, USD 8 ceiling where configured, subscription/fallback settings and time limits. No new command is required. Engine repair and
  legacy identifier repair are separate work.
- Both default and explicitly configured limits work through normal scheduled commands, including positions 3 and 4 and selected-read failure receipts. Invalid
  settings and tampered selection fail closed.
- On both inventories all genuinely waiting roots remain discoverable; machine rows use no places or identifier-error counts; current human-held roots use no
  places, and a newer inbound re-enters the queue when otherwise eligible. Interrupted ticks retain drafts and unfinished places, with no duplicate reply or
  false resolution.
- The next actual cron tick on each upgraded clone provides the acceptance evidence: effective limit, selected/finished/held/deferred counts, exact private
  per-root evidence, budget/deadline outcome, drafts created or specific reasons none can be created, and no customer sends. A run with eligible customer work
  and no demonstrated progress remains open for diagnosis.
