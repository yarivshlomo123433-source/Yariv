"""Watchdog (agent #2). Task Scheduler runs this every 15 min, separately from
the orchestrator, so it still alerts when the orchestrator itself is dead.

Sends ONE Telegram message per check with every new problem and what is
needed from Yariv. The same problem is not repeated for `repeat_hours`.

    python core/watchdog.py            # check and alert
    python core/watchdog.py --print    # check and print only
"""
from __future__ import annotations

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (STATE_DIR, STATUS_DIR, iso, load_config, load_registry,  # noqa: E402
                    minutes_since, read_json, write_json)
import locks  # noqa: E402

ALERTS_FILE = STATE_DIR / "alerts.json"


def find_problems(cfg: dict) -> list[tuple[str, str]]:
    """Return (dedupe_key, message) pairs."""
    problems: list[tuple[str, str]] = []
    wd = cfg.get("watchdog", {})

    hb = read_json(STATE_DIR / "orchestrator.json", {}) or {}
    age = minutes_since(hb.get("last_tick"))
    if age is None or age > wd.get("orchestrator_max_silence_min", 15):
        when = "אף פעם" if age is None else f"לפני {int(age)} דק'"
        problems.append(("orchestrator-dead",
                         f"🔴 המנהל לא רץ (ריצה אחרונה: {when}). צריך: לבדוק שהמחשב דלוק ושהמשימה "
                         f"YarivAgents\\Orchestrator פעילה ב-Task Scheduler"))

    if cfg.get("telegram", {}).get("bot_token"):
        bot = read_json(STATE_DIR / "bot.json", {}) or {}
        bage = minutes_since(bot.get("last_poll"))
        if bage is None or bage > wd.get("bot_max_silence_min", 10):
            problems.append(("bot-dead", "🔴 בוט הטלגרם לא מאזין – כפתורי מאשר/פוסל לא יעבדו. "
                                         "צריך: להריץ setup\\start_all.ps1"))

    for agent in load_registry():
        if not agent.get("enabled", True):
            continue
        st = read_json(STATUS_DIR / f"{agent['id']}.json")
        if not st:
            continue
        name = agent.get("name", agent["id"])
        state, step, updated = st.get("state"), st.get("step", ""), st.get("updated")
        if state == "failed":
            problems.append((f"{agent['id']}-failed-{updated}", f"🔴 {name} נכשל: {step}"))
        elif state == "stuck":
            need = st.get("need") or "לא צוין"
            problems.append((f"{agent['id']}-stuck-{step}", f"🟠 {name} {step}\nצריך ממך: {need}"))
        elif state == "running":
            limit = agent.get("stuck_after_min", wd.get("default_stuck_after_min", 20))
            idle = minutes_since(updated)
            if idle is not None and idle > limit:
                problems.append((f"{agent['id']}-silent-{updated}",
                                 f"🟠 {name} לא התקדם {int(idle)} דק'. שלב אחרון: {step}"))

    for res in ("gemini", "browser"):
        g = locks.holder(res, max_age_min=10_000)
        if g:
            gage = minutes_since(g.get("since")) or 0
            if gage > wd.get("gemini_max_hold_min", 90):
                label = locks.LOCK_LABELS.get(res, res)
                problems.append((f"{res}-held-{g.get('since')}",
                                 f"🟠 {label} תפוס {int(gage)} דק' ע\"י {g.get('owner')}. שאר הסוכנים מחכים."))

    browser = read_json(STATE_DIR / "browser.json", {}) or {}
    for site, info in (browser.get("sites") or {}).items():
        if info.get("ok") is False:
            problems.append((f"login-{site}-{browser.get('checked', '')[:10]}",
                             f"🟠 התנתקות: {site}. צריך: לפתוח את כרום של הסוכנים ולהתחבר ל-{site} "
                             f"(עם 'זכור אותי')"))
    return problems


def run(send: bool = True) -> list[str]:
    cfg = load_config()
    repeat_min = float(cfg.get("watchdog", {}).get("repeat_hours", 3)) * 60
    sent = read_json(ALERTS_FILE, {}) or {}
    fresh = []
    for key, msg in find_problems(cfg):
        last = minutes_since(sent.get(key))
        if last is None or last > repeat_min:
            fresh.append(msg)
            sent[key] = iso()
    # forget keys older than a week
    sent = {k: v for k, v in sent.items() if (minutes_since(v) or 0) < 7 * 24 * 60}

    if fresh and send:
        import telegram
        silent = None if not cfg.get("alerts_ignore_quiet_hours") else False
        telegram.send_text("שומר תקלות\n\n" + "\n\n".join(fresh), silent=silent)
    if send:
        write_json(ALERTS_FILE, sent)
        write_json(STATE_DIR / "watchdog.json", {"last_check": iso(), "new_alerts": len(fresh)})
    return fresh


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--print", action="store_true")
    a = ap.parse_args()
    if a.print:
        for _, m in find_problems(load_config()):
            print(m, "\n")
    else:
        out = run()
        print(f"alerts sent: {len(out)}")
