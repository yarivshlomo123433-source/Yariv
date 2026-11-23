"""Named locks (e.g. "gemini") so only one agent uses a shared resource at a time.

A lock records the PID that holds it. A lock whose PID died, or that is older
than its max age, is treated as free, so a crashed agent never blocks forever.
"""
from __future__ import annotations

import json
import os

from common import STATE_DIR, iso, minutes_since, pid_alive, read_json

LOCK_DIR = STATE_DIR / "locks"
LOCK_DIR.mkdir(parents=True, exist_ok=True)


def _path(name: str):
    return LOCK_DIR / f"{name}.lock.json"


def holder(name: str, max_age_min: float = 120) -> dict | None:
    data = read_json(_path(name))
    if not data:
        return None
    age = minutes_since(data.get("since"))
    if not pid_alive(data.get("pid")) or age is None or age > max_age_min:
        release(name, force=True)
        return None
    return data


def acquire(name: str, owner: str, pid: int | None = None, max_age_min: float = 120) -> bool:
    if holder(name, max_age_min):
        return False
    path = _path(name)
    payload = json.dumps({"owner": owner, "pid": pid or os.getpid(), "since": iso()})
    try:
        # O_EXCL: if two processes race, exactly one creates the file.
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        return False
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(payload)
    return True


def release(name: str, owner: str | None = None, force: bool = False) -> None:
    path = _path(name)
    if not force and owner:
        data = read_json(path) or {}
        if data.get("owner") != owner:
            return
    try:
        path.unlink()
    except FileNotFoundError:
        pass


LOCK_LABELS = {"gemini": "ג'מיני", "browser": "הדפדפן"}


def resources(agent: dict) -> list[str]:
    """Shared resources an agent needs exclusively. Gemini runs in the browser,
    so a Gemini agent also holds the browser."""
    res = list(agent.get("locks", []))
    if agent.get("uses_gemini"):
        res += ["gemini", "browser"]
    return sorted(set(res))


def acquire_all(names: list[str], owner: str) -> str | None:
    """Take every lock or none. Returns the name that was busy, or None on success."""
    taken = []
    for n in names:
        if not acquire(n, owner):
            for t in taken:
                release(t, owner=owner)
            return n
        taken.append(n)
    return None
