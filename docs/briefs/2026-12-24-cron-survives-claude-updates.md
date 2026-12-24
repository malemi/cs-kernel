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

Judging the form of the output instead of the version is rejected: the launch
binding and the reviewed build are what make the events proof, and a renamed or
moved event would still stop the cron after an update.

The operator's own settings do not reach the run. The supervisor starts it with
`--setting-sources project` and sets the permission mode, `auto` as today, itself.
What the runs take from the operator's settings today, such as the rule for
`echo`, is part of the settings file that the supervisor already builds for the
run. The operator's global `CLAUDE.md` and the instruction files of parent
directories do not load either: a change to them must not change how customers are
answered. Nothing changes in the clone's `.claude/settings.json`, so a person who
works there sees no difference.

### 2. The check reads strictly only what it needs

The proof of finished work uses the start event, the tool calls and their results,
the run's own hooks, task and background events, refused permissions and the final
result, and in them only the fields the proof needs. Everything else is skipped.
No content written by the model or the service is checked for an exact set of keys.
A run that did not finish, and events from a process that is not the launched
build, are still refused.

### 3. A list of allowed `cs rpc` methods for the scheduled agent

In a scheduled agent's run, `cs rpc` accepts `emails.list_by_thread`,
`emails.search` and `tasks.list`, and refuses every other method. A refusal is
recorded as a refusal: it gives no credit and does not make the run fail. The
existing workset guards still apply to the listed methods (`emails.search` is
deferred outside the selected conversations).

| Method | Why it is on the list |
|---|---|
| `emails.list_by_thread` | `cs-triage-mail`, `cs-campaign-tick` and both clones' instructions use it |
| `emails.search` | clone instructions name it, for precedent in Sent mail; the workset guard covers it |
| `tasks.list` | the Pydantic executor's grammar allows it; in `cs-triage-mail` it appears only in the interactive branch |

`stripe.*` stays off: `cs-stripe` says never to use it in a scheduled operator.
Named `cs` verbs, which call the engine from kernel code, are unchanged.

A run is recognised by its launchers: the supervisor, the operator wrapper of the
kernel template and the wrappers the clone declares (mrcall-cs's send wrapper), by
their process ancestry, or by the markers they set. Other programs started by cron,
such as the daily alert, are not agent runs. The run's own settings deny
`python -c`, `python3 -c`, `bash -c` and `sh -c`.

### 4. Our own fixed jobs

The same recognition is one kernel function. A fixed job, such as the coming
analysis job, is a `cs` verb that calls its methods from its own code and refuses
to start in an agent's run. Cron starts it outside any run, so it works; the agent
cannot reach the methods through `cs rpc` or by running the verb. This release
ships the function and the list; the job itself belongs to the analysis work.

### 5. Documentation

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
4. **New and denied methods.** `preparation.unpause`, `preparation.resume`, a
   made-up method and every method of the analysis change are refused in an
   agent's run and none reaches the engine. Tests show it for all of them; the
   trial on each clone uses a method that only reads, `preparation.status`, so
   that even a success would change nothing.
5. **Hiding.** Inside a real supervised tick, the same refusal holds after
   `env -u`, `env -i`, `setsid` and a background detach, and `python -c`,
   `python3 -c`, `bash -c` and `sh -c` are refused.
6. **Fixed job.** A program using the guard calls an unlisted method when started
   by cron, and refuses when the agent starts it, plainly or detached.
7. `cs rpc` run by a person behaves as before, and the daily alert still reads the
   analysis state after the upgrade.

## Assumptions and limits

- 2.1.296 authenticates with the subscription and runs the configured model (seen
  in a scratch project). Check 1 proves the whole tick. If it fails, the fallback
  is to qualify a current build with the same pinned-copy design.
- Anthropic may one day retire the old build or remove it from the release site.
  The daily alert (`scripts/operator_tick_watch.py` in hb) reports the failure;
  moving to a newer build is then a reviewed kernel change.
- Only platforms whose checksum the kernel holds are supported, as today.
- No scheduled transcript is retained on this host, so the method list comes from
  the skills, clone instructions and executor code. A method found missing is
  refused and recorded, never silently allowed.
- **The method list is not a boundary against code the run writes.** It covers
  `cs rpc` and the fixed-job verbs. A script written during the run that calls the
  engine is not covered, nor is another spelling of inline code, nor a process that
  is detached from its parents and stripped of the markers at once. Using one of
  these needs a mail that makes the model write it and a classifier that lets it
  pass; `preparation.resume` has the same exposure today, and the daily spending
  cap bounds the damage. A later version closes it (harness backlog).
