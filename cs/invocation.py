"""The command that starts this program again, as a person can copy it.

`Settings.prog_name` is a display name that no shell knows. A message that tells
a person to run something names the program that is running instead.
"""
from __future__ import annotations

import os
from pathlib import Path
import shlex
import sys


def _from_here(path: str) -> str:
    """The path as the current folder reaches it; a bare name would be searched in PATH."""
    path = os.path.abspath(path)
    try:
        inside = os.path.relpath(path)
    except (OSError, ValueError):  # The current folder is gone, or on another drive.
        return path
    if inside.split(os.sep)[0] == os.pardir:
        return path
    return inside if os.sep in inside else os.path.join(os.curdir, inside)


def program() -> str:
    """Shell text for this program: its console script, or else its interpreter and module."""
    script = Path(sys.argv[0] or "")
    if script.name == "cs" and script.is_file():
        return shlex.quote(_from_here(sys.argv[0]))
    return shlex.quote(_from_here(sys.executable)) + " -m cs"
