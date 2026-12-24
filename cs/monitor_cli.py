"""Collect or inspect operational problems; acknowledgement is interactive."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="cs monitor", description=__doc__)
    parser.add_argument("action", choices=("once", "run", "status", "events", "ack", "watchdog"))
    parser.add_argument("--config", required=True)
    parser.add_argument("--incident")
    parser.add_argument("--offset", type=int, default=0)
    parser.add_argument("--seconds", type=int, default=86400)
    args = parser.parse_args(argv)
    if args.action not in {"status", "events"} and any(
        os.environ.get(name) for name in ("CS_OPERATOR_HEADLESS", "CS_HEADLESS_SEND")
    ):
        print(
            "Monitoring changes and acknowledgements require an interactive operator",
            file=sys.stderr,
        )
        return 2
    from .monitor_config import load

    config = None
    try:
        config = load(args.config, watchdog=args.action == "watchdog")
        if args.action == "watchdog":
            from .monitor_watchdog import WatchdogServer

            server = WatchdogServer(config)
            print(json.dumps({"port": server.server_port}), flush=True)
            try:
                server.serve_forever(poll_interval=0.5)
            except KeyboardInterrupt:
                pass
            finally:
                server.server_close()
            return 0
        if args.action in {"status", "events"}:
            from .monitor_store import snapshot
            from .operational_inbox import freshness, spoken

            result = snapshot(config.state_dir, config.owner_uid, incident_id=args.incident,
                              incident_offset=args.offset)
            result["problems_path"] = str(Path(config.state_dir) / "problems.json")
            result["investigations_path"] = str(Path(config.state_dir) / "investigations")
            result["mode"] = config.mode
            if config.mode == "filesystem":
                result["inbox"] = freshness(result)
                if line := spoken(result["inbox"]):
                    print(line, file=sys.stderr)
            if args.action == "status":
                result.pop("events", None)
        elif args.action == "ack":
            import time
            from .monitor_store import MonitorStore
            import re

            if not args.incident or not re.fullmatch(r"[a-f0-9]{64}", args.incident):
                raise ValueError("Exact incident ID required")
            result = {
                "acknowledged": MonitorStore(config.state_dir, config.owner_uid).ack(
                    args.incident, time.time(), args.seconds
                )
            }
        elif args.action == "once":
            from .monitor import scan

            result = scan(config)
        else:
            from .monitor import run

            run(config)
            return 0
        print(json.dumps(result, separators=(",", ":"), allow_nan=False))
        return 0 if result.get("status") not in {"degraded", "unavailable", "absent"} else 1
    except Exception as exc:
        from .observability_producers import error_metadata

        # The class and the place, never the message: it can hold private data.
        place = error_metadata(exc)
        where = f" at {place['error_file']}:{place['error_line']}" if "error_file" in place else ""
        print(
            f"Problem collection unavailable: {type(exc).__name__}{where}; "
            "inspect the selected configuration and storage",
            file=sys.stderr,
        )
        if config is not None and args.action == "once":
            from .operational_inbox import age_line

            if line := age_line(config):
                print(line, file=sys.stderr)
        return 2


def add_subparsers(sub) -> None:
    parser = sub.add_parser("monitor", help="collect or inspect recorded operational problems")
    parser.add_argument("arguments", nargs=argparse.REMAINDER)
    parser.set_defaults(func=lambda args: main(args.arguments))


if __name__ == "__main__":
    raise SystemExit(main())
