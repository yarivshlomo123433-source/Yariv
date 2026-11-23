"""Append one line to journal.md at the end of a run.

    python core/journal.py <agent-id> "<what was done, what came out>"
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import JOURNAL_FILE, agent_by_id, now  # noqa: E402


def write(agent: str, text: str) -> None:
    info = agent_by_id(agent) or {}
    name = info.get("name", agent)
    text = " ".join(text.split())
    if not JOURNAL_FILE.exists():
        JOURNAL_FILE.write_text("# יומן סוכנים\n\n| זמן | סוכן | מה נעשה |\n|---|---|---|\n", encoding="utf-8")
    with open(JOURNAL_FILE, "a", encoding="utf-8") as f:
        f.write(f"| {now().strftime('%Y-%m-%d %H:%M')} | {name} | {text.replace('|', '/')} |\n")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit('usage: journal.py <agent-id> "<text>"')
    write(sys.argv[1], " ".join(sys.argv[2:]))
    print("OK")
