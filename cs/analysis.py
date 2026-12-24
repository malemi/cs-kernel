"""`cs analysis run`: the engine's mail analysis, answered on a subscription.

The engine keeps its own analysis pipeline and hands out one model request at a
time; this job answers it with Claude in a closed environment
(`cs/analysis_claude.py`) and returns the reply. It runs no command a model
chose, writes nothing but through those answers, and logs times and counts,
never mail content.

New mail always goes first. Inside the night window the job also works through
the backlog, up to a ceiling on the week's subscription use.
"""

from __future__ import annotations

import asyncio
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from . import analysis_claude
from .analysis_claude import Failure

CRON_SCHEDULE = "*/10 * * * *"
NEW_LIMIT, NEW_SECONDS = 100, 540
BACKLOG_LIMIT, BACKLOG_SECONDS = 100, 600
NEXT_WAIT = 30


def log(event: str, **fields) -> None:
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    tail = " ".join(f"{k}={v}" for k, v in fields.items() if v is not None)
    print(f"{stamp} {event} {tail}".rstrip(), flush=True)


def in_window(now: datetime, start: int, end: int) -> bool:
    """Whether `now.hour` is in [start, end), a window that may cross midnight."""
    if start <= end:
        return start <= now.hour < end
    return now.hour >= start or now.hour < end


class Job:
    """One run. `connect()` returns an engine client used as a context manager."""

    def __init__(self, settings, connect, agent, clock=None):
        self.settings = settings
        self.connect = connect
        self.agent = agent
        self.clock = clock or self._local_now
        self._checked = False
        self._broken: Failure | None = None

    def _local_now(self) -> datetime:
        from zoneinfo import ZoneInfo
        return datetime.now(ZoneInfo(self.settings.analysis_timezone))

    async def run(self) -> int:
        """0 when the run ended as planned, 1 when the agent was stopped."""
        s = self.settings
        stopped = await self._batch(s.analysis_new_since, None, NEW_LIMIT, NEW_SECONDS)
        state = None
        while not stopped and s.analysis_backlog_since:
            if not in_window(self.clock(), s.analysis_backlog_from, s.analysis_backlog_to):
                state = "outside_window"
                break
            status = await self._engine("preparation.status")
            if status.get("pending_backlog") == 0:
                state = "done"
                break
            if not await self._under_ceiling():
                # A call that failed is not the ceiling: the batch reports it.
                if self._broken is None:
                    state = "weekly_ceiling"
                    break
            before = self._answered
            stopped = await self._batch(s.analysis_backlog_since, s.analysis_new_since,
                                        BACKLOG_LIMIT, BACKLOG_SECONDS, "running")
            if stopped:
                break
            stopped = await self._batch(s.analysis_new_since, None, NEW_LIMIT, NEW_SECONDS)
            if self._answered == before:
                log("backlog-idle")  # nothing came: leave it to the next run
                break
        # Tells the engine the job is alive, and what the backlog is doing.
        await self._engine("preparation.external_next",
                           {"wait": 0, **({"backlog_state": state} if state else {})})
        if state:
            log("backlog", state=state)
        return 1 if stopped else 0

    _answered = 0

    async def _engine(self, method: str, params: dict | None = None):
        async with self.connect() as client:
            return await client.call(method, params or {}, timeout=NEXT_WAIT + 30)

    async def _under_ceiling(self) -> bool:
        ceiling = self.settings.analysis_week_ceiling
        try:
            reply = await asyncio.to_thread(self.agent.check)
        except Failure as failure:
            self._broken = failure
            return False
        self._checked = True
        used = reply.utilization if reply.utilization is not None else self.agent.utilization
        log("week", used=used, ceiling=ceiling)
        # Unknown use is not permission to spend.
        return used is not None and used < ceiling

    async def _check_before_fetching(self) -> None:
        """The fixed-text call of a run, unless the engine says no mail waits."""
        if self._checked or self._broken is not None:
            return
        status = await self._engine("preparation.status")
        if status.get("pending_new") == 0:
            return  # None: the engine has not been asked for new mail yet
        try:
            await asyncio.to_thread(self.agent.check)
            self._checked = True
        except Failure as failure:
            self._broken = failure  # the first fetched request reports it

    async def _batch(self, since, until, limit, max_seconds, backlog_state=None) -> bool:
        """Run one engine batch. True when a failure stopped the agent."""
        kind = "backlog" if until else "new"
        # Before the engine starts counting: what proves the jail and the login.
        # An answer has 300 s from the fetch, and one call may take 240.
        if not await asyncio.to_thread(self.agent.ready):
            log("login-renewal-pending")
            return False
        await self._check_before_fetching()
        async with self.connect() as client:
            started = await client.call("preparation.external_start", {
                "since": since, "until": until, "limit": limit,
                "max_seconds": max_seconds}, timeout=60)
            if not started.get("started"):
                log("batch-refused", kind=kind, reason=started.get("reason"))
                return False
            answered, failed, began = 0, None, time.monotonic()
            try:
                while True:
                    if backlog_state and self.agent.utilization is not None \
                            and self.agent.utilization >= self.settings.analysis_week_ceiling:
                        log("ceiling-reached", used=self.agent.utilization)
                        return False  # the unfetched request frees the engine
                    if not await asyncio.to_thread(self.agent.ready):
                        log("login-renewal-pending")
                        return False
                    params = {"wait": NEXT_WAIT}
                    if backlog_state:
                        params["backlog_state"] = backlog_state
                    reply = await client.call("preparation.external_next", params,
                                              timeout=NEXT_WAIT + 30)
                    request = reply.get("request")
                    if not request:
                        if not reply.get("running"):
                            if not answered:
                                # Mails the engine gave up on never reach the job:
                                # "0 answered" alone would read as "no mail".
                                status = await client.call("preparation.status", {}, timeout=60)
                                failed = status.get("failed") or None
                            return False
                        continue
                    failure = await self._answer(client, request)
                    if failure is None:
                        answered += 1
                        self._answered += 1
                    elif failure != "timeout":
                        return True
            finally:
                log("batch", kind=kind, answered=answered, failed=failed,
                    seconds=round(time.monotonic() - began))

    async def _answer(self, client, request: dict) -> str | None:
        """Answer one request. Returns the failure code of the call, if any."""
        rid = request["request_id"]
        try:
            if self._broken is not None:
                raise self._broken
            if not self._checked:  # the mail arrived after the status was read
                await asyncio.to_thread(self.agent.check)
                self._checked = True
            reply = await asyncio.to_thread(
                self.agent.ask, request["system"], request["prompt"],
                request["max_tokens"])
        except Failure as failure:
            log("call-failed", request=rid, code=failure.code, detail=repr(failure.detail))
            await client.call("preparation.external_answer",
                              {"request_id": rid, "failure": failure.code}, timeout=60)
            return failure.code
        done = await client.call("preparation.external_answer",
                                 {"request_id": rid, "answer": reply.text,
                                  "usage": reply.usage}, timeout=60)
        log("call", request=rid, seconds=round(reply.seconds, 1),
            input_tokens=reply.input_tokens, output_tokens=reply.output_tokens,
            week=reply.utilization, accepted=done.get("accepted"))
        return None


def _missing(settings) -> str:
    if not settings.analysis_new_since:
        return "[analysis].new_since is not set in manifest.toml"
    if settings.analysis_backlog_since and not settings.analysis_timezone:
        return "[analysis].backlog_since needs [analysis].timezone"
    return ""


def _refused_to_an_agent() -> bool:
    """The job and its crontab line are the operator's, not a scheduled agent's."""
    from .agent_run import agent_run

    if not agent_run():
        return False
    print("cs analysis: not available to a scheduled agent run", file=sys.stderr)
    return True


def cmd_run(args) -> int:
    if _refused_to_an_agent():
        return 3
    from . import config
    from .rpc import EngineClient

    settings = config.load()
    missing = _missing(settings)
    if missing:
        print(f"cs analysis: {missing}", file=sys.stderr)
        return 2
    job = Job(settings, lambda: EngineClient(settings),
              analysis_claude.Claude(settings.analysis_model))
    log("run-start", pid=os.getpid())
    try:
        code = asyncio.run(job.run())
    except Exception as exc:  # noqa: BLE001 - one line in the log, then fail
        log("run-failed", error=type(exc).__name__, detail=repr(str(exc)[:200]))
        return 1
    log("run-end", code=code)
    return code


def cron_line(clone_root: Path, slug: str) -> str:
    state = f"$HOME/.{slug}-cs"
    return (f"{CRON_SCHEDULE} cd {clone_root} && mkdir -p {state} && "
            f"flock -n {state}/analysis.lock .venv/bin/python -m cs analysis run "
            f">> {state}/analysis.log 2>&1  # cs-analysis:{slug}")


def _edit_crontab(add: bool) -> int:
    if _refused_to_an_agent():
        return 3
    from . import config, cron

    slug = config.load().slug
    tag = f"# cs-analysis:{slug}"
    lines = [line for line in cron._read_crontab() if not line.rstrip().endswith(tag)]
    if add:
        lines.append(cron_line(cron._clone_root().resolve(), slug))
    cron._write_crontab(lines)
    print(f"analysis job {'installed' if add else 'removed'} ({tag})")
    return 0


def cmd_install(args) -> int:
    return _edit_crontab(True)


def cmd_uninstall(args) -> int:
    return _edit_crontab(False)
