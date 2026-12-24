"""The ten-minute collection keeps working, and says so when it does not.

A repeated fault once filled the collector's saved state. From then on every scan
ended before the inbox was written, for weeks, and nothing named the reason.
"""
import contextlib
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import io
import json
import os
from pathlib import Path
import sqlite3
import tempfile
import threading
import time
from types import SimpleNamespace
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit
import uuid

from cs import monitor_cli, review
from cs.monitor import scan
from cs.monitor_config import Component, Endpoint, MonitorConfig
from cs.monitor_evaluate import initial_state, observe
from cs.monitor_process import bounded
from cs.monitor_store import MonitorStore
from cs.observability import EventStore
from cs.observability_causal import decision
from cs.observability_store import _cursor, _parse_cursor

LIMIT = 262144
FACTS = dict(effective_entry_ms=32183, elapsed_ms=20434, remaining_ms=11749, expected_roots=114, scheduler_dispatched=3,
             returned_values=2, read_timeouts=1, scheduler_deferred=111, serial_read_ms=7952, global_concurrency=4,
             account_concurrency=1, shared_deadline_selected=True, batch_deadline_selected=False,
             request_timeout_selected=False, bound_ms=1514)


def size(value):
    return len(json.dumps(value, separators=(",", ":")).encode())


class Fixture(unittest.TestCase):
    def setUp(self):
        # Every retained event is one durable write; memory keeps thousands of them quick.
        directory = tempfile.TemporaryDirectory(dir="/dev/shm" if os.access("/dev/shm", os.W_OK) else None)
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.source = EventStore(self.root / "source", "owner")
        self.config = MonitorConfig(
            mode="filesystem", clone_label="example-cs", scan_seconds=600, monitor_id="a" * 32, owner_uid="owner",
            state_dir=str(self.root / "monitor"), expected_start_utc=int(time.time()),
            components=[Component(id="operator", kind="kernel", local_root=str(self.source.root))])
        self.now = time.time()
        self.fault = self.source.emit(
            "authority", "failed", reason="timeout", level="ERROR", root_id="root", command="assignment",
            method="tasks.assignment.budget", causal=decision(
                "assignment_time_budget", "shared_deadline_exhausted", layer="source", command="assignment",
                method="tasks.assignment.budget", outcome="failed", **FACTS))
        self.refused = self.source.emit(
            "generation", "failed", reason="incomplete-input", level="ERROR", effect_certainty="none", root_id="refused",
            command="draft-reply", method="draft.prepare", causal=decision(
                "person_reply", "draft_exists", layer="source", method="draft.prepare", phase="review",
                command="draft-reply", outcome="failed", detail="unnamed"))

    def another(self, event, root, age):
        """The same event for another conversation, `age` seconds ago."""
        stamp = time.strftime("%Y-%m-%dT%H:%M:%S.000000+00:00", time.gmtime(self.now - age))
        return {**event, "event_id": uuid.uuid4().hex, "trace_id": uuid.uuid4().hex, "span_id": uuid.uuid4().hex,
                "root_id": hashlib.sha256(root.encode()).hexdigest(), "timestamp": stamp}

    def collect(self, events, **options):
        """One real scan of these events, in pages as the event store returns them."""
        def reader(component, owner, cursor):
            start = int(cursor or 0)
            return {"events": events[start:start + 200], "next_cursor": str(min(start + 200, len(events))),
                    "coverage": {"available": True, "status": "observed", "gaps": [],
                                 "continuation_required": start + 200 < len(events)}}
        MonitorStore(self.config.state_dir, "owner").set("cursor:operator", None)
        return scan(self.config, now=self.now, reader=reader, **options)

    def inbox(self):
        return json.loads((Path(self.config.state_dir) / "problems.json").read_text())

    def store(self):
        return MonitorStore(self.config.state_dir, "owner")

    def active(self):
        with self.store().connect() as db:
            return {row[0] for row in db.execute("SELECT id FROM incidents WHERE active=1")}

    def problem(self, event):
        return next((p for p in self.inbox()["problems"] if p["evidence"].get("event_id") == event["event_id"]), None)

    def legacy(self):
        """The state both clones have on disk: full to the limit, and written by v0.77.0."""
        state, age = initial_state(), 40 * 86400
        while True:
            fault = self.another(self.fault, f"old {age}", age)
            candidate = json.loads(json.dumps(state))
            observe(candidate, fault, self.now)
            if size(candidate) > LIMIT:
                break
            state, age = candidate, age - 60
        self.assertGreater(size(state), LIMIT - 4096)
        self.store().set("state:operator", state)
        return state


class Capacity(Fixture):
    def test_512_failures_of_real_size_fit_and_reach_the_inbox(self):
        faults = [self.another(self.fault, f"fault {n}", 6000 - n) for n in range(512)]
        self.assertGreater(size(faults), 2 * LIMIT)
        self.collect(faults)
        self.assertLessEqual(size(self.store().get("state:operator")), LIMIT)
        self.assertIsNotNone(self.problem(faults[-1]), "the newest problem is missing")
        self.assertIn("observer-capacity", self.store().get("state:operator")["gaps"])
        # A problem the state had no room for was not solved: it stays open.
        self.assertGreaterEqual(len(self.active()), self.inbox()["problem_count"])
        before = self.active()
        self.collect([])
        self.assertEqual(self.active(), before)

    def test_many_open_stages_and_expectations_fit_too(self):
        start = self.source.emit("rpc", "start", method="system.read", deadline_seconds=30)
        owed = self.source.emit("selection", "deferred", reason="none", root_id="owed", request_revision="revision")
        events = [self.another(event, f"{event['stage']} {n}", 90000 - n) for n in range(512) for event in (start, owed)]
        self.collect([*events, self.another(self.refused, "refused", 5)])
        self.assertLessEqual(size(self.store().get("state:operator")), LIMIT)
        self.assertTrue([p for p in self.inbox()["problems"] if p["stage"] == "generation"])

    def test_the_full_state_of_the_earlier_release_recovers_by_itself(self):
        state = self.legacy()
        # The earlier release retained this refusal and then failed to save it.
        lost, new = self.another(self.refused, "lost", 86400), self.another(self.refused, "new", 60)
        self.store().remember("operator", lost, self.now - 86400)
        # Problems it had recorded, and that its state no longer holds.
        with self.store().connect() as db:
            db.executemany(
                "INSERT INTO incidents(id,component,cause,first,last,active,revision,detail) VALUES (?,?,?,?,?,1,1,?)",
                [(hashlib.sha256(str(n).encode()).hexdigest(), "operator", "operation-failure", self.now - 50 * 86400 + n,
                  self.now - 20 * 86400, json.dumps({"stage": "cleanup", "reason": "logging"})) for n in range(300)])
        recorded = self.active()
        self.collect([new])
        self.assertLessEqual(size(self.store().get("state:operator")), LIMIT)
        self.assertIsNotNone(self.problem(new), "a new refusal does not reach the inbox")
        self.assertIsNotNone(self.problem(lost), "a refusal lost by the earlier release does not reach the inbox")
        self.assertLessEqual(recorded, self.active(), "an open problem was closed without evidence")
        # Evidence still closes a problem that the state holds.
        solved = max(state["failures"].values(), key=lambda failure: failure["last"])
        recovery = {**self.another(self.refused, "x", 30), "root_id": solved["root_id"], "status": "completed",
                    "reason": "none", "level": "INFO", "stage": solved["stage"], "method": solved["method"]}
        recovery.pop("causal")
        self.assertIsNotNone(self.problem(solved))
        with patch("cs.monitor_evaluate.matching_evidence", side_effect=lambda old, event, verified: (
                old["root_id"] == event["root_id"])):
            self.collect([recovery])
        self.assertIsNone(self.problem(solved))

    def test_a_repeated_fault_never_hides_a_rare_one(self):
        rare = self.another(self.refused, "rare", 30 * 3600)
        flood = [self.another(self.fault, f"flood {n}", 20 * 3600 - n) for n in range(600)]
        self.collect([rare, *flood])
        self.collect([self.another(self.fault, f"later {n}", 3600 - n) for n in range(600)])
        self.assertIsNotNone(self.problem(rare))

    def test_problems_nobody_observes_expire(self):
        self.collect([self.another(self.refused, "refused", 5)])
        with self.store().connect() as db:
            db.execute("INSERT INTO incidents(id,component,cause,first,last,active,revision,detail) "
                       "VALUES (?,'operator','operation-failure',?,?,1,1,'{\"stage\":\"cli\",\"reason\":\"unknown\"}')",
                       ("f" * 64, self.now - 60 * 86400, self.now - 31 * 86400))
        self.collect([])
        self.assertNotIn("f" * 64, self.active())
        self.assertEqual(self.inbox()["problem_count"], 1)

    def test_a_full_page_of_engine_events_does_not_stop_the_collection(self):
        """The engine writes no level; the one added on this side fits beside a full page."""
        engine = EventStore(self.root / "engine", "owner", component="engine")
        facts = dict(list(FACTS.items())[:6])
        held, failed = (engine.emit(
            "authority", status, reason="policy-hold", root_id="root", command="assignment",
            method="tasks.assignment.budget", causal=decision(
                "assignment_time_budget", "shared_deadline_exhausted", layer="source", command="assignment",
                method="tasks.assignment.budget", outcome="failed", **facts)) for status in ("held", "failed"))
        for event in (held, failed):
            del event["level"]
        events = [*(self.another(held, f"held {n}", 9000 - n) for n in range(200)), self.another(failed, "failed", 5)]
        pages = []

        class Engine(BaseHTTPRequestHandler):
            def do_GET(handler):
                cursor = parse_qs(urlsplit(handler.path).query).get("cursor")
                start = _parse_cursor(cursor[0])[1] if cursor else 0
                coverage = {"available": True, "status": "observed", "gaps": [], "continuation_required": False}
                page = {"schema_version": 1, "owner_uid": "owner", "component": "engine", "events": [],
                        "next_cursor": None, "coverage": coverage}
                for event in events[start:]:
                    # The rule by which the engine closes a page.
                    if len(json.dumps(page).encode()) + len(json.dumps(event).encode()) + 2048 > LIMIT:
                        page["next_cursor"] = _cursor(f"events-{0:020}.jsonl", start + len(page["events"]))
                        coverage["continuation_required"] = True
                        break
                    page["events"].append(event)
                pages.append(page)
                raw = json.dumps(page, separators=(",", ":")).encode()
                handler.send_response(200)
                handler.send_header("Content-Length", str(len(raw)))
                handler.end_headers()
                handler.wfile.write(raw)

            def log_message(handler, *values):
                pass

        server = ThreadingHTTPServer(("127.0.0.1", 0), Engine)
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        reader = Endpoint.model_construct(url=f"http://127.0.0.1:{server.server_port}", token_env="ENGINE_READER_TOKEN")
        config = self.config.model_copy(update={
            "components": [Component.model_construct(id="engine", kind="engine", reader=reader)]})
        with patch.dict(os.environ, {"ENGINE_READER_TOKEN": "x" * 32}):
            scan(config, now=self.now, reader=lambda *page: bounded("read", page, seconds=60))
        full = [{**event, "level": "WARNING"} for event in pages[0]["events"]]
        self.assertGreater(len(json.dumps({**pages[0], "events": full}).encode()), LIMIT)
        self.assertIsNotNone(self.problem(events[-1]), "the failure after the full page does not reach the inbox")

    def test_a_full_store_makes_room_and_the_collection_goes_on(self):
        """The file of the store never shrinks by itself: refusing at its limit stopped every later scan."""
        limit = 4 * 1024**2
        identity = lambda name: hashlib.sha256(name.encode()).hexdigest()

        def fill(table, columns, rows):
            with self.store().connect() as db:
                db.executemany(f"INSERT INTO {table}({columns}) VALUES ({','.join('?' * (columns.count(',') + 1))})", rows)
            self.assertGreater(self.store().path.stat().st_size, limit)

        def problems(name, active, age):
            detail = json.dumps({"stage": "cleanup", "reason": "logging"})
            return ((identity(f"{name} {n}"), "operator", "operation-failure", self.now - age, self.now - age + n / 1000,
                     active, 1, detail) for n in range(8000))

        old, new = (self.another(self.refused, name, age) for name, age in (("old", 86400), ("new", 5)))
        columns = "id,component,cause,first,last,active,revision,detail"
        with patch("cs.monitor_store.MAX_BYTES", limit):
            self.collect([old])
            # A month of a busy engine: identities alone fill the file.
            fill("seen", "id,stamp", ((uuid.uuid4().hex, self.now - 86400) for _ in range(60000)))
            self.collect([])
            self.assertLessEqual(self.store().path.stat().st_size, limit)
            self.assertIsNotNone(self.problem(old), "an open problem left before the identities")
            # Then problems do: the closed ones leave before the open ones, and the oldest first.
            fill("incidents", columns, (row for group in (("open", 1, 9 * 86400), ("closed", 0, 86400), ("late", 1, 3600))
                                        for row in problems(*group)))
            self.collect([new])
            self.assertLessEqual(self.store().path.stat().st_size, limit)
        self.assertIsNotNone(self.problem(new), "a new problem does not reach the inbox")
        with self.store().connect() as db:
            closed = db.execute("SELECT count(*) FROM incidents WHERE active=0").fetchone()[0]
        kept = self.active()
        self.assertEqual(closed, 0)
        self.assertLess(len(kept & {identity(f"open {n}") for n in range(8000)}), 8000)
        self.assertLessEqual({identity(f"late {n}") for n in range(8000)}, kept)
        # An event that is still retained is recognised without its identity.
        with self.store().connect() as db:
            db.execute("DELETE FROM seen")
        self.assertFalse(self.store().remember("operator", new, self.now))

    def test_an_interrupted_scan_loses_no_problem(self):
        new = self.another(self.refused, "new", 5)
        with patch("cs.monitor.observe", side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            self.collect([new])
        self.collect([new])
        self.assertIsNotNone(self.problem(new))


class Reports(Fixture):
    """A collection that stopped is named where a person looks."""

    def run_cli(self, *arguments):
        path = self.root / "monitor.json"
        path.write_text(self.config.model_dump_json())
        path.chmod(0o600)
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err), \
             patch.dict(os.environ, {"CS_OPERATOR_HEADLESS": "", "CS_HEADLESS_SEND": ""}):
            code = monitor_cli.main([*arguments, "--config", str(path)])
        return SimpleNamespace(code=code, value=json.loads(out.getvalue()) if out.getvalue() else None, spoken=err.getvalue())

    def test_the_log_names_the_exception_and_the_age_of_the_inbox(self):
        self.now -= 7200
        self.collect([])
        with patch("cs.monitor_store.MonitorStore.prune", side_effect=ValueError("PRIVATE_CANARY")):
            failed = self.run_cli("once")
        self.assertEqual(failed.code, 2)
        self.assertRegex(failed.spoken, r"ValueError at cs/monitor\.py:\d+")
        self.assertRegex(failed.spoken, r"last complete collection was 20\d\d-\d\d-\d\d \d\d:\d\d UTC, 2 hours ago")
        self.assertNotIn("PRIVATE_CANARY", failed.spoken)

    def test_status_and_review_report_an_inbox_older_than_one_hour(self):
        settings = SimpleNamespace(state_dir=self.root, engine_owner_uid="owner", slug="example",
                                   observability=SimpleNamespace(monitor_config_path=str(self.root / "monitor.json")))
        for age, stale in ((60, False), (3500, False), (3700, True)):
            with self.subTest(age=age):
                self.now = time.time() - age
                self.collect([])
                status = self.run_cli("status")
                self.assertEqual((status.code, status.value["inbox"]["stale"]), (0, stale))
                self.assertEqual("last complete collection" in status.spoken, stale)
                from cs.operational_inbox import overdue
                line = overdue(settings)
                self.assertEqual(line is not None, stale)
                shown = review.render({"problem_collection": line, "last_tick": ["tick end"]})
                self.assertEqual("last complete collection" in shown, stale)

    def test_the_age_counts_from_the_last_scan_that_wrote_the_inbox(self):
        written = self.now - 3 * 86400
        self.now, present = written, self.now
        self.collect([])
        self.now = present
        with patch("cs.operational_inbox._atomic", side_effect=OSError("disk full")):
            self.collect([])
        status = self.run_cli("status")
        self.assertEqual((status.value["inbox"]["collected_at"], status.value["inbox"]["stale"]), (written, True))
        self.assertIn(", 3 days ago", status.spoken)
        # A release before v0.77.1 recorded the time of the scan and whether it wrote the inbox.
        record = {key: value for key, value in self.store().get("last_scan").items() if key != "inbox_written_at"}
        for delivered, expected in ((True, present), (False, None)):
            with self.subTest(delivered=delivered):
                self.store().set("last_scan", {**record, "alert_delivery_ok": delivered})
                self.assertEqual(self.run_cli("status").value["inbox"]["collected_at"], expected)
        self.assertIn("No complete collection of the problem inbox is recorded.", self.run_cli("status").spoken)

    def test_review_names_a_collector_it_cannot_read_and_only_that(self):
        from cs.operational_inbox import age_line, overdue
        settings = SimpleNamespace(state_dir=self.root, engine_owner_uid="owner", slug="example",
                                   observability=SimpleNamespace(monitor_config_path=""))
        self.assertIsNone(overdue(settings), "a clone without a collector")
        self.assertIsNone(age_line(self.config.model_copy(update={"mode": "transport"})), "this mode writes no inbox")
        self.collect([])
        self.run_cli("status")
        settings.observability.monitor_config_path = str(self.root / "monitor.json")
        self.assertIsNone(overdue(settings))
        (Path(self.config.state_dir) / "monitor.sqlite3").write_bytes(b"not a database, PRIVATE_CANARY")
        self.assertEqual(overdue(settings), "The age of the problem inbox is unknown: DatabaseError")
        settings.engine_owner_uid = "another"
        self.assertEqual(overdue(settings), "The age of the problem inbox is unknown: ValueError")

    def test_a_running_collection_is_not_reported_as_an_unreadable_inbox(self):
        from cs.operational_inbox import overdue
        settings = SimpleNamespace(state_dir=self.root, engine_owner_uid="owner", slug="example",
                                   observability=SimpleNamespace(monitor_config_path=str(self.root / "monitor.json")))
        self.collect([])
        self.run_cli("status")
        for read in (lambda: self.assertIsNone(overdue(settings)), lambda: self.assertEqual(self.run_cli("status").code, 0)):
            collection = sqlite3.connect(Path(self.config.state_dir) / "monitor.sqlite3", check_same_thread=False)
            collection.execute("BEGIN EXCLUSIVE")
            finished = threading.Timer(0.4, collection.close)
            finished.start()
            read()
            finished.join()

    def test_a_technical_notice_does_not_make_a_stopped_collection_look_alive(self):
        from cs.operational_inbox import publish
        self.now -= 86400
        self.collect([])
        publish(self.store(), clone_label="example-cs")
        self.assertTrue(self.run_cli("status").value["inbox"]["stale"])


if __name__ == "__main__":
    unittest.main()
