"""Minimal Telegram Bot API client (stdlib only, no paid service).

Without a token in config.json every call prints to the console instead
(dry-run), so the rest of the system can be tested before the bot exists.
"""
from __future__ import annotations

import json
import mimetypes
import urllib.error
import urllib.request
import uuid
from pathlib import Path

from common import in_quiet_hours, load_config

API = "https://api.telegram.org/bot{token}/{method}"
PHOTO_EXT = {".jpg", ".jpeg", ".png", ".webp"}
VIDEO_EXT = {".mp4", ".mov", ".webm"}


class TelegramError(RuntimeError):
    pass


def _cfg() -> dict:
    return load_config().get("telegram", {})


def enabled() -> bool:
    t = _cfg()
    return bool(t.get("bot_token")) and bool(t.get("chat_id"))


def call(method: str, params: dict | None = None, files: dict | None = None, timeout: int = 60):
    t = _cfg()
    token = t.get("bot_token")
    if not token:
        print(f"[telegram dry-run] {method}: {json.dumps(params or {}, ensure_ascii=False)[:500]}")
        return None
    url = API.format(token=token, method=method)
    if files:
        body, ctype = _multipart(params or {}, files)
    else:
        body = json.dumps(params or {}).encode("utf-8")
        ctype = "application/json"
    req = urllib.request.Request(url, data=body, headers={"Content-Type": ctype})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")
        raise TelegramError(f"{method} HTTP {e.code}: {detail}") from e
    if not data.get("ok"):
        raise TelegramError(f"{method}: {data}")
    return data.get("result")


def _multipart(fields: dict, files: dict) -> tuple[bytes, str]:
    boundary = uuid.uuid4().hex
    parts: list[bytes] = []
    for k, v in fields.items():
        if isinstance(v, (dict, list)):
            v = json.dumps(v, ensure_ascii=False)
        parts.append(
            f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode("utf-8")
        )
    for field, path in files.items():
        path = Path(path)
        mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        head = (
            f'--{boundary}\r\nContent-Disposition: form-data; name="{field}"; '
            f'filename="{path.name}"\r\nContent-Type: {mime}\r\n\r\n'
        ).encode("utf-8")
        parts.append(head + path.read_bytes() + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode("utf-8"))
    return b"".join(parts), f"multipart/form-data; boundary={boundary}"


def _base(silent: bool | None) -> dict:
    cfg = load_config()
    params = {"chat_id": cfg.get("telegram", {}).get("chat_id")}
    if silent is None:
        silent = in_quiet_hours(cfg)
    if silent:
        params["disable_notification"] = True
    return params


def send_text(text: str, buttons: list[list[dict]] | None = None, silent: bool | None = None):
    params = _base(silent) | {"text": text[:4000]}
    if buttons:
        params["reply_markup"] = {"inline_keyboard": buttons}
    return call("sendMessage", params)


def send_media(path: str | Path, caption: str = "", buttons=None, silent: bool | None = None):
    path = Path(path)
    ext = path.suffix.lower()
    if ext in PHOTO_EXT:
        method, field = "sendPhoto", "photo"
    elif ext in VIDEO_EXT:
        method, field = "sendVideo", "video"
    else:
        method, field = "sendDocument", "document"
    params = _base(silent) | {"caption": caption[:1000]}
    if buttons:
        params["reply_markup"] = {"inline_keyboard": buttons}
    return call(method, params, files={field: path}, timeout=300)


def send_album(paths: list[str | Path], silent: bool | None = None):
    """Up to 10 photos/videos in one message group."""
    paths = [Path(p) for p in paths][:10]
    if len(paths) < 2:
        return send_media(paths[0], silent=silent) if paths else None
    media, files = [], {}
    for i, p in enumerate(paths):
        key = f"file{i}"
        kind = "video" if p.suffix.lower() in VIDEO_EXT else "photo"
        media.append({"type": kind, "media": f"attach://{key}"})
        files[key] = p
    params = _base(silent) | {"media": media}
    return call("sendMediaGroup", params, files=files, timeout=300)


def edit_text(message_id: int, text: str):
    cfg = load_config()
    return call("editMessageText", {
        "chat_id": cfg["telegram"]["chat_id"], "message_id": message_id, "text": text[:4000],
    })


def edit_caption(message_id: int, caption: str):
    cfg = load_config()
    return call("editMessageCaption", {
        "chat_id": cfg["telegram"]["chat_id"], "message_id": message_id, "caption": caption[:1000],
    })
