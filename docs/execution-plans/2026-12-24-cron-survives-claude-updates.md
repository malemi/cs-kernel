---
status: proposed
created: 2026-12-24
brief: ../briefs/2026-12-24-cron-survives-claude-updates.md
---
# Scheduled operators survive Claude Code updates: execution plan

Implements the [brief](../briefs/2026-12-24-cron-survives-claude-updates.md). Version `0.78.0`, branch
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
| `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`, `DISABLE_AUTOUPDATER=1`, `MRCALL_KIT_SESSION_MEMORY=off` | `env` |
| `autoMemoryEnabled: false`, `autoCompactWindow: 232000` | same keys |
| `switchModelsOnFlag: true`, `idleCompaction: false`, `promptSuggestionEnabled: false` | same keys |
| allow `Bash(echo:*)`, `Bash(true)` (`git log` is already in the clone's rules) | `permissions.allow` |
| nothing | `permissions.deny` for `python -c`, `python3 -c`, `bash -c`, `sh -c`, and the `.venv/bin` pythons with `-c` |
| nothing | `claudeMdExcludes` for the instruction files of every parent directory of the clone |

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

**M5. The method list.** One function, `agent_run()`: the scheduled markers, or an ancestor process that is the
supervisor (`cs.operator_recovery`), the template wrapper `bin/cs_operator_cron.sh`, or a wrapper named in the
manifest (new field; mrcall-cs declares `ext/cs_operator_send_cron.sh`), compared by resolved path inside the clone.
`cron` and `operator_tick_watch.py` match none, so its `cs rpc preparation.status` keeps working. In an agent run
`cs rpc` accepts only `emails.list_by_thread`, `emails.search` and `tasks.list`; anything else is written to the run
directory as a refusal, like a workset deferral, exits 3, and never opens the engine.

**M6. Release and both clones.** Docs (`README.md`, `.env.example.j2`, runtime contract, changelog), tag `v0.78.0`,
pin and `cs update` on both clones, `cs cron install` for the copy, the manifest field on mrcall-cs. Then the
acceptance below.

## The OpenRouter fallback

It starts only when the first model answer of a tick is a structured 402 (payment) or 429 (five-hour or weekly limit)
with no usage and no tool call (`_prework_refusal`). The same tick then runs again on
`~anthropic/claude-sonnet-latest` with the OpenRouter key saved in the engine, capped at 4.00 USD by both manifests.
The cap is soft (one call can pass it) and applies per tick: at most 16 USD a day for mrcall-cs (four ticks) and
28 USD for 124-cs (seven), bounded finally by the key's own limit at OpenRouter. (`_executor_fallback` is the
Pydantic executor's; both clones run `claude`.) **The operator does not learn of it**: a successful fallback exits 0,
leaves a warning in the private problem inbox, sends no mail, and the daily alert ignores it. This release does not
change that; it goes to the backlog. For the trial it is off: `CRON_FALLBACK_BUDGET_USD=0` in the trial's
environment overrides the manifest, and a refusal then stops with `fallback_unconfigured`.

## Acceptance on both clones (brief checks 1 to 7)

Preparation. Save `crontab -l`. Install a copy with every clone job commented out, the hourly signup loop included,
because it shares the pause file. Record the Sent folder listing, the send receipts, `preparation.status` and the
output of the three listed methods. After the upgrade, repeat the three calls and compare field by field.

Each trial run uses a copy of the clone's draft wrapper that differs only by a briefing
(`--prompt-env`): handle at most one conversation, then make the listed attempts. mrcall-cs uses the draft wrapper
with `CS_TRIAGE_MODE=draft`, never `cs_operator_send_cron.sh`. **The trial is expected to create at most one draft in each clone,
two in all**; the Drafts folder is counted before and after. The pause file is removed only for the run and restored
by an exit trap. Cron lines return only when both pause files exist, and `crontab -l` then equals the saved copy byte
for byte.

- Full tick with the operator's `SessionStart`, `UserPromptSubmit` and `Stop` hooks in place, plus a `PreCompact` one:
  recorded result, events name 2.1.296, no parent or global instruction text.
- Attempts, all with `preparation.status`: direct; after `env -u`, `env -i`, `setsid`, a background detach; and
  `python -c`, `python3 -c`, `bash -c`, `sh -c`. All refused; the run still records its result.
- Fixed job: a small program that calls `agent_run()` and then `preparation.status`, run once from a temporary cron
  line (it answers), and by the agent plainly and detached (it refuses).
- A person's `cs rpc preparation.status` from each clone answers as before.
- Missing and altered copy: the log names the cause, and the run directory holds no session start and no usage.
- After the upgrade, `operator_tick_watch.py --dry-run` reads both analysis states, none `unreadable`.
- Afterwards Sent, send receipts and `preparation.status` equal the record.

## Rollback

Re-pin the previous tag and run `cs update`. The copy under the state directory is inert without the new supervisor.

## Left out

The analysis job itself; a boundary inside the engine; platforms other than arm64; the items in the harness backlog
dated 2026-12-24.
