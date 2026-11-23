"""Telegram listener: Yariv's "מאשר / פוסל" buttons and a few commands.

Runs all the time (Task Scheduler starts it at logon). Only messages from the
configured chat_id are obeyed; anything else is ignored (iron rule 4).

Commands:  /status  /pending  /pause  /resume  /help
After ❌ פוסל, the next text message (within 10 min) is saved as the reason.
"""
from __future__ import annotations

import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import STATE_DIR, STATUS_DIR, iso, load_config, load_registry, minutes_since, read_json, write_json  # noqa: E402
import approval  # noqa: E402
import telegram  # noqa: E402

BOT_STATE = STATE_DIR / "bot.json"
PAUSE_FLAG = STATE_DIR / "PAUSED"
HELP = ("פקודות:\n/status – מי עובד ומה המצב\n/pending – מה מחכה לאישור\n"
        "/pause – לעצור את כל הסוכנים\n/resume – להפעיל מחדש")


def status_text() -> str:
    icon = {"done": "✅", "failed": "🔴", "stuck": "🟠", "running": "🔵", "idle": "⚪"}
    lines = ["מצב הסוכנים:"]
    for a in load_registry():
        if not a.get("enabled", True):
            continue
        st = read_json(STATUS_DIR / f"{a['id']}.json", {}) or {}
        lines.append(f"{icon.get(st.get('state'), '⚪')} {a.get('name')}: {st.get('step', 'עוד לא רץ')}")
    if PAUSE_FLAG.exists():
        lines.insert(0, "⏸ המערכת בהשהיה (/resume להפעלה)")
    return "\n".join(lines)


def handle_callback(cb: dict, state: dict, chat_id: str) -> None:
    msg = cb.get("message") or {}
    if str(msg.get("chat", {}).get("id")) != chat_id:
        return
    data = cb.get("data", "")
    action, _, item_id = data.partition(":")
    item = approval.decide(item_id, approve=(action == "a"), source="telegram")
    if not item:
        telegram.call("answerCallbackQuery", {"callback_query_id": cb["id"], "text": "לא נמצא"})
        return
    done = "✅ אושר" if item["decision"] == "approved" else "❌ נפסל"
    telegram.call("answerCallbackQuery", {"callback_query_id": cb["id"], "text": done})
    new_text = f"{done} – {item['agent_name']}: {item['title']}"
    try:
        if msg.get("caption") is not None:
            telegram.edit_caption(msg["message_id"], new_text)
        else:
            telegram.edit_text(msg["message_id"], new_text)
    except telegram.TelegramError:
        pass
    if item["decision"] == "rejected":
        state["awaiting_reason"] = {"id": item_id, "since": iso()}
        telegram.send_text("למה נפסל? (תכתוב משפט קצר, או 'דלג')", silent=True)


def handle_message(m: dict, state: dict, chat_id: str) -> None:
    if str(m.get("chat", {}).get("id")) != chat_id:
        return
    text = (m.get("text") or "").strip()
    cmd = text.split()[0].lower() if text.startswith("/") else ""
    if cmd in ("/start", "/help"):
        telegram.send_text(HELP, silent=True)
    elif cmd == "/status":
        telegram.send_text(status_text(), silent=True)
    elif cmd == "/pending":
        items = approval.list_items("pending")
        if not items:
            telegram.send_text("אין כלום שמחכה לאישור.", silent=True)
        for it in items[:10]:
            telegram.send_text(f"🟡 {it['agent_name']}: {it['title']}\n\n{it['text'][:1500]}",
                               buttons=approval.buttons(it["id"]), silent=True)
    elif cmd == "/pause":
        PAUSE_FLAG.write_text(iso(), encoding="utf-8")
        telegram.send_text("⏸ עצרתי. סוכנים שכבר רצים יסיימו את הריצה הנוכחית. /resume להפעלה.", silent=True)
    elif cmd == "/resume":
        PAUSE_FLAG.unlink(missing_ok=True)
        telegram.send_text("▶️ המערכת פועלת.", silent=True)
    elif not cmd and state.get("awaiting_reason"):
        wait = state["awaiting_reason"]
        waited = minutes_since(wait.get("since"))
        if waited is not None and waited <= 10:
            if text != "דלג":
                approval.set_reason(wait["id"], text)
            telegram.send_text("נשמר.", silent=True)
        state["awaiting_reason"] = None
    elif text:
        telegram.send_text("לא הבנתי. " + HELP, silent=True)


def main() -> None:
    cfg = load_config()
    chat_id = str(cfg.get("telegram", {}).get("chat_id") or "")
    if not cfg.get("telegram", {}).get("bot_token") or not chat_id:
        sys.exit("חסר bot_token או chat_id ב-config.json. ראה README – שלב טלגרם.")
    state = read_json(BOT_STATE, {}) or {}
    offset = state.get("offset", 0)
    print("bot listening")
    while True:
        state["last_poll"] = iso()
        write_json(BOT_STATE, state)
        try:
            updates = telegram.call("getUpdates", {"offset": offset, "timeout": 50,
                                                   "allowed_updates": ["message", "callback_query"]},
                                    timeout=70) or []
        except Exception as e:  # network blip: wait and retry, never die
            print(f"poll error: {e}")
            time.sleep(15)
            continue
        for u in updates:
            offset = u["update_id"] + 1
            state["offset"] = offset
            try:
                if "callback_query" in u:
                    handle_callback(u["callback_query"], state, chat_id)
                elif "message" in u:
                    handle_message(u["message"], state, chat_id)
            except Exception as e:
                print(f"handle error: {e}")
        write_json(BOT_STATE, state)


if __name__ == "__main__":
    main()
