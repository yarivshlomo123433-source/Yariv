"""Morning/evening summary: ONE message to Yariv instead of one per agent.

    python core/summary.py morning|evening [--print]
"""
from __future__ import annotations

import argparse
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import STATUS_DIR, load_registry, read_events, read_json  # noqa: E402
from approval import list_items  # noqa: E402

ICON = {"done": "✅", "failed": "🔴", "stuck": "🟠", "running": "🔵", "idle": "⚪"}


def build(kind: str) -> str:
    hours = 12
    events = read_events(since_minutes=hours * 60)
    by_agent: dict[str, list[dict]] = defaultdict(list)
    for e in events:
        by_agent[e["agent"]].append(e)

    title = "☀️ סיכום בוקר" if kind == "morning" else "🌙 סיכום ערב"
    lines = [f"{title} – {hours} השעות האחרונות", "", "סוכן | מצב | מה עשה"]
    for a in load_registry():
        if not a.get("enabled", True) or a.get("type") == "python" and a.get("hide_in_summary"):
            continue
        st = read_json(STATUS_DIR / f"{a['id']}.json", {}) or {}
        evs = by_agent.get(a["id"], [])
        if not st and not evs:
            continue
        done = sum(1 for e in evs if e["state"] == "done")
        failed = sum(1 for e in evs if e["state"] == "failed")
        icon = ICON.get(st.get("state"), "⚪")
        extra = f" ({done} הצליחו, {failed} נכשלו)" if (done or failed) else ""
        lines.append(f"{icon} {a.get('name', a['id'])} | {st.get('step', '—')}{extra}")

    if kind == "morning":
        from common import STATE_DIR, now
        day = now().strftime("%Y-%m-%d")
        for name in (f"store-{day}.md", f"security-{day}.md"):
            rep = STATE_DIR / "reports" / name
            if rep.exists():
                lines += ["", rep.read_text(encoding="utf-8").strip()]

    pending = list_items("pending")
    lines += ["", f"🟡 מחכים לאישור שלך: {len(pending)}"]
    for p in pending[:10]:
        lines.append(f"• {p['agent_name']}: {p['title']}")

    needs = [read_json(f, {}) for f in STATUS_DIR.glob("*.json")]
    needs = [n for n in needs if n and n.get("state") == "stuck"]
    if needs:
        lines += ["", "צריך ממך:"]
        lines += [f"• {n['agent']}: {n.get('need')}" for n in needs]
    return "\n".join(lines)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=["morning", "evening"])
    ap.add_argument("--print", action="store_true")
    a = ap.parse_args()
    text = build(a.kind)
    if a.print:
        print(text)
    else:
        import telegram
        telegram.send_text(text, silent=False)
        print("sent")
