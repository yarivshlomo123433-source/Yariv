"""Prepare the agents' fixed Chrome profile BEFORE Chrome starts:
downloads go straight to the agents' downloads folder – no "Save as" window.

Chrome rewrites Preferences when it exits, so this only runs while Chrome
(with this profile) is closed. start_chrome.ps1 calls it.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "core"))
from common import load_config  # noqa: E402


def main() -> None:
    cfg = load_config()["browser"]
    profile = Path(cfg["profile_dir"])
    downloads = Path(cfg["downloads_dir"])
    downloads.mkdir(parents=True, exist_ok=True)
    prefs_path = profile / "Default" / "Preferences"
    prefs_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        prefs = json.loads(prefs_path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        prefs = {}

    prefs.setdefault("download", {}).update({
        "default_directory": str(downloads),
        "prompt_for_download": False,
        "directory_upgrade": True,
    })
    prefs.setdefault("savefile", {})["default_directory"] = str(downloads)
    content = prefs.setdefault("profile", {}).setdefault("default_content_setting_values", {})
    content["automatic_downloads"] = 1  # allow several files from one site without asking
    prefs.setdefault("profile", {})["exit_type"] = "Normal"  # no "restore pages?" bubble
    prefs_path.write_text(json.dumps(prefs, ensure_ascii=False), encoding="utf-8")
    print(f"profile ready: {profile}\ndownloads -> {downloads}")


if __name__ == "__main__":
    main()
