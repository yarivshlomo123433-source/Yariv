"""Local live dashboard – reads the real status files, nothing manual.

    python dashboard/server.py      → http://localhost:8765

Binds to 127.0.0.1 only: not reachable from other machines.
"""
from __future__ import annotations

import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "core"))
from common import (APPROVALS_DIR, ROOT, STATE_DIR, STATUS_DIR, load_config,  # noqa: E402
                    load_registry, minutes_since, read_events, read_json)
import approval  # noqa: E402
import locks  # noqa: E402
from runner import run_file  # noqa: E402

HERE = Path(__file__).resolve().parent


def snapshot() -> dict:
    agents = []
    for a in load_registry():
        st = read_json(STATUS_DIR / f"{a['id']}.json", {}) or {}
        run = read_json(run_file(a["id"]), {}) or {}
        agents.append({
            "id": a["id"], "name": a.get("name"), "group": a.get("group", ""),
            "enabled": a.get("enabled", True), "schedule": a.get("schedule"),
            "uses_gemini": a.get("uses_gemini", False),
            "uses_browser": "browser" in locks.resources(a),
            "state": st.get("state", "idle"), "step": st.get("step", "עוד לא רץ"),
            "need": st.get("need"), "updated": st.get("updated"),
            "idle_min": minutes_since(st.get("updated")),
            "last_start": run.get("last_start"), "last_exit": run.get("last_exit"),
        })
    hb = read_json(STATE_DIR / "orchestrator.json", {}) or {}
    wd = read_json(STATE_DIR / "watchdog.json", {}) or {}
    bot = read_json(STATE_DIR / "bot.json", {}) or {}
    return {
        "agents": agents,
        "pending": approval.list_items("pending"),
        "recent_decisions": (approval.list_items("approved") + approval.list_items("rejected"))[-10:],
        "events": read_events(since_minutes=24 * 60)[-60:][::-1],
        "gemini": locks.holder("gemini"),
        "browser_lock": locks.holder("browser"),
        "orchestrator": {"last_tick": hb.get("last_tick"), "age_min": minutes_since(hb.get("last_tick")),
                         "paused": (STATE_DIR / "PAUSED").exists()},
        "watchdog": {"last_check": wd.get("last_check"), "age_min": minutes_since(wd.get("last_check"))},
        "bot": {"age_min": minutes_since(bot.get("last_poll")),
                "configured": bool(load_config().get("telegram", {}).get("bot_token"))},
        "browser": read_json(STATE_DIR / "browser.json", {}),
    }


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _send(self, code: int, body: bytes, ctype: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, data, code: int = 200) -> None:
        self._send(code, json.dumps(data, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")

    def do_GET(self):
        path = urlparse(self.path).path
        if path in ("/", "/index.html"):
            self._send(200, (HERE / "index.html").read_bytes(), "text/html; charset=utf-8")
        elif path == "/api/state":
            self._json(snapshot())
        elif path.startswith("/media/"):
            rel = unquote(path[len("/media/"):])
            target = (APPROVALS_DIR / "media" / rel).resolve()
            if not str(target).startswith(str((APPROVALS_DIR / "media").resolve())) or not target.is_file():
                return self._send(404, b"not found", "text/plain")
            import mimetypes
            self._send(200, target.read_bytes(), mimetypes.guess_type(target.name)[0] or "application/octet-stream")
        else:
            self._send(404, b"not found", "text/plain")

    def do_POST(self):
        # Same-origin only: a random website must not approve things for Yariv.
        origin = self.headers.get("Origin", "")
        host = self.headers.get("Host", "")
        if origin and urlparse(origin).netloc != host:
            return self._json({"error": "forbidden"}, 403)
        path = urlparse(self.path).path
        parts = path.strip("/").split("/")
        if len(parts) == 3 and parts[0] == "api" and parts[1] in ("approve", "reject"):
            item = approval.decide(parts[2], approve=parts[1] == "approve", source="dashboard")
            return self._json({"ok": bool(item), "item": item})
        if path == "/api/pause":
            (STATE_DIR / "PAUSED").write_text("dashboard", encoding="utf-8")
            return self._json({"ok": True})
        if path == "/api/resume":
            (STATE_DIR / "PAUSED").unlink(missing_ok=True)
            return self._json({"ok": True})
        self._json({"error": "unknown"}, 404)


def main() -> None:
    port = int(load_config().get("dashboard_port", 8765))
    os.chdir(ROOT)
    srv = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"dashboard: http://localhost:{port}")
    srv.serve_forever()


if __name__ == "__main__":
    main()
