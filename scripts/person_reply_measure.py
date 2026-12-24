#!/usr/bin/env python3
"""Measure how often a reply a person asks for is refused, and why.

Run it in a clone's folder with that clone's Python. It creates no draft, sends
nothing and calls no model.

    person_reply_measure.py select --dir DIR [--count 50]
    person_reply_measure.py before --dir DIR
    person_reply_measure.py after  --dir DIR

`select` writes the fixed list of threads once: COUNT of every active mailbox of
the profile, spread over the whole time that the mailbox covers. `before` needs
an environment with cs-kernel v0.76.1 and replays its comparison of Gmail with
the engine. `after` runs the installed `cs draft-reply --check` on the same
threads.

DIR holds thread and mail IDs, so it must be private (mode 700). The printed
report holds counts only: never an ID, an address or a subject.
"""
from __future__ import annotations

import argparse
import ast
import collections
import contextlib
import datetime
import inspect
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
from email.utils import parseaddr
from pathlib import Path

LIST = "threads.json"
PAGE = 100
LARGEST = 300
CHECK_SECONDS = 300
# These say that the engine was not measured, not that a mail cannot be answered.
NOT_MEASURED = ("engine_unreachable", "engine_too_old")


class Stop(Exception):
    """A condition the person who runs the tool must repair first."""


def private_directory(path):
    path = Path(path).absolute()
    path.mkdir(mode=0o700, parents=True, exist_ok=True)
    if path.stat().st_uid != os.getuid() or path.stat().st_mode & 0o077:
        raise Stop(f"{path} must belong to you and be closed to others: chmod 700 {path}")
    return path


def write_new(path, value):
    try:
        handle = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    except FileExistsError:
        raise Stop(f"{path} exists already and is never overwritten; use another --dir") from None
    with os.fdopen(handle, "w", encoding="utf-8") as out:
        json.dump(value, out, indent=1)
        out.write("\n")


def write_run(directory, name, rows):
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    write_new(directory / f"{name}-{stamp}.json", rows)


def threads(directory):
    try:
        return json.loads((directory / LIST).read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise Stop(f"{directory / LIST} is missing: run select first") from None


def report(**values):
    print(json.dumps(values, indent=1))


def in_each_mailbox(listed):
    """How many threads of the list each mailbox gave; 0 is the primary, as in lists written without the number."""
    return dict(sorted(collections.Counter(item.get("mailbox", 0) for item in listed).items()))


# -- select -----------------------------------------------------------------

def outside(row, own):
    """The sender of a mail that came from outside, or None."""
    sender = parseaddr(row.get("from_email") or "")[1].lower()
    return None if not sender or row.get("is_user_sent") or sender in own else sender


def candidate(rows, mailbox, own):
    """The thread as this mailbox holds it, or None when nobody awaits an answer."""
    received = sorted(((row, outside(row, own)) for row in rows
                       if (row.get("mailbox_address") or "").lower() == mailbox and outside(row, own)),
                      key=lambda item: (item[0].get("date") or "", item[0]["id"]))
    if not received or received[-1][0].get("is_auto_reply"):
        return None
    latest, sender = received[-1]
    others = [row["id"] for row, other in received if other != sender and not row.get("is_auto_reply")]
    return {"source_id": latest["id"], "date": latest.get("date") or "", "several_senders": bool(others),
            "other_source_id": others[-1] if others else None, "certified": latest.get("pec_markers") is not None}


def inbox(settings, mailbox_id):
    """Every thread of one mailbox that holds a mail from outside."""
    from cs import rpc
    found = []
    while True:
        page = rpc.call_sync(settings, "emails.list_inbox",
                             {"limit": PAGE, "offset": len(found), "mailbox_id": mailbox_id})["threads"]
        found += [summary["thread_id"] for summary in page]
        if len(page) < PAGE:
            return found


def select(directory, count):
    from cs import config, rpc
    if (directory / LIST).exists():
        raise Stop(f"{directory / LIST} exists already and is never overwritten; use another --dir")
    settings = config.load()
    mailboxes = rpc.call_sync(settings, "mailboxes.list", {})["mailboxes"]
    own = {*(box["address"].lower() for box in mailboxes), *settings.self_email_set}
    chosen = []
    for number, box in enumerate(mailboxes):
        listed = inbox(settings, box["id"])
        # One thread of each of COUNT equal parts: a list of the newest ones, or of the
        # primary mailbox alone, cannot meet a cause that lies elsewhere.
        for part in range(count):
            for root in listed[part * len(listed) // count:(part + 1) * len(listed) // count]:
                rows = rpc.call_sync(settings, "emails.list_by_thread", {"thread_id": root})["emails"]
                value = candidate(rows, box["address"].lower(), own)
                if value is not None:
                    chosen.append({"thread_id": root, "mailbox": number, **value})
                    break
    if not chosen:
        raise Stop("the engine lists no thread with a mail from outside")
    write_new(directory / LIST, chosen)
    report(command="select", threads=len(chosen), several_senders=sum(row["several_senders"] for row in chosen),
           certified=sum(row["certified"] for row in chosen), mailboxes=in_each_mailbox(chosen))
    return 0


# -- before -----------------------------------------------------------------

def snapshot(folder):
    """What changes when an event is written in the clone's own store."""
    return {str(path): (path.stat().st_mtime_ns, path.stat().st_size)
            for path in sorted(folder.rglob("*")) if path.is_file()}


@contextlib.contextmanager
def isolated(settings):
    """The same settings on a copy of the database, with their own event store.

    Every state path follows HOME. The session token files keep their place, as
    for any other command.
    """
    with tempfile.TemporaryDirectory(prefix="person-reply-before-") as home:
        copy = Path(home) / "cs.db"
        if Path(settings.db_path).exists():
            with contextlib.closing(sqlite3.connect(f"file:{settings.db_path}?mode=ro", uri=True)) as source, \
                    contextlib.closing(sqlite3.connect(copy)) as target:
                source.backup(target)
        actual = os.environ.get("HOME")
        os.environ["HOME"] = home
        try:
            yield settings.model_copy(update={"db_path": str(copy)})
        finally:
            if actual is None:
                del os.environ["HOME"]
            else:
                os.environ["HOME"] = actual


def fixed_sentences(function):
    """The refusals written in the function itself; any other text may hold data."""
    tree = ast.parse(inspect.getsource(inspect.getmodule(function)))
    return {node.args[0].value for node in ast.walk(tree)
            if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "ValueError" and node.args
            and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str)}


def before(directory):
    from cs import config, interactive_draft, observability_causal
    source = getattr(interactive_draft, "source", None)
    if source is None:
        raise Stop("this environment has no comparison to replay: run before with cs-kernel v0.76.1")
    listed, known = threads(directory), fixed_sentences(source)
    settings = config.load()
    events = settings.state_dir / "observability"
    earlier, rows, counts = snapshot(events), [], collections.Counter()
    with isolated(settings) as copied:
        for item in listed:
            with observability_causal.scope():
                try:
                    source(copied, item["thread_id"], item["source_id"], 120)
                    cause, diagnostic = "accepted", None
                except Exception as exc:
                    cause = str(exc) if str(exc) in known else type(exc).__name__
                    selected = observability_causal.selected() or {}
                    diagnostic = selected.get("cause")
            rows.append({"thread_id": item["thread_id"], "cause": cause, "diagnostic": diagnostic})
            counts[cause] += 1
    write_run(directory, "before", rows)
    unchanged = snapshot(events) == earlier
    report(command="before", threads=len(rows), refused=len(rows) - counts["accepted"], causes=dict(counts.most_common()),
           diagnostics=dict(collections.Counter(row["diagnostic"] for row in rows if row["diagnostic"]).most_common()),
           clone_events="unchanged" if unchanged else "changed")
    if not unchanged:
        print("The clone's event store changed during the replay. This tool writes to a temporary store, so check "
              "which other command of the clone ran at the same time.", file=sys.stderr)
    return 0


# -- after ------------------------------------------------------------------

def check(item):
    """Run the command a person runs; return its exit code and its JSON object."""
    done = subprocess.run([sys.executable, "-m", "cs", "draft-reply", "--check", f"--thread-id={item['thread_id']}",
                           f"--source-id={item['source_id']}"], capture_output=True, text=True, timeout=CHECK_SECONDS)
    try:
        value = json.loads(done.stdout)
    except ValueError:
        value = None
    return done.returncode, value if isinstance(value, dict) else {}


def failure(code, value, causes, exists):
    """Why this outcome is not an accepted one, or None."""
    cause = value.get("cause")
    if code == 0:
        return None if value.get("state") == "checked" and not cause else "invalid_result"
    # A check creates nothing: exit 5 means that an earlier operation on the mail must end first.
    if code != (5 if cause == "effect_unconfirmed" else 3) or not cause:
        return "invalid_result"
    if cause in NOT_MEASURED:
        return "not_measured"
    if cause not in causes:
        return "cause_outside_the_list"
    if cause == "draft_exists" and not exists((value.get("existing_draft") or {}).get("id")):
        return "named_draft_missing"
    return None


def after(directory):
    from cs import config, rpc
    try:
        from cs.reply_refusals import CAUSES
    except ImportError:
        raise Stop("this environment has no draft-reply --check: run after with cs-kernel v0.77.0 or later") from None
    listed, settings = threads(directory), config.load()

    def exists(handle):
        return bool(handle) and rpc.call_sync(settings, "drafts.get", {"draft_id": handle}).get("ok") is True

    rows, counts, failures, refused = [], collections.Counter(), collections.Counter(), []
    for item in listed:
        code, value = check(item)
        problem = failure(code, value, CAUSES, exists)
        cause = value.get("cause") if value.get("cause") in CAUSES else "unlisted" if value.get("cause") else None
        rows.append({"thread_id": item["thread_id"], "source_id": item["source_id"], "exit": code,
                     "cause": value.get("cause"), "detail": value.get("detail"), "failure": problem})
        counts["accepted" if code == 0 and problem is None else cause or f"exit {code}"] += 1
        refused += [] if code == 0 and problem is None else [item]
        failures.update([problem] if problem else [])
    write_run(directory, "after", rows)
    report(command="after", threads=len(rows), refused=len(rows) - counts["accepted"], causes=dict(counts.most_common()),
           failures=dict(failures.most_common()), mailboxes=in_each_mailbox(listed),
           refused_in_mailboxes=in_each_mailbox(refused))
    if failures:
        print(f"{sum(failures.values())} of {len(rows)} threads failed; they are marked in {directory}.", file=sys.stderr)
    return 1 if failures else 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("select", "before", "after"):
        command = commands.add_parser(name)
        command.add_argument("--dir", required=True, help="private folder of this clone's lists and results")
        if name == "select":
            command.add_argument("--count", type=int, choices=range(1, LARGEST + 1), metavar="N", default=50,
                                 help=f"threads to keep of each mailbox, at most {LARGEST} (default 50)")
    args = parser.parse_args(argv)
    try:
        directory = private_directory(args.dir)
        if args.command == "select":
            return select(directory, args.count)
        return before(directory) if args.command == "before" else after(directory)
    except Stop as stop:
        print(f"Nothing was measured: {stop}.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
