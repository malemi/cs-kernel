# A reply a person asks for is never refused by a source comparison

## Intent

When a person asks for a reply, the tool prepares it, on every maintained clone.
How the customer's mail program quotes older messages, who else wrote in the
thread, and whether the thread is held must not stop it. The operator set this
rule on 2026-11-21: when a person says to write a mail, the system must not
allow itself to refuse. Evidence: meta-repository session record
`617dd083-145f-41e1-975e-e50096c231f4`.

This brief removes the check that keeps refusing. It does not add another
exception to that check. It also decides every other refusal on the same path,
because removing one and leaving the next would repeat the incident.

## Scope and ownership

One delivery with one owner, the lead session that executes the plan. It covers:

- **The kernel** (`cs-kernel`): `cs draft-reply` and its stamped documentation.
- **The engine** (`mrcall-desktop/engine`): `drafts.compose_reply` for a person.
- **Both clones and the engine each one composes with**: `mrcall-cs` with the
  Support engine, `124-cs` with the Café 124 production engine. The other account
  of `124-cs` is a read-only sweep that drafts nothing (its `manifest.toml`).

The result counts only when a person can reply from **both** clones. The other
five hosted engines then move to the same release, under the operator's
standing order of 2026-11-20 for one build. They are the last milestone and do
not delay the two composing engines.

## Why the same failure keeps coming back

`cs/interactive_draft.py::source` runs before every reply a person requests. It
reads the thread from Gmail and refuses unless Gmail and the engine agree on
sender, second, subject and newly written text. `authored_plain` extracts that
text by pattern, and returns nothing when it meets a quote it does not know.

| Date | What the customer's mail contained | Result |
|---|---|---|
| 2026-10-24 | Reply with unquoted text under the quote delimiter (trace `0952cb83a7f8487fbe9eb3f203c3b2e6`) | Refused |
| 2026-11-20 | Outlook reply with an English `From:`/`Sent:` block and a folded subject | Refused |
| 2026-12-23 | Outlook reply with an Italian quote block | Refused |
| 2026-12-23 | Person asked to answer one participant; another had written later. The participant's own last mail was a bare forward, with no new text | No accepted route |

The failure was reported as handled and was not:

1. **October.** The [corroboration brief](2026-10-25-interactive-draft-source-corroboration.md)
   asked for a repair and for diagnostics. No execution plan followed from it.
   `v0.54.0` shipped the diagnostics only; its changelog says the parser and
   source guards remain intact. The one accepted format is still
   `-----Messaggio originale-----`.
2. **21 November.** The operator rejected checks built from exceptions, chose the
   Message-ID as the identity, then set the rule above and placed the work in the
   engine. The decision of that day was to use the engine's MCP route and leave
   the kernel command alone. The command kept its check.
3. **23 November.** Commit `3e65dcd` moved composition to the engine
   (`drafts.compose_reply`), which applies the person rule. Until then the kernel
   pasted the Gmail body into a prompt, and the comparison protected that text.
   Now `prepare` uses only `source(...)["id"]`, and the compared bodies are
   discarded. The check lost its purpose and stayed in place as a refusal.
4. **23 December.** Two engine commits repaired other defects, `4320299a`
   (generated replies refused when the model returned a reasoning block) and
   `3ba8d3b5` (the customer's Cc dropped). They run on the Support engine only,
   as `dev83`. The kernel refusal is unchanged in both clones. The Café 124
   production engine runs `dev81`, which still refuses every generated reply.

Tests keep the check in place. `test_interactive_draft_continuity.py` and
`test_draft_source_logging.py` require exit 3 for an unknown quote, a named older
source and a newer participant. A green suite therefore proves that the
refusal works, not that a person can reply.

## Every refusal on the path, and its disposition

This table is the contract for a person's request. A refusal that is not in it
is a defect. The plan re-derives the list from source before coding and adds any
cause it finds, with a disposition.

| Where | Refusal today | Disposition |
|---|---|---|
| Kernel | Gmail read incomplete, or text, subject, date or sender differ | **Removed** |
| Kernel | Quote parser finds no new text in the engine's own copy | **Removed** |
| Kernel | Named source is not the latest inbound; two mails share the same second | **Removed** |
| Kernel | Any other row of the thread has no date, no sender or an unknown direction; more than 100 rows | **Removed** |
| Kernel | Sender is on the do-not-contact list | **Warning** with the list entry; the draft is created |
| Kernel | A first failure becomes a recovery call and surfaces as `reply_operation_not_found` | **Removed**; the first cause is reported |
| Engine | Thread longer than 100 messages or over the context limit | **Engine change**: keep the source, drop the oldest, report how many were left out |
| Engine | A certified-mail (PEC) message elsewhere in the thread | **Engine change**: leave that message out and report it |
| Engine | Mail arrives in the thread while the reply is being written | **Engine change**: keep the draft and report the new mail |
| Engine | The model answers `needs_review` and writes nothing | **Engine change**: for a person it writes the draft, and returns its doubts and missing facts beside it, never inside it |
| Engine | The model returned a reasoning block | Repaired in `4320299a`; **deploy** to Café 124 |
| Engine | Provider error, budget reached, unusable model output, published instructions missing or changed meanwhile | **Accepted** for generated text; the person's own text does not depend on them |
| Engine | The source itself is certified mail | **Engine change**: the row already holds the unwrapped sender, subject and body; the reply goes to that sender and threads on `original_message_id`, as the engine's `docs/features/mailboxes.md` specifies |
| Engine | The source is a certified-mail receipt, or an envelope without its original | **Accepted**: the provider wrote it, not a customer; the message names the mail to answer instead, when the receipt refers to one |
| Engine | Unknown or foreign source ID; no Message-ID; source row changed | **Accepted**; the command lists the mails of the thread that can be answered |
| Both | The sender is the company's own address or a configured own identity; the mail has more than one From address | **Accepted**; the command lists the mails of the thread that can be answered |
| Engine | The person's own text is empty or over 64 KiB | **Accepted**; the limit is stated |
| Engine | The mailbox Drafts folder cannot be read | **Accepted**: without it a second draft could be created unseen; the person retries |
| Engine | A draft for this mail already exists | **Accepted** once, with the exact `--replace` command (requirement 5) |
| Engine | `--replace`: the draft has attachments | **Accepted**: the person edits it in Gmail, or trashes it, which loses the attachment, and asks again |
| Engine | `--replace`: the named draft is gone or now answers another mail | **Accepted**; the command names the current draft, or says that there is none and a plain request will create one |
| Engine | An earlier operation on the same mail has an unconfirmed effect; request key reused for another request | **Accepted**: continuing could create or send twice; repeating the original request key reconciles the unconfirmed operation |
| Both | Engine unreachable, wrong profile, or an engine without the needed capability | **Accepted** |

An accepted refusal names its cause in words, exits non-zero, and says what the
person can do next, as the row states. When only the generated text failed, the
next step is the own-text route below. No outcome without a usable draft exits zero.

## Requirements

1. **No comparison on a person's request.** The kernel does not read Gmail or
   compare text, subject or date before calling the engine. The engine row, named
   by ID and carrying its Message-ID, is the source. The engine already verifies
   its mailbox, thread and Message-ID in `mailbox_reply.compose`.
2. **The person chooses which mail to answer.** `--source-id` selects exactly that
   mail and its sender, even if others wrote later or its new text is empty. The
   default instruction to the model names that mail, not "the latest". Without
   the option, the source is the latest inbound mail in the engine's thread.
3. **Report instead of refusing.** The result shows the final To and Cc, the
   messages that arrived after the chosen one with sender and time, anything left
   out of the context, and any warning. The draft exists either way.
4. **The person's own text and recipients.** `--body-file` and `--cc` go to the
   engine through `drafts.compose_reply`, which uses the text unchanged. This route
   calls no model and does not read the published instructions or the thread
   context, so none of their refusals can reach it. The engine computes To, subject
   and threading headers for both routes, so there is one implementation. Without
   `--cc` the customer's Cc is kept; `--cc` replaces it. On 2026-12-23 this needed a
   raw RPC that the clone settings deny.
5. **An existing draft is never passed off as the new one.** Today both
   `drafts.compose_reply` and `drafts.create` can return an older draft with
   `created: false`, and the kernel drops that field and reports success. For
   both routes the engine looks for a draft on the source before it generates. If
   one exists, the command calls no model, changes nothing, names the draft, exits
   non-zero, and gives the exact command that replaces it. `--replace HANDLE`
   puts the new text and recipients into that named draft. A person may have edited
   it, so it is never overwritten without that option. A draft that appears while
   the reply is being written is reported the same way, and the new text is
   returned in the result instead of being lost.
6. **Refusals can be counted without creating anything.** `cs draft-reply --check`
   makes the engine run the same admission, addressing and context code and return
   the source, To, Cc, warnings and any refusal. It calls no model and writes
   nothing. It shares the code path of the real command; a separate
   implementation would measure itself.
7. **A refusal of a person's request is visible.** It is logged as an error with
   its cause from the table, so `cs-diagnose` reports the next one before the
   operator does.
8. **Delete, do not bypass.** Remove `source`'s comparison, the Italian-header
   exception and their diagnostics. Replace the tests that require the refusal,
   and keep proof that each remaining cause reaches the logs.

## Boundaries

- Scheduled replies keep every hold, assignment, Sent, `needs_review` and launcher
  check, and every engine limit above. They must name `--source-id`; the plan
  checks every stamped scheduled command for it.
- `draft-reply` still only creates a draft. Sending stays `cs draft-send`.
- `authored_plain` also serves `draft_state` and `gmail_archive`. Those uses do
  not gate a person's reply and are not changed here.
- Source and tests contain no customer names, addresses or correspondence.

## Acceptance

1. The four cases above, rebuilt as synthetic mail, each reach exactly one engine
   call and one draft addressed to the chosen sender. Run them on `v0.76.1` first:
   each must fail there, or it does not reproduce the incident.
2. A test fails if a person's request opens Gmail or reads quoted text before the
   engine call. It covers formats nobody has listed yet.
3. Every row of the table has a test that produces its cause and checks the stated
   outcome, in the repository that owns it. The rows marked as removed or as engine
   changes fail on `v0.76.1` or `dev83` first.
4. With a draft already on the source, each route names it and leaves it
   unchanged; `--replace` then puts the new text in it.
5. **Measured on both clones**, over the latest 50 customer threads of each:
   - before: a read-only replay of the `v0.76.1` `source` check, which counts
     refusals by cause. It uses an isolated event store, so it raises no false
     errors in the clone's monitoring;
   - after: `cs draft-reply --check` on the same fixed list of threads, with the
     installed release and the deployed engine.

   The after count contains only accepted causes, each listed with its thread. A
   thread that shows any other cause fails the release. Neither number has been
   measured yet.
6. **Performed on both clones**, with the installed release and the deployed
   engine: a person's request drafts a generated reply to a real Outlook mail, a
   generated reply to a participant who did not write last, and one reply with the
   person's own text and Cc. On `124-cs`, one more answers a certified mail, if the
   mailbox holds one. Each draft is read back in Gmail, then moved to Trash
   unless the operator wants it. Nothing is sent.
7. Scheduled-path tests pass unchanged in both repositories. The kernel release
   follows the FULL tier on both clones, because it touches a send-adjacent path
   and the CLI.
8. The two engine commits of 23 December went live without an independent review.
   They are reviewed with this work, before any other engine receives them.
9. `docs/draft-lifecycle.md` describes the new behavior, and
   `docs/known-issues-and-solutions.md` records the incident with the kernel and
   engine releases that fixed it. **Nobody reports it as resolved before items 1 to
   8 pass on both clones.** Diagnostics, a brief, a green suite or one working
   clone do not count.

## Decisions and assumptions

- **Do-not-contact list: warn, do not refuse.** The list protects against
  unrequested outreach. The operator's rule covers a person who asks to answer a
  customer, and the result is a draft that the same person still has to send.
  Campaigns and scheduled replies keep refusing.
- The kernel ships as `v0.77.0` from `v0.76.1`, because `main` carries unreleased
  Desktop components. The tag claims no integration of `main`; the change is then
  integrated there.
- Order: engine release first, on the two composing engines, then the kernel,
  which requires the new engine capability and says so when it is missing.
- Deploying to the Café 124 production engine restarts it, and its telephone
  listener with it. The plan chooses a time without calls and checks the listener
  afterwards.
- How often certified mail appears in Café 124 threads has not been measured.
- The operator has several times found a "fixed" reply path still refusing. When
  evidence is ambiguous, the plan treats the path as still broken.

## Review result and notes for the plan

An independent reviewer approved this brief on 2026-12-23, on the third pass. The
plan must cover these points:

- For a certified-mail source, the existing-draft lookup must match
  `original_message_id`. Today `preflight` and `create` match `message_id_header`,
  so a draft would go unseen and a second one could be created.
  `person_request.from_row` and `matches_row` also refuse those rows today.
- Returning the new text when a draft appears meanwhile needs an engine change:
  `create` returns the old draft and the operation record keeps only a hash.
- Trashing a draft is `cs draft-delete HANDLE --commit`, which asks the person for
  permission in the clones. The stamped skill says so.
- Some certified mailboxes reject ordinary mail, so a reply to one can still fail
  when it is sent. The documentation says so.

## Rejected alternatives

- Teach the parser more Outlook formats. That is the approach that failed.
- Compare Message-IDs and fall back to text. The fallback would refuse again.
- Fix the kernel and leave the engine as a dependency. Café 124 would still
  refuse, and the incident would be closed on one clone.
- Send from another mail client. It bypasses the product instead of fixing it.
