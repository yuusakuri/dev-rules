"""
Save timing.json for runs that were executed by Codex subagents.

Codex does not report token usage in the completion notification, but records
it in the session files under $CODEX_HOME/sessions. aggregate_benchmark.py calls
this module when it runs inside a Codex session.
"""

from __future__ import annotations

import json
import os
import re
import unicodedata
from datetime import datetime
from pathlib import Path


def read_subagent(session_file: Path, parent_id: str) -> tuple[str, dict] | None:
    """Return (tool call inputs, timing) of a completed subagent of parent_id."""
    with open(session_file, encoding="utf-8") as f:
        meta = json.loads(f.readline())["payload"]
        source = meta.get("source")
        subagent = source.get("subagent") if isinstance(source, dict) else None
        spawn = subagent.get("thread_spawn") if isinstance(subagent, dict) else None
        if not spawn or spawn.get("parent_thread_id") != parent_id:
            return None

        # A forked session starts with a copy of its parent's turns. Skip them.
        created_at = int(datetime.fromisoformat(meta["timestamp"][:19] + "+00:00").timestamp())
        calls = []
        tokens = duration_ms = 0
        running = False
        for line in f:
            event = json.loads(line).get("payload", {})
            kind = event.get("type")
            if kind == "task_started":
                running = event.get("started_at", 0) >= created_at
            elif not running:
                continue
            elif kind == "task_complete":
                running = False
                duration_ms += event.get("duration_ms") or 0
            elif kind == "token_count" and event.get("info"):
                tokens = event["info"]["total_token_usage"]["total_tokens"]
            elif kind in ("custom_tool_call", "function_call"):
                calls.append(str(event.get("input") or event.get("arguments")))

    if running or not duration_ms or not tokens:
        return None
    return unicodedata.normalize("NFC", "\n".join(calls)), {
        "total_tokens": tokens,
        "duration_ms": duration_ms,
        "total_duration_seconds": round(duration_ms / 1000, 1),
    }


def save_codex_timing(run_dirs: list[Path]) -> None:
    """Write timing.json to each run directory that has none, if its subagent is found."""
    parent_id = os.environ.get("CODEX_THREAD_ID")
    if not parent_id or all((d / "timing.json").exists() for d in run_dirs):
        return

    # <workspace>/<iteration>/<eval>/<config>/<run> identifies a run within one session
    outputs = {
        d: re.compile(
            r"(?<![\w.-])"
            + re.escape(unicodedata.normalize("NFC", "/".join(d.resolve().parts[-5:])))
            + "/outputs"
        )
        for d in run_dirs
    }
    timings = {}
    codex_home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    # File names start with the creation time, so a rerun replaces an earlier run
    for session_file in sorted(codex_home.glob("sessions/*/*/*/rollout-*.jsonl"), key=lambda p: p.name):
        try:
            found = read_subagent(session_file, parent_id)
        except (OSError, ValueError, KeyError, AttributeError, TypeError):
            continue
        if not found:
            continue
        calls, timing = found
        matches = [d for d, pattern in outputs.items() if pattern.search(calls)]
        # Skip graders, and agents that touched several runs
        if len(matches) == 1 and "grading.json" not in calls:
            timings[matches[0]] = timing

    for run_dir, timing in timings.items():
        path = run_dir / "timing.json"
        if not path.exists():
            path.write_text(json.dumps(timing, indent=2) + "\n")
