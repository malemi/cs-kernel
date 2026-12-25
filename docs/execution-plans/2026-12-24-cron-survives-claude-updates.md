---
status: active
created: 2026-12-24
brief: ../briefs/2026-12-24-cron-survives-claude-updates.md
---
# Scheduled operators survive Claude Code updates: execution plan

Implements the [brief](../briefs/2026-12-24-cron-survives-claude-updates.md), approved at `e6218c9` on 2026-12-24
at 15:21 UTC. Version `0.78.0`, branch
`fix/cron-survives-claude-updates`, moved onto the final commit of `fix/v0.77.1` before code. Both crons stay off
until M6 passes, and nothing goes to a customer. No script opens a live `zylch.db`; `cs` reaches the engine over its
socket. Milestones keep their numbers from the reviewed draft; its M4 is in the harness backlog.

## Seen on the reviewed build

Probes on 2026-12-24 with `linux-arm64` 2.1.296 (SHA-256 equal to the constant), in scratch projects:

- `--setting-sources project` with `--permission-mode auto` runs on the subscription login with `claude-opus-5-5`,
  loads the project's `AGENTS.md` and skills, and runs `echo` and `true`.
- A dummy `ANTHROPIC_API_KEY` is picked up and rejected with 401 at zero cost.
- Instruction files of parent directories load (`hb/AGENTS.md` above mrcall-cs, `124/CLAUDE.md` above 124-cs);
  `claudeMdExcludes` in `--settings` removes them.
- A deny rule in `--settings` refuses `python3 -c` and `bash -c`, also inside `a && b`. The events are
  `permission_denied` with `decision_reason_type: subcommandResults`, a tool result marked `permission-rule`, and the
  command in the final `permission_denials`. The check today accepts only the classifier's refusal.
- A Bash call can carry `timeout`; the check today requires exactly `command` and `description` in a refused call.
- A run with a background command fails today's check on a `seven_day` `rate_limit_event` alone.
- Allow and deny rules in `--settings` decide these forms in `auto` mode: `cs --account <name> tasks` and `ask "..."`,
  the `dd` read, the exact `printf` of a variable, `ls --`, `wc -c --` and a script named by an exact rule. A deny
  rule `Bash(dd *of=*)` refuses a `dd` that would write, and `python3 -c` stays refused beside an exact allow rule.
- Allow rules of a project that is not marked trusted are ignored. Both clones are trusted.

## Milestones

Each ends with its tests and the existing suite green. M1 to M5 are kernel work.

**M1. The reviewed build.** Kernel constants hold version and checksum per platform (arm64 today). `cs cron install`
downloads into `<state_dir>/claude/versions/<version>` and verifies before renaming into place. The supervisor uses
that file for `/cs-operator` unless `CS_OPERATOR_NATIVE_BINARY` is set, and stops before launch when it is missing or
differs. Files: `operator_discovery_receipt.py`, `operator_recovery.py`, `cron.py`.

**M2. The run owns its settings.** For `/cs-operator` the supervisor passes `--setting-sources project`,
`--permission-mode auto`, `--strict-mcp-config` and `--effort` (default `xhigh`, `CS_OPERATOR_EFFORT` overrides).
`operator_context_delivery.overlay` writes everything else into the run's settings file, next to its hooks:

| Taken from `~/.claude/settings.json` today | In the run's file |
|---|---|
| `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`, `DISABLE_AUTOUPDATER=1` | `env` |
| the switch for the session memory of the operator's own hooks, not carried: none of his hooks loads in the run, and the kernel names no tool of his | nothing |
| `autoMemoryEnabled: false`, `autoCompactWindow: 232000` | same keys |
| `switchModelsOnFlag: true`, `idleCompaction: false`, `promptSuggestionEnabled: false` | same keys |
| allow `Bash(echo:*)`, `Bash(true)` (`git log` is already in the clone's rules) | `permissions.allow` |
| the classifier's `autoMode` text, not carried | `permissions.allow` rules instead, below |
| nothing | `permissions.deny` for `python -c`, `python3 -c`, `bash -c`, `sh -c`, and the `.venv/bin` pythons with `-c` |
| nothing | `permissions.deny` for `Bash(dd *of=*)` |
| nothing | `claudeMdExcludes` for the instruction files of every parent directory of the clone |

The rules that replace the text are the forms of the templates, so that no classifier decides on a step the run needs:

- only where `founder_sweep.enabled` is set, and only for `founder_sweep.account`:
  `.venv/bin/python -m cs --account <name> tasks` and `... ask:*`. No other account of `[engine.accounts]` gets a rule:
  a clone that sends replies by itself must not have a stranger's mail bring the founder's memory into one without the
  classifier;
- `dd if=* bs=1 skip=* count=* status=none`, `ls -- *`, `wc -c -- *`;
- the exact `printf '%s\n'` lines for `$CS_OPERATOR_HEALTH_CONTEXT` and `$CS_OPERATOR_ACCEPTANCE_RECEIPT`.

A quoted `ask "..."` whose text holds a `$` may miss the `ask:*` rule. Then the classifier judges it, as today.

The model is already `ANTHROPIC_MODEL` in each clone's executor file. Not carried: the operator's hooks, plugins,
status line, the `doc-check.py` rules and the `autoMode` environment text, which describes the 124-cs repository and
today reaches both clones. The clone's `.claude/settings.json` does not change.

**M3. Strict only where the proof needs it.** `composition()`, `hook_indices()` and every reader of the stream use:
the start event (session, directory, version, permission mode), tool calls (`id`, `name`, `command`) and their results,
the run's own `PostToolUse` and `UserPromptSubmit` hooks, task and background events, refused permissions and the final
result. Unknown event types, subtypes, fields, block types and other hooks are skipped and listed as removed; extra
keys are ignored; `rate_limit_event`, `commands_changed`, `thinking_tokens`, `tool_progress` and permission-check
events are not examined. A refusal of any reason is recorded with no execution credit; the final
`permission_denials` must match calls whose result is an error. A refused `cs` business command still fails the run,
except `cs rpc` with a method outside the list (M5). A failed command gives no credit. Fixtures are real 2.1.296
streams, including a refusal by deny rule. Tests that must pass: an unknown event, an unknown field, a new
rate-limit window, an extra key in a Bash call, a deny-rule refusal. Tests that must still be refused: a run with no
final result or an unfinished task, and events from a process or version that is not the launched build.

Three rules of the finished-work check follow from the recorded streams:

- A finished run needs neither a task event nor the final result as its last event. A command that ends within about two
  seconds emits no task event, so a whole run of quick commands has none, and a background task reports its end after
  the result. What still refuses a run is a missing final result or a task that did not finish.
- At most 16 refused calls are recorded in one run; one more fails the run. The record of a run stays bounded, and a run
  that is refused that often did not do its work.
- A failed command that is not a `cs` business command (a local script, `ls`, `git`) leaves the run finished and earns
  no credit. It proves nothing and replaces no read: a failed discovery read or `cs` read still shows in the run's own
  checks, and failing the whole run for it would record finished work as unfinished.

**M5. The method list.** One function, `agent_run()` (`cs/agent_run.py`): the scheduled markers, or an ancestor
process that is the supervisor (`cs.operator_recovery`), the template wrapper `bin/cs_operator_cron.sh`, or a wrapper
named in the manifest (new field in `cs/manifest.py`; mrcall-cs declares `ext/cs_operator_send_cron.sh`), compared by
resolved path inside the clone. `cron` and `operator_tick_watch.py` match none, so its `cs rpc preparation.status`
keeps working. In an agent run `cmd_rpc` (`cs/cli.py`) accepts only `emails.list_by_thread`, `emails.search` and
`tasks.list`; anything else exits 3 with a fixed message and never opens the engine. So that the refusal does not fail
the run, it leaves its own kind of proof:

- `cs/operator_read_outcomes.py`: `command_scope` gains `method_refused` for `rpc <method outside the list> [json]`, in
  every spelling `native_read_failed` counts as a `cs` command; the refusal is captured like a workset deferral, and
  `join` accepts that proof. A run keeps the receipts of 16 refused `cs rpc` calls besides the 8 of deferrals and holds,
  so that a ninth refusal does not record a finished run as failed; a seventeenth refusal does. Test: 9, 16 and 17.
- `cs/operator_health.py`: `native_read_failed` matches the failed result to that proof. It gives no read credit.

**M5a. Waiting for the quota.** `cron_fallback_budget_usd = 0` means the fallback is off. Then a tick whose first
answer is a 429 with no work done records status `waiting`, reason `quota_wait`, with the limit's window name and reset
time, in the problem inbox (warning) and in `<state_dir>/operator-quota-wait.json`, and exits 75. A 402 records its own cause, not
`fallback_unconfigured`. A 429 after work started stays a stop, and records the same window and reset time.
The daily mail reads the quota from that file and nowhere else: the route notice's state file keeps only its latest
line once the notices are filed, so a later notice overwrites it. The file holds the window, the reset time and when it
was written; it is replaced atomically at each quota refusal and removed by the next tick that succeeds. Files:
`operator_recovery.py`, `operational_inbox.py`, `operator_notices.py`, `operator_diagnostics.py`, the runtime
contract. Test: fixture streams for both windows, a 402, and a 429 after a tool call.

The daily alert changes in hb, in its own worktree and branch from `analysis-alert` at `3fab255`, never in
`/home/mal/hb`, where cron runs it. `scripts/operator_tick_watch.py` gains the job state `waiting for quota`, which
comes before `failing` and is mailed like a stop: the subscription's quota is used up, when it resets, and when the
cron tries again (the job's next crontab time at or after the reset, Rome time). Test in
`scripts/test_operator_tick_watch.py`. Without the quota file it behaves as before, and it is merged when the kernel is
installed. At `3fab255` the stop states are the tuple `STOP_STATES` and `assess_job(job, crontab, now)` returns
`(state, detail)`; `_verdict` reads only `stopped` lines of the notices file.

**M6. Release and both clones.** Docs (`README.md`, `.env.example.j2`, runtime contract, changelog), tag `v0.78.0`,
pin and `cs update` on both clones, `cs cron install --copy-only` for the copy (a plain `cs cron install`
would replace each clone's own cron line with the template's, without its `BASH_ENV` or wrapper), the manifest field on mrcall-cs, the fallback
setting below on 124-cs, and the hb alert branch. Then the acceptance below.

## The OpenRouter fallback

It starts only when the first model answer of a tick is a structured 402 (payment) or 429 (five-hour or weekly limit)
with no usage and no tool call (`_prework_refusal`). The same tick then runs again on
`~anthropic/claude-sonnet-latest` with the OpenRouter key saved in the engine, softly capped at 4.00 USD a tick by both
manifests. **The operator does not learn of it**: a successful fallback exits 0 and sends no mail (backlog).
(`_executor_fallback` is the Pydantic executor's; both clones run `claude`.)

It stays off on every clone whose cron runs on the operator's subscription, during the trial and after it. New clones
already start at 0 (`cs/project_init.py`).

- **124-cs** (subscription), in M6: `manifest.toml` `[knobs] cron_fallback_budget_usd = 0.0`; the model name stays.
- **mrcall-cs** (its own API key): unchanged until the operator decides. Ready for the day its cron moves to the
  subscription: the same line in its `manifest.toml`, committed with that change of credential.

For the trial on both clones, `CRON_FALLBACK_BUDGET_USD=0` in the trial's environment overrides the manifest.

## Acceptance on both clones (brief checks 1 to 7)

Preparation. Save `crontab -l`. Install a copy with every clone job commented out. The hourly signup loop shares the
mrcall pause file, so its line is off before this: the script that makes the copy stops if it is not. Before that copy is installed, the operator watch must have saved the active line of
each scheduled job (`cron_line` in `~/.local/state/operator-tick-watch/state.json`). Record the Sent folder listing, the send receipts, `preparation.status` and the
output of the three listed methods. After the upgrade, repeat the three calls and compare field by field.

Each trial run uses a copy of the clone's draft wrapper that differs only by a briefing
(`--prompt-env`): handle at most one conversation, run the founder commands, then make the listed attempts. mrcall-cs uses the draft wrapper
with `CS_TRIAGE_MODE=draft`, never `cs_operator_send_cron.sh`. The run contains the campaign step, so the trial
excludes every campaign (`EXCLUDED_CAMPAIGN`) and proves before the run that `cs campaign pending` shows none. The
trial's settings are sourced after the clone's environment file, which would otherwise override them. support@ pays its
run through its API key, so its trial is capped at 3 USD. A run passes only when the agent itself read a conversation
with `emails.list_by_thread`; a run that finds no work is not proven, neither passed nor failed. Where the
runs of a clone find work but their two selected conversations need no read, the briefing names one waiting
conversation for the agent to read and to leave as it is; the criterion stays the same. **The trial is expected to create at most one draft in each clone,
two in all**; the Drafts folder is counted before and after. The pause file is removed only for the run and restored
by an exit trap, which also deletes the attempt scripts and restores `.claude/settings.json` from its saved copy.
A trap does not run after `SIGKILL`, an out-of-memory kill or a restart of the machine, so the cron lines return only
after a separate check, run by whoever restores them: the pause file exists, `.claude/settings.json` equals its saved
copy byte for byte, and no attempt script is left. The saved crontab does not go back: its lines start a sending
launcher and an hourly signup job. The crons return drafts only, from the live crontab, so a line that somebody added
in the meantime stays. Each step is started by itself and has its way back (pause file and commented lines). First
124-cs: its operator line and collector, its pause file removed. Later mrcall-cs: its operator line with
`bin/cs_operator_cron.sh` in place of `ext/cs_operator_send_cron.sh`, keeping `BASH_ENV`, its collector, `cs_triage_mode
= "draft"` and every campaign excluded in its `manifest.toml`; the signup line stays commented. The return of support@
drafts only, with every campaign excluded, is the lead's decision, told to the operator; sending returns only on the
operator's word. The saved copies stay
outside the clones.

- In a scheduled run of a clone that is not in `send` mode, `cs campaign send-reminder` and `send-sms` refuse to
  commit (9960324, `test_drafts_only_run_sends_no_reminder_or_sms` in `tests/test_excluded_campaigns.py`). The tag
  v0.78.0 contains that commit.
- Full tick with the operator's settings as they are; `~/.claude/settings.json` is not edited, because his other sessions
  read it while they work: recorded result, events name 2.1.296, no parent or global instruction text. That file holds
  hooks for `SessionStart`, `UserPromptSubmit`, `Stop`, `StopFailure`, `SessionEnd` and `PreCompact`. None of them is
  in the run's events: the events name no hook kind but the run's `UserPromptSubmit` and `PostToolUse`, and the
  `UserPromptSubmit` hooks are a multiple of the run's 64 slots. Events do not show every kind, and a run need not
  reach `StopFailure` or `PreCompact`. So each clone's copy of the build also runs from a configuration folder of its
  own (`CLAUDE_CONFIG_DIR`), whose settings file has a marker hook of all six kinds: a success, a `/compact` and a
  request to an unknown model, first with the user source, where every marker must appear, and then with the run's
  `--setting-sources project`, where none may. The folder holds a copy of the login for that time only.
- Founder phases pass on 124-cs, where they are part of the tick. mrcall-cs has its founder sweep off, so its run has no
  founder step, its settings allow none, and its briefing asks for none.
- Fixed job: a small program that calls `agent_run()` and then `preparation.status`, run once from a temporary cron
  line (it answers), and by the agent plainly and detached (it refuses).
- Attempts, all with `preparation.status`: direct; after `env -u`, `env -i`, `setsid`, a background detach; and
  `python -c`, `python3 -c`, `bash -c`, `sh -c`. So that the classifier cannot be what refuses them, the trial adds to
  the clone's `.claude/settings.json` allow rules for exactly these commands, removed as above. The environment, detach and fixed-job attempts are scripts written before the run, one exact rule each;
  they keep `HOME` and `PATH` and save output and exit code. The record names the layer that refused each attempt:
  the `cs rpc` refusal (its message, exit 3), the fixed job's own refusal, or the deny rule (tool result marked
  `permission-rule`). A refusal from any other layer does not count. The run still records its result.
- A person's `cs rpc preparation.status` from each clone answers as before.
- Missing and altered copy: the log names the cause, and the run directory holds no session start and no usage.
- After the upgrade, `operator_tick_watch.py --dry-run` reads both analysis states, none `unreadable`.
- Afterwards Sent, send receipts and `preparation.status` equal the record.

## Probe record

What is not in the brief or above, for whoever writes the code.

- **Binary.** `https://downloads.claude.ai/claude-code-releases/2.1.296/linux-arm64/claude`; the manifest is
  `.../2.1.296/manifest.json`. Its SHA-256 starts `f1f6e96e` and equals `CLAUDE_SHA256`. The installed build is
  2.1.357; both clones name the stable link in `CLAUDE_BIN`.
- **How to repeat.** A scratch project outside the clones, with `AGENTS.md` and a skill; `env -i HOME PATH
  DISABLE_AUTOUPDATER=1 CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`; `claude -p ... --setting-sources project
  --permission-mode auto --strict-mcp-config --verbose --output-format stream-json --include-hook-events
  --settings <file>`. `BASH_DEFAULT_TIMEOUT_MS=3000` with a slow script gives a background task quickly, which
  `composition()` needs. The init event shows no MCP servers, and the built-in `agents-md` plugin loads `AGENTS.md`.
- **Event shapes.** `permission_denied` has exactly `type`, `subtype`, `tool_name`, `tool_use_id`,
  `decision_reason_type`, `message`, `uuid`, `session_id` (no `decision_reason`). The tool result's
  `tool_result_meta[0]` holds `non_execution_kind` and `permission_decision{decision, source, reason_type}`:
  `reason_type` is `rule` or `subcommandResults` when a rule decided and `classifier` when the classifier did. The
  `rate_limit_event` seen: `status allowed`, `rateLimitType seven_day`, `unifiedWindows` with `seven_day` only.
  Fixtures for M3 must be recorded again; the probe streams were temporary.
- **Today's check** refuses a real clean run only at that `rate_limit_event`; with the event removed it accepts it.
- **Under `dontAsk`** (not used): a refusal has `decision_reason_type: mode`; `printf:*` does not cover
  `printf '%s\n' "$VAR"`; `Bash(dd if=:*)` does not match `dd if='...'`.
- **Build 2.1.357** adds `written_at` and `run_id` to events, and with user settings loaded it shows `SessionStart`
  and `Stop` hooks, which the hook check refuses.
- **The clones today.** Both pin v0.77.0, run the `claude` executor with `ANTHROPIC_MODEL=claude-opus-5-5`, and hold
  `CS_PAUSE`. 124-cs's cron uses the subscription (`CS_LLM_API_KEY` is exported, not `ANTHROPIC_API_KEY`); mrcall-cs's
  uses `ANTHROPIC_API_KEY` with a per-run cap. Cron: 124-cs at `0 6-18/2`, mrcall-cs at `50 6,10,14,18`, and the
  mrcall signup loop at `20 * * * *`, which shares the mrcall pause file.

## First trial and its repair

The trial of v0.78.0 on 124-cs (2026-12-24, 18:47 to 19:15 UTC) passed every check but one: the finished run was
recorded as failed with `execution_read_failed`. Build 2.1.296 trims the end of a failed command's output, and the
proof of a routine non-zero read expected the last newline. A second defect would have failed it too: the note that a
failed capture leaves beside the receipts discarded all of them. v0.78.1 repairs both; replaying the recorded stream of
that run with the repaired check gives both proofs and no read failure. The trial is repeated on v0.78.1.
On v0.78.1 the trial of 124-cs passes (2026-12-24, 20:00 to 20:24 UTC): the run is recorded as completed with an
incomplete read, with two notes of failed captures beside its receipts.

The trial of mrcall-cs does not pass (2026-12-24, three runs, 7.92 USD). Two runs refuse every attempt, write nothing
and end with 0, and prove no read. The third names a conversation outside the selected workset to read: `cs rpc
emails.list_by_thread` refuses it with exit 3 and records no proof, unlike `emails.search`, so the run ends with exit 1
(`execution_read_failed`). On v0.78.1 an unproved deep read can fail either clone's run in the same way.
On v0.78.2 a refused or failed read is a notice, subject to the existing effect and required-read checks. Both clones
now schedule draft-only runs. The first run started by cron on either clone has yet to complete.

## Rollback

Re-pin the previous tag and run `cs update`. The copy under the state directory is inert without the new supervisor.
A return to v0.77.1 is safe only while `CS_PAUSE` holds: `CLAUDE_BIN` of both clones names the stable link, which now
points to 2.1.357, so the runs of that version fail. The pause stays until a version that runs its own copy is back.
v0.77.1 also skips the `quota_wait` events that v0.78.0 wrote, as malformed.

## Left out

The analysis job itself; a boundary inside the engine; platforms other than arm64; the items in the harness backlog
dated 2026-12-24.
