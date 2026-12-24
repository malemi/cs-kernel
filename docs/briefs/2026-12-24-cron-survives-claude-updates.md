# Scheduled operators survive Claude Code updates and call only listed engine methods

## Intent

A clone's scheduled operator keeps working when Claude Code updates itself, and
its `cs rpc` reaches only the engine methods it needs. This is the cs-kernel
version after v0.77.1. The two clones (support@ and Café 124) keep their crons
off until it is installed on both.

## What is wrong today

- The operator's run is read from Claude Code's machine events, and the kernel
  accepts one build: 2.1.296, by version and SHA-256
  (`cs/operator_discovery_receipt.py`). The updater has removed that build. With
  any other build a finished run is recorded as `stopped||no_result`.
- A version number is not the only obstacle. One small run of 2.1.357 (the
  installed build) shows `written_at` and `run_id` fields that the checks, which
  require exact field sets, do not know. It also shows `SessionStart` and `Stop`
  hook events from the host user's own settings, which the hook check refuses.
  The session-start hook on this host is newer than the last scheduled tick, so
  restoring the old build alone is not enough.
- `.claude/settings.json` allows `cs rpc:*`; the cron wrapper denies methods one
  by one. A new engine method, such as `preparation.unpause`, is open by default.

## What the version check protects

The kernel reads an undocumented event protocol (background task lifecycle,
permission events, hook boundaries, the shell wrapper, the exit status of a
command) and lets it count as proof that work finished. The check ensures that
only a build whose events were observed is read this way, and that the process
which printed them is the file that was launched
(`docs/briefs/2026-10-18-native-async-discovery.md`). A post-run hash or a
guessed wrapper target is not accepted.

## Scope

### 1. The scheduled run uses its clone's own copy of the reviewed build

The copy lives under the clone's state directory, in
`~/.<slug>-cs/claude/versions/<version>`, where Claude Code's updater never
writes. An explicit command (part of `cs cron install` or a sibling of it)
downloads it from Anthropic's release site and accepts it only when its SHA-256
equals the constant in the kernel. The published `linux-arm64` checksum of
2.1.296 equals today's constant, and these hosts are arm64. The supervisor picks
the copy itself for an ordinary `/cs-operator` run and turns its updater off.
`CS_OPERATOR_NATIVE_BINARY` still overrides it. A missing or different copy stops
the run before any model is called, with a named cause.

Judging the form of the output instead of the version is rejected. It needs the
exact-field checks to tolerate unknown fields, which weakens the protection, and
a renamed or moved event would still stop the cron after an update.

The operator's own settings do not reach the run: the supervisor starts it with
`--setting-sources project,local`. The kernel's hooks still arrive through
`--settings`, and the hook check covers only the hooks of the run, so a hook the
operator adds later cannot make a run unreadable. The operator's global
`CLAUDE.md` does not load either: it is written for coding agents, and a change
to it must not change how customers are answered. Everything the run needs comes
from the clone's files and the supervisor's environment.

### 2. A list of allowed `cs rpc` methods for the agent's run

In an agent's run, `cs rpc` accepts `emails.list_by_thread`, `emails.search` and
`tasks.list`, and refuses every other method. The existing workset guards still
apply to the listed ones (`emails.search` is deferred inside a workset).

| Method | Who uses it in a scheduled run |
|---|---|
| `emails.list_by_thread` | `cs-triage-mail`, `cs-campaign-tick`, both clones' instructions |
| `emails.search` | both clones' instructions, for precedent in Sent mail |
| `tasks.list` | allowed today by the Pydantic executor; `cs-triage-mail` names it |

`stripe.*` stays off: `cs-stripe` says never to use it in a scheduled operator.
`drafts.*`, `chat`, `campaign.*` and `system.*` are used there through no
scheduled skill. Named `cs` verbs, which call the engine from kernel code, are
unchanged.

The run starts with `--permission-mode dontAsk`, so a command that no rule names
is refused instead of being judged by a classifier under the operator's
`defaultMode: "auto"`. This is what stops code that calls the engine without
passing through `cs rpc`, such as `python -c` or a script written during the run.
The clone's allow list holds the exact command forms that `cs-operator` and
`cs-triage-mail` use today, such as `dd`, `printf`, `ls --` and `wc -c --`, and
no form that runs code of the agent's choosing or writes outside what the run
needs. A refusal under this mode leaves the run readable.

A run counts as an agent's run when it carries the scheduled environment markers
**or** descends from the supervisor or the cron wrapper. Removing the variables
does not change the ancestry. The supervisor adopts orphaned descendants (Linux
child subreaper), so a detached command stays inside its tree, and it ends what
is left before it exits.

### 3. Our own fixed jobs

The same test is one kernel function. A fixed job, such as the coming analysis
job, is a `cs` verb that calls its methods from its own code and refuses to start
in an agent's run. Cron starts it outside any run, so it works; the agent cannot
reach the methods through `cs rpc` or by running the verb. This release ships the
function and the list; the job itself belongs to the analysis work.

### 4. Documentation

`README.md` and `.env.example.j2` name `CS_LLM_API_KEY` as the key `cs llm`
reads first, and say that `ANTHROPIC_API_KEY` in the cron's environment makes
Claude Code bill that key instead of the operator's subscription. The project
README template names no key, so it needs no change. `CLAUDE_BIN` in templates
stays the stable link `~/.local/bin/claude`. The runtime contract, changelog and
version move with the code.

## Constraints

- No company literals in `cs/`; no change to engine code; no paid API key.
- The send rules, deny rules and the Pydantic executor's own grammar stay.
- The launch binding stays as it is: fingerprint before launch, live child equal
  to it, event version equal to it.

## How we know that it works

1. **Update.** On a clone, with the copy installed, the stable link pointing at a
   newer build and a `PreCompact` hook in the operator's settings, a real
   scheduled tick in draft mode ends with a recorded result, not `no_result`; the
   events name 2.1.296.
2. **Missing or wrong copy.** Removing or altering the copy stops the tick before
   any model call, and the alert shows the cause.
3. **Every method today.** From an agent's run on each clone, the three listed
   methods behave as before.
4. **New and denied methods.** From an agent's run on each clone,
   `preparation.unpause`, `preparation.resume`, a made-up method and every method
   of the analysis change are refused, and none reaches the engine.
5. **Hiding and going around.** The same refusal holds after `env -u`,
   `env -i`, `setsid` and a background detach, and for `python -c`, `bash -c` and
   a script written during the run that each call a refused method, all inside a
   real supervised tick.
6. **Fixed job.** A program using the guard calls an unlisted method when started
   by cron, and refuses when the agent starts it, plainly or detached.
7. A person's interactive `cs rpc` behaves as before.

## Assumptions and limits

- Not yet verified: 2.1.296 still authenticates and runs the configured model,
  and its events pass the checks. Check 1 is the proof. If
  it fails, the fallback is to qualify a current build with the same pinned-copy
  design, which means teaching the checks its new fields.
- Anthropic may one day retire the old build or remove it from the release site.
  The daily alert (`scripts/operator_tick_watch.py` in hb) reports the failure;
  moving to a newer build is then a reviewed kernel change.
- Only platforms whose checksum the kernel holds are supported, as today.
- No scheduled transcript is retained on this host, so the method list comes from
  the skills, clone instructions and executor code. A method found missing is
  refused and reported, never silently allowed.
- The list and the permission mode are barriers of this run, not of the operating
  system. The agent runs as the same user as the engine session, so an allowed
  command that can be made to run other code would pass both. A complete boundary
  needs the engine to know the caller, which is engine work.
