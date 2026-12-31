# A ready-made customer-service operator

cs-kernel is an agentic platform that runs your customer service.
It reads your inbox(es), whatsapp, or any other channel, answers in
your company's voice, runs periodic loops, and manages campaigns end
to end — with a memory of every relationship.

What it actually does is adding a powerful harness on top of **[mrcall-desktop](https://github.com/hahnbanach/mrcall-desktop)**, leveraging also on external platforms like OpenCode, Claude Code or Codex. 

One real requirement: you must be able to use the terminal. CS is terminal-based. 

### What a morning looks like

While you slept, the operator worked: it triaged everything that came
in, wrote every reply — in your company's voice, with each
correspondent's full history in mind — and advanced the campaigns that
were due. You open Claude Code (or OpenCode) in your project folder,
and the session in front of you is not a generic chatbot: it **is**
your customer service. It holds every relationship, every open task,
every promise and its date — the total recall no human operator
sustains across hundreds of threads.

```text
> what's new today?

support@acme.com ✓ · overnight: 11 mails handled · 9 replies written · 2 campaigns advanced

Ready to go — in Gmail → Drafts:
  studio.bianchi@example.it    Re: number unreachable after the migration
  academy@example.com          Re: calendar integration
  … 7 more

Brought to you (1):
  pms@example.com — third report of the same bug, and on Aug 11 we
  promised a fix. A template apology would make this worse: they need
  a date, or a call. Say the word and the reply goes out.

> the fix ships Friday — write it straight, and offer them a call

Done: in the thread, in your voice. Anything else from the list?
```

That is the product: **everything handled** — and the one case where
another apology would have burned the customer, it understood the
situation and brought it to you with a recommendation. On day one every
reply waits in Gmail Drafts for your send. Interactive sending requires
your authorization and the configured send permissions; the supplied
headless cron wrapper keeps its own send denials in force.

---

## What you get

A complete customer-service operator, not an autocomplete:

1. **Triage and replies** for your whole inbox, in your company's voice,
   grounded in each correspondent's history — it answers what it can
   defend and brings you the rest with a recommendation
2. **Campaigns and follow-ups** advanced on schedule, with hard dedup
   against your own Sent folder and a pause file for subsequent guarded ticks
   and campaign sends; engine work and running processes have separate controls
3. **Memory that compounds**: every mail synced and every session worked
   makes the next answer better — no retraining, no CRM data entry
4. A **cron wrapper** for unattended triage and campaign drafts, with
   customer sends blocked by the wrapper

---

## Integrations

Integrations let the operator consult company systems and perform supervised
service operations. The kernel owns reusable code and workflows; each clone
supplies its own configuration, credentials and company procedure.

| Integration and guide | What we can do | Current status |
|---|---|---|
| [**Vonage SIP**](docs/integrations/vonage.md) | Inspect trunks, preview and perform authorized domain/user creation and public-IP ACL additions | Released; installed in both maintained clones, enabled in the configured clone |
| [**Shopify**](docs/integrations/shopify.md) | Look up customers by email and add order-count, spend and tag context to dossiers | Existing CRM adapter |
| [**Google Drive**](docs/integrations/google-drive.md) | Find and read shared documents and extract supported file formats | Existing read-only integration |
| [**Faire**](docs/integrations/faire.md) | Inspect the existing application setup and prepare account-access verification; handle synced Faire email through the normal mailbox workflow | Application credentials present in a clone; authenticated API access unverified; no kernel adapter |

Each guide explains configuration, supported requests, verification evidence,
limits and failure handling. The entries have different readiness levels:
credential setup, tested development code and deployed functionality are stated
separately. Read the relevant guide before promising or performing an operation.

[Provider connections](docs/provider-connections.md) explains the configuration
boundaries between the new connection surface and the existing CRM/Drive paths.

---

## Prerequisites

What you need:

- **Python 3.11+** and **[uv](https://github.com/astral-sh/uv)**
- **Codex**, **Claude Code**, or **OpenCode** (the session you work in; agent access is paid separately)
- A **mrcall-desktop** engine profile
- Email IMAP for the operator mailbox (supported Google Mail at the moment)
- Primary mailbox IMAP/SMTP access configured in the engine with its existing
  app password; mailbox drafts require no separate Gmail OAuth grant

---

## Setup example: ACME

Say your operator address is `support@acme.example`.

### 1. Install [mrcall-desktop](https://github.com/hahnbanach/mrcall-desktop) and sign in

**[mrcall-desktop](https://github.com/hahnbanach/mrcall-desktop)** is a separate desktop app: it holds the mailbox sync,
the memory and the task list, and it fronts the **engine** — the daemon
that does the mail work.

Launch MrCall Desktop, sign in with the Google account for your support
mailbox, and click **Activate** in the sidebar: that provisions your
engine, which then runs continuously — your operator does not stop when
your laptop sleeps. Run `cs` on a machine where you have signed in to
the app (that sign-in is what the next step reads its configuration
from).

### 2. Create your company project

Copy-paste this whole block into the terminal. Nothing to install first:
it fetches the latest release and runs the setup wizard directly.

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh    # once, if uv is missing
# Resolve the newest release tag and run the wizard from it — always a tag, never a branch.
TAG=$(git ls-remote --tags --refs https://github.com/malemi/cs-kernel 'v*' | sed 's|.*refs/tags/||' | sort -V | tail -1)
uvx --from "cs-kernel @ git+https://github.com/malemi/cs-kernel@${TAG}" cs init
```

The `cs init` wizard prompts various questions to setup your agentic customer service
platform. It should not be difficult, as all technical questions
are prefilled.

The wizard never asks you to type a uid. It reads the mrcall-desktop sign-in
on this machine: one profile is used as is, several and it picks the one
matching the operator email you just gave — or lists them for you to choose by
number. If it says no sign-in was found, that is Step 1 missing: sign in to
mrcall-desktop as that mailbox and re-run.

The wizard also accepts an explicit desktop handoff:

```bash
cs init --descriptor "/path/to/cs-descriptor.json"
```

This selects that exact profile even when other profiles exist. The handoff
contains a refresh credential: keep it outside the workspace. Invalid handoffs
stop initialization instead of selecting another account. Connection settings
come from the selected engine; if unavailable, the wizard asks you to confirm
them. The descriptor and mailbox password never enter the workspace's tracked
files. Use the latest release; older tags may not provide these setup commands.

Here is what to expect for ACME:

| Question | Example |
|---|---|
| Company name | `ACME Corp` |
| Display name | `ACME` |
| From name for emails | `ACME` |
| Short slug | names your project (`acme` → `acme-cs/`); the wizard suggests one, Enter accepts |
| Operator email | `support@acme.example` (required) |
| Engine URL + owner uid | read from Step 1's sign-in, never typed |
| Default account | `support` + that same uid |
| CRM / producer / SMS / Drive | leave defaults unless you know you need them |
| Mailbox app password | You need your gmail [app password](https://support.google.com/mail/answer/185833?hl=en) |

When you confirm, you get a folder **`acme-cs/`**.

If you are interested, `cs init` wrote all the info into `~/.acme-cs/.env`.

The install prompt creates `.venv` and installs the pinned kernel after an
explicit **y**. The wizard then offers engine login, also with a
default-no confirmation. A declined install leaves a created workspace; a
failed install or login exits nonzero with the stage to retry. Successful login
confirms the configured UID. It does not prove email preparation is complete.
Skip steps already completed by the wizard.

### 3. Install the project pin (only if you said no above)

Your project has its own private copy of the tool, pinned in
`requirements.txt` — upgrades happen when *you* decide, per project.
Do this only if you skipped the wizard's own install prompt:

```bash
cd acme-cs
uv venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
uv pip install -r requirements.txt
```

### 4. Sign in

If you skipped step 3, enter `acme-cs` and activate its environment first.
If you completed step 3, you are already there:

```bash
cd acme-cs                        # only if you skipped step 3
source .venv/bin/activate          # if not already active; Windows: .venv\Scripts\activate
cs login
```

It picks up Step 1's sign-in (`selected: email (uid)`), stores a session
under `~/.acme-cs/` and proves it with one live call. When something is
off it tells you exactly what to do — paste a `FIREBASE_WEB_API_KEY` line
into `~/.acme-cs/.env`, or go back to Step 1 — do that and re-run it.

### 5. Check the engine

```bash
cs whoami
```

One real call through the engine. Expected:

```text
signed in as support@acme.example
uid: AbC123dEf456gHi789jKl012mNo3
session valid until 2026-08-21 12:54 CEST (auto-renews)
```

`not signed in — run cs login` → redo step 4. Anything else:
Troubleshooting below. (Raw JSON, if you want it: `cs whoami --json`.)

Run `cs setup` (or `cs setup --json`) for the
full readiness report. It checks workspace files, configured mailbox settings,
the expected engine identity, email preparation, company memory, and whether
Codex or Claude Code is on this terminal's PATH. Exit zero means those checks
passed; mailbox credential validity and external-agent login remain unverified.
Missing evidence on an older engine is reported as unverified. A connected empty
mailbox needs preparation, not another login. Memory processing proves neither
reply quality nor completed tasks.

The report starts no sync, training, generation, sending, installation, or agent.
Authentication may refresh existing local token caches. Each RPC response has a
15-second timeout, in addition to the existing authentication and connection
bounds. Address the first reported action, then repeat `cs setup`.

### 6. Open the TUI and work

Still inside `acme-cs/` with the venv active:

```bash
# pick one:
codex
# or
claude
# or
opencode
```

What each agent reads first is `AGENTS.md`, the project's instructions:
Codex and OpenCode load it natively, Claude Code reaches it through the
`@AGENTS.md` import in `CLAUDE.md`. `cs init` writes that `CLAUDE.md` once
and never touches it again, so a documentation harness may take it over —
the one in [mrcall-ai-kit](https://github.com/malemi/mrcall-ai-kit) does,
through its `/doc-create`. That is optional; nothing here depends on it.

Start the review skill: **`/cs-review`** in Claude Code, **`$cs-review`** in
Codex, or OpenCode's native skill invocation. This is the review bootstrap, zero
side effects: what the operator prepared for you (drafts waiting in
Gmail Drafts, open tasks, campaign flags) and, when a lead source is
configured, the day's outreach candidates with one dossier each. Or
just talk:

- *"What's still open in support mail?"* → triage review
- *"Load customer Northwind"* → customer skill (docs + engine memory)
- *"Draft a reply to …"* → grounded draft; **nothing is sent** until you
  review and approve it
- *"From now on, ask for the order number before handling returns"* →
  `cs-instructions`; an interactive human can teach, amend or withdraw a
  standing rule. Legacy mode verifies file publication and commits only named
  changes; managed mode requires human Desktop confirmation. It sends no mail.

Lost at any point? **`/cs-help`** in Claude Code, **`$cs-help`** in Codex,
or OpenCode's `cs-help` skill shows the whole map. The skills are
the product surface; the CLI is plumbing the AI (and you, if you want)
can call — map in [The `cs` CLI](#the-cs-cli) under Reference.

### Load procedures and discover available systems

The interactive bootstrap is **`cs-bootstrap`**: `/cs-bootstrap`
in Claude Code, `$cs-bootstrap` in Codex, or the named skill in OpenCode.
Older releases use `cs-capabilities`; `cs-bootstrap` is the canonical name. Plain invocation loads published procedures and mailbox
identity with a brief confirmation; systems discovery requires a systems request.
Its acceptance qualifications are in the
[bootstrap guide](docs/briefs/2026-10-08-capability-discovery.md).

Ask *"Load our company procedures and explain how we handle refunds"*.
The workflow reads authenticated published procedures and mailbox identity into
this conversation and reports missing, unwritten or unreadable guidance. Published
reads require engine reachability, without MCP or ai-kit. Legacy file authoring
and managed Desktop authority remain distinct. Loading existing
rules does not edit them, publish them or teach future sessions. To teach or
change a standing rule, use `cs-instructions` as described above.

For *"Which systems are connected, and what can you read?"*, the workflow
checks engine capabilities and, when supported, its read-only RPC catalog.
Engine systems are separate from the host agent's connectors. Discovery
explains available operations; executing one requires your request and its
applicable approvals. An unreadable catalog leaves availability unknown.

---

## Day-to-day mental model

Three pieces:

1. **The engine** — the always-on daemon behind mrcall-desktop. It holds
   the synced mailbox, the relationship memory, the tasks, and a writing
   voice trained on your own sent mail. It keeps working when your
   laptop doesn't.
2. **Your session** — Codex, Claude Code or OpenCode opened in `acme-cs/`, with
   the pre-built skills (`/cs-review`, `/cs-account`, …) that read and
   drive the engine. This is where you talk to your customer service —
   and where you build on it.
3. **Your automations** — the cron ticks *you* choose to run: the
   ready-made operator (type `/cs-cron` in a session — triage +
   campaigns, unattended) and any recurring job you invent.

Pieces 1 and 2 come ready from this kit; piece 3 is yours — and piece 2
is how you build it, with a workflow command for each move: `/cs-cron`
installs, pauses or removes the operator tick from inside the session;
`/cs-campaign` designs a new campaign and produces the whole automation —
the **pack** (`campaigns/<name>/` — copy, timing, playbook), wired so
the regular tick advances it. That
is how we run our own migration campaigns: designed in a session one
afternoon, then ticking on their own schedule for weeks — and months
later "have we ever done something like this?" is answered by
`cs campaign packs`, and re-running one is copy-and-edit.

| You care about | What happens |
|---|---|
| Customer context | Skill loads shared written projects + **entity memory** |
| Memory over time | Engine keeps relationships as mail is synced and you work |
| Replies | Written end-to-end; land in Drafts for authorized sending |
| Campaigns | Templates/packs advanced as drafts unless you opt into send mode |
| Stop subsequent operator ticks | Create `~/.acme-cs/CS_PAUSE`; engine work and already-running processes are separate |

### Shared written projects

Project records live in the company engine with recoverable revisions, separate
from synthesized entity memory. Both the kernel's project commands and an engine
providing `projects.*` RPCs are required; older engines report an upgrade action.
The [implementation plan](docs/execution-plans/2026-09-10-shared-project-memory.md)
records acceptance and rollout status.

Use `cs project list` and `cs project show <name>` to read selected records.
`cs project checkout <name> .project-work/<name>` creates an editable copy;
`cs project save .project-work/<name> --commit` saves verified revisions.
Import existing folders with `cs project import docs/projects --all` (preview),
then `--commit`; originals are retained and existing divergent data is refused.

### How memory gets rich

You don’t “train a model” by hand. You:

- work interactively (customers, drafts, questions)  
- let mrcall-desktop **sync the mailbox** into entities/memory/tasks  
- optionally write durable facts the AI should keep (when you ask it to)  

Next sessions — interactive or cron — start from that memory instead of a blank page.

---

## Troubleshooting

- **`not signed in — run cs login`** — the exact line every engine-backed
  verb prints when no session is stored yet, or the stored one does not
  match this clone's configured uid. Run `cs login` (step 4 above).
- **Connection refused / the engine seems unreachable** — the daemon is
  not answering at the configured WebSocket URL. During `cs login` this
  is caught and printed as one line (`cs login: stored the session, but
  the proof call to '<url>' failed: …`); on other verbs (`cs whoami` and
  friends) it prints a configured-engine connection diagnostic and exits
  unsuccessfully. Check that the engine is running and reachable at
  `[engine].ws_url` in the clone manifest. The engine can run on another
  machine; the configured URL determines where `cs` connects.
- **`cs login: no profile descriptor found under ~/.zylch/profiles/ —
  sign in to the mrcall-desktop app first (it writes the descriptor at
  sign-in)`** — you have not signed in to mrcall-desktop on this machine
  yet, or your build predates the v0.1.29 descriptor writer (Step 1).
  Sign in (or update the app), then re-run `cs login`.
- **Nothing shows up in Gmail Drafts after a tick** — inspect
  `cs logs locations --local --json` and `cs logs recent --json`, then follow
  the matching trace and reported coverage limits. Check
  `~/.<slug>-cs/CS_PAUSE` separately: it prevents subsequent guarded ticks,
  while running processes and engine work have independent controls. Use the
  [log-driven diagnosis workflow](docs/log-diagnosis-workflow.md) to distinguish
  a legitimate hold from missing work and a supported cause from an unknown.
  The legacy `~/.<slug>-cs/cs_operator.log` supplies additional private context.

---

You’re set up. Everything from here on is reference material for when you
need it, not more onboarding.

---

## Reference

### The `cs` CLI

`cs --help` is the reference: one line per verb there, details under
`cs <verb> --help`. The map — **setup**: `init`, `update`, `login`,
`accounts`, `cron`; **read-only**: `review`, `plan`, `dossier`, `ask`,
`whoami`, `thread`, `contacted` (the re-contact gate: one mailbox, N days),
`history` (the other question: has this company EVER written to or heard
from this address across the configured scope — a mailbox is never asked
about its own owner; every answer prints read, unreadable and skipped mailboxes), `unanswered`, `tasks`, `business`,
`drive`, `llm`, `config` (the settings in force and which file declares
each — ask it rather than reading the manifest and the `.env` chain);
**gated writing**: `draft-reply` (one mailbox draft that answers a mail), `reply-send` (authorized scheduled direct reply), `draft-send` (named mailbox draft), `chat` (explicit tool approvals), `campaign` (Sent-dedup, pause file), `draft-delete` (move
ONE named draft to Trash), `tasks
create`/`close`, `handled` (this contact was resolved off-email — by phone,
WhatsApp, in person — so their mail up to that moment stops being raised),
`escalated` (the opposite: NOT resolved, but a human has personally taken the
contact over, so nobody else writes to them and it is listed as his, with an
age, instead of being handed out as work);
**standing rules**: `instructions` (preview compiled company rules;
`--commit` publishes them through the engine); **plumbing**: `rpc`, `project`.

The mailbox owner can run `cs history --sent-inventory --json` for a read-only
inventory of the entire primary Sent folder. The command accepts neither an
email argument nor `--account`, and scheduled agents cannot run it. Exit 0
and `complete: true` mean the initial and final Sent folder designation,
UIDVALIDITY, UIDNEXT and UID inventories agree, with no membership or UID state
change observed in the IMAP responses through session close. The JSON names `owner`,
`folder`, `uidvalidity` and `uidnext`. Compare UIDNEXT between inventories as well
as the UIDs and header hashes, because an append followed by an expunge can
leave the UID set unchanged.
Its UID-ordered `rows` contain `uid`, `message_id`, `date`, `from`, `to`, `cc`,
`bcc` and `header_sha256` for the exact fetched header literal. An empty folder
is a successful empty inventory. Exit 3 means the read failed or
the inventory changed. `identity_complete: false` and per-row `identity_gaps`
flag unreadable historical identities even when UID coverage is complete. A
correctly framed empty header literal retains its UID and SHA-256 with identity
gaps. An identity gap prevents a claim of absence based on that identity. Visible Bcc
headers provide no assurance about hidden envelope recipients. Keep the
inventory private.

### Company thread assignments

`cs assignment status`, `preview`, `export` and `commit` consume the engine's
company task subtype. An independent host operator approves exact writes;
unknown or human-held thread authority blocks scheduled preparation. A person
can ask for a reply on a held thread.
A local `handled` record does not settle company ownership without an exact
engine acknowledgement. Current availability and examples are in
[the assignment guide](docs/task-assignment.md).

### Replies

`cs draft-reply "Prepare a reply" --thread-id ROOT` creates one mailbox draft and
sends nothing. When a person asks, the command always returns a draft or one
sentence with the cause and a next step; it never compares the mail with another
copy. `--source-id` answers one exact mail, `--body-file` uses the person's own
text, `--cc` changes who is copied, `--check` creates nothing, and
`--replace HANDLE` overwrites a named draft. The engine must report
`person_reply: 1`.

A scheduled session names the mail with `--source-id` and uses none of the other
options; it needs `mailbox_reply: 1`. A send-enabled launcher uses
`cs reply-send`. Named send and Trash need `mailbox_drafts: 1`. See the
[mailbox draft lifecycle](docs/draft-lifecycle.md).

### The kernel's own model calls

Start with [operator runtime and controls](docs/operator-runtime.md) for exact
model, authentication, budget and pause boundaries, including the selected unattended host.


Three different things spend model tokens, and only the middle one is the
engine:

| Who | On what | Paid by |
|---|---|---|
| Agent host (interactive or selected scheduled executor) | reasoning and tool selection | its actual agent login/API authentication, independent of Desktop |
| The **engine** (mrcall-desktop) | replies and campaign copy — memory + trained voice | the engine's account |
| The **`cs` kernel itself** | the send guard's register judgment; classification a skill routes directly | a provider key in `~/.<slug>-cs/.env` |

That third one is small but real. Set `OPENROUTER_API_KEY` (or
`ANTHROPIC_API_KEY`) in your `.env` and the kernel talks straight to the
provider; leave it unset and those checks degrade to deterministic rules —
the guard still refuses, it just judges less. `cs llm` prints what your
configuration resolves to; `cs llm test` makes one real call.

### Optional: run it automatically (cron)

This is where the operator takes over the routine entirely: on a
schedule, unattended, it triages inbound mail and advances campaigns —
the same triage and drafting work as your sessions, without you in the room.
The supplied wrapper denies customer-send commands independently of the
configured mode and session permissions. A mode change does not enable
sending from this cron.

#### What’s already in the project

After `cs init`, you have:

- `bin/cs_operator_cron.sh` — one headless tick  
- skill `/cs-operator` — `/cs-triage-mail` + `/cs-campaign-tick`, then stop  
- kill-switch: `touch ~/.acme-cs/CS_PAUSE` (any slug: `~/.<slug>-cs/CS_PAUSE`)  
- log: `~/.<slug>-cs/cs_operator.log`  

The wrapper re-denies send surfaces so a cron run cannot “accidentally” send.

The default host requires the **Claude Code CLI** available to cron (default
`~/.local/bin/claude`, overridable with `CLAUDE_BIN`). An explicitly reviewed
`CS_OPERATOR_EXECUTOR=pydantic` launch uses the installed Python executor instead.
That route requires dedicated API, pricing and admission configuration; a Claude
subscription login is not an API credential. Follow the [runtime contract](docs/operator-runtime.md#pydantic-executor-authority-and-evidence)
and the recorded adoption gates before changing a schedule.

The cron line can load one file for the scheduled host before the wrapper runs
(`BASH_ENV=~/.<slug>-cs/operator-executor.env`). That file selects the executor
and the model, and holds the credential of the scheduled Claude run
(`ANTHROPIC_API_KEY`) with its spending cap per run in USD
(`CS_PRIMARY_BUDGET_USD`, passed to Claude Code as `--max-budget-usd`). Without
a key there the run uses the host's Claude Code login. `~/.<slug>-cs/.env` holds
the kernel's own credentials; the scheduled Claude run does not read it.

#### Try one tick by hand

```bash
cd acme-cs
source .venv/bin/activate
./bin/cs_operator_cron.sh
# then inspect Gmail Drafts / run your review skill in the TUI
```

#### Install a schedule (when you’re ready)

The CLI has a `cron` verb that reads `[cron].schedule` from your
`manifest.toml`, builds the crontab line with the absolute path to your
clone, and installs it idempotently:

```bash
cs cron install    # cs cron status | cs cron uninstall
```

If you'd rather manage it by hand instead, edit the crontab directly (adjust
the schedule to taste):

```bash
crontab -e
```

```cron
0 6-18/2 * * 2-5  /home/YOU/work/acme-cs/bin/cs_operator_cron.sh
```

Use the **absolute path** to your clone. Pause anytime with:

```bash
touch ~/.acme-cs/CS_PAUSE
# resume:
rm ~/.acme-cs/CS_PAUSE
```

Review the prepared drafts in an interactive session. Sending from that
session follows its authorization and permissions; the cron remains draft-only.

### Upgrading later

One command:

```bash
cd acme-cs
source .venv/bin/activate
cs update
```

It looks at the pinned origin first; when a newer release exists it asks —
`Found new tag (vX.Y.Z). Update? [y/N]` — and on **y** it re-pins,
installs, and re-runs itself on the new kernel before refreshing the
stamped files (your edits are kept, except the two security-critical
files — `settings.json` and the cron wrapper — which are applied with
your version saved as `*.local-bak`). Anything but an explicit **y**
changes nothing: a pin that updates itself is not a pin. Offline, the
check is skipped in one line and the refresh proceeds.

That is the whole upgrade — three things happen behind that one **y**:
the pin in `requirements.txt` moves, the new kernel is installed into
your `.venv`, and the stamped files are re-rendered from it.

**`--pin` is the escape hatch, not the normal path.** `cs update` only
ever offers the *newest* tag, so name a version explicitly when you want
a different one — above all to **go back**:

```bash
cs update --pin v0.9.1      # roll back (or jump to a specific tag)
uv pip install -r requirements.txt   # --pin rewrites the pin; it never installs
cs update                   # re-stamp the files from that kernel
```

And to look before leaping, writing nothing at all:

```bash
cs update --check           # installed vs latest, plus the re-collaudo tier
```

Every kernel upgrade owes a re-collaudo per the new tag's CHANGELOG
entry — the prompt names the tier when the entry declares one. Then
reopen `codex`, `claude` or `opencode` in that folder.

### Safety (defaults)

- **Draft first** — automated paths are not free-fire send.  
- No cold outreach without a proper contact check.  
- Contact history uses **Gmail’s own Sent mail** as ground truth.  
- `~/.<your-slug>-cs/CS_PAUSE` prevents subsequent guarded ticks; it does not terminate a running tick or stop the engine.

The supplied headless operator remains draft-only even when interactive
sending is enabled.

### Versioning

Install a **version tag**, not a floating branch. The snippet resolves the
newest release tag at install time, so it never goes stale:

```bash
TAG=$(git ls-remote --tags --refs https://github.com/malemi/cs-kernel 'v*' | sed 's|.*refs/tags/||' | sort -V | tail -1)
uv pip install "cs-kernel @ git+https://github.com/malemi/cs-kernel@${TAG}"
```

See [CHANGELOG.md](CHANGELOG.md) for what each release changes.

### License & status

MIT. Public setup kit for operators that sit in front of **mrcall-desktop**.
You still need engine access, credentials, and human review in draft mode.

The install snippets above resolve the newest release tag at run time. See
[CHANGELOG.md](CHANGELOG.md) for what each release changes, the current
operational pin of the live clones, and the re-collaudo each release
requires.
