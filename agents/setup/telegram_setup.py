"""Find your Telegram chat_id after creating the bot (free).

1. In Telegram open @BotFather, send /newbot, choose a name -> you get a token.
2. Put the token in config.json -> telegram.bot_token.
3. Send any message (e.g. "שלום") to your new bot.
4. Run:  .venv\\Scripts\\python.exe setup\\telegram_setup.py
   It prints your chat_id, saves it to config.json and sends a test message.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "core"))
import telegram  # noqa: E402

cfg_path = ROOT / "config.json"
cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
if not cfg.get("telegram", {}).get("bot_token"):
    sys.exit("קודם לשים את הטוקן מ-BotFather ב-config.json תחת telegram.bot_token")
updates = telegram.call("getUpdates", {"timeout": 0}) or []
chats = {u["message"]["chat"]["id"]: u["message"]["chat"].get("first_name", "")
         for u in updates if "message" in u}
if not chats:
    sys.exit("לא מצאתי הודעה. לשלוח הודעה כלשהי לבוט בטלגרם ולהריץ שוב.")
if len(chats) > 1:
    sys.exit(f"יותר מצ'אט אחד שלח לבוט: {chats}. לשים ידנית את המספר שלך ב-chat_id.")
chat_id = str(next(iter(chats)))
cfg["telegram"]["chat_id"] = chat_id
cfg_path.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
telegram.send_text("✅ הבוט של הסוכנים מחובר. מעכשיו כל ההתראות והאישורים מגיעים לכאן.", silent=False)
print(f"chat_id={chat_id} נשמר ונשלחה הודעת בדיקה.")
