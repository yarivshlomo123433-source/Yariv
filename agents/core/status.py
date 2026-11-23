"""Write an agent's current status. Agents call this at every step.

    python core/status.py <agent-id> <running|done|failed|stuck|idle> "<step>" [--need "..."]
"""
from __future__ import annotations

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import STATUS_DIR, append_event, iso, read_json, write_json  # noqa: E402

STATES = ("running", "done", "failed", "stuck", "idle")


def set_status(agent: str, state: str, step: str, need: str | None = None, **extra) -> dict:
    if state not in STATES:
        raise ValueError(f"state must be one of {STATES}")
    path = STATUS_DIR / f"{agent}.json"
    prev = read_json(path, {}) or {}
    data = {
        **prev,
        "agent": agent,
        "state": state,
        "step": step,
        "need": need if state == "stuck" else None,
        "updated": iso(),
        **extra,
    }
    if state == "running" and prev.get("state") != "running":
        data["started"] = iso()
    write_json(path, data)
    append_event(agent, state, step, **({"need": need} if need else {}))
    return data


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("agent")
    p.add_argument("state", choices=STATES)
    p.add_argument("step")
    p.add_argument("--need")
    a = p.parse_args()
    set_status(a.agent, a.state, a.step, a.need)
    print(f"OK {a.agent} {a.state}")


if __name__ == "__main__":
    main()
