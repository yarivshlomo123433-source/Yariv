"""Shared helpers: paths, config, atomic JSON files, process checks, events."""
from __future__ import annotations

import json
import os
import sys
import tempfile
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATUS_DIR = ROOT / "status"
STATE_DIR = ROOT / "state"
LOGS_DIR = ROOT / "logs"
APPROVALS_DIR = ROOT / "approvals"
OUTPUT_DIR = ROOT / "output"
EVENTS_FILE = STATUS_DIR / "events.jsonl"
JOURNAL_FILE = ROOT / "journal.md"
REGISTRY_FILE = ROOT / "registry.json"
CONFIG_FILE = ROOT / "config.json"
CONFIG_EXAMPLE = ROOT / "config.example.json"

for d in (STATUS_DIR, STATE_DIR, LOGS_DIR, OUTPUT_DIR,
          APPROVALS_DIR / "pending", APPROVALS_DIR / "approved", APPROVALS_DIR / "rejected"):
    d.mkdir(parents=True, exist_ok=True)

# Hebrew output on a Windows console must not crash a script.
for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass


def now() -> datetime:
    return datetime.now().replace(microsecond=0)


def iso(dt: datetime | None = None) -> str:
    return (dt or now()).isoformat()


def parse_iso(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value)
    except ValueError:
        return None


def minutes_since(value: str | None) -> float | None:
    dt = parse_iso(value)
    if dt is None:
        return None
    return (now() - dt) / timedelta(minutes=1)


def read_json(path: Path, default=None):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def write_json(path: Path, data) -> None:
    """Write atomically so a reader never sees half a file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".tmp-", suffix=".json")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def load_config() -> dict:
    cfg = read_json(CONFIG_EXAMPLE, {}) or {}
    user = read_json(CONFIG_FILE, {}) or {}
    _deep_merge(cfg, user)
    return cfg


def _deep_merge(base: dict, extra: dict) -> None:
    for k, v in extra.items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            _deep_merge(base[k], v)
        else:
            base[k] = v


def load_registry() -> list[dict]:
    data = read_json(REGISTRY_FILE, {}) or {}
    return data.get("agents", [])


def agent_by_id(agent_id: str) -> dict | None:
    return next((a for a in load_registry() if a["id"] == agent_id), None)


def append_event(agent: str, state: str, step: str, **extra) -> None:
    event = {"time": iso(), "agent": agent, "state": state, "step": step, **extra}
    with open(EVENTS_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(event, ensure_ascii=False) + "\n")


def read_events(since_minutes: float | None = None) -> list[dict]:
    events = []
    try:
        with open(EVENTS_FILE, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    ev = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if since_minutes is not None:
                    age = minutes_since(ev.get("time"))
                    if age is None or age > since_minutes:
                        continue
                events.append(ev)
    except FileNotFoundError:
        pass
    return events


def pid_alive(pid: int | None) -> bool:
    if not pid:
        return False
    if os.name == "nt":
        # os.kill(pid, 0) on Windows sends CTRL_C_EVENT, so ask the kernel instead.
        import ctypes
        PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
        STILL_ACTIVE = 259
        kernel32 = ctypes.windll.kernel32
        handle = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, int(pid))
        if not handle:
            return False
        try:
            code = ctypes.c_ulong()
            if not kernel32.GetExitCodeProcess(handle, ctypes.byref(code)):
                return False
            return code.value == STILL_ACTIVE
        finally:
            kernel32.CloseHandle(handle)
    try:
        os.kill(int(pid), 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def in_quiet_hours(cfg: dict) -> bool:
    q = cfg.get("quiet_hours") or {}
    start, end = q.get("start"), q.get("end")
    if not start or not end:
        return False
    t = now().strftime("%H:%M")
    if start <= end:
        return start <= t < end
    return t >= start or t < end
