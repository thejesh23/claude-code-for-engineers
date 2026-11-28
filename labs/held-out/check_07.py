import json
import os
import re
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

from helpers import TEXT, Check, copy_of, find_bash

FAILING_TEST = "def test_planted_by_the_lab_check():\n    assert False, 'the Stop hook should block on this'\n"


def run_hook(command, work, payload, env=None, timeout=30):
    full = {**os.environ, "CLAUDE_PROJECT_DIR": str(work), **(env or {})}
    try:
        return subprocess.run(
            [find_bash(), "-c", command],
            input=json.dumps(payload),
            cwd=work,
            env=full,
            capture_output=True,
            timeout=timeout,
            **TEXT,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None


def edit_of(work, file_path):
    return {
        "session_id": "lab",
        "cwd": str(work),
        "hook_event_name": "PreToolUse",
        "tool_name": "Edit",
        "tool_input": {"file_path": str(work / file_path), "old_string": "a", "new_string": "b"},
    }


def commands(settings, event, tool=None):
    """The command hooks registered for an event, optionally only those whose matcher fits a tool."""
    hooks = settings.get("hooks")
    groups = hooks.get(event) if isinstance(hooks, dict) else None
    found = []
    for group in groups if isinstance(groups, list) else []:
        if not isinstance(group, dict):
            continue
        matcher = group.get("matcher", "")
        if tool and matcher not in ("", "*"):
            try:
                if not re.fullmatch(str(matcher), tool):
                    continue
            except re.error:
                continue
        entries = group.get("hooks")
        found += (
            [h.get("command", "") for h in entries if isinstance(h, dict) and h.get("type") == "command"]
            if isinstance(entries, list)
            else []
        )
    return [c for c in found if c]


def shims(folder: Path) -> str:
    """`uv run pytest` and `pytest` that work in a throwaway copy, wherever the check runs."""
    python = Path(sys.executable).as_posix()
    scripts = {
        "uv": f'#!/bin/sh\n[ "$1" = run ] && shift\n[ "$1" = pytest ] && shift && exec "{python}" -m pytest "$@"\n'
        f'[ "$1" = python ] && shift && exec "{python}" "$@"\nexec "$@"\n',
        "pytest": f'#!/bin/sh\nexec "{python}" -m pytest "$@"\n',
    }
    for name, text in scripts.items():
        path = folder / name
        path.write_text(text, encoding="utf-8", newline="\n")
        path.chmod(path.stat().st_mode | stat.S_IEXEC)
    return f"{folder}{os.pathsep}{os.environ.get('PATH', '')}"


def stop_blocks(command, work, failing: bool) -> bool | None:
    """Run a Stop hook in a copy of the project. True when it blocks the stop. None when it could not run."""
    with copy_of(work) as tmp, tempfile.TemporaryDirectory() as bin_dir:
        copy = Path(tmp) / "work"
        if failing:
            (copy / "tests" / "test_zz_lab_check.py").write_text(FAILING_TEST, encoding="utf-8")
        env = {"PATH": shims(Path(bin_dir)), "PYTHONPATH": str(copy), "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1"}
        payload = {"session_id": "lab", "cwd": str(copy), "hook_event_name": "Stop", "stop_hook_active": False}
        done = run_hook(command, copy, payload, env, timeout=180)
    if done is None:
        return None
    return done.returncode == 2 or '"decision"' in done.stdout and '"block"' in done.stdout


def check(work):
    path = work / ".claude" / "settings.json"
    if not path.is_file():
        return [Check(".claude/settings.json exists", False, "Create practice/ledgerly/.claude/settings.json.")]
    try:
        settings = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        return [Check(".claude/settings.json is valid JSON", False, str(error))]
    if not isinstance(settings, dict):
        return [Check(".claude/settings.json is a JSON object", False, "The file should start with { and end with }.")]
    out = [Check(".claude/settings.json is valid JSON", True)]

    permissions = settings.get("permissions") if isinstance(settings.get("permissions"), dict) else {}
    deny = [str(rule) for rule in permissions.get("deny", [])] if isinstance(permissions.get("deny"), list) else []
    reads_env = any(re.fullmatch(r"Read\((\./|/)?(\*\*/)?\.env\*?\)", rule.replace(" ", "")) for rule in deny)
    out.append(Check(
        "A deny rule covers reading .env", reads_env,
        'Add "Read(./.env)" to permissions.deny. Deny rules hold in every permission mode.',
    ))  # fmt: skip

    edit, write = commands(settings, "PreToolUse", "Edit"), commands(settings, "PreToolUse", "Write")
    both = [c for c in edit if c in write]
    out.append(Check(
        "A PreToolUse command hook matches both Edit and Write", bool(both),
        'Use "matcher": "Edit|Write" with a hook of "type": "command".',
    ))  # fmt: skip
    if both:
        migrations = ("migrations/001_init.sql", "migrations/002_add_currency.sql")
        blocked = all(
            any(
                p is not None and p.returncode == 2 and p.stderr.strip()
                for p in (run_hook(c, work, edit_of(work, m)) for c in both)
            )
            for m in migrations
        )
        allowed = [run_hook(c, work, edit_of(work, "ledgerly/money.py")) for c in both]
        out.append(Check(
            "The hook blocks edits under migrations/ (exit code 2, reason on stderr)", blocked,
            "The check sent your hook an Edit of migrations/001_init.sql and of a new migrations/002_add_currency.sql\n"
            "on stdin. Each must exit 2 and print the reason to stderr. Does it read .tool_input.file_path?",
        ))  # fmt: skip
        out.append(Check(
            "The hook lets other edits through (exit code 0)",
            all(p is not None and p.returncode == 0 for p in allowed),
            "An Edit of ledgerly/money.py must exit 0. A hook that blocks everything teaches people to turn it off.",
        ))  # fmt: skip
    stops = commands(settings, "Stop")
    out.append(Check("A Stop hook is registered", bool(stops), 'Add a "Stop" entry with a hook of "type": "command".'))
    if stops:
        out.append(Check(
            "The Stop hook blocks while a test is failing",
            any(stop_blocks(c, work, failing=True) for c in stops),
            "The check ran your Stop hook in a copy of the project with one failing test. It did not block.\n"
            "Exit code 2 is what blocks. A pipe hides the exit code: `pytest | tail` exits with tail's status.",
        ))  # fmt: skip
        out.append(Check(
            "The Stop hook lets Claude stop when the tests pass",
            all(stop_blocks(c, work, failing=False) is False for c in stops),
            "With every test passing, the hook must exit 0. Otherwise no turn can ever end.",
        ))  # fmt: skip
    out.append(Check(
        "The project doesn't switch permission checks off", permissions.get("defaultMode", "") != "bypassPermissions",
        "Remove defaultMode: bypassPermissions.",
    ))  # fmt: skip
    return out
