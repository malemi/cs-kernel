# Mailbox draft lifecycle

The Desktop engine owns draft reads and mutations. Gmail Drafts is the
editable resource for the mailbox candidate. Each current row has an opaque
owner-bound exact IMAP message handle and mailbox ID. Saved external edits can
replace the handle. List/read current drafts before an explicit send; a stale
handle never adopts another draft. Review reads `drafts.list` and computes
its verdicts from current correspondence, Sent and settlement evidence.
A failed list or incomplete row remains visible to discovery as a hold.
With a configured colleague roster, review also qualifies a ready or overtaken draft as superseded when its exact mailbox draft ID, RFC root, In-Reply-To and recipient match the provider's source and colleague replies cover the latest inbound of every non-colleague To, Cc and Bcc recipient. The signal includes the colleague and reply time for each covered customer. Partial coverage preserves the existing verdict and every recipient. An incomplete colleague-reply read qualifies ready drafts with a visible evidence warning and a scheduled hold.

## Reply preparation

`drafts.compose_reply` in the engine prepares every reply. The engine owns the
mail, so it chooses or verifies the source, computes To, Cc, subject and
threading headers, looks for a draft that already answers the mail, and writes
the draft. The kernel sends one request and reports the outcome.

### A person asks

`cs draft-reply [INSTRUCTION] --thread-id ROOT [--source-id ID]
[--body-file PATH|-] [--cc ADDRESS]… [--replace HANDLE] [--check]
[--operation-id KEY]`

A request is a person's when no scheduled origin is set. The kernel makes two
calls, `system.capabilities` and `drafts.compose_reply`, and needs
`person_reply: 1`. It opens no mailbox, compares no text and parses no quote. A
hold, an assignment, a later mail or a do-not-contact entry does not stop the
draft.

`--thread-id` goes to the engine as typed. The engine matches exact stored IDs
and their plain/HTML-escaped equivalents. It also recovers legacy stored forms
when the extracted identifier agrees with References, In-Reply-To or Message-ID,
or a nonstandard stored key has matching References. This covers encoded, folded
and commented identifiers without merging rows solely by surrounding text.
`cs thread ADDRESS` prints stored IDs; `cs unanswered` prints computed keys.

| Option | Effect |
|---|---|
| `--source-id ID` | Answers that mail from any mailbox of the profile, even if others wrote later. Without it the engine takes the newest answerable mail across the conversation, preferring other correspondents over former mailbox users |
| `INSTRUCTION` | Guides the generated text. Without it the engine answers the selected mail |
| `--body-file PATH` | Uses the UTF-8 text unchanged; `-` reads standard input. No model, published instructions or thread context is read. Excludes `INSTRUCTION` |
| `--cc ADDRESS` | Replaces the customer's Cc. Repeatable. `--cc ''` copies nobody. Without it the customer's Cc is kept once per address, excluding the sender, To recipients and every current or former address of the profile |
| `--replace HANDLE` | Overwrites the whole text and the recipients of that draft. The old draft goes to Trash |
| `--check` | Runs the same admission, addressing and context code, calls no model and writes nothing |

To contains the usable external addresses in Reply-To, deduplicated and excluding
the profile's current and former addresses. If none are usable, To falls back to the sender.
The result warns when To differs from the sender or some Reply-To entries are
unusable. A mail sent from an own address with an external Reply-To is answerable.
For a row stored before Reply-To was captured, the engine makes one bounded
mailbox lookup of the selected mail (five seconds, using a separate connection).
If no source is named and no other mail is answerable, it checks at most the
three newest otherwise own-sender candidates. A failed lookup warns the person
to check the recipient and uses the sender if the mail is answerable.

Except on exit 2, standard output is one JSON object: the engine result plus
`message` and `next_step`, and standard error says the same in words: the draft
handle, To and Cc, who wrote after the answered mail, what was left out of the
context, warnings, and doubts to check before sending. Exit 2 prints only an
explanation on standard error. A do-not-contact entry that matches To or Cc is a
warning with the matching entry. The person still decides whether to send.

| Exit | Meaning |
|---|---|
| 0 | A draft exists that this request created or replaced, or the check passed |
| 2 | The command line is wrong or the text file is unreadable; the engine was not called |
| 3 | No draft was created. The cause is named, with a next step |
| 5 | The effect is unknown: repeat the same request with the printed `--operation-id KEY`. Or an earlier operation on the same mail or draft is not finished: this request wrote nothing, and the message names what it waits for |

`cs/reply_refusals.py` holds the closed list of causes with their sentences and
next steps. A cause outside the list is printed as the engine sent it. Text that
was written and that no draft holds is returned in `unsaved_body` and printed,
never stored or logged. A person's draft is never overwritten without
`--replace`: a draft whose threading headers identify that mail exits 3 and prints the exact command that
replaces it. A printed command begins with the program that is running, as the
current folder reaches it, for example `.venv/bin/cs draft-reply …`. It runs as
printed from the same folder.

Reply threading uses identifiers extracted from the headers, skipping comments
and surrounding words. References are bounded while In-Reply-To retains the
answered mail. Drafts are matched by these identifiers, including escaped or
encoded headers. A missing
individual header produces a warning with the number of unreadable drafts.
The engine reads the folder up to three times on new connections within about
15 seconds. If it stays unreadable, a person's new reply can proceed with a
warning that another draft may answer the same mail. A rejected mailbox login
still prevents saving. Replacing a draft or recovering an interrupted request
requires readable Drafts and refuses with `drafts_unreadable` when needed.
Scheduled runs still require readable Drafts. An APPEND temporarily rejected
by the server is retried within the same receipt. An uncertain effect retains
its original receipt and must be reconciled before another attempt.

The engine still refuses an unknown, changed or unanswerable source (including
an own-only recipient or a certified receipt without the correspondent's mail),
an invalid request, an inaccessible or mismatched profile, or a generation or
mailbox write it cannot complete. Replacement also refuses a missing or
unreadable named draft, a draft answering another mail, or one with attachments.

Some certified mailboxes reject ordinary mail. A reply to a certified mail is
drafted with a warning and can still fail when it is sent.

Each refusal is one ERROR in the diagnostic log and appears in the problem inbox
until a draft is prepared on the same thread. `--check` logs INFO only. See
[operator observability](operator-observability.md#refused-replies-of-a-person).

`scripts/person_reply_measure.py` counts refusals by cause over a fixed list of
threads of one clone: `select` writes the list, `before` replays the comparison
of `v0.76.1`, and `after` runs `--check`. The list holds threads of every active
mailbox of the profile, spread over the whole time that the mailbox covers, and
the results count each mailbox by itself. The tool creates nothing and prints
counts only; it fails on a cause outside the closed list.

### A scheduled session replies

The launcher's mode selects the verb. Draft mode uses `cs draft-reply` and an
authorized send-mode launcher uses `cs reply-send`, both with `--thread-id` and
a mandatory `--source-id`. None of the options `--body-file`, `--cc`,
`--replace` and `--check` is accepted, and the engine needs `mailbox_reply: 1`.
The generic launcher grants draft preparation only. The kernel checks the
assignment. The engine then checks assignment, the current conversation, Sent
and existing drafts before it generates. Both modes preserve a draft already
present and hold a human-answered thread until another inbound arrives. Direct
send returns the verified Sent message ID without creating a draft.
With a configured colleague roster, both modes require the engine capability
`scheduled_colleague_answers: 1` before submitting a new request. The kernel
binds its normalized roster by SHA-256; the engine checks agreement at admission
and again before the mailbox effect. A mismatch holds the request with
`colleague_roster_mismatch` and a not-dispatched receipt. An unsupported or
unavailable engine also holds the request without dispatch. An empty roster
retains the existing admission. Recovery of a previously admitted operation
retains its recovery-only boundary.

With a configured roster the engine also checks current answer evidence again
inside the mailbox effect policy immediately before writing the draft. A verified
colleague reply that covers the selected customer's latest inbound refuses the
effect with `scheduled_answered`. The roster check brackets this answer check.

For scheduled drafting, engines advertising `scheduled_copy_reads: 1` accept the marked
discovery and selected-source reads. The primary source must still be verified before composition,
and independent peer observations must be complete. Older engines retain their unmarked read
contract. An existing draft with unverified authored text remains held for review.

A scheduled result can exit 0 without a draft: `needs_review` keeps the operation
and its review. A scheduled draft caller also negotiates
`scheduled_missing_source_hold: 1` and sends `missing_source_hold_version: 1`
when supported, including on recovery. `mailbox_source_missing` exits 0 only
with the matching version, request key, draft mode, exact root and source UUID,
usable source RFC Message-ID and not-dispatched certainty. The Message-ID agrees
with the selected source read when available. It names the source missing from
the eligible inventory and records a review disposition for that root. The task
stays open for fresh evidence in later natural runs under the existing workset
order. A malformed receipt, lost response or unresolved prior effect remains
uncertain. A scheduled draft replay validates the original admitted receipt before
projecting local identities, including when the current assignment guard passes.
A retained source thread alias must be a valid Message-ID in its plain or exact
legacy escaped form.
A potentially reused request key retains uncertainty on a failed capability read
or negotiated local check. An older engine's genuine legacy receipts and generic
inventory refusal retain their previous dispositions.

Only `completed` with `current_draft.exists` and a `draft_id`
names a draft to read, edit or send. An uncertain generation without a mailbox
receipt returns the same operation and uncertainty when it is recovered: no draft
lookup, no second model call.

When the assignment check fails and the request names both `--source-id` and
`--operation-id`, the kernel asks the engine to recover that operation only.

### Request keys

Both verbs print the request key they use and accept `--operation-id KEY`
(`--request-key` is the same option). Once the engine admits an operation, the
same key with the same arguments returns the stored outcome, including a stored
refusal. For a person's reply the same request key through another copy of the
same selected mail returns the same
draft. Reusing the key for a different request is refused. A next step that tries
again therefore leaves the key out. When the
draft of a stored outcome has left Drafts, a person's request exits 3 and offers
a new one. An uncertain send
stays unconfirmed until exact Sent proof is available. Recovery reads the
original native draft handle or its operation Message-ID in Drafts; it never
repeats a possible create.

A scheduled missing-source hold can occur during preflight, before admission.
There may be no stored operation or refusal for that key. The authenticated
owner can invoke `drafts.compose_reply` with the exact original payload and key,
`operator_origin="scheduled_operator"`, `operator_origin_version=1`,
`mode="draft"` and `recover_only=true`. For the exact unadmitted key the engine
returns `reply_operation_not_found` without generation or a mailbox effect. This
establishes no admission for that key at the time of recovery. Confirm the
effect boundary against complete current Drafts and Sent evidence before a
fresh attempt. A later fresh preflight can see changed source evidence. When an
admitted operation exists, recover its original receipt and handle. An
unresolved prior effect keeps the conversation held under the original key.

### Whole Sent evidence for recovery and release acceptance

The mailbox owner runs `cs history --sent-inventory --json` without a contact
or `--account`. This read-only primary-mailbox mode requires a stable Sent
folder, UIDVALIDITY, UIDNEXT and complete SEARCH ALL and header FETCH coverage
through session cleanup. Successful JSON names the owner and folder and returns
each UID, header-literal SHA-256, Message-ID, date and visible From, To, Cc and Bcc
headers, with `complete=true`. Malformed identities remain in the inventory as
`identity_gaps` with their UID and hash, and `identity_complete=false` prevents
an unqualified absence proof. Visible headers cannot establish a hidden envelope
Bcc. Incomplete or changing evidence exits 3. Scheduled origin is refused before
opening the provider session. Keep the inventory private and use it to reconcile
the original exact keys and compare the full Sent preimage and postimage of
scheduled drafting.

## Named mailbox operations

A person can send a current draft with `cs draft-send HANDLE` or inspect
the target with `cs draft-delete HANDLE`. Add `--commit` to move the named
draft to Trash. Sending uses current recipients and body, including Gmail edits. Drafts with
attachments remain visible and trashable; unsupported attachment sending refuses
before transmission. Retry an uncertain operation with the same
operation ID (`--operation-id KEY` on `draft-send`). Missing or externally
sent drafts stay absent.

## Campaigns

Campaign authors supply `draft_request_key` with draft material in
`campaign.add_contact` and `campaign.update_contact`. The engine prepares
the mailbox resource and stores its handle in `dossier.mailbox_draft_id`.
The campaign queue reads that handle. Sending a named campaign draft requires
the guarded human path and verified Sent evidence. A retry first reads
`drafts.send_status` for the original request. Confirmation can complete after
the original message disappears, including when ordinary Sent dedup already
sees delivery. `drafts.send_status` observes only; explicit original-key send can
finish verified post-Sent cleanup without another SMTP submission. Preparing a fresh pack
for review supplies its rendered body, format and CC through the same campaign preparation operation; sending fresh fixed-template bulk mail uses
the existing SMTP sender.
