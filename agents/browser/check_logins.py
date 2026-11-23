"""Morning login check: is the agents' Chrome still logged in everywhere?

Connects to the running agents' Chrome over CDP (never launches its own),
opens each site in a background tab, decides logged-in/out, closes the tab.
Writes state/browser.json; the watchdog alerts on anything logged out.
Never types anything.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "core"))
from common import STATE_DIR, iso, load_config, write_json  # noqa: E402
from status import set_status  # noqa: E402

AGENT_ID = "login-check"


def main() -> int:
    cfg = load_config()["browser"]
    result = {"checked": iso(), "sites": {}}
    set_status(AGENT_ID, "running", "בודק התחברויות בכרום של הסוכנים")
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        set_status(AGENT_ID, "failed", "חסרה ספריית playwright (להריץ setup\\install.ps1)")
        return 1

    with sync_playwright() as p:
        try:
            browser = p.chromium.connect_over_cdp(f"http://127.0.0.1:{cfg['cdp_port']}", timeout=15000)
        except Exception:
            set_status(AGENT_ID, "stuck", "נתקע: כרום של הסוכנים לא פתוח",
                       need="להריץ browser\\start_chrome.ps1 (או להפעיל מחדש את המחשב)")
            write_json(STATE_DIR / "browser.json", {"checked": iso(), "chrome": False, "sites": {}})
            return 1
        context = browser.contexts[0] if browser.contexts else browser.new_context()
        for site in cfg.get("login_checks", []):
            page = context.new_page()
            ok, url = None, ""
            try:
                page.goto(site["url"], wait_until="domcontentloaded", timeout=45000)
                time.sleep(site.get("settle_seconds", 6))  # let redirects finish, human pace
                url = page.url
                ok = not any(m in url for m in site.get("logged_out_if_url_contains", []))
                sel = site.get("logged_out_if_selector")
                if ok and sel and page.locator(sel).count() > 0:
                    ok = False
            except Exception as e:
                url = f"error: {e.__class__.__name__}"
                ok = None  # unknown – not reported as logged out
            finally:
                page.close()
            result["sites"][site["name"]] = {"ok": ok, "url": url[:200]}
        result["chrome"] = True

    write_json(STATE_DIR / "browser.json", result)
    bad = [k for k, v in result["sites"].items() if v["ok"] is False]
    if bad:
        set_status(AGENT_ID, "stuck", "נתקע: מנותק מ-" + ", ".join(bad),
                   need="לפתוח את כרום של הסוכנים ולהתחבר ל-" + ", ".join(bad) + " עם 'זכור אותי'")
    else:
        set_status(AGENT_ID, "done", "כל ההתחברויות תקינות")
    return 0


if __name__ == "__main__":
    sys.exit(main())
