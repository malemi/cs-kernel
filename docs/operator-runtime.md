# Operator runtime, models and spending

The agent host executes the skills; the `cs` CLI executes their commands. In an
interactive workspace the host is the user's chosen coding agent. Unattended
operator ticks select their host through the generated
[`bin/cs_operator_cron.sh` template](../cs/templates/project/bin/cs_operator_cron.sh.j2)
and the kernel's deterministic supervisor. The wrapper retains its legacy Claude
default until reviewed adoption explicitly exports `CS_OPERATOR_EXECUTOR=pydantic`.
That selection launches a Python executor child instead of `claude -p`; it does
not launch the configured legacy Claude executable. Interactive hosts are unchanged.
This is distinct from a headless engine daemon:
that daemon is an RPC service whose LLM work uses provider APIs.

[Operational logging](operator-observability.md) provides `cs logs`, DEBUG-first
records and a ten-minute filesystem problem collector on both maintained clones.
The human launches `cs-diagnose` to investigate. Routine technical notices are
recorded in the private problem inbox instead of being emailed to users. The old
scanner/SMTP services and off-host watchdogs are disabled; engine readers remain
available. Logging does not establish current customer-mail reliability.

| Execution path | Model/auth owner | Budget boundary | Pause boundary |
|---|---|---|---|
| Claude Code operator reasoning/tool selection | Primary authentication uses the Claude subscription or an API key. Optional fallback: explicit manifest model and saved OpenRouter key supplied to that process | Primary account limits or fallback key limit; the engine ledger does not cover either | Wrapper checks `~/.<slug>-cs/CS_PAUSE`; the local supervisor checks before/after intake and before fallback; does not terminate a running process |
| Pydantic scheduled reasoning/tool selection | Explicit executor API provider/model/key binding; Anthropic or the existing OpenRouter Anthropic Messages route; no reuse of a Claude subscription login | Separate soft target and supervisor-admitted ceiling, conservative request reservations and retained uncertainty; neither the engine ledger nor session quota covers it | Same wrapper and supervisor pause boundaries; timeout/cancellation cleanup revalidates owned process identities |
| Engine-paid analysis, memory, task judgement and contextual generation | Active engine profile `LLM_PROVIDER`, model preset/role overrides and personal key or MrCall credits | Engine profile's daily reservation ledger | Preparation pause/automatic-update settings govern paid processing; budget zero refuses new paid engine requests |
| Subscription mail analysis (`cs analysis run`) | Authenticated engine RPC for the clone profile and the operator's Claude subscription login for model answers | Subscription quota. Backlog stops at its weekly utilization ceiling or when utilization is unknown. The job rejects API credentials and answers reporting paid extra usage | Separate analysis cron and `analysis.lock`. `CS_PAUSE`, the operator lock and the engine's paid-preparation pause leave this path eligible |
| Kernel direct classification | Clone/provider env and `model_config.py`, independent of engine profile | Direct provider billing; no engine reservation or daily cap | Not disabled globally by `CS_LLM_ROUTE=engine`; caller-specific guards apply |

An operator tick can spend on three separate billing paths: its selected host reasons, commands request
engine generation, and a send guard requests its own classification. A read-labelled
RPC is not a zero-cost guarantee: ordinary `emails.needs_reply` can invoke engine
model classification. Deterministic health assessment and problem collection consume
recorded execution evidence and issue no extra model requests. A draft-only
policy does not make reasoning or generation free. Charging Claude to a subscription rather than
API billing must be checked in its actual runtime authentication, not inferred
from `claude -p` or the engine's credentials. The legacy supervisor's primary run
adds `--max-budget-usd` when `CS_PRIMARY_BUDGET_USD` supplies a valid positive cap;
an unset cap leaves its command unchanged and an invalid cap refuses before launch.
The fallback retains its independently configured model and cap. The budget flag
is a soft guard that may be exceeded by one model call.
The alternate key's provider-side limit is the final spending boundary. Never
assume the engine's selected model is Claude's.

A clone-owned executable may supply primary API authentication and its own
budget flag before invoking Claude. Inspect that executable as well as the
supervisor: the generic primary flags do not establish the clone's actual
billing route or cap.

A `knobs.cron_fallback_budget_usd` of `0` turns this backend's fallback off, and
no refusal moves the run to another service. It belongs on every clone whose cron
runs on the operator's subscription. A structured 429 that did no work records
status `waiting`, reason `quota_wait`, with the limit's window (`five_hour` or
`seven_day`) and reset time, as a warning in the problem inbox, and exits `75`. A
402 records its own cause and stops. A quota 429 after work started is a stop.
Every quota refusal replaces `<state_dir>/operator-quota-wait.json` atomically
(`limit_window`, `reset_at`, `written_at`), and the next tick that succeeds
removes it. The daily alert reads the quota from that file and nowhere else.

For the legacy backend, the supervisor in [`operator_recovery.py`](../cs/operator_recovery.py) starts a
second Claude process only after a structured, immediate quota or payment
refusal proves no tool ran and no tokens were billed. It reuses the same prompt,
command allow list, command deny list and headless send marker for both attempts.
Before launching Claude, it checks that a `send` triage mode has explicit send
permissions and the headless send marker, while a `draft` mode has neither.
A mismatch stops the tick and records a stopped-run problem. A three-hour
process watchdog stops a hung tick and
records the stop; it never retries that tick. The manifest must set
`knobs.cron_fallback_model` to an
explicit Claude model route and `knobs.cron_fallback_budget_usd` to a positive
per-tick amount; with a budget of `0` it behaves as above, and with any other
unusable value it stops and records a technical problem. The
fallback key comes from the engine's saved `OPENROUTER_API_KEY` secret. It is
passed in process environment, so tools launched by Claude may inherit it;
the key must have a provider-side spending limit. It is never written to the
Claude settings file or placed in command arguments. Existing workspace trust
and permissions are used for both attempts. A fixed, non-LLM technical notice records service changes,
effective model changes and stopped runs in the filesystem inbox. The retained
notice renderer distinguishes informational backup/model changes, recovery and
unconfirmed/stopped runs; rendered subjects are diagnostic data, not automatic
mail delivery. Existing queued notices migrate only after durable recording.

The local candidate reports symptom, evidenced cause, affected provider/account,
repair and post-repair behavior. It distinguishes account payment refusal from a
proved exhausted OpenRouter key cap, API billing from Claude subscription usage,
authentication from request permissions, and per-run budgets from engine budgets.
Repair links point to the relevant provider billing, usage or key page. Known
account emails, organization/workspace/creator IDs and masked key identifiers
identify the credential involved; the recipient mailbox and engine profile UID
are explicitly not evidence of the provider payer. Unknown causes and identities
remain explicit, with captured safe codes and concrete read-only diagnostic
commands using the scheduled executable and workspace. There is no assumed
administrator or invented contact address.

Legacy primary identity comes from the configured Claude-compatible executable's
read-only `auth status --json`, with a five-second deadline and 16 KiB retained
response limit. Custom launchers must honor that command contract. Failed probes
never prevent the scheduled run. API authentication never borrows a saved OAuth
email. Inherited key fingerprints and endpoint overrides are used only for native
executables; opaque wrappers may replace those values, so unreported identity
stays unknown. A firstParty API report from an opaque wrapper is also insufficient
to establish the provider: Claude-compatible gateways can report that same value.
Rejected backup credentials point specifically to the engine profile's saved key
in Desktop Settings. The backup identity uses the exact saved OpenRouter key and its
[read-only key metadata](https://openrouter.ai/docs/api/api-reference/api-keys/get-current-api-key).
This lookup has a five-second request timeout and 16 KiB response limit; failed
lookups retain the masked key. Limits are re-read after a failed backup attempt.
Diagnostic classification does not authorize replay: the independent pre-work
proof remains required before a backup run can start.

Ordinary account repairs require no daemon restart or manual replay; the next
enabled, unpaused scheduled tick tries the main service again. A completed backup
is informational. If both routes fail, repairing the main service alone can
restore the next run. Uncertain or interrupted work requires checking recent
sent messages and drafts before manually repeating it. Unknown failures receive
a concrete diagnostic step rather than a claimed definitive repair.

Queued notices retain the failed attempt's diagnostic/account/configuration
context, including the engine profile that stores the backup credential, excluding full keys and arbitrary agent/tool error text. Legacy queued
reasons remain renderable with their missing historical evidence disclosed.
Cause/provider/account changes notify again; timestamps and session IDs do not
break deduplication. Failed filesystem recording retains the pending queue. These
records concern the scheduled run, including its email-intake prerequisite.
The [delivery plan](execution-plans/2026-10-13-operator-actionable-diagnostics.md)
records its diagnostic contract; current filesystem adoption is covered by the
[logging plan](execution-plans/2026-10-23-debug-logs-hybrid-monitor.md).

## Independent subscription mail analysis

`cs analysis install` installs a ten-minute cron entry for the clone.
It uses a nonblocking exclusive lock on `<state_dir>/analysis.lock` for the whole
job and appends its output to `analysis.log`. `cs analysis uninstall` removes
the entry. A scheduled agent cannot run these commands or `cs analysis run`.
The subscription clone's manifest enables this job, and the API-key clone leaves it off. Whether the cron entry is installed at the moment is a fact of the [living context](active-context.md).

The job connects through the clone's authenticated engine session. The engine's
`preparation.external_start`, `preparation.external_next` and
`preparation.external_answer` endpoints retain control of its mail-analysis
pipeline and task changes. The job answers individual model requests using
`[analysis].model` and the operator's Claude subscription OAuth login. It uses
an isolated Claude process with no tools or MCP servers. The job rejects API
credentials in its environment before calling Claude. It checks the returned
startup event for absence of an API key and rejects the answer when the events
report paid extra usage or quota rejection. It attempts token renewal and stops or waits when the login is
unusable. The engine's paid-provider daily ledger and the operator tick's
per-run API budget do not fund these model answers.

Every run prioritizes new mail from `[analysis].new_since`. Backlog processing
uses `[analysis].backlog_since`, the configured local-time window and
`week_ceiling`. It stops the backlog if the weekly utilization is unknown or
reaches that ceiling. The ceiling applies to backlog processing. New-mail
batches remain subject to the subscription's own quota.

Within an engine, external analysis shares the pipeline's one-run admission. It can run
while paid engine preparation is paused. It can change tasks during an operator
tick and does not create mailbox drafts or send mail. Suspend its cron and drain
the entire job before replacing the clone environment or switching its engine.
See the [upgrade procedure](release-procedure.md#upgrade-each-clone--in-order).

## Pydantic executor authority and evidence

The migration replaces the scheduled host, not the CLI, engine, workflow or
business oracle. The supervisor's `--executor pydantic` option retains the existing
mode/send-marker check, pause, intake and bounded child boundary. Select the host
in the scheduled launch environment or explicit supervisor arguments; merely
putting the selector in a dotenv file read later by Python does not select it
in the shell wrapper. Adoption state and outstanding acceptance are recorded in
[active context](active-context.md), not inferred from source tests.

The private executor includes the first-cause diagnostics and F/P controls
below. Current immutable installed identities and genuine BOTH FULL/signup
acceptance are recorded in the living context and private-adoption plan, rather
than inferred from source tests. The diagnostics keep the existing journal schema. Its `Diagnostic.observed` string can contain the bounded
`cs.executor.diagnostic.v1` envelope, with a corroborated first phase failure
separate from the terminal failure. Capacity details distinguish SDK payload
bytes, the conservative token upper bound, framing/output allowances and the
configured capacity; they are not a measured provider token count. The refused
request's existing private history reference identifies the input without
printing its contents. Legacy or malformed details remain unavailable.
Controlled job rejection and unexpected runner infrastructure failure have
separate readable messages and retained run references. Current installation
proof belongs to the private-adoption plan, not the older691delivery proof.

The installed fail-fast control terminates after a validated discovery
`assignment_read_incomplete` phase through the existing failed-job cleanup path.
From `v0.77.1` a validated `local_state_unreadable` phase ends the job in the same
way, and from `v0.78.0` a validated `assignments_unreadable` phase. It preserves the
one-time discovery recovery and legitimate complete business holds. The held phase and
first-cause references remain in the journal; no later model request, reservation or
business tool starts in that attempt.

Its request-history paging preserves the initial bootstrap and immutable original
history. Only eligible tool-return page bodies can become explicit archive
references after an earlier reconciled successful request delivered the exact
full bytes in both retained SDK and actual HTTP captures. References preserve
page metadata, original tool-call placement and reread coordinates; kernel and
independent consumer validate witnesses chronologically. Archived references add
no coverage. Fresh reads return full bytes, and accumulated coverage and original
effect-time guards remain required. Fixture-only captures grant no production
witness. The transformed request copy is both retained and dispatched.

F/P history paging does not alter capacity, output reserves or money admission. Archive metadata
and nonpage history still grow; irreducible oversize fails with the existing
visible capacity diagnostic and no new submission/reservation. Installed source
integrity does not establish workflow completion or FULL acceptance.

Executor configuration is separate from classifier and engine settings. It binds
`CS_EXECUTOR_PROVIDER`, `CS_EXECUTOR_MODEL`, `CS_EXECUTOR_API_KEY_ENV`, the exact
endpoint and reviewed `CS_EXECUTOR_PRICING_JSON`, together with the separate soft
target and `CS_EXECUTOR_ADMITTED_CEILING_USD`. The model cannot edit those inputs.
An alias requires a finite reviewed set of actual response models. OpenRouter
uses the existing `https://openrouter.ai/api/v1/messages` route and an explicit
isolated token; it is not silently promoted to primary. Claude subscription
login is not API authority. Never print or put credentials in process arguments.

For an enabled Python fallback, the supervisor resolves the configured model
through OpenRouter's anonymous model-metadata endpoint before intake on every
tick. One bounded GET supplies the canonical model and current token/cache rates;
there is no inference, credential forwarding or automatic retry in this step.
The original configured alias remains unchanged. Its reviewed fallback pricing
policy supplies the provider/model constraint, upper rates and context limit;
metadata cannot raise those limits. An alias policy follows its current supported
target, while an explicitly canonical policy requires that exact target.

The fetch has a ten-second total allowance, including owned-worker cleanup, and
a 64 KiB response limit. Invalid identity, missing/unsupported prices, prices over
the configured caps or failed renewal hold the tick before intake and model work.
Complete bounded metadata and its digest remain private evidence. Compact decimal
values are bounded before expansion. Each new tick renews its policy automatically;
a running tick keeps its canonical model, prices, cache mode and job identity
frozen even if environment values change.

The real child invokes canonical CLI commands through finite `run_cs` arguments,
loads the rendered workflow source and reads bounded current-run artifacts.
There is no shell, arbitrary Python, raw unrestricted RPC or model-callable file
mutation tool. The shared rendered host mapping preserves native interactive
spelling while mapping scheduled typed tools to the same operations. Bare
`campaign mark CONTACT` previews the current contact without committing a
classification update.

The `pydantic-executor-v1` journal is distinct from native Claude events. Parent
process/config/source binding, actual CLI start/end/output joins and complete
SDK-to-provider call maps establish provenance. Pages must reach the real
provider request and a matching response before effects. Both the kernel and
the independent Desktop consumer reject missing identities, foreign results,
partial delivery and unresolved lifecycle events. Transport proof still does
not establish model compliance, a mailbox effect or full operational acceptance.

Both primary and fallback receipts retain the frozen resolution and current job
binding. The independent reader checks the actual observed launch/configuration,
external nonce, owner, clone, supervisor identity and metadata-derived prices.
Parent and child enforce one absolute job deadline inside the original allowance;
fallback cannot restart it. A shorter expiry remains shorter. The standing
relative deadline is a maximum, not evidence of fresh time after each launch.

Request admission reserves a conservative maximum before transport. Usage-price
estimates distinguish new input, cache reads, cache writes and output using
explicit reviewed rates; normalized input totals already include cached tokens.
`CS_EXECUTOR_CACHE_MODE` selects disabled,5m or the opt-in1h source capability.
Caching requires complete positive explicit prices bounded by the configured
conservative upper rates. One-hour mode additionally requires
`cache_write_1h_usd_per_million`; a dated reviewed active-model price binds
adoption, while generic code does not hardcode a model's list prices. Preserve a
larger existing upper bound and never assume a cache hit during admission.
An uncached configuration without billing-rate detail is labelled a conservative
usage upper estimate, not a provider invoice. Invalid or unsupported usage
retains the reservation; fallback cannot reset it.

Cache creation is an inclusive total W, with the one-hour amount H as a subset.
For normalized input I and reads R, normal input is I-R-W, five-minute creation
is W-H and one-hour creation is H. Require0 <= H <= W and R+W <= I. A positive
creation total in1h mode requires an unambiguous supported raw duration split,
matching SDK counters; absent, conflicting, malformed or unknown charge buckets
refuse reconciliation and preserve uncertainty. Never add H to W or input.
Legacy disabled/5m configurations retain their four-rate serialization and
refuse unsupported one-hour usage.

The fallback uses its independently reviewed
`CS_EXECUTOR_FALLBACK_CACHE_MODE`. Its existing metadata-resolution v1 contract
supports disabled/5m; a requested fallback1h is refused before intake or primary
submission. A primary1h attempt and a separate fallback5m attempt can therefore
coexist without silently downgrading a requested mode or adding a new allowance.
Each keeps its own frozen configuration, original job remainder and deadline.

The explicit public SDK cache point follows the complete immutable bootstrap.
Automatic, instruction, tool and bootstrap markers use the selected uniform TTL;
disabled mode remains marker-free. Serialized SDK settings and actual provider
markers must agree, including before admitting a prework fallback. The request
content, chronology, complete paging and original business guards stay intact.
The [longer-cache candidate](execution-plans/2026-11-01-executor-long-cache.md)
adds1h and exact duration accounting. Kernel and independent Desktop controls,
including a normally installed Python3.11 development candidate, pass. Normal
immutable operational adoption and new installed FULL acceptance remain pending. Provider retention/savings are established only by
actual usage, and source controls grant no business or installation acceptance.

One distinct existing fallback may follow a strictly evidenced immediate
prework billing refusal, with no model-executed tools or business work. The
current new backend supports the structured HTTP402 billing case; HTTP429 does
not establish the old native weekly/five-hour refusal category and remains held.
Retain the primary's full unknown reservation and known cost, subtract them from
the original admitted job ceiling, and admit the fallback only within that
remainder and any narrower approved fallback cap. Its manifest soft target does
not enlarge that ceiling. The parent preserves both proofs and the independent
consumer checks the admission chain. Unknown effects, timeout, missing evidence,
same-route retry and a second fallback remain forbidden. A successful fallback
does not erase the primary's uncertainty. The reviewed rationale is in the
[execution plan](execution-plans/2026-10-28-pydantic-headless-executor.md).

## Shared workflow time bounds

Workflow time is separate from model spending. The installed kernel gives
review 2700 seconds of work, 10 seconds cleanup and a 2715-second total envelope.
Scheduled discovery observes for 2710 seconds, reserves its last 10 seconds for
completion, and separately bounds cleanup/publication/finalization at 10/5/5
seconds, for 2730 seconds total. Both worker admission ceilings follow those
actual payload deadlines. Standalone projection remains capped at 3600 seconds;
a caller's inherited earlier deadline still wins.

The reviewed E9 launcher correction binds both `BASH_DEFAULT_TIMEOUT_MS` and
`BASH_MAX_TIMEOUT_MS` to 2730000 in the ordinary `/cs-operator` child's copied
environment. The canonical parent operator instruction requests that same Bash tool
timeout for discovery/review. Installed66 triage and campaign instructions
request the same2730000ms. Custom prompts and the parent environment retain
their existing behavior. This aligns host command lifetime with bounded kernel
work; it grants no new kernel, suite, financial or authority allowance. Actual
rendered instructions are verified on both clones; genuine native conformance
remains a separate gate in the current release plan. A structured killed/stopped task remains a failure,
with its upstream cause unknown unless independently evidenced.

The reviewed Desktop acceptance consumer bounds the native support-clone/second-clone/signup
jobs at 6600/1800/600 seconds and its suite at 10200 seconds. Resume age and
terminal elapsed validation use that same finite suite envelope; native terminal
validation also rejects overrun or nonfinite timestamps. The original
consumer/policy preimages stay preserved during owned maintenance. Activation
requires exact installed composition, independent review and installed preflight.
Protected fixture authority still expires at 5400 seconds; a longer test window
never extends that authority or waives expiry refusal.

The sizing uses partial measured per-account read work with explicit headroom,
not a guaranteed completion time. Legacy and unmarked work retains one active read
per account and four globally. Scheduled draft reads negotiate up to four independent
roots on each supporting engine, at most eight globally. Parallel reads confirm the
capability on their own connection; account token refresh and fallback reads serialize. The 150-second assignment
requests, 180-second batches, 120-second backend bound, three-hour ordinary watchdog
and financial controls remain unchanged. A timeout
or invalid input stays incomplete and held; the larger envelope grants no replay,
assignment or send permission. The existing release plan owns adoption and
unchanged strict BOTH-clone acceptance.

## The scheduled run: build, settings and engine methods

The supervisor starts `<state>/claude/versions/2.1.296`, the clone's own copy of the
reviewed build, checked by its SHA-256 before every launch
([`operator_discovery_receipt.py`](../cs/operator_discovery_receipt.py)). `CLAUDE_BIN` and the
build that the operator's account updates do not matter to it. `cs cron install` fetches the
copy, and `cs cron install --copy-only` does only that. Without a matching copy the run stops
before any call, with the notice `reviewed_build_unavailable`.

The run passes `--setting-sources project --permission-mode auto --strict-mcp-config` and
`--effort` (`CS_OPERATOR_EFFORT`, default `xhigh`), and writes its own settings file next to
its hooks: no automatic memory, no update, allow rules for the steps the templates name, and
deny rules for inline code. It excludes the instruction files above the clone. The founder
account gets a rule only where `founder_sweep.enabled` is set.

In a scheduled run `cs rpc` answers only `emails.list_by_thread`, `emails.search` and
`tasks.list` ([`agent_run.py`](../cs/agent_run.py)); anything else exits 3 with
`Method not allowed in a scheduled agent run`. A run is recognised by its environment markers
or by an ancestor that is the supervisor or a cron wrapper of the clone; a wrapper other than
`bin/cs_operator_cron.sh` is declared in `[local_scripts].agent_wrappers`. This is no boundary
against code that the run writes itself.

In a scheduled run of a clone whose `cs_triage_mode` is not `send`, `cs campaign
send-reminder` and `send-sms` refuse, because neither has a draft form, and `send-first`
makes a mailbox draft.

The check of a finished run reads strictly what its proof needs and skips every other event.
It accepts a run without a task event and a result that is not the last event, records at most
16 refused calls, and gives no credit for a failed command that is not a `cs` business
command.

## Deterministic ordinary-run health

The local [ordinary-health repair](execution-plans/2026-10-15-ordinary-operator-health.md)
adds a private per-attempt discovery artifact to the canonical `/cs-operator`
run. Its nonce, owner and actual process ancestry bind the bounded complete CLI
result to that attempt. Ordinary output supplies its path; protected runs can
read the existing current health context instead. Capture grants no authority.
Clipped native discovery requires complete genuine current automatic context or
contiguous matching bounded `dd` reads through EOF of the validated semantic view
AND envelope before recognized drafting. Scheduled v2 recurring material cannot
be replaced by raw discovery alone. Native identity, configuration, tasks, discovery,
campaign and review results are required, plus enabled founder reads.

Health assessment, filesystem recording and pending-recording retry are deterministic
code; none requires an LLM or paid model credit. They consume existing execution
results and do not launch extra discovery or classification. Technical unknown
scope, unreadable mailboxes, missing phases or incomplete inspection return an
unhealthy nonzero tick even when Claude exits zero. Legitimate human holds and
empty queues remain healthy. A failed attempted draft or contextual send also
requires a deterministic operation-failure notice, without inferring a cause
from agent prose. Independently eligible work can continue; no post-work failure
authorizes replay. Earlier technical incompleteness still
warns even if one exact conversation later recovers.

Engine email action failures are collected in bounded request-local metadata,
including the scoped assignment-draft route. Failed create_draft/update_draft/
send_draft results set metadata.error and activate the existing CLI/supervisor
failure path. Delivery certainty remains unknown and no blind replay is
permitted. Safe engine chat diagnostics, where deployed, contain a fixed known
exception label and validated relative engine file/line locations; they exclude
exception messages, source lines, locals, arguments and chained error payloads.
The RPC response remains generic. Current installations and full ordinary
acceptance belong to the assignment recovery plan and living context.

Pending notices are recorded before intake/authentication/model launch when the
supervisor runs. Recording failure keeps the queue and visible failure state,
with no fallback to the selected user's mailbox. An intentionally paused outer
wrapper does not invoke the supervisor. The separate ten-minute collector reads
ordinary observations; it does not start business work or classify mail. Both
maintained clones have the filesystem notice route installed. Already-running
processes retain their imported older code until they finish; changing installed
files does not hot-patch them. Historical SMTP receipts establish only their
previous candidate's notification route.

The separately reviewed
[assignment recovery](execution-plans/2026-10-15-ordinary-assignment-recovery.md)
is installed on both clones and all six company engines. The retained captured
native corpus has complete original/canonical observation coverage without
terminal technical errors; its exact proof and the fresh ordinary acceptance result are
separate records in that plan. Assignment-specific read bounds are documented in
[task assignments](task-assignment.md). Public pins and automatic reconciliation
are unchanged.
Exact source, preimages and receipts belong to the respective delivery plans.

## Bounded ordinary triage — source contract

The workset installed on both clones in v0.79.0 ([delivery plan](execution-plans/2026-12-25-more-customers-per-run.md))
records the actual recurring task and draft-review inventories before discovery,
without extra upstream reads. Full discovery and every held bucket stay visible.
A private owner/run-bound cursor reserves up to the validated company setting `[knobs] operator_workset_limit` (default four, integer 1–8) across inbound, actionable tasks and draft re-decisions. Untouched reservations resume before new priority work; the service-turn queue rotates attempted roots regardless of success, with one fair place before protected and newest work. Durable per-root starts distinguish interruption from nonexecution; each selected root is triaged through its disposition before the next starts. A verified contact dossier is reused for selected sibling roots; a contact-wide read does not consume their individual attempt priority. Dossier evidence is bound to the contact and exact root, so overlapping contact scopes are read independently. Every attempted dossier covering a root must pass its existing effect guard. An effect attempt rotates that root even after preliminary reads were batched. Verified dispositions are recorded at their producers before retained run evidence can disappear. Waiting age survives metadata and revision changes until service is proven. A reservation, attempt, draft or task never means human handling, closure or cached action authority. The v2 cursor leaves the old v1 cursor readable for rollback.

Set `[knobs].colleague_addresses` in `manifest.toml` to a comma-separated list of exact sender addresses (for example `helper@example.test, team@example.test`). `CS_COLLEAGUE_ADDRESSES` overrides it; `cs config` reports the effective list. Mirror that value interactively on every configured engine account with `cs rpc settings.update '{"updates":{"COLLEAGUE_ADDRESSES":"helper@example.test, team@example.test"}}'` for the default account and `cs --account NAME rpc settings.update` with the same argument for each peer. An empty list retains the ordinary sweep and is the default.
Pause and drain scheduled runs before enabling the roster. Install the supporting engine first, then the new kernel. The effective roster must agree across the clone and its configured engine accounts before resuming; verify the values with `cs config`, `settings.get` and the engine's `scheduled_colleague_answers: 1` capability. On rollback, pause and drain, revert the kernel first and the engine last, and preserve the roster when both targets support it. Clear the roster before rolling back beyond roster support, as described in the [release procedure](release-procedure.md#paired-kernel-and-hosted-engine-rollback). With an active roster, a new scheduled reply holds without dispatch if the selected engine lacks that capability. Each new scheduled request with an active roster carries the normalized roster's SHA-256 binding. The engine verifies agreement at admission and before the mailbox effect; `colleague_roster_mismatch` names a hold without dispatch.
Discovery excludes these senders from customers. Complete All Mail header evidence of a later nonautomatic reply to the customer in To or Cc on the exact RFC conversation, directly referencing the latest customer Message-ID, yields an `answered` row under `courtesy`, with author and date. Later customer mail reopens consideration. For those exact customer/root pairs, fully covered actionable tasks and draft re-decisions take no scheduled place. Assignment projections read unanswered work first and retain their authority audit for covered conversations. Unproved colleague mail appears under `colleague_review` for human inspection and is included in daily escalations; listed contacts are excluded from workset reply selection and the final scheduled source check. Tasks and drafts remain available to people. The sweep uses existing mailbox reads; copies outside them establish no answer.

In draft-only scheduled runs, discovery, selected source reads and assignment guards can use the
engine's negotiated `scheduled_copy_reads: 1` capability. The caller verifies support per engine and
supplies the scheduled origin pair; unmarked callers and engines without the capability retain the
existing read scope. A refused marked read does not authorize an effect. Existing drafts whose
complete authored content cannot be established remain explicit review holds.

Scheduled CLI guards refuse unselected deep reads and contextual composition
before their upstream calls. Selected roots still pass all current assignment,
dossier, history, dedup and engine guards. Immediately before a new scheduled reply dispatch, resolve its exact source sender from a fresh thread read, require that recipient to belong to the verified reservation, and reread local ownership, dated handling and suppression; recovery-only requests retain their existing boundary. Only address takeover blocks an entire
contact; a held sibling root does not. Deferred roots and draft verdicts remain
explicit pending work. Native evidence-agent tools are denied for the ordinary
operator; separate custom prompts do not acquire these scheduling restrictions.
Incomplete workset evidence is a technical health failure using existing symbolic
notices. No model is needed for scheduling, checking or alerting.

A valid negotiated `mailbox_source_missing` draft receipt completes that root's
turn as `needs_review`, with no mailbox effect. The native and structured
executors retain the bound request and source Message-ID and continue with
other selected roots. Unknown effects still fail the run. See
[the scheduled draft contract](draft-lifecycle.md#a-scheduled-session-replies).

### When a part cannot be read

A scheduled run goes on with the parts that were read, and its report names the
part that failed. A conversation is held when the missing part could hide that a
person is already answering it.

| What is missing or open | What the run does |
|---|---|
| Campaigns in the review (`campaigns_error`) | Goes on with the campaigns that were read. |
| Tasks in the review (`tasks_error`) | Goes on. It takes its tasks from `cs tasks --json`, which must be complete. |
| Company assignments in the review (`assignments_error`), or a review that stopped early (`review_incomplete`) | Goes on when the draft list is complete. |
| Taken-over contacts or contacts answered elsewhere, in the review (`escalated_error`, `handled_out_of_band_error`) | Goes on. The discovery reads the same records itself, for the contacts who wrote in the last 14 days. |
| The clone's own records in the discovery (`local_state_error`): taken-over contacts, contacts answered elsewhere, contacts that asked for no mail | Selects no conversation: each one is held as `local_state_unreadable`. Nobody is answered, so the run ends as failed (exit 1) with that notice, at every tick until the records can be read. |
| A part of the mailbox in the discovery (`read_incomplete`) | Publishes no worklist, because a conversation in the missing part could change it. Nobody is answered, so the run ends as failed (exit 1) with the notice `mailbox_read_incomplete`. |
| Taken-over contacts, in a campaign | Withholds every delivery (`delivery_blocked`), and the senders refuse. Replies stay in the worklist. |
| Machine-owned task (`action_required` is boolean false) | Keeps the raw task record but contributes no conversation, assignment root or missing-root error. |
| An open company assignment, of this mailbox or of a colleague | Holds that conversation. |
| A closed company assignment of a contact that a person took over | Holds that conversation. |
| A contact that a person has taken over, including outside the 14-day discovery window | The complete review ledger holds the contact before reservation, including task-only and draft-derived work. Active ownership remains held until released. A dated handled record holds only covered inbound; newer inbound reopens consideration. |
| Who owns one conversation (state `unknown`) | Holds that conversation and records the notice `assignment_read_incomplete`. The Pydantic executor stops there. |
| Who owns any conversation (`assignments_unreadable`): the engine, the shared memory or one account of `[engine.accounts]` cannot be asked | Holds every conversation. Nobody is answered, so the run ends as failed (exit 1) with that notice, at every tick until the engine can tell the owner of at least one. |
| The drafts in the mailbox (`drafts_error`, `drafts_reconcile_error`) | Stops before the discovery with `review_inventory_incomplete`: without that list the run could write a second answer. |

A run that could not tell the owner of one conversation, and is healthy otherwise, did
its work on the rest: it leaves its notice and ends with exit 0. A run without the
clone's own records, without a part of the mailbox or without the owner of any
conversation answered nobody: its problem stays open in the inbox, and the first later
run that completes closes it.

A program that watches the scheduled runs needs two facts: the exit code of a run, and
the reason of its stop. `<state>/operator-route-notices.json` holds the reason: `current`
begins with `stopped||<reason>||` when the last notice was a stop. The exit code decides
whether somebody must be told, because a run with one unknown owner writes a reason too.

`cs/operator_inventory_material.py` declares every field that `cs review --json` can
write, and an undeclared one stops the run. `tests/test_operator_inventory_material.py`
reads the names of the top-level fields from `cs/review.py` and publishes the output of
the real commands with each part failing, so a new top-level field without its
declaration fails there. A new field inside a draft, a task or an assignment fails there
only when the test data produces it. That data holds one draft with the verdict `ready`
and one task written by hand, not by the engine.

The [active context](active-context.md) records the installed release of both
clones. Both include the foreground/inventory and typed read-outcome repairs
and the configurable workset with four places. Bounded selection
does not bound full discovery/review latency or prove a successful native terminal.
V18's real second-clone draft and received support-clone reply passed their provider checks, but
the second-clone tick reached 45 minutes without completing. The source composition below supports evidenced automatic-task metadata; actual
ordinary native acceptance remains unverified. No paid retry, larger
budget or deadline, release, or signed PASS follows from this source change.

## Scheduled email intake — installed source

The installed [mail-intake source](execution-plans/2026-10-13-scheduled-mail-intake.md)
performs one authenticated `sync.run` with `scope=email` and `days_back=14`
after permission validation and before probing or launching either assistant
model. It requires the engine to echo `scope=email`, return a boolean successful
result and an empty errors array; busy or warning results also stop the tick.
An older engine that ignores the scope cannot satisfy this prerequisite.
The fallback shares the completed intake. A pause before intake prevents it;
a pause during intake prevents model launch afterward.

This prerequisite synchronizes the selected owner's configured email mailboxes
without WhatsApp, memory extraction, task classification or paid generation.
Paid automatic-processing settings, model budgets and send permissions retain
their independent controls. Success does not prove complete folder/message
coverage: missing exact original bodies remain unknown and cannot authorize
reply generation.

Authentication uses the existing synchronous HTTP request timeout separately
from the 180-second asynchronous connection/request wait. Socket close and
reader cleanup each have a two-second limit, with transport abort on failed
close. These client limits do not cancel actual server ingestion. The separately
reviewed engine contract retains its synchronization lock until actual work
finishes. Failed or malformed intake stops before either model and records a
credential-free operational problem; the next eligible scheduled tick tries again.
Both normal clone interpreters use clean immutable local release packages;
`cs verify-install` and the current release plan own their actual-byte verification.
Historical hosted-override and R9 evidence certifies only its frozen candidate,
not current ordinary queues or public Git installation provenance.

## Scheduled reply origin — installed source

The source-reviewed [provenance caller](execution-plans/2026-10-13-scheduled-reply-provenance.md)
opts in only in the engine branch when the existing launcher supplies
`CS_HEADLESS_SEND=1` and the caller allows `send_draft`. Read-only and direct
classification paths retain their behavior. One capability query includes
`operator_reply_provenance`; only integer version 1 permits `operator_origin`
`scheduled_operator` with `operator_origin_version=1`. Unsupported or malformed
support refuses before the chat request; requested intent is never dropped.

This is authenticated caller-asserted automation intent under the trusted-host
boundary. It grants no send permission, proves no cryptographic launcher origin,
and provides no assignment exemption. Existing approval predicates remain
independent. The corresponding engine contract requires exact owner/root/target
and complete unheld current authority immediately before opted-in SMTP, scoped
context isolation, truthful outgoing automation headers and complete References
persistence. Manual/default requests and historical rows retain their meaning.
The two hosted ACTOR engines and four assignment peers now use the independently
verified R8 deadline-cleanup repair; Qonto is excluded. The same previously failing
Sent source now verifies as complete AUTOMATIC with NORMAL/unheld root authority.
This read-only recovery proves the repair, not complete operational acceptance.
Both ACTOR engines advertise integer capability 1. R9 verified both ordinary
clone interpreters on the approved 116-file workflow/provenance base `9857f1bb…`.
Both maintained clones run clean immutable public release packages. The living
context records the current version and outstanding acceptance. Earlier scoped hosted acceptance
is retained below. Activation and adoption evidence live
under `/tmp/operator-operational-evidence/full-completion-plan/postterminal-authority-observer/activation/`
and `/tmp/mrcall-ai-kit/exact-draft-live/scheduled-reply-provenance/`.

## Current authority in ordinary triage

The reviewed workflow correction distinguishes a discovery-time UNKNOWN snapshot
from the later ordinary exact-thread status read. Only a new fully typed complete
normal/unheld peer-merged result for the same actor/owner/company/root and original
RFC message can recover that transient read. Human assignments and every current
unknown or independent business hold still refuse. Generation keeps actual source
body, existing mode/tool authority and current effect-time guards. Discovery must
be inspected consecutively through EOF; retained complete bytes alone are not
proof the model inspected them. The source checks and M4 source review pass;
both ordinary clone packages and canonical workflows are independently
verified adopted for historical R9. Its retained complete acceptance is recorded
below. Current exact-candidate ordinary-run health and FULL remain owned by the
canonical release plan; component evidence alone does not certify them.

## Optional complete discovery evidence

The local [native-stream diagnostic candidate](execution-plans/2026-10-18-private-native-stream.md)
retains ordered stdout lines admitted by the supervisor's bounded four-million-byte
cap as `native-stream.jsonl` in its private per-attempt run directory. The saved
bytes preserve whitespace and malformed data; the existing fallback-key redaction
also applies before storage. `native-stream.json` records the retained-byte digest,
counts, child identity, process exit, overflow and recording status. Files are0600
inside the0700 directory. Retention is incomplete on overflow or recording failure;
an unavailable manifest is not proof. These private files may contain mailbox
content and tool arguments and must not be published. No additional model call,
retry or permission is introduced. Recording failures leave execution and strict
acceptance decisions unchanged. Both maintained clones carry this local source
candidate; fresh ordinary acceptance remains pending.

The [ordered continuation candidate](execution-plans/2026-10-18-native-background-continuation.md)
recognizes repeated native init/result segments only through the evidenced
same-session background-task protocol. Init configuration stays identical apart
from UUID, result indices are sequential, and native task/run/tool completion IDs
must explain each resumed terminal's explicit task-notification origin. All tasks
and callbacks must finish; foreign sessions, duplicates, pending or failed tasks,
unexplained results and failed terminals remain rejected. Original init IDs and
raw event evidence are retained. The supervisor emits an explicit version1 proof,
which the candidate Desktop consumer requires for repeated init IDs. Discovery's
canonical foreground invocation, complete capture/source/process join and native
inspection remain mandatory. This legacy version1 path does not admit background
discovery; the separate version2 source composition below owns that boundary. One genuine isolated native stream supplies protocol
evidence; constructed negatives and source checks establish no ordinary mailbox
acceptance. Both maintained clones carry this source candidate, with approved
composition review; fresh ordinary acceptance remains pending.

The installed [discovery transport](execution-plans/2026-10-13-operator-discovery-proof.md)
captures the complete output of the canonical
`.venv/bin/python -m cs unanswered --days 14 --json --all-buckets` during
explicit operational acceptance. `CS_OPERATOR_ACCEPTANCE_RECEIPT` and its
existing nonce enable the private receipt path. With capture disabled, the CLI
performs no optional receipt I/O. Capture preserves ordinary stdout, stderr,
semantic exit and business decisions; exit 3 remains incomplete/held work, or records
of the clone that could not be read.

The [helper](../cs/operator_discovery_receipt.py) uses an isolated capture worker
under a five-second parent deadline, retaining the actual CLI parent's process
identity. Overdue owned workers are killed; ordinary interruptible workers are
reaped. Uninterruptible operating-system I/O is not claimed instantly quiescent;
an unaccepted partial may remain when bounded cleanup cannot complete.
Private directories and committed regular files require owner-only permissions.
Nonblocking receipt opens reject FIFOs and other nonregular files.

The supervisor joins one complete receipt to one genuine canonical native
use/result/session through exact owner, nonce, CLI/native/supervisor process and
start identities, argv, pinned platform-wrapper grammar and package digest.
Missing, ambiguous or mismatched evidence earns no phase. Full capture does not
prove model inspection; canonical guidance requires complete bounded reads.
Local source checks pass. Historical genuine joins and hosted R9 acceptance,
including complete native receipt inspection, certify their retained source
hashes. Current recovery requires its separate exact-candidate ordinary case.

## Direct kernel calls

[`rpc.chat`](../cs/rpc.py) normally calls engine `chat.send`. Its optional
`CS_LLM_ROUTE` branch applies only when an explicit role is supplied; this is
not a global routing policy for every classifier.
[`send_guard`](../cs/send_guard.py) invokes
[`worker_llm.classify`](../cs/worker_llm.py) directly without that switch.
The worker uses a separate provider client, currently with two default SDK
retries; it does not reserve spend in the engine ledger.

[`model_config.py`](../cs/model_config.py) layers platform env, clone state env,
repo `.env`, then process environment (highest precedence). `CS_LLM_PROVIDER`,
`CS_LLM_BASE_URL`, `CS_LLM_API_KEY` and provider keys choose its endpoint/auth;
`MODEL_CLASSIFIER`, then `MODEL_WORKER`, then role/provider defaults choose the
classifier model. These are distinct from engine `LLM_PROVIDER` settings.
Changing a key through Desktop Settings does not populate the clone's env.
A classifier's historical evaluation does not certify memory or merge quality.

## Read-only engine questions

`cs ask` first requires `system.capabilities.chat_read_only_policy == 1`, then
sends `mutation_policy=read_only` and `policy_version=1` with `chat.send`. It
refuses an older engine rather than treating an empty approval allowlist as a
mutation policy. Generic supervised `cs chat` retains its separate approvals. The mailbox
candidate requires native draft/reply capabilities for `cs draft-reply` and
named operations; it does not fall back to private drafts. Explicit contextual
bindings retain their [own policy](task-assignment.md#contextual-email-and-mailbox-preparation).
The [released caller plan](execution-plans/2026-10-13-released-email-caller-compatibility.md)
records the historical hosted compatibility contract; it does not activate the
mailbox candidate. Supplied newer bindings never fall back to unbound calls.
The scheduled wrapper also denies raw RPC entry points that run
update, reconsolidation, memory join/reset/restore, preparation resume or
`instructions.store` in every supported command spelling; the wrapper denies
the `cs instructions` verb itself the same way — compiling and storing the
operator's standing instructions stays an interactive gesture.

## Inspect before recommending or pausing

- Read the clone wrapper and its installed cron entry: company extensions may
  replace the generic draft-only wrapper and its send permissions.
- Check that clone's pause marker and running processes separately. A scheduled
  entry plus absent pause marker proves eligibility, not a successful recent tick.
- Check the independent `cs-analysis:<slug>` cron entry, its `analysis.lock`,
  `analysis.log` and engine preparation status. Inspect the subscription login
  and quota separately from operator and engine API billing.
- Inspect the actual Claude model/auth configuration without printing credentials.
- Inspect engine `usage.today`, saved model policy and preparation status through
  authenticated RPC; report which profile was checked.
- `cs llm` shows the separate kernel provider/model resolution. `cs llm test`
  makes a real provider call and is not a free configuration check.

Pausing the wrapper does not stop the independent engine daemon. Pausing engine
preparation does not disable the cron, Claude reasoning or direct classifiers.
Both pauses leave subscription mail analysis eligible. Remove its cron entry
and wait for the job to finish to stop this independent path.
No single existing control is a global spending or process kill switch.

## Retained hosted development acceptance

Genuine r9 (`ecc64a8400e35d6f699a9c193ba5e399`) passes the unchanged strict
seven-check matrix on the actual installed kernel `9857f1bb…` and repaired
six engine runtimes. The support clone sends the correct 212 reply; the second clone creates the exact
engine draft with result311 and one
provider mirror without sending. Both operators terminate naturally with exit0.
Signup's documented policy passes with legacy exit1, not three zero exits.
The new Sent source is complete AUTOMATIC, root authority complete NORMAL/unheld,
and the actually received reply is classified automatic with no additional
received/sent/provider-draft/engine-draft effects. No manual intake or substituted
model output supplies native generation. Cleanup restores exact cron759ab3,
removes owned enrollments/markers/processes and preserves six runtimes plus Qonto.

The original signed result and complete pre/post1053-object tested source are
retained before documentation edits at `/home/mal/.local/share/mrcall-operational-evidence/2026-10-14/after-repair-full-checkpoint-guard-r9`. Retention manifest SHA-256:
`0701b581b092c6c0360d159dc36cedd3bbe949e33e6ec5c9b229b11ce08b8482`.
This is `development_hosted` acceptance; public installer/release and native
Gmail browser/mobile/API edit/send preservation remain unverified. Automatic
reconciliation remains off. Earlier failed runs stay failed and unsigned.
Operational acceptance remains separate from checker-governed documentation
completion and public release.
Independent operational APPROVED: `/tmp/mrcall-ai-kit/r9-acceptance-verification/report.md`,
SHA-256 `7de3884807f781e8a0aa5391113c6652ba059f378d6fe764a3aee124492435bc`.
Actual native inspection covers both complete physical receipts through EOF.


## Native Bash composition — installed producer and local repair

The [composition candidate](execution-plans/2026-10-18-native-bash-lifecycle-composition.md)
binds ordinary scheduled task metadata to the known prelaunch-pinned executable
and actual child. Direct launches resolve the executable before launch. An
explicit CS_OPERATOR_NATIVE_BINARY separately identifies the emitter behind an
exec launcher; the launcher, its arguments and its authentication/budget behavior
remain intact. Both clones use the reviewed build copy for their ordinary scheduled
operator. Public-tag provenance is verified for both clones. Current whole-workflow
acceptance remains pending.

Version2 preserves every original init and result in order, strict indexed
successful terminals and actual callback origins. Complete foreground, explicit
background and evidenced automatic false-to-true tasks are separately bound.
Only validated task/membership metadata leaves the literal control projection;
original/projected hashes and exact removed indices remain in the proof. Known
thinking counters, pending Bash heartbeats, closed tool permission pairs and the
observed allowed-rate envelope remain literal. Other billing telemetry shapes
remain unsupported. Unknown events, Agent/Task/workflow work, interrupted tasks,
other asynchronous failures and absent original terminals refuse. The original
version1 continuation validator remains byte-identical; legacy foreground and
custom signup behavior remain supported.

Canonical automatic discovery still requires the complete private physical
capture, exact native payload plus numeric exit trailer and owner/nonce/process/
source joins. Its actual task record supports one or multiple complete segments.
Native launch false/null is preserved; typed completion carries exit0 or legitimate
held-only3. Full inspection precedes contextual draft-reply and chat. The Actor
consumer checks explicit version2 producer/child/session, hashes, counts, task,
removal and actual callback bindings before accepting multiple init IDs.

Producer/configuration readback establishes component adoption. Complete ordinary
acceptance additionally requires inventory inspection, actual provider outcomes
and signed candidate-specific evidence in the current release plan. Failed
historical cases remain retained there.

## Complete semantic global inventory

The [reviewed component](execution-plans/2026-10-19-semantic-complete-inventory-view.md)
creates separate private inventory-view.jsonl, inventory-view-envelope.json and
inventory-view-progress.json beside unchanged discovery.json. The readable view
keeps every global root/group/ordered occurrence, ownership/hold/error/reason,
material fact, workset selection and ordered observation semantic judgement.
Opaque commitments and selected message/provider navigation stay RAW REF, not
native-inspected case detail. Unknown fields/material shapes refuse compact use.
Scheduled v2 requires the paired material view and envelope, including tasks and
review rows; raw discovery alone cannot replace that recurring material.

Envelope/raw/view hashes, owner/nonce/ancestry/supervisor/source bind the exact
projection. Actor independently recomputes its typed field/universe parity and
matches native stream commitments/process/session to complete genuine automatic
context or exact successful bounded dd results for BOTH envelope and view through
EOF before recognized effects. Current
engine guards and fresh selected-root deep reads remain required. The assessment
is after terminal, not an additional runtime action-prevention gate; separate
ordinary inspection status prevents clean native terminal from implying success.

Private bounded nofollow/owner/mode/nlink checks reject substituted artifacts.
The source emits an exact initial page plan and updates remaining offsets from
actual matched page results. Progress reads are OPTIONAL recovery hints, never
mandatory after every page, never coverage or polling. Independent literal dd
calls may be issued together; no shell loop/script/summarizer or synthetic native
messages are introduced. No extra model requests or permission/budget/engine/
scheduler change. The historical pre-framing replay uses six view pages plus one envelope
(43,313 bytes); about56% fewer bytes and46.15% fewer calls than13
raw reads, withoutUSD4 or compliance guarantees. The historical117-file semantic payload retains its offline evidence; current
installed package identity belongs to `cs verify-install` and the release plan.
Current compact/native and ordinary/provider acceptance remain separate gates.

## Source-bound business read outcomes

The installed [read-outcome contract](execution-plans/2026-10-19-native-business-read-outcomes.md)
preserves three finite observational exits: exact `assignment status ROOT --json`
typed human/ancestry-conflict hold3, complete single-mailbox `contacted` absence1 and complete configured
scope `history` absence1 (prose or JSON). Typed private capture uses already
computed results, without extra upstream or model requests. A uniquely joined
receipt binds the ordinary health nonce, owner, source digest, process/start
ancestry, shell/argv, root or contact/query/window and exact native result/code.
The acceptance envelope's separate nonce remains unchanged. Actor independently
checks the exported typed and native bindings. Human/configured-peer evidence
grants no action authority; required discovery/review phases remain mandatory.

Unreadable, unknown, partial, duplicate or foreign evidence is not an observation.
In an ordinary Claude scheduled run, a failed or refused read, including a raw
read RPC or off-workset deferral, leaves a private diagnostic receipt. The
supervisor records the reason and available root or contact in
`read-notices.json`, including allowed RPC reads with a timeout before the method,
`campaign packs`, `llm models` and reads denied before background execution starts.
Confirmed assignment holds also leave an exact-root receipt on successful reads,
with their finite reason. They are diagnostic records and confer no action authority.
RPC methods outside the scheduled read allowlist and the `analysis` operations
retain their existing failure and typed-refusal checks. Every joined RPC refusal
is a run notice. The final parsed occurrence of a repeated assignment selection,
thread or contact option determines the conversation. Arguments after `--` remain positional text. Read notice matching recognizes literal Bash line
continuations and newline-separated CLI commands.
An effect on the same conversation without another proven
read remains a failure. Mandatory discovery, inventory and effect checks remain
in force. The supervisor still launches the agent to read discovery and assess
its other duties. Public CLI output, codes, flags and effect-time guards
are unchanged. Scheduled factual sources use selected RFC roots; off-workset
corroboration is deferred without its RPC. Complete task output is inspected
through built-in Read with paging, without Python/shell summarizers or another
review. Installed/free controls certify this component, not a new ordinary or
provider acceptance, permission to retry, or public release.

## Scheduled root-bound exact sending

The mailbox candidate binds both reply modes to the selected RFC thread and
inbound email ID. The generic launcher grants draft preparation. A send-enabled
launcher grants `reply-send` in its supported CLI spellings, with send mode and
the headless send marker. The engine checks current assignment, conversation,
Sent and existing drafts before generating. An existing draft or an answered
thread holds in both modes. A direct-send receipt requires verified Sent
evidence and a message ID. Current mailbox drafts are sent or trashed only
under explicit interactive instructions. [Mailbox draft lifecycle](draft-lifecycle.md).

## Installed foreground and inventory repair

The [repair](execution-plans/2026-10-18-native-foreground-held-composition.md)
recognizes canonical foreground discovery3 only with agreeing original native
notification/error envelopes and complete physical capture. Each held task needs
its own tool/session-bound joined phase. Missing transport prevents a clean
protected receipt; later health assessment preserves that failure. Actor checks
foreground3 only for the exact complete discovery transport and still rejects
technical review failures. Known telemetry, original terminals and literal
false/null values stay unchanged. Killed tasks remain invalid.

Observer failures expose allowlisted reason/key codes on stderr and in a private
workset failure record. Native refusal receipts expose a bounded reason and event
index/type. Diagnostics grant no authority and include no customer payload.

In the mailbox candidate, the inventory binds every returned native handle to
its mailbox and review verdict. Missing identities or failed reads prevent a complete
inventory. A ready draft contributes its identity to the revision of an
otherwise eligible root. Missing source evidence and assignment holds still
withhold that root.

Source regressions combine real local capture with labelled constructed controls.
Unchanged genuine V18 support-clone lifecycle passes replay; two other complete streams
contain killed tasks and refuse. V19 technical review3 and the second clone's zero-result
stream remain negative. One audited raw snapshot read39/74 engine and3/7 Gmail
drafts with complete UID/identity coverage; all projected verdicts were explicitly
unobserved/held. It proves input shape, not reply/draft authority or acceptance.
Source adoption is verified separately from ordinary acceptance; no additional
paid case or release follows.

## Native inventory context delivery and retained EOF framing

The canonical producer offers48 bounded slots at both PostToolUse and
UserPromptSubmit. Both normal clone interpreters must pass `cs verify-install`
against the declared immutable release before adoption is considered verified.
Hook settings alone do not prove native delivery or ordinary acceptance.

Installed66 prefers8000-character parts of the exact paired envelope and
view. If any complete part exceeds the existing UTF-16 bound, the whole
payload uses the original7000-character partition. Native acceptance requires
separate proof of complete current inspection; installed byte checks alone do
not establish it.
Every complete visible value must remain below10000 UTF-16 units. Input is
bounded at4MiB. Reserved markers, stale or foreign files, wrong owner/nonce/
session/source/process, duplicate parts and missing parts grant no compact proof.
An initial boundary without published artifacts is not a technical error; a later
boundary can deliver current artifacts but cannot repair an earlier effect.

A valid snapshot requiring more slots records finite `discovery_context_capacity`
/ `context_slots_exhausted` evidence with required and available counts and the
safe producer origin. The private diagnostic contains no mailbox content or
exception text. Capacity refusal grants no inspection credit; valid complete
literal paging remains supported. Diagnostic recording does not authorize replay.

Kernel assessment and the independent Actor consumer require complete genuine
paired payloads before effects. Indexed reconstruction preserves exact bytes and
actual event order. Complete current automatic context is an alternative to the
literal page plan; generic hook execution, partial context and progress are not
coverage. Every retained task/review row, hold, root and semantic judgement remains
mandatory. RAW REF details require fresh selected-root authority, thread, dossier,
history and dedup reads before effects. Existing engine action guards remain
mandatory; inspection assessment is post-terminal.

Deduplication is per exact snapshot/session/part. Failed delivery after writing its
marker can leave missing proof; no replay is authorized. Runtime budgets, quota
and deadlines remain unchanged. A forecast of future cost does not prove budget
exhaustion or justify abandoning unread material; actual limits leave incomplete
inspection visibly failed. Source checks establish protocol behavior only.
Genuine native retention, affordability and strict BOTH-clone FULL remain required
for the candidate's release acceptance. The release plan owns current results.

Scheduled dossiers retain complete correspondence/Sent and fresh exact selected-root
assignment authority inside a600-second lifecycle including20-second cleanup.
Task-list rows provide auxiliary context, never complete absence. Malformed or
explicit failures refuse; ready clears only a read-failure marker. Fresh engine
draft/send guards remain mandatory. In-progress/failed attempts hold their roots.
Actor runner timing and native permission acceptance remain separate obligations.


The hook validator admits one observed full-output `hook_progress` duplicate per
pending known hook. Its exact identity/session/name/event and field set must
match; output is nonempty, equals stdout and must exactly equal the later
successful final stdout, with matching empty stderr. Missing, repeated, foreign,
changed, out-of-order or otherwise unsupported progress refuses. Progress alone
grants no context, tool-result or terminal coverage. The complete original
stream and its projection hashes/removal indices remain retained. Only genuine
successful final responses can establish paired inventory inspection.

Private native stdout/stderr capture is bounded at4,000,000bytes. The unchanged
1,915,431-byte genuine prefix plus a finite constructed continuation exceeds the
old2MBbound; free tests verify exact4MBretention and refusal above it. Constructed
continuations prove capacity only. The source repair's exact native-prefix replay
does not supply a missing terminal or certify a new installed package's FULL.
