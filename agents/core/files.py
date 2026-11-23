"""File helpers for agents that work in the browser.

    python core/files.py latest-download --since-min 10 --to output/product-editor/x/ [--count 2] [--ext .png .jpg]
        Move the newest file(s) the agents' Chrome downloaded (e.g. a Gemini
        image) into the output folder. Prints the new paths, one per line.
        Fails (exit 1) when nothing new arrived – no "Save as" guessing.

    python core/files.py wait-download --timeout-min 5 --to <dir> [--ext ...]
        Same, but waits until a finished download appears.
"""
from __future__ import annotations

import argparse
import os
import shutil
import sys
import time
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, load_config  # noqa: E402

PARTIAL = (".crdownload", ".tmp", ".part")


def downloads_dir() -> Path:
    return Path(load_config()["browser"]["downloads_dir"])


def recent(since_min: float, exts: list[str] | None) -> list[Path]:
    d = downloads_dir()
    if not d.exists():
        return []
    cutoff = time.time() - since_min * 60
    files = [p for p in d.iterdir() if p.is_file() and p.stat().st_mtime >= cutoff
             and not p.name.endswith(PARTIAL)]
    if exts:
        files = [p for p in files if p.suffix.lower() in exts]
    return sorted(files, key=lambda p: p.stat().st_mtime, reverse=True)


def move(files: list[Path], to: str) -> list[Path]:
    target = Path(to) if os.path.isabs(to) else ROOT / to
    target.mkdir(parents=True, exist_ok=True)
    out = []
    for f in files:
        dst = target / f.name
        i = 1
        while dst.exists():
            dst = target / f"{f.stem}-{i}{f.suffix}"
            i += 1
        shutil.move(str(f), dst)
        out.append(dst)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("latest-download", "wait-download"):
        p = sub.add_parser(name)
        p.add_argument("--to", required=True)
        p.add_argument("--count", type=int, default=1)
        p.add_argument("--ext", nargs="*")
        if name == "latest-download":
            p.add_argument("--since-min", type=float, default=10)
        else:
            p.add_argument("--timeout-min", type=float, default=5)
    a = ap.parse_args()
    exts = [e.lower() if e.startswith(".") else "." + e.lower() for e in (a.ext or [])] or None

    if a.cmd == "latest-download":
        files = recent(a.since_min, exts)[: a.count]
    else:
        start = time.time()
        files = []
        while time.time() - start < a.timeout_min * 60:
            files = recent((time.time() - start) / 60 + 0.1, exts)[: a.count]
            if len(files) >= a.count:
                time.sleep(2)  # let the file finish writing
                break
            time.sleep(3)
    if not files:
        print("NO NEW DOWNLOAD", file=sys.stderr)
        return 1
    for p in move(files, a.to):
        print(p.relative_to(ROOT).as_posix() if str(p).startswith(str(ROOT)) else p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
