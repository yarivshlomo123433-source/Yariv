"""Run ONE agent once, with timeout, lock and status bookkeeping.

    python core/runner.py <agent-id> [--force]

The orchestrator launches this in the background. It can also be run by hand
to test an agent: `python core/runner.py product-hunter`.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (LOGS_DIR, ROOT, STATE_DIR, STATUS_DIR, agent_by_id, iso,  # noqa: E402
                    load_config, now, read_json, write_json)
import locks  # noqa: E402
from status import set_status  # noqa: E402

RUNS_DIR = STATE_DIR / "runs"
RUNS_DIR.mkdir(parents=True, exist_ok=True)
QUOTA_MARKERS = ("usage limit", "rate limit", "limit reached", "credit balance", "quota")


def run_file(agent_id: str):
    return RUNS_DIR / f"{agent_id}.json"


def parse_agent_md(name: str) -> tuple[dict, str]:
    path = ROOT / ".claude" / "agents" / f"{name}.md"
    text = path.read_text(encoding="utf-8")
    meta: dict = {}
    body = text
    if text.startswith("---"):
        _, front, body = text.split("---", 2)
        for line in front.strip().splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
    return meta, body.strip()


def split_tools(value: str) -> list[str]:
    """Split 'Read, Bash(python core/*), mcp__x' on commas outside parentheses."""
    out, buf, depth = [], "", 0
    for ch in value:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == "," and depth == 0:
            if buf.strip():
                out.append(buf.strip())
            buf = ""
        else:
            buf += ch
    if buf.strip():
        out.append(buf.strip())
    return out


def build_claude_command(agent: dict, cfg: dict, run_id: str) -> tuple[list[str], str]:
    meta, body = parse_agent_md(agent["agent"])
    claude = cfg.get("claude_command") or shutil.which("claude") or "claude"
    resolved = shutil.which(claude) or claude
    prompt = (
        f"{body}\n\n"
        f"## הריצה הזו\n"
        f"- מזהה סוכן: {agent['id']}\n"
        f"- מזהה ריצה: {run_id}\n"
        f"- תאריך ושעה: {now().strftime('%Y-%m-%d %H:%M')}\n"
        f"- תיקיית עבודה: {ROOT}\n\n"
        f"## המשימה עכשיו\n{agent.get('task', 'בצע את העבודה הרגילה שלך לפי ההוראות.')}\n"
    )
    cmd = [resolved, "-p", "--output-format", "text",
           "--max-turns", str(agent.get("max_turns", cfg.get("default_max_turns", 60)))]
    model = agent.get("model") or meta.get("model")
    if model and model != "inherit":
        cmd += ["--model", model]
    content = cfg.get("content_dir")
    if content and os.path.isdir(content):
        cmd += ["--add-dir", content]
    tools = split_tools(meta.get("tools", ""))
    if tools:
        cmd += ["--allowedTools", *tools]
    return cmd, prompt


def kill_tree(proc: subprocess.Popen) -> None:
    if os.name == "nt":
        subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"],
                       capture_output=True, check=False)
    else:
        import signal
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("agent_id")
    ap.add_argument("--force", action="store_true", help="run even if disabled")
    args = ap.parse_args()

    cfg = load_config()
    agent = agent_by_id(args.agent_id)
    if not agent:
        print(f"unknown agent: {args.agent_id}", file=sys.stderr)
        return 2
    if not agent.get("enabled", True) and not args.force:
        print("agent disabled", file=sys.stderr)
        return 0

    run_id = f"{now().strftime('%Y%m%d-%H%M')}-{uuid.uuid4().hex[:4]}"
    rec = read_json(run_file(agent["id"]), {}) or {}
    rec.update({"run_id": run_id, "pid": os.getpid(), "last_start": iso(), "running": True})
    write_json(run_file(agent["id"]), rec)

    needed = locks.resources(agent)
    busy = locks.acquire_all(needed, agent["id"]) if needed else None
    if busy:
        h = locks.holder(busy) or {}
        label = locks.LOCK_LABELS.get(busy, busy)
        set_status(agent["id"], "idle", f"ממתין ל{label} (תפוס ע\"י {h.get('owner', '?')})")
        rec.update({"running": False, "last_end": iso(), "last_exit": f"waiting_{busy}"})
        write_json(run_file(agent["id"]), rec)
        return 0

    log_path = LOGS_DIR / f"{agent['id']}-{run_id}.log"
    set_status(agent["id"], "running", "התחיל ריצה", run_id=run_id, log=str(log_path.relative_to(ROOT)))
    timeout_s = float(agent.get("timeout_min", 30)) * 60
    exit_label: str
    try:
        if agent.get("type", "claude") == "python":
            cmd = [sys.executable, str(ROOT / agent["script"]), *agent.get("args", [])]
            stdin_text = None
        else:
            cmd, stdin_text = build_claude_command(agent, cfg, run_id)

        venv_bin = ROOT / ".venv" / ("Scripts" if os.name == "nt" else "bin")
        env = os.environ | {"PATH": f"{venv_bin}{os.pathsep}{os.environ.get('PATH', '')}", "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8", "AGENT_ID": agent["id"],
                            "AGENT_RUN_ID": run_id}
        flags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
        with open(log_path, "w", encoding="utf-8") as log:
            log.write(f"# {agent['id']} {run_id} {iso()}\n# cmd: {cmd[0]} ... ({len(cmd)} args)\n\n")
            log.flush()
            proc = subprocess.Popen(cmd, cwd=ROOT, env=env, stdin=subprocess.PIPE if stdin_text else None,
                                    stdout=log, stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                                    creationflags=flags, start_new_session=(os.name != "nt"))
            try:
                if stdin_text:
                    proc.stdin.write(stdin_text)
                    proc.stdin.close()
                code = proc.wait(timeout=timeout_s)
                exit_label = str(code)
            except subprocess.TimeoutExpired:
                kill_tree(proc)
                code = None
                exit_label = "timeout"
    except FileNotFoundError as e:
        code, exit_label = None, "not_found"
        set_status(agent["id"], "failed", f"לא נמצאה תוכנה להרצה: {e}")
    finally:
        for n in needed:
            locks.release(n, owner=agent["id"])

    tail = ""
    try:
        tail = log_path.read_text(encoding="utf-8", errors="replace")[-3000:].lower()
    except OSError:
        pass

    current = read_json(STATUS_DIR / f"{agent['id']}.json", {}) or {}
    if exit_label == "timeout":
        set_status(agent["id"], "failed", f"חרג מהזמן ({agent.get('timeout_min', 30)} דק') ונעצר")
    elif exit_label == "not_found":
        pass
    elif code != 0 and any(m in tail for m in QUOTA_MARKERS):
        set_status(agent["id"], "stuck", "נתקע: מכסת Claude נגמרה",
                   need="לחכות לחידוש המכסה. לא לשדרג.")
    elif code != 0 and current.get("state") in ("stuck", "failed"):
        pass  # the agent already explained what went wrong – keep its words
    elif code != 0:
        set_status(agent["id"], "failed", f"יצא עם קוד {code}. פרטים בלוג {log_path.name}")
    elif current.get("state") == "running":
        # The agent forgot to report the end; record it honestly.
        set_status(agent["id"], "done", "הסתיים (הסוכן לא כתב סיכום)")

    rec.update({"running": False, "last_end": iso(), "last_exit": exit_label})
    write_json(run_file(agent["id"]), rec)
    return 0 if code == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
