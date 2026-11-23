"""The manager (agent #1, mechanical part). Task Scheduler runs this every 5 min.

Each tick it: writes a heartbeat, cleans up crashed runs, and launches every
agent that is due according to registry.json – never twice at once, never
two agents in Gemini or in the browser together, never more than max_parallel at a time.

    python core/orchestrator.py            # one tick (what Task Scheduler runs)
    python core/orchestrator.py --dry-run  # show what would start, start nothing
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (LOGS_DIR, ROOT, STATE_DIR, iso, load_config, load_registry,  # noqa: E402
                    now, parse_iso, pid_alive, read_json, write_json)
import approval  # noqa: E402
import locks  # noqa: E402
from runner import run_file  # noqa: E402
from status import set_status  # noqa: E402

HEARTBEAT = STATE_DIR / "orchestrator.json"
PAUSE_FLAG = STATE_DIR / "PAUSED"


def is_running(agent_id: str) -> bool:
    rec = read_json(run_file(agent_id), {}) or {}
    if not rec.get("running"):
        return False
    if pid_alive(rec.get("pid")):
        return True
    # Runner died without cleaning up (PC restarted, killed, crashed).
    rec.update({"running": False, "last_exit": "crashed", "last_end": iso()})
    write_json(run_file(agent_id), rec)
    set_status(agent_id, "failed", "התהליך נעצר באמצע (המחשב כבה או קריסה)")
    return False


def due_reason(agent: dict, cfg: dict, t: datetime) -> str | None:
    sched = agent.get("schedule") or {}
    if sched.get("manual"):
        return None
    days = sched.get("days")  # Python weekday: 0=Mon ... 6=Sun
    if days is not None and t.weekday() not in days:
        return None
    rec = read_json(run_file(agent["id"]), {}) or {}
    last = parse_iso(rec.get("last_start"))

    if "every_minutes" in sched:
        window = sched.get("window")  # optional ["08:00", "23:00"]
        if window and not (window[0] <= t.strftime("%H:%M") < window[1]):
            return None
        if last is None or t - last >= timedelta(minutes=sched["every_minutes"]):
            return f"every {sched['every_minutes']}m"
        return None

    times = sched.get("daily_at")
    if times:
        if isinstance(times, str):
            times = [times]
        catch_up = timedelta(hours=float(cfg.get("catch_up_hours", 4)))
        for hhmm in sorted(times, reverse=True):
            h, m = map(int, hhmm.split(":"))
            slot = t.replace(hour=h, minute=m, second=0)
            if slot <= t:
                if (last is None or last < slot) and t - slot <= catch_up:
                    return f"daily {hhmm}"
                break  # only the latest past slot counts
    return None


def launch(agent_id: str) -> int:
    flags = 0
    if os.name == "nt":
        flags = subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP | 0x00000008  # DETACHED
    out = open(LOGS_DIR / "runner-launch.log", "a", encoding="utf-8")
    proc = subprocess.Popen([sys.executable, str(ROOT / "core" / "runner.py"), agent_id],
                            cwd=ROOT, stdout=out, stderr=subprocess.STDOUT,
                            creationflags=flags, start_new_session=(os.name != "nt"))
    rec = read_json(run_file(agent_id), {}) or {}
    rec.update({"running": True, "pid": proc.pid, "last_start": iso()})
    write_json(run_file(agent_id), rec)
    return proc.pid


def tick(dry_run: bool = False) -> list[str]:
    cfg = load_config()
    t = now()
    agents = [a for a in load_registry() if a.get("enabled", True)]
    hb = read_json(HEARTBEAT, {}) or {}
    hb.update({"last_tick": iso(t), "pid": os.getpid()})

    if PAUSE_FLAG.exists():
        hb["paused"] = True
        write_json(HEARTBEAT, hb)
        return []
    hb["paused"] = False

    running = {a["id"] for a in agents if is_running(a["id"])}
    busy = {n for n in ("gemini", "browser") if locks.holder(n)}
    for a in agents:
        if a["id"] in running:
            busy.update(locks.resources(a))
    slots = int(cfg.get("max_parallel", 2)) - len(running)

    started = []
    for agent in sorted(agents, key=lambda a: a.get("priority", 50)):
        if slots <= 0:
            break
        if agent["id"] in running:
            continue
        reason = due_reason(agent, cfg, t)
        if not reason:
            continue
        if agent.get("when_approved") and not approval.open_work(agent["id"], agent["when_approved"]):
            continue  # event agent with nothing approved waiting for it
        if busy.intersection(locks.resources(agent)):
            continue  # Gemini / browser in use – try again next tick
        if dry_run:
            started.append(f"{agent['id']} ({reason})")
        else:
            launch(agent["id"])
            started.append(agent["id"])
        slots -= 1
        busy.update(locks.resources(agent))

    hb["last_started"] = started or hb.get("last_started", [])
    if not dry_run:
        write_json(HEARTBEAT, hb)
    return started


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    s = tick(dry_run=a.dry_run)
    print("started:", ", ".join(s) if s else "nothing")
