"""Approval queue: nothing gets published or changed without Yariv's "מאשר".

Create (agents call this):
    python core/approval.py new --agent product-hunter --title "..." --text "..." \
        [--media img1.jpg img2.jpg] [--data proposal.json]
List / check:
    python core/approval.py list [pending|approved|rejected]
    python core/approval.py status <id>

Files move pending/ -> approved/ or rejected/ when Yariv taps a button in
Telegram (telegram_bot.py) or in the dashboard. An agent may act ONLY on an
item that sits in approved/.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import APPROVALS_DIR, ROOT, agent_by_id, iso, read_json, write_json  # noqa: E402

BUCKETS = ("pending", "approved", "rejected")


def _path(bucket: str, item_id: str):
    return APPROVALS_DIR / bucket / f"{item_id}.json"


def find(item_id: str) -> tuple[str, dict] | tuple[None, None]:
    for b in BUCKETS:
        data = read_json(_path(b, item_id))
        if data:
            return b, data
    return None, None


def list_items(bucket: str = "pending") -> list[dict]:
    items = [read_json(p) for p in sorted((APPROVALS_DIR / bucket).glob("*.json"))]
    return [i for i in items if i]


def buttons(item_id: str) -> list[list[dict]]:
    return [[
        {"text": "✅ מאשר", "callback_data": f"a:{item_id}"},
        {"text": "❌ פוסל", "callback_data": f"r:{item_id}"},
    ]]


def create(agent: str, title: str, text: str, media: list[str] | None = None,
           data_file: str | None = None, notify: bool = True, score: float | None = None,
           ref: str | None = None) -> dict:
    item_id = f"{agent}-{uuid.uuid4().hex[:6]}"
    media_dir = APPROVALS_DIR / "media" / item_id
    stored = []
    for m in media or []:
        src = (ROOT / m) if not os.path.isabs(m) else m
        if not os.path.exists(src):
            raise FileNotFoundError(f"media not found: {m}")
        media_dir.mkdir(parents=True, exist_ok=True)
        dst = media_dir / os.path.basename(src)
        shutil.copy2(src, dst)
        stored.append(dst.relative_to(ROOT).as_posix())
    payload = None
    if data_file:
        data_path = data_file if os.path.isabs(data_file) else ROOT / data_file
        payload = read_json(data_path)
        if payload is None:
            raise ValueError(f"data file missing or not valid JSON: {data_file}")
    item = {
        "id": item_id,
        "agent": agent,
        "agent_name": (agent_by_id(agent) or {}).get("name", agent),
        "title": title,
        "text": text,
        "media": stored,
        "data": payload,
        "created": iso(),
        "decision": None,
        "decided": None,
        "reason": None,
        "telegram_message_id": None,
        "quality_score": score,
        "ref": ref,          # id of the earlier approval this one continues
        "consumed_by": {},   # agent-id -> time it finished acting on this approval
    }
    write_json(_path("pending", item_id), item)
    if notify:
        try:
            send_to_telegram(item)
        except Exception as e:  # never lose the item because Telegram failed
            print(f"telegram send failed: {e}", file=sys.stderr)
    return item


def send_to_telegram(item: dict) -> None:
    import telegram
    from common import ROOT as root
    score = f"\nציון איכות: {item['quality_score']}/10" if item.get("quality_score") is not None else ""
    caption = f"🟡 לאישור – {item['agent_name']}\n{item['title']}\n\n{item['text']}{score}\n\nמזהה: {item['id']}"
    media = [root / m for m in item.get("media", [])]
    msg = None
    if len(media) > 1:
        telegram.send_album(media, silent=None)
        msg = telegram.send_text(caption, buttons=buttons(item["id"]))
    elif len(media) == 1:
        msg = telegram.send_media(media[0], caption=caption[:1000], buttons=buttons(item["id"]))
        if len(caption) > 1000:
            telegram.send_text(caption[1000:])
    else:
        msg = telegram.send_text(caption, buttons=buttons(item["id"]))
    if msg:
        item["telegram_message_id"] = msg.get("message_id")
        item["telegram_has_caption"] = bool(media) and len(media) == 1
        write_json(_path("pending", item["id"]), item)


def decide(item_id: str, approve: bool, reason: str | None = None, source: str = "telegram") -> dict | None:
    bucket, item = find(item_id)
    if bucket != "pending":
        return item  # already decided (or unknown) – idempotent
    item["decision"] = "approved" if approve else "rejected"
    item["decided"] = iso()
    item["decided_via"] = source
    if reason:
        item["reason"] = reason
    target = "approved" if approve else "rejected"
    write_json(_path(target, item_id), item)
    _path("pending", item_id).unlink(missing_ok=True)
    from common import append_event
    append_event(item["agent"], "approval", f"{'אושר' if approve else 'נפסל'}: {item['title']}", id=item_id)
    return item


def open_work(consumer: str, sources: list[str]) -> list[dict]:
    """Approved items from `sources` agents that `consumer` has not handled yet."""
    return [i for i in list_items("approved")
            if i.get("agent") in sources and consumer not in (i.get("consumed_by") or {})]


def consume(item_id: str, consumer: str, result: str = "") -> bool:
    bucket, item = find(item_id)
    if bucket != "approved":
        return False
    item.setdefault("consumed_by", {})[consumer] = {"time": iso(), "result": result}
    write_json(_path("approved", item_id), item)
    return True


def set_reason(item_id: str, reason: str) -> None:
    bucket, item = find(item_id)
    if not item:
        return
    item["reason"] = reason
    write_json(_path(bucket, item_id), item)


def main() -> None:
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("new")
    n.add_argument("--agent", required=True)
    n.add_argument("--title", required=True)
    n.add_argument("--text", required=True)
    n.add_argument("--media", nargs="*", default=[])
    n.add_argument("--data")
    n.add_argument("--no-notify", action="store_true")
    n.add_argument("--score", type=float, help="quality score 1-10 from the quality checker")
    n.add_argument("--ref", help="id of the earlier approval this continues")
    w = sub.add_parser("work", help="approved items waiting for an agent")
    w.add_argument("--for", dest="consumer", required=True)
    w.add_argument("--from", dest="sources", nargs="+", required=True)
    c = sub.add_parser("consume", help="mark an approved item as handled")
    c.add_argument("id")
    c.add_argument("--by", required=True)
    c.add_argument("--result", default="")
    sh = sub.add_parser("show")
    sh.add_argument("id")
    ls = sub.add_parser("list")
    ls.add_argument("bucket", nargs="?", default="pending", choices=BUCKETS)
    st = sub.add_parser("status")
    st.add_argument("id")
    a = p.parse_args()

    if a.cmd == "new":
        item = create(a.agent, a.title, a.text, a.media, a.data, notify=not a.no_notify,
                      score=a.score, ref=a.ref)
        print(f"OK pending {item['id']}")
    elif a.cmd == "list":
        for i in list_items(a.bucket):
            print(f"{i['id']}\t{i['agent_name']}\t{i['title']}\t{i.get('reason') or ''}")
    elif a.cmd == "work":
        items = open_work(a.consumer, a.sources)
        print(json.dumps(items, ensure_ascii=False, indent=1) if items else "[]")
    elif a.cmd == "consume":
        print("OK" if consume(a.id, a.by, a.result) else "NOT APPROVED – nothing done")
    elif a.cmd == "show":
        bucket, item = find(a.id)
        print(json.dumps({"bucket": bucket, **(item or {})}, ensure_ascii=False, indent=1))
    elif a.cmd == "status":
        bucket, item = find(a.id)
        print(bucket or "unknown", (item or {}).get("reason") or "")


if __name__ == "__main__":
    main()
