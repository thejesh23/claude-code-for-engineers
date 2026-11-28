import json
import os
import re
import subprocess

from helpers import Check


def run_hook(command, work, file_path):
    payload = {
        "session_id": "lab",
        "cwd": str(work),
        "hook_event_name": "PreToolUse",
        "tool_name": "Edit",
        "tool_input": {"file_path": str(work / file_path), "old_string": "a", "new_string": "b"},
    }
    env = {**os.environ, "CLAUDE_PROJECT_DIR": str(work)}
    try:
        return subprocess.run(
            ["bash", "-c", command],
            input=json.dumps(payload),
            cwd=work,
            env=env,
            capture_output=True,
            text=True,
            timeout=30,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None


def commands(settings, event, tool=None):
    found = []
    for group in settings.get("hooks", {}).get(event, []):
        matcher = group.get("matcher", "")
        if tool and matcher not in ("", "*") and not re.fullmatch(matcher, tool):
            continue
        found += [h.get("command", "") for h in group.get("hooks", []) if h.get("type") == "command"]
    return found


def check(work):
    path = work / ".claude" / "settings.json"
    if not path.is_file():
        return [Check(".claude/settings.json exists", False, "Create practice/ledgerly/.claude/settings.json.")]
    try:
        settings = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        return [Check(".claude/settings.json is valid JSON", False, str(error))]
    out = [Check(".claude/settings.json is valid JSON", True)]

    deny = settings.get("permissions", {}).get("deny", [])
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
        blocked = [run_hook(c, work, "migrations/001_init.sql") for c in both]
        allowed = [run_hook(c, work, "ledgerly/money.py") for c in both]
        out.append(Check(
            "The hook blocks an edit under migrations/ (exit code 2, reason on stderr)",
            any(p is not None and p.returncode == 2 and p.stderr.strip() for p in blocked),
            "The check sent your hook an Edit of migrations/001_init.sql on stdin. It must exit 2\n"
            "and print the reason to stderr. Is the script executable? Does it read .tool_input.file_path?",
        ))  # fmt: skip
        out.append(Check(
            "The hook lets other edits through (exit code 0)",
            all(p is not None and p.returncode == 0 for p in allowed),
            "An Edit of ledgerly/money.py must exit 0. A hook that blocks everything teaches people to turn it off.",
        ))  # fmt: skip
    stops = commands(settings, "Stop")
    out.append(Check(
        "A Stop hook runs the tests and can block", any("pytest" in c and "2" in c for c in stops),
        'Something like: "uv run pytest -q 1>&2 || exit 2". Exit code 2 is what blocks the stop.',
    ))  # fmt: skip
    mode = settings.get("permissions", {}).get("defaultMode", "")
    out.append(
        Check(
            "The project doesn't switch permission checks off",
            mode != "bypassPermissions",
            "Remove defaultMode: bypassPermissions.",
        )
    )
    return out
