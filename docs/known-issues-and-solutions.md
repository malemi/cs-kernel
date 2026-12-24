# Known Issues and Solutions

Issues with a confirmed fix, kept because the symptom is misleading enough that
the next person would re-diagnose it from scratch.

## 2026-12-24 — The problem inbox stopped, and its log blamed the configuration

**Repaired in kernel `v0.77.1`.** Both maintained clones run a later release, which
contains it. The first run of the collector after the installation started again from
the state on disk.

**Symptom.** `cs-diagnose` shows nothing new for days, although commands fail.
`problems.json` is old: 2026-12-19 on the MrCall clone, 2026-11-24 on Café 124.
The collector still runs every ten minutes, and its log holds one line: "Problem
collection unavailable; inspect the selected configuration and storage". The
configuration is right and the disk has room.

**Root cause.** Three limits refused to go on instead of making room, and each one
hid the next.

1. The collector saves its open work and its failures for each component in one
   value of at most 256 KiB. A few hundred failures fill it: 164 on Café 124, 285
   on the MrCall clone. From then on every run raised `ValueError: Monitoring state
   limit` before it wrote the inbox.
2. The engine fills a page of its log up to 262,144 bytes. The kernel added a level
   to each event and then measured the page against the same number, so it refused
   full pages.
3. The store kept the identity of every event for 30 days in a file of at most 64
   MiB, and a SQLite file does not shrink. With the first two repairs alone, the
   catch-up filled it after 79 runs on one clone and 87 on the other.

Each run starts from what the last one saved, so a run that meets such a limit once
meets it for ever. The log named neither the exception nor the age of the inbox.

**Fix.** Each limit now makes room, in an order that
[operational logging](operator-observability.md) describes, and the inbox says when
something had to leave. An inbox older than one hour is reported by `cs monitor
status`, `cs logs`, `cs review` and `cs-diagnose`.

**How it was verified.** Both real stores were read into memory and went through
the released collector, against the engines' real logs, until nothing was left to
read. The MrCall clone needed 123 runs for 450,486 engine events and then has 7,603
open problems; Café 124 needed 125 runs for 452,139 and has 5,739. No run ended in
an error, and the inbox was written from the first one on. It shows 172 problems on
each clone, with every one of the 65 and 63 kinds among them.

**How to diagnose.** `cs monitor status --config CONFIG` returns `inbox`, with the
time of the last collection and `stale`. The latest-run log names the exception
class and the kernel source line. Exit 1 of the collector means that problems are
open; only exit 2 means that the collection failed.

**Rule.** A limit in a job that repeats must make room. A limit that only refuses
stops the job for good. Test each one with a store that is already full.

## 2026-12-23 — A person's reply was refused because two copies of the mail differed

**Repaired in kernel `v0.77.0`.** Both maintained clones run a later release, which
contains it. The engine must report `person_reply: 1` (`hosted-engine-0.1.57.dev84` or
later). The final review of the
[delivery plan](execution-plans/2026-12-23-person-reply-never-refused.md) is pending.

**Symptom.** `cs draft-reply` exits 3 with "Gmail and engine source do not
identify the same latest inbound", "latest inbound source body is incomplete" or
"requested source is not the latest inbound". The mail is ordinary: a reply
written in Outlook, a folded subject, text under a quote delimiter, or a mail
from one participant after which another wrote. It looks like damaged mail or a
bad sync, and it is neither.

**Root cause.** Before every reply a person asked for, the kernel read the thread
from Gmail and required sender, second, subject and newly written text to equal
the engine's copy. A parser extracted that text by quote format and returned
nothing for a format it did not know. The compared text had stopped being used on
2026-11-23, when composition moved to the engine; the check stayed as a refusal.

**Why earlier repairs failed.** None removed the comparison. October's work logged
the refusal better and accepted one quote format, `-----Messaggio originale-----`.
November's moved composition to the engine and left the check behind. December's
first one repaired other engine defects, on one clone's engine only. Two test
files required the refusal, so a green suite proved that it worked.

**Fix.** The comparison is deleted, not extended. The engine's row, named by ID,
is the source. The kernel test that forbids any mailbox read or quote parsing on
this path covers formats nobody has listed yet. From `v0.78.1` the thread ID goes to
the engine as typed; before, the kernel rewrote three rare forms of it, and the engine
then found no mail.

**How it was verified.** On 50 fixed threads per clone, `v0.76.1` refused 43 on
the MrCall clone and 34 on Café 124. `v0.77.0` and `v0.77.1` refuse 0 and 5. The five
are all `draft_exists`, and each has a draft in Gmail. On both clones one run created,
replaced and trashed real drafts and left Sent unchanged.

**How to diagnose.** Run `cs draft-reply --check --thread-id ROOT`: it writes
nothing and names one cause. `engine_too_old` means that the engine lacks the
capability. [`cs/reply_refusals.py`](../cs/reply_refusals.py) lists every cause; for
one that the engine returned, read the engine's log of that request before the
customer's mail. `scripts/person_reply_measure.py` counts causes over a fixed list
of threads.

**Rule.** Do not add a source check in front of a person's reply. A cause that
must stop it belongs in the engine, in the closed list of
[`cs/reply_refusals.py`](../cs/reply_refusals.py), with a next step that works.

## 2026-10-06 — Self-owner history was mistaken for a colleague reply

**Local candidate fix; release pending.** A fan-out asking a colleague's own
mailbox for messages from that colleague reads their outbox to third parties as
reply evidence. It can falsely report prior company contact, permanently block
a colleague contact and generate one header FETCH per message.

**Operator decision, 2026-10-06 (original quotation).** “non capisco. se un
collega umano ha risposto, il thread diventa suo e il kernel lo deve mettere
come non più suo. metti nel brief che bisogna capire come fare, ovviamente
la cosa più normale sarebbe avere i task assegnati alle persone”. Only a real
answer is reply evidence; human thread ownership has a separately reviewed
[design](2026-10-07-human-thread-ownership-design.md). Explicit engine task
assignment is now implemented in the compatible release candidate; production
trust installation and clone acceptance remain release obligations. The
quotation records the original authority.

**Guard.** One shared self-owner filter skips normalized owner/address pairs
before opening IMAP. Single-address and bulk readers use it; merged scope names
read, unreadable and skipped mailboxes. Deliberate skips alone remain complete,
while unreadable evidence refuses applicable sends. Batched shared readers use
200-UID BODY.PEEK chunks and raise on non-OK SEARCH/FETCH. Dossier names unknown
correspondence and preserves independent sections instead of deriving a verdict
from an unread result. Fixtures preserve genuine exchanges and non-owner gate
ASKED sets/verdicts, and prove the original false YES becomes no.

**Explicitly excluded SEARCH-status holes.** `headers_for_addresses_on`,
`sent_body_match`, `inbound_recent` and `sent_recent` still have non-OK SEARCH
paths that can look like absence. This work does not fix their reconcile,
duplicate-check or sweep semantics. Live per-chunk latency, both maintained
clones' FULL acceptance and clone-owned direct wrapper callers remain release
obligations in the [local plan](execution-plans/2026-10-06-fanout-bounded-reads.md).
No tag, clone upgrade or live send is part of this candidate.

## A gated engine tool "hangs the engine" — it was our own client deadlocking

**Fixed in `v0.3.7`.**

**Symptom.** `cs chat --allow send_draft` composes and sends — the mail really
lands in Gmail Sent — and then never returns; the caller is killed at its own
timeout (SIGTERM/143). Same for every `update_memory` write-back. The natural
reading is "the engine hung after the tool ran", and that reading is wrong.

**Root cause, client-side, in `cs/rpc.py`.** `EngineClient._recv_loop` is the
only consumer of the WebSocket and it `await`ed the notification handler inline.
`chat()`'s handler answers a `chat.pending_approval` by calling
`await client.call("chat.approve", …)`, which ends in
`await asyncio.wait_for(fut, …)` — on a future only the receive loop can
resolve. The approve *request* goes out (the send completes before the await), so
the engine approves and the tool genuinely runs; every frame after that is
buffered and never dispatched. Sixty seconds later the inner `wait_for` raises
`TimeoutError` **inside** `_recv_loop`, the `except (ConnectionClosed,
CancelledError)` clause does not catch it, the receive task dies silently, and
the outer `chat.send` future is never resolved *nor failed*.

**Blast radius is wider than it looks.** The handler calls `chat.approve`
unconditionally, including `mode="deny"` — so `cs ask` and `cs draft-reply`,
both of which pass `allow_tools=set()`, hang identically whenever the model
merely *attempts* a gated tool. An empty allow-set is not protection here.

**Evidence it was never the engine.** Daemon journal, 2026-07-25: `chat.approve`
delivered 09:14:07, SMTP sent 09:14:09, `chat.send` **returned in 43.2 s** at
09:14:14 — and the client was killed at 09:16:00 having never consumed a result
delivered 106 s earlier. It also left the engine holding a zombie turn per
abandoned call (one ran 18m49s after the client was gone, burning tokens).

**Fix.** Never await the handler inline: spawn it with `asyncio.create_task` into
a tracked set, cancelled in `__aexit__`. Plus defence in depth — `_recv_loop`
now fails every pending future on ANY exception, not only on connection close,
so a dead reader surfaces as an error instead of an indefinite hang, and a failed
handler is reported on stderr rather than at garbage-collection time.

**How it was verified** (2026-07-27, live, against the support@mrcall.ai engine —
not a unit test): a turn containing **two** gated `update_memory` calls returned
in 50 s with both applied; pre-fix only the first ever landed. The daemon journal
shows `chat.send -> result` followed by a clean `CLOSE 1000` in both directions,
so no zombie turn is left behind. Reproduced first against a fake engine replaying
the live frame timing, where the approve path and the deny path both hang on
`v0.3.6` and both return on `v0.3.7`.

## `send_mail` opened a new thread for every reply

**Fixed across `v0.3.5` + `v0.3.6`.**

`build_mime()` set no `In-Reply-To`/`References`, so a reply to a customer arrived
as a fresh thread — invisible as an answer to them, and untraceable by any
"did we already answer this?" check that reads `References` back. Adding the
headers in `v0.3.5` was not enough: those two fields are absent from
`email.policy.default`'s header registry, so they fold as unstructured text and
any Message-ID too long for one 78-column line came out RFC2047 encoded-word
mangled. Measured on a live mailbox, 2 of 25 repliers had inbound Message-IDs
over 78 characters, so `v0.3.5` threading silently did nothing for them.
`v0.3.6` builds the message with `policy.default.clone(max_line_length=998)`;
verified in delivered mail on a 105-character id, reproduced verbatim.

Mapping the two headers to `MessageIDHeader` in a cloned `header_factory` was
tried and rejected: it fixes `In-Reply-To` and silently truncates a multi-id
`References` to the first id.
