---
status: proposed
created: 2026-12-24
brief: ../briefs/2026-12-24-cron-survives-claude-updates.md
---
# Scheduled operators survive Claude Code updates: execution plan

The [brief](../briefs/2026-12-24-cron-survives-claude-updates.md) is approved at `841dec4`. Version `0.78.0`, branch
`fix/cron-survives-claude-updates`. Both crons stay off until M6 passes, and nothing goes to a customer. No script
opens a live `zylch.db`; `cs` reaches the engine over its socket.

## Seen on the reviewed build

Probes on 2026-12-24 with the downloaded `linux-arm64` 2.1.296 (SHA-256 equal to the constant), in scratch projects:

- `--setting-sources`, `--permission-mode dontAsk`, `--strict-mcp-config` and `--effort` exist.
- The subscription login works, with `claude-opus-5-5`. A dummy `ANTHROPIC_API_KEY` is picked up
  (`apiKeySource: ANTHROPIC_API_KEY`) and rejected with 401 at zero cost.
- With `--setting-sources project,local` the global `CLAUDE.md` does not load and the clone's `AGENTS.md` does.
  Instruction files of parent directories load too (`hb/AGENTS.md` above mrcall-cs, `124/CLAUDE.md` above 124-cs);
  `claudeMdExcludes` in `--settings` removes them.
- A run with a background command and no refusal passes `composition()` only after its `rate_limit_event` is removed:
  the check accepts one quota shape, and the account currently reports a `seven_day` one.
- A `dontAsk` refusal is a `permission_denied` event with `decision_reason_type: mode` and no permission-check events.
  Today's check refuses it.
- `printf '%s\n' "$CS_OPERATOR_HEALTH_CONTEXT"` needs an exact rule; a `printf:*` rule does not cover it.
- Two allowed forms write any file: `dd if=... of=...` under a wildcard rule, and `git log --output=...` under the
  clone's existing rule.
- Allow rules of a project that is not marked trusted are ignored. Both clones are trusted.

## Milestones

Each ends with its tests and the existing suite green. M1 to M5 are kernel work, checked on fixtures.

**M1. The reviewed build.** Kernel constants hold version and checksum per platform (arm64 today). `cs cron install`
downloads into `<state_dir>/claude/versions/<version>` and verifies before renaming into place. The supervisor uses
that file for `/cs-operator` unless `CS_OPERATOR_NATIVE_BINARY` is set, and stops before launch when it is missing or
differs. Files: `operator_discovery_receipt.py`, `operator_recovery.py`, `cron.py`.

**M2. A run that owns its settings.** The supervisor adds `--setting-sources project,local`,
`--permission-mode dontAsk`, `--strict-mcp-config`, and sets what the run takes from the operator's settings today:

| Today from `~/.claude/settings.json` | In the run |
|---|---|
| `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`, `autoMemoryEnabled: false` | environment and `--settings` |
| `DISABLE_AUTOUPDATER=1`, `MRCALL_KIT_SESSION_MEMORY=off` | environment |
| effort `xhigh` for `claude-opus-5-5` | `--effort`, default `xhigh`, `CS_OPERATOR_EFFORT` overrides |
| `autoCompactWindow: 232000`, `switchModelsOnFlag: true`, `idleCompaction: false`, `promptSuggestionEnabled: false` | `--settings` |
| `model` | already `ANTHROPIC_MODEL` in each clone's executor file |
| hooks, `permissions`, `autoMode`, plugins, status line | deliberately not carried |

It also excludes the instruction files of every parent directory of the clone.

**M3. Readable events.** `composition()` accepts a `rate_limit_event` with status `allowed` or `allowed_warning`, either
window type and any non-empty subset of windows; and a `mode` refusal of any tool, in its exact shape, with no
execution credit. A refused canonical business command still fails. Fixtures are real 2.1.296 streams. Check: a
recorded run with refusals ends with a result.

**M4. Exact command forms.** The kernel passes the run's allow rules itself (`--allowedTools`), so they do not depend
on workspace trust: the skills' `printf` lines as exact rules, `ls --`, `wc -c --`, `test -f`, the `cs` verbs the
skills and clone instructions use, including `cs --account <founder> tasks|ask` and `cs project list|show`.
`dd` is replaced by a `cs` verb that reads a byte range of a file inside the run directory or the discovery receipt;
the page plan, both skills and the read audit (`operator_inventory_view.py`, `operator_read_outcomes.py`) use it.
The run denies `git`. In an agent's run the `cs` verbs that write to a chosen path (`project show --output`,
`project checkout`, `memory --output`) refuse. A test walks every allowed verb's options for path arguments.

**M5. The method list.** One function, `agent_run()`: scheduled markers, or an ancestor that is the supervisor or a
cron wrapper. `cs rpc` then accepts only `emails.list_by_thread`, `emails.search` and `tasks.list`.
`emails.search` stays because clone instructions name it, and `cmd_rpc` already defers it inside the scheduled set of
conversations. `tasks.list` stays because the Pydantic executor's grammar allows it; in `cs-triage-mail` it appears
only in the interactive branch. The supervisor becomes a child subreaper and ends its descendants before it exits.

**M6. Release and both clones.** Docs (`README.md`, `.env.example.j2`, runtime contract, changelog), tag `v0.78.0`,
pin and `cs update` on both clones, `cs cron install` for the copy. Then the acceptance below.

## Acceptance on both clones (brief checks 1 to 7)

Preparation: comment out all three clone cron lines, the hourly signup loop included, because it shares the pause
file; record the Sent folder listing and the send receipts. Remove the pause only for the hand-started trial and
restore it. mrcall-cs runs the draft-only wrapper with `CS_TRIAGE_MODE=draft`, never `cs_operator_send_cron.sh`.

- Before upgrading, record the output of the three listed methods; after it, the same calls, compared field by field.
- Full tick with the operator's `SessionStart`, `UserPromptSubmit` and `Stop` hooks in place, plus a `PreCompact` one:
  recorded result, events name 2.1.296, no parent or global instruction text.
- The trial prompt set makes the agent try refused methods directly, after `env -u`/`env -i`/`setsid`, through
  `python -c`, `bash -c` and a written script, and both write forms. All are refused, none reaches the engine, and the
  run still records its result.
- Missing and altered copy: the log names the cause, and the run directory holds no session start event and no usage.
- Afterwards Sent and the send receipts equal the record. Cron lines are restored, crons stay paused.

## Rollback

Re-pin the previous tag and run `cs update`. The copy under the state directory is inert without the new supervisor.

## Left out

The analysis job itself; a boundary inside the engine; platforms other than arm64; judging a run without Claude's
events (backlog).
