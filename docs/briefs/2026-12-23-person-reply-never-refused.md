# A reply a person asks for is never refused by a source comparison

## Intent

When a person asks for a reply, the tool prepares it, on every maintained clone.
How the customer's mail program quotes older messages, who else wrote in the
thread, and whether the thread is held must not stop it. The operator set this
rule on 2026-11-21: when a person says to write a mail, the system must not
allow itself to refuse. Evidence: meta-repository session record
`617dd083-145f-41e1-975e-e50096c231f4`.

The source of the reply is the mail chosen by the person. The following
contract covers the accepted refusals and the limits of the delivery.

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

## Incident reproduced on the baseline

On `v0.76.1`, `cs/interactive_draft.py::source` reads the thread from Gmail and
requires matching sender, second, subject and newly written text before every
reply. `authored_plain` returns nothing for an unknown quote format.

| Date | What the customer's mail contained | Result |
|---|---|---|
| 2026-10-24 | Reply with unquoted text under the quote delimiter (trace `0952cb83a7f8487fbe9eb3f203c3b2e6`) | Refused |
| 2026-11-20 | Outlook reply with an English `From:`/`Sent:` block and a folded subject | Refused |
| 2026-12-23 | Outlook reply with an Italian quote block | Refused |
| 2026-12-23 | Person asked to answer one participant; another had written later. The participant's own last mail was a bare forward, with no new text | No accepted route |

## Every refusal on the path, and its disposition

This table and the detailed cause list in the plan define the contract for a
person's request. Any other refusal is a defect.

| Where | Cause | Disposition |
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
| Engine | The model answers `needs_review` and writes nothing | **Retry once**: the model must write a draft and return doubts and missing facts beside it. Continued absence of usable text is an accepted refusal |
| Engine | The model returns a reasoning block before its text | **Removed** |
| Engine | Provider error, budget reached, unusable model output, published instructions missing or changed meanwhile | **Accepted** for generated text; the person's own text does not depend on them |
| Engine | The source itself is certified mail | **Engine change**: the row already holds the unwrapped sender, subject and body; the reply goes to that sender and threads on `original_message_id`, as the engine's `docs/features/mailboxes.md` specifies |
| Engine | The source is a certified-mail receipt, or an envelope without its original | **Accepted**: the provider wrote it, not a customer; the message names the mail to answer instead, when the receipt refers to one |
| Engine | Unknown or foreign source ID; no Message-ID; source row changed | **Accepted**; the command lists the mails of the thread that can be answered |
| Both | The sender is the company's own address or a configured own identity and `Reply-To` names nobody else; the mail has more than one From address | **Accepted**; the command lists the mails of the thread that can be answered |
| Engine | No mail is named, and a stored key that is no identifier joins different conversations | **Accepted**; the command lists the mails instead of choosing a customer (requirement 11) |
| Engine | The person's own text is empty or over 64 KiB | **Accepted**; the limit is stated |
| Engine | The mailbox Drafts folder cannot be read | **Removed for a new reply that a person orders** (requirement 13): the folder is read again on a new connection, then the reply goes on with a warning. Replacing a draft, completing an interrupted request and scheduled runs still need the folder |
| Engine | The server does not deliver the headers of single drafts | **Engine change**: skip them and warn (requirement 12) |
| Engine | Text around an identifier in a header; References too long for one header | **Engine change** (requirement 11) |
| Engine | A draft for this mail already exists | **Accepted** once, with the exact `--replace` command (requirement 5) |
| Engine | `--replace`: the draft has attachments | **Accepted**: the person edits it in Gmail, or trashes it, which loses the attachment, and asks again |
| Engine | `--replace`: the named draft is gone or now answers another mail | **Accepted**; the command names the current draft, or says that there is none and a plain request will create one |
| Engine | An earlier operation on the same mail has an unconfirmed effect; request key reused for another request | **Accepted**: continuing could create or send twice; repeating the original request key reconciles the unconfirmed operation |
| Both | Engine unreachable, wrong profile, or an engine without the needed capability | **Accepted** |

An accepted refusal names its cause in words, exits non-zero, and says what the
person can do next, as the row states. When only the generated text failed, the
next step is the own-text route below. Except for `--check`, exit zero requires a usable draft.

## Requirements

1. **No comparison on a person's request.** The kernel does not read Gmail or
   compare text, subject or date before calling the engine. The selected engine
   row supplies To, Cc, subject, quoted text, In-Reply-To and References, subject
   to the header and context limits. The row can belong to any mailbox of the
   profile, including a switched-off mailbox. The draft stays in the primary
   mailbox and leaves from its address.
2. **The person chooses which mail to answer.** `--source-id` selects exactly that
   mail and its sender, even if others wrote later or its new text is empty. The
   default instruction to the model names that mail. Without the option, the
   engine chooses the newest answerable mail across the conversation and prefers
   other customers over former mailbox users. Copies share the Message-ID and
   sender address, using the original values for certified mail. No other fields
   are compared to identify copies. A different sender under the same ID is a
   different mail. Copies determine the conversation, mailbox and request replay.
   An empty or unusable thread ID adds no connection. The mail itself belongs to
   the conversation. The same request key through another copy returns the same
   draft. An existing draft on that Message-ID counts regardless of sender.
   Mail sent by any mailbox of the profile counts as own mail in every copy.
   The default Cc excludes every current or former mailbox of the profile.
   MCP send takes the source row named in the person's receipt if it still exists.
   Otherwise it refuses ambiguous sources. References must belong to the source
   and its copies. A different stored thread ID alone does not prevent sending.
3. **Report instead of refusing.** The result shows the final To and Cc, the
   messages that arrived after the chosen one with sender and time, anything left
   out of the context, and any warning. The draft exists either way.
4. **The person's own text and recipients.** `--body-file` and `--cc` go to the
   engine through `drafts.compose_reply`, which uses the text unchanged. This route
   calls no model and does not read the published instructions or the thread
   context, so none of their refusals can reach it. The engine computes To, subject
   and threading headers for both routes, so there is one implementation. Without
   `--cc` the customer's Cc is kept with the exclusions above; `--cc` replaces it.
5. **An existing draft is never passed off as the new one.** For both routes
   the engine looks for a draft on the source before it generates. If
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
8. **Task closure after mail sync.** The engine's `close_answered_tasks` closes a
   task whose conversation is provably answered, without a model call. The paid
   analysis keeps its own ways of closing a task. The step requires a stored reply
   later than the task's creation, last reopening and every mail requiring an
   answer. Unusable dates, unresolved malformed identifiers, a concurrent stored
   change, a source mail missing or in a switched-off mailbox, and Message-ID
   collisions across senders leave the task open when closure cannot be proven.
   The paid detection retains the recipient fallback for standalone mail.
   An answered task that stays open is an accepted limit. Sending never waits
   for task closure.
9. **Scheduled read failures.** In kernel `v0.78.2`, a refused or failed read in a
   scheduled Claude run, including an allowed `cs rpc` read, becomes a notice
   with its reason and conversation when known. The rule fails the run for an
   effect on that conversation without a proven read of it. An effect with an
   unresolved conversation can also fail the run. Required discovery, inventory
   and other failure checks retain their disposition.
10. **The reply goes where the customer asks for it.** The engine stores the
    `Reply-To` header at mail sync. To is the usable addresses in that header
    that are not ours. When there is none, or the header is broken, To is the
    sender. One rule decides who receives the reply, which mails can be answered
    and which mail is taken when the person names none. So a mail that one of our
    own addresses sent with a customer in `Reply-To`, as a contact form does, can
    be answered, and the reply goes to the customer. The result says so when the
    recipient is not the sender. For a mail stored before this rule, the engine
    reads the header of that one mail from the mailbox. When it cannot, the reply
    is prepared for the sender and the result asks the person to look at the
    recipient.
11. **Identifiers are read out of their headers.** Message-ID, In-Reply-To and
    References give the identifiers between angle brackets. Comments, commas and
    words around them do not count, in new mail and in rows already stored. Mails
    of unrelated customers never form one conversation because they share a text
    that is no identifier. The text by which the sync recognizes a stored mail
    does not change, so no mail is stored twice after an upgrade or a way back.
    The finished References of a reply, root, answered mail and separators
    included, fits every limit on its way; `In-Reply-To` always stays.
12. **One unreadable draft does not stop a reply.** When the server does not
    deliver the headers of single drafts, the reply is prepared, and the result
    says how many drafts it could not read and that one of them may answer the
    same mail. A draft named with `--replace` must itself be readable. An
    interrupted request does not count as unwritten while a draft cannot be read.
    The folder as a whole must be readable.
13. **A passing fault of the mailbox does not refuse a person.** A step that
    shortens the time limit of a connection gives it back, and a connection
    whose command was given up is not used again. When the Drafts folder cannot
    be read for a new reply that a person orders, the engine reads it again on a
    new connection, at most twice more within about 15 seconds. If it still
    cannot be read, the reply goes on and the result warns that a draft for the
    same mail may already exist: a second draft that the person sees is a
    smaller harm than a refusal. Replacing a draft, completing an interrupted
    request and scheduled runs still need the folder and refuse without it.

## Boundaries

- Scheduled replies keep every hold, assignment, Sent, `needs_review` and launcher
  check, and every engine limit above. They must name `--source-id`; the plan
  checks every stamped scheduled command for it.
- Scheduled drafts for conversations whose mail lies in two mailboxes are a
  separate delivery in `mrcall-desktop`, with brief
  `docs/briefs/2026-12-24-scheduled-mailbox-scope.md` and the matching plan.
  Until then the scheduled operator must hold such conversations. Existing
  assignment holds name unproven scope in the daily mail. A person's reply to
  such a conversation remains in scope.
- Requirements 10 to 12 weaken no safeguard of a scheduled reply. A scheduled
  reply to a mail with a foreign `Reply-To` is either addressed correctly or
  recorded as a hold of that conversation, without a draft. It does not fail the
  run.
- Replies from a colleague's address outside the profile's mailboxes, and
  skipping agent startup when a scheduled run has no work, are outside scope.
  The colleague-address case has a separate plan to follow.
- Accepted command-line limits: `cs unanswered` can print a rewritten ID when
  the conversation is split. IDs containing a line break are unsupported for
  copying and running the printed command.
- `draft-reply` only creates a draft. Sending stays `cs draft-send`.
- Accepted identity limits include different messages sharing both Message-ID
  and sender, and certified mail stored by two versions of the parser.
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
   thread that shows any other cause fails the release. The measurement tool also
   samples up to 50 threads from every active mailbox across its stored history.
6. **Performed on both clones**, with the installed release and the deployed
   engine: a person's request drafts a generated reply to a real Outlook mail, a
   generated reply to a participant who did not write last, and one reply with the
   person's own text and Cc. Certified mail has synthetic coverage only because
   the two old envelopes on `124-cs` lack the stored originals. Each live draft
   is read back in Gmail, then moved to Trash unless the operator wants it.
   Nothing is sent to customers.
7. Scheduled-path tests preserve all existing effect checks in both repositories.
   Test read-failure notices and the effect-without-read exception, cross-mailbox
   selection, identity, replay and MCP sending,
   including foreign references and ambiguous sources. Test post-sync closure
   with a newer customer mail, reopened tasks, missing sources, switched-off
   mailboxes, ambiguous IDs and concurrent changes. The kernel release follows
   the FULL tier on both clones, because it touches a send-adjacent path and the CLI.
8. The two engine commits of 23 December went live without an independent review.
   They are reviewed with this work, before any other engine receives them.
9. `docs/draft-lifecycle.md` describes the new behavior, and
   `docs/known-issues-and-solutions.md` records the incident with the kernel and
   engine releases that fixed it. **Nobody reports it as resolved before items 1 to
   8 and item 10 pass on both clones.** Diagnostics, a brief, a green suite or one
   working clone do not count.
10. Requirements 10 to 13 have tests that fail on `dev92` and pass on the release
    that repairs them, rows stored by `dev92` and an incompletely read Drafts
    folder included. The ordinary commands of the installed clones show each fault
    on `dev92` and its repair on a throwaway engine. With the release installed,
    each clone answers one real mail with a foreign `Reply-To` between our own
    addresses, one from another sender and one from an own sender across the two
    clones: the draft names that address and the right mail, the sent reply arrives
    there, and the task closes. The fixed lists of item 5 are asked again on the
    same release.

## Decisions and assumptions

- **Do-not-contact list: warn, do not refuse.** The list protects against
  unrequested outreach. The operator's rule covers a person who asks to answer a
  customer, and the result is a draft that the same person still has to send.
  Campaigns and scheduled replies keep refusing.
- The first kernel release is `v0.77.0` from `v0.76.1`. Section 5 of the plan
  names the installed releases.
- Order: engine release first, on the two composing engines, then the kernel,
  which requires the new engine capability and says so when it is missing.
- Deploying to the Café 124 production engine requires a restart. The plan
  checks the telephone listener before and after if it is active.
- Real certified-mail preparation remains unverified. Synthetic tests cover the supported stored originals.
- The operator has several times found a "fixed" reply path still refusing. When
  evidence is ambiguous, the plan treats the path as still broken.

## Review result and notes for the plan

An independent reviewer approved this brief on 2026-12-23, on the third pass. The
plan must cover these points:

- For a certified-mail source, the existing-draft lookup must match
  `original_message_id`. Source binding and existing-draft lookup both use that
  identity for certified originals.
- When a draft appears meanwhile, the result must return the new text. The
  operation record keeps only a hash.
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
