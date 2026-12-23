# A reply a person asks for is never refused by a source comparison

## Intent

When a person asks for a reply, `cs draft-reply` prepares it. How the customer's
mail program quotes older messages, who else wrote in the thread, and whether the
thread is held must not stop it. This brief removes the check that keeps
refusing. It does not add another exception to that check.

This is a brief only. It authorizes no implementation, release or clone upgrade.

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
   Message-ID as the identity, then set the wider rule: a person's explicit
   request to write is never refused by a hold, an assignment or a source
   comparison, and the work belongs in the engine. The engine's MCP route was
   built on that rule. This command was left as it was. Evidence: meta-repository
   session record `617dd083-145f-41e1-975e-e50096c231f4`.
3. **23 November.** Commit `3e65dcd` moved composition to the engine
   (`drafts.compose_reply`). Until then the kernel pasted the Gmail body into a
   prompt, and the comparison protected that text. Now `prepare` uses only
   `source(...)["id"]`, and the compared bodies are discarded. The check lost its
   purpose and stayed in place as a refusal.

Tests keep it in place. `test_interactive_draft_continuity.py` and
`test_draft_source_logging.py` require exit 3 for an unknown quote, a named older
source and a newer participant. A green suite therefore proves that the
refusal works, not that a person can reply.

## Requirements

1. **No comparison on a person's request.** The kernel does not read Gmail or
   compare text, subject or date before calling the engine. The engine row,
   named by ID and carrying its Message-ID, is the source. The engine already
   verifies the row's mailbox, thread and Message-ID in `mailbox_reply.compose`.
2. **The person chooses which mail to answer.** `--source-id` selects exactly that
   mail and its sender, even if others wrote later or its new text is empty.
   Without it, the source is the latest inbound mail in the engine's thread.
3. **Report instead of refusing.** The result lists messages that arrived after
   the chosen one, with sender and time. The draft exists either way.
4. **Exact text and recipients.** A person can supply finished text and Cc
   (`--body-file`, `--cc`) without a model rewriting them, through the engine's
   `drafts.create`. On 2026-12-23 this needed a raw RPC the clone settings deny.
   If the source already has a draft, the command says so and names it.
   `drafts.create` returns the older draft with `created: false`, which must not
   be presented as the requested text.
5. **Delete, do not bypass.** Remove `source`'s comparison, the Italian-header
   exception and their diagnostics. Replace the tests that require the refusal.

Remaining refusals are facts, each naming its cause: unknown or foreign source
ID, no Message-ID, only the company's own address to answer, engine unreachable.

## Boundaries

- Scheduled replies keep every hold, assignment, Sent and launcher check. They
  must name `--source-id`; the plan checks every stamped scheduled command for it.
- `draft-reply` still only creates a draft. Sending stays `cs draft-send`.
- `authored_plain` also serves `draft_state` and `gmail_archive`. Those uses do
  not gate a person's reply and are not changed here.
- Source and tests contain no customer names, addresses or correspondence.

## Dependencies in the engine (`mrcall-desktop`)

- The reply model can answer `needs_review` and produce no draft, for a person's
  request too. That is another refusal and needs its own change there.
- Generated replies were all refused when the model returned a reasoning block.
  This is fixed on the Support engine (`dev83-3ba8d3b55876`). The Production and
  Mario engines run `dev81` and still refuse. The second clone cannot pass
  acceptance until its engine is updated.

## Acceptance

1. The four cases above, rebuilt as synthetic mail, each reach exactly one engine
   call and one draft addressed to the chosen sender. Run them on `v0.76.1` first:
   each must fail there, or it does not reproduce the incident.
2. A test fails if a person's request opens Gmail or reads quoted text before the
   engine call. It covers formats nobody has listed yet.
3. A read-only run over the latest 50 customer threads in each maintained clone
   reports refusals before and after. After the change there are none, except
   the factual causes listed above. This number has not been measured yet.
4. In the installed MrCall clone, a person drafts a reply to a real Outlook mail,
   and to a participant who did not write last, and reads both drafts in Gmail.
5. Scheduled-path tests pass unchanged. The release follows the FULL tier on both
   clones, because it touches a send-adjacent path and the CLI.
6. `docs/known-issues-and-solutions.md` records this incident with the release
   that fixed it. **Nobody reports it as resolved before items 1 to 4 pass on the
   installed package.** Diagnostics, a brief or a green suite do not count.

## Assumptions and one open decision

- The change ships as `v0.77.0` from `v0.76.1`, because `main` carries unreleased
  Desktop components. It is then integrated into `main`.
- **Do-not-contact list.** Today it also refuses a reply a person requests. The
  proposal is to keep refusing and name the list entry, because the operator put
  the address there. The alternative is to warn and create the draft.

## Rejected alternatives

- Teach the parser more Outlook formats. That is the approach that failed.
- Compare Message-IDs and fall back to text. The fallback would refuse again.
- Send from another mail client. It bypasses the product instead of fixing it.
