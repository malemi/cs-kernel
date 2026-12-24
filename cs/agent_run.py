"""Whether this process was started by a scheduled agent run, and what it may ask.

One function answers for `cs rpc` and for the jobs that must not be run by the
agent: the scheduled markers in the environment, or an ancestor process that is
the supervisor or a cron wrapper of this clone. The second test is what still
holds after the markers are removed. It does not hold for a process that is both
detached from its parents and stripped of the markers, nor against code that
calls the engine itself: this is not a boundary against code the run writes.
"""
from __future__ import annotations

import os
from pathlib import Path

from .interactive_draft import scheduled
from .manifest import find_manifest_path, load_manifest

# The engine methods an agent run may call through `cs rpc`.
AGENT_METHODS = ("emails.list_by_thread", "emails.search", "tasks.list")
SUPERVISOR = "cs.operator_recovery"
TEMPLATE_WRAPPER = "bin/cs_operator_cron.sh"
_SHELLS = ("bash", "sh", "dash", "zsh")


def _wrappers() -> set[Path]:
    """The cron wrappers of the clone this process runs in, resolved."""
    manifest = find_manifest_path()
    if manifest is None:
        return set()
    root = manifest.resolve().parent
    declared = load_manifest(manifest).local_scripts.agent_wrappers
    found = {(root / name).resolve() for name in (TEMPLATE_WRAPPER, *declared)}
    return {path for path in found if path.is_relative_to(root)}


def _argv(pid: int) -> list[str]:
    raw = Path(f"/proc/{pid}/cmdline").read_bytes()
    return [os.fsdecode(part) for part in raw.split(b"\0")[:-1]]


def _parent(pid: int) -> int:
    return int(Path(f"/proc/{pid}/stat").read_bytes().rsplit(b")", 1)[1].split()[1])


def _is_supervisor(argv: list[str]) -> bool:
    return (bool(argv) and Path(argv[0]).name.startswith("python")
            and any(argv[i:i + 2] == ["-m", SUPERVISOR] for i in range(1, len(argv))))


def _runs_wrapper(pid: int, argv: list[str], wrappers: set[Path]) -> bool:
    """Is `pid` a shell running one of `wrappers` as its script?"""
    if not argv or Path(argv[0]).name not in _SHELLS:
        return False
    options = []
    rest = argv[1:]
    while rest and rest[0].startswith("-"):
        options.append(rest.pop(0))
    if not rest or any(not o.startswith("--") and "c" in o for o in options):
        return False
    candidates = [Path(f"/proc/{pid}/cwd") / rest[0]]
    # The wrappers change directory, so a relative script name no longer
    # resolves against the shell's cwd. bash keeps the script it reads open
    # on descriptor 255.
    candidates.append(Path(f"/proc/{pid}/fd/255"))
    for candidate in candidates:
        try:
            if candidate.resolve(strict=True) in wrappers:
                return True
        except OSError:
            continue  # another user's process, or not this shell's script
    return False


def agent_run() -> bool:
    """True when the caller is part of a scheduled agent run."""
    if scheduled():
        return True
    wrappers = _wrappers()
    pid, seen = os.getppid(), set()
    while pid > 1 and pid not in seen:
        seen.add(pid)
        try:
            argv, parent = _argv(pid), _parent(pid)
        except OSError:
            break  # no /proc, or the ancestor has just exited
        if _is_supervisor(argv) or _runs_wrapper(pid, argv, wrappers):
            return True
        pid = parent
    return False
