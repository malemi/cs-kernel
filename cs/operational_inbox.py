"""Owner-private problem projection and retained technical-notice evidence."""

from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
import time

from .monitor_store import RETENTION, MonitorStore, snapshot
from .observability_store import _check

STALE_SECONDS = 3600


def _atomic(path: Path, value: dict) -> None:
    _check(path.parent, directory=True)
    if path.exists() or path.is_symlink():
        _check(path)
    raw = json.dumps(value, sort_keys=True, allow_nan=False).encode() + b"\n"
    if len(raw) > 262144:
        raise ValueError("Problem file size limit")
    fd, name = tempfile.mkstemp(prefix=".problem-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(name, path)
        directory = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def publish(store: MonitorStore, *, clone_label: str = "", now: float | None = None) -> dict:
    """Project bounded safe incidents; manually written investigations stay separate."""
    label = clone_label or "selected-runtime"
    if not re.fullmatch(r"[A-Za-z0-9_.-]{1,80}", label):
        raise ValueError("Invalid diagnostic clone label")
    investigations = store.root / "investigations"
    investigations.mkdir(mode=0o700, exist_ok=True)
    _check(investigations, directory=True)
    rows = store.incidents(active_only=True)
    problems = []
    total = store.counts()["active"]
    result = {
        "schema_version": 1, "owner_uid": store.owner_uid, "clone": label,
        "generated_at": time.time() if now is None else now,
        "problem_count": total, "problems": problems,
        "remaining_count": total,
        "retrieval": "cs monitor events --config <private-config> --offset 0; follow next_incident_offset",
        "incident_index_offset": 0,
        "investigations_path": str(investigations),
    }
    base_size = len(json.dumps(result, sort_keys=True, allow_nan=False).encode()) + 1
    if base_size > 262144:
        raise ValueError("Problem file size limit")
    total_digits = len(str(total))
    for row in rows:
        detail = row["detail"]
        findings = investigations / (row["id"] + ".md")
        retained = findings.exists() or findings.is_symlink()
        if retained:
            _check(findings)
        item = {
            "id": row["id"], "clone": label, "component": row["component"],
            "first_observed": row["first"], "last_observed": row["last"],
            "severity": detail.get("level", "ERROR"), "symptom": row["cause"],
            "stage": detail.get("stage", "monitor"), "reason": detail.get("reason", "unknown"),
            "revision": row["revision"], "evidence": detail,
            "investigation_status": "findings-retained" if retained else "open",
            "investigation_path": str(findings),
            "next_step": "Read matching cs logs trace and retained evidence; preserve uncertain effects",
        }
        if row["component"] == "operator-notices":
            retained_notice = store.root / "notice-evidence" / (row["id"] + ".json")
            item["restricted_evidence_path"] = str(retained_notice)
            item["restricted_evidence_available"] = retained_notice.is_file() and not retained_notice.is_symlink()
        candidate_size = len(json.dumps(problems + [item], allow_nan=False).encode())
        remaining = total - len(problems) - 1
        wire_size = base_size + candidate_size - 2 + len(str(remaining)) - total_digits
        if candidate_size > 220000 or wire_size > 262144:
            continue
        else:
            problems.append(item)
    result["remaining_count"] = total - len(problems)
    _atomic(store.root / "problems.json", result)
    return {"path": str(store.root / "problems.json"), "problem_count": total}


def freshness(observed: dict) -> dict:
    """How old the inbox is, from a `snapshot`: the last collection that wrote it.

    A technical notice rewrites the file on its own, so the date in the file does
    not prove that the collection still runs.
    """
    written = (observed.get("scan") or {}).get("inbox_written_at")
    if written is None:
        return {"collected_at": None, "age_seconds": None, "stale": True}
    age = max(0, time.time() - written)
    return {"collected_at": written, "age_seconds": round(age), "stale": age > STALE_SECONDS}


def spoken(value: dict) -> str | None:
    """One line for a person when the collection stopped, else None."""
    from .invocation import program

    if not value["stale"]:
        return None
    where = f"are in `{program()} logs recent` and not in cs-diagnose."
    if value["collected_at"] is None:
        return f"No complete collection of the problem inbox is recorded. Problems {where}"
    date = datetime.fromtimestamp(value["collected_at"], timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    hours = int(value["age_seconds"] // 3600)
    age = f"{hours // 24} days" if hours >= 48 else f"{hours} hour{'' if hours == 1 else 's'}"
    return (f"The problem inbox is out of date: the last complete collection was {date}, {age} ago. "
            f"Newer problems {where}")


def _unknown(exc: Exception) -> str:
    return f"The age of the problem inbox is unknown: {type(exc).__name__}"


def age_line(config) -> str | None:
    """The line for this collector, also when its store cannot be read."""
    if config.mode != "filesystem":
        return None
    try:
        return spoken(freshness(snapshot(config.state_dir, config.owner_uid, limit=1)))
    except Exception as exc:
        return _unknown(exc)


def overdue(settings) -> str | None:
    """The same line for the selected clone; None when it has no collector."""
    try:
        config = deployment(settings)
    except Exception as exc:
        return _unknown(exc)
    return age_line(config) if config is not None else None


def deployment(settings):
    """The collector configuration of the selected clone, or None when it has none."""
    from .monitor_config import load

    binding = getattr(settings, "observability", None)
    configured = getattr(binding, "monitor_config_path", "")
    installed = Path(settings.state_dir) / "observability" / "deployment" / "monitor.json"
    legacy = Path(settings.state_dir) / "observability" / "monitor-config.json"
    target = Path(configured) if configured else installed if installed.exists() or installed.is_symlink() else legacy
    if any(parent.is_symlink() for parent in (target, *target.parents)):
        raise PermissionError("Unsafe technical evidence configuration")
    if target.exists():
        config = load(target)
        if config.owner_uid != str(settings.engine_owner_uid or "").strip():
            raise ValueError("Technical evidence owner mismatch")
        return config
    if configured:
        raise ValueError("Configured technical evidence unavailable")
    return None


def location(settings) -> tuple[Path, str, str]:
    """Resolve the selected deployment without borrowing another owner's inbox."""
    from .observability import owner_root

    owner = str(settings.engine_owner_uid or "").strip()
    if not owner:
        raise ValueError("Selected owner required for technical evidence")
    label = (str(getattr(settings, "slug", "")) + "-cs").lstrip("-") or "selected-runtime"
    config = deployment(settings)
    if config is not None:
        return Path(config.state_dir), owner, config.clone_label or label
    return owner_root(settings.state_dir, owner) / "monitor", owner, label


# A notice of the scheduled run says how its last run ended, so a newer one replaces
# it, and a run that its main service completed leaves none open. The conditions on
# `causal` and `level` find the notices of releases that did not record the method. No
# scan looks at notices, so any other one closes here when its retention is over.
REPLACED = (
    "UPDATE incidents SET active=0,last=:now WHERE component='operator-notices' AND active=1 AND id<>:id "
    "AND (json_extract(detail,'$.method')='operator.tick' OR json_extract(detail,'$.causal') IS NOT NULL "
    "OR json_extract(detail,'$.level')='WARNING' OR last<:expired)"
)


def record_notice(settings, notice: dict) -> str:
    """Retain a queued technical notice before its original queue may be removed."""
    root, owner, label = location(settings)
    raw = json.dumps(notice, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    if len(raw) > 65536:
        raise ValueError("Technical evidence limit")
    identity = hashlib.sha256(raw).hexdigest()
    if any(parent.is_symlink() for parent in (root, *root.parents)):
        raise PermissionError("Unsafe technical evidence root")
    missing = []
    current = root
    while not current.exists():
        missing.append(current)
        current = current.parent
    for directory in reversed(missing):
        directory.mkdir(mode=0o700, exist_ok=True)
    store = MonitorStore(root, owner)
    evidence = root / "notice-evidence"
    evidence.mkdir(mode=0o700, exist_ok=True)
    _check(evidence, directory=True)
    entries = list(evidence.iterdir())
    if len(entries) > 4096:
        raise ValueError("Technical evidence capacity exhausted")
    size = 0
    retained_count = 0
    for entry in entries:
        _check(entry)
        if not re.fullmatch(r"[a-f0-9]{64}\.json", entry.name):
            raise ValueError("Unexpected technical evidence file")
        if entry.stat().st_mtime < time.time() - 30 * 86400:
            entry.unlink()
            continue
        retained_count += 1
        size += entry.stat().st_size
    target = evidence / (identity + ".json")
    if (retained_count >= 4096 or size + len(raw) > 64 * 1024**2) and not target.exists():
        raise ValueError("Technical evidence capacity exhausted")
    _atomic(target, notice)
    from .observability import REASONS
    reason = notice.get("reason")
    reason = reason if isinstance(reason, str) and reason in REASONS else "unknown"
    status = notice.get("status")
    level = "INFO" if status == "primary" else "WARNING" if status in ("fallback", "waiting") else "ERROR"
    active = int(status != "primary")
    detail = {"stage": "alert", "reason": reason, "level": level}
    scheduled_run = status in ("stopped", "fallback", "primary")
    if scheduled_run:
        detail["method"] = "operator.tick"
    causal = notice.get('causal')
    if causal is not None:
        from .observability_causal import validate
        detail['causal'] = validate(causal)
    now = time.time()
    with store.connect() as db:
        if scheduled_run:
            db.execute(REPLACED, {"now": now, "id": identity, "expired": now - RETENTION})
        db.execute(
            "INSERT INTO incidents(id,component,cause,first,last,active,revision,detail) "
            "VALUES (?, 'operator-notices', 'operation-failure', ?, ?, ?, 1, ?) "
            "ON CONFLICT(id) DO UPDATE SET last=excluded.last,active=excluded.active",
            (identity, now, now, active, json.dumps(detail)),
        )
    publish(store, clone_label=label, now=now)
    return identity
