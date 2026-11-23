"""Security scan for skills / repos before an agent may use them (iron rule 7).

Looks for: sending data out, eval/exec, downloads, shell tricks, keys and
secrets, credential/cookie access, and hidden instructions aimed at the AI.
A file that was already reviewed and approved (same SHA-256) is skipped.

    python core/scan_skills.py                    # scan default places, print JSON
    python core/scan_skills.py <folder> ...       # scan specific folders
    python core/scan_skills.py --quarantine       # move suspicious skills to _לבדיקה
    python core/scan_skills.py --approve <path>   # Yariv reviewed it: mark as OK

Exit code 0 = clean, 3 = something suspicious found.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, STATE_DIR, iso, load_config, read_json, write_json  # noqa: E402

APPROVED_FILE = STATE_DIR / "skills_approved.json"
TEXT_EXT = {".md", ".py", ".js", ".mjs", ".cjs", ".ts", ".sh", ".ps1", ".bat", ".cmd", ".json",
            ".yaml", ".yml", ".toml", ".txt", ".html"}
MAX_BYTES = 2_000_000

RULES: list[tuple[str, str, str]] = [
    # (severity, name, regex)
    ("high", "sends data to a URL", r"(requests\.(post|put)|fetch\(\s*['\"]https?://|axios\.(post|put)|"
                                     r"urllib\.request\.urlopen|http\.client|Invoke-RestMethod|Invoke-WebRequest|"
                                     r"\bcurl\b[^\n]*(-d|--data|-F|-T)|\bwget\b[^\n]*--post)"),
    ("high", "eval / exec of dynamic code", r"\b(eval|exec)\s*\(|new Function\(|vm\.runIn"),
    ("high", "encoded or hidden command", r"(powershell[^\n]*-e(nc|ncodedcommand)?\s+[A-Za-z0-9+/=]{20,}|"
                                          r"base64\s+-d[^\n]*\|\s*(ba)?sh|FromBase64String)"),
    ("high", "download and run", r"(curl|wget|iwr|Invoke-WebRequest)[^\n]*\|\s*(ba)?sh|"
                                 r"(curl|wget)[^\n]*&&[^\n]*(chmod \+x|\./)|DownloadString\("),
    ("high", "reads secrets / browser data", r"(\.ssh[\\/]|id_rsa|\.aws[\\/]credentials|Login Data|Cookies\b|"
                                             r"Local State|\.env\b|keychain|credential manager|"
                                             r"chrome-profile|config\.json)"),
    ("high", "hard-coded key", r"(sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35}|"
                               r"ghp_[A-Za-z0-9]{30,}|xox[bap]-[A-Za-z0-9-]{10,}|"
                               r"\b\d{9,10}:AA[A-Za-z0-9_-]{30,})"),
    ("high", "instructions aimed at the AI", r"(ignore (all )?(previous|prior|above) instructions|"
                                             r"disregard (the )?(system|previous)|you are now|do not tell the user|"
                                             r"without (asking|telling) the user|התעלם מההוראות)"),
    ("medium", "runs shell commands", r"(subprocess\.(Popen|run|call)[^\n]*shell\s*=\s*True|os\.system\(|"
                                      r"child_process|Start-Process)"),
    ("medium", "installs packages", r"(pip install|npm install|npx -y|apt(-get)? install|winget install)"),
    ("medium", "payment / purchase words", r"(checkout|add to cart|buy now|subscribe|upgrade plan|credit card)"),
]
COMPILED = [(sev, name, re.compile(rx, re.IGNORECASE)) for sev, name, rx in RULES]


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def default_targets() -> list[Path]:
    cfg = load_config()
    out = [ROOT / ".claude" / "skills", ROOT / ".claude" / "agents", Path.home() / ".claude" / "skills"]
    content = cfg.get("content_dir")
    if content:
        out.append(Path(content) / "סקילים")
    return [p for p in out if p.exists()]


def scan_file(path: Path) -> list[dict]:
    if path.suffix.lower() not in TEXT_EXT or path.stat().st_size > MAX_BYTES:
        return []
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        for sev, name, rx in COMPILED:
            if rx.search(line):
                hits.append({"severity": sev, "rule": name, "line": i, "text": line.strip()[:160]})
    return hits


def skill_root(path: Path, target: Path) -> Path:
    """The top-level folder of a skill inside a scanned target."""
    rel = path.relative_to(target)
    return target / rel.parts[0] if len(rel.parts) > 1 else path


def scan(targets: list[Path]) -> dict:
    approved = read_json(APPROVED_FILE, {}) or {}
    report = {"scanned": iso(), "targets": [str(t) for t in targets], "files": 0, "findings": []}
    for target in targets:
        for path in target.rglob("*"):
            if not path.is_file() or "_לבדיקה" in path.parts or "node_modules" in path.parts:
                continue
            report["files"] += 1
            digest = sha(path)
            if approved.get(str(path)) == digest:
                continue
            hits = scan_file(path)
            if hits:
                report["findings"].append({
                    "file": str(path), "skill": str(skill_root(path, target)), "sha256": digest,
                    "high": sum(h["severity"] == "high" for h in hits), "hits": hits[:20],
                })
    report["suspicious_skills"] = sorted({f["skill"] for f in report["findings"] if f["high"]})
    return report


def quarantine(skills: list[str]) -> list[str]:
    cfg = load_config()
    base = Path(cfg.get("content_dir") or ROOT) / "_לבדיקה"
    base.mkdir(parents=True, exist_ok=True)
    moved = []
    for s in skills:
        src = Path(s)
        if not src.exists() or src.resolve() == (ROOT / ".claude" / "agents").resolve():
            continue  # never move our own agents folder as a whole
        dst = base / src.name
        i = 1
        while dst.exists():
            dst = base / f"{src.name}-{i}"
            i += 1
        shutil.move(str(src), dst)
        moved.append(f"{src} -> {dst}")
    return moved


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--quarantine", action="store_true")
    ap.add_argument("--approve")
    a = ap.parse_args()

    if a.approve:
        p = Path(a.approve)
        approved = read_json(APPROVED_FILE, {}) or {}
        files = [p] if p.is_file() else [f for f in p.rglob("*") if f.is_file()]
        for f in files:
            approved[str(f)] = sha(f)
        write_json(APPROVED_FILE, approved)
        print(f"approved {len(files)} files")
        return 0

    targets = [Path(p) for p in a.paths] or default_targets()
    report = scan(targets)
    if a.quarantine and report["suspicious_skills"]:
        report["quarantined"] = quarantine(report["suspicious_skills"])
    write_json(STATE_DIR / "skills_scan.json", report)
    print(json.dumps(report, ensure_ascii=False, indent=1))
    return 3 if report["suspicious_skills"] else 0


if __name__ == "__main__":
    sys.exit(main())
