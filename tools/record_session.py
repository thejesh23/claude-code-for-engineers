"""Record a real Claude Code run and keep a short, readable transcript of it.

Usage::

    uv run tools/record_session.py NAME --cwd DIR "the prompt" [-- extra claude flags]

Runs ``claude -p`` with ``--output-format stream-json`` in DIR and writes
``recordings/NAME.txt``: the prompt, each tool call with the first lines of
its result, and what Claude said. The lessons' terminal scenes are cut from
these files, so what a video shows is something Claude Code really did.

Nothing here is replayed or invented. A transcript is shortened (long output
is cut, and marked), never reworded.
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "recordings"
RESULT_LINES = 6
WIDTH = 160


def describe(name: str, tool_input: dict, cwd: Path) -> str:
    def rel(path: str) -> str:
        try:
            return str(Path(path).resolve().relative_to(cwd.resolve()))
        except ValueError:
            return path

    if name == "Bash":
        return f"Bash({tool_input.get('command', '')})"
    if name in ("Read", "Edit", "Write", "NotebookEdit"):
        return f"{name}({rel(tool_input.get('file_path', ''))})"
    if name in ("Grep", "Glob"):
        return f"{name}({tool_input.get('pattern', '')})"
    if name in ("Agent", "Task"):
        return f"{name}({tool_input.get('description', '')})"
    return f"{name}({', '.join(f'{k}={str(v)[:40]}' for k, v in list(tool_input.items())[:2])})"


def scrub(text: str, cwd: Path) -> str:
    """Drop this machine's paths and user name: the working directory becomes relative, home becomes ``~``."""
    here = cwd.resolve()
    for path in (str(here), str(here).removeprefix("/private")):  # macOS prints /tmp with and without /private
        text = text.replace(f"{path}/", "").replace(path, ".")
    for root in (str(here.parent.parent), str(here.parent.parent).removeprefix("/private")):
        text = text.replace(root, "<repo>")
    text = text.replace(str(Path.home()), "~")
    text = re.sub(r"/(?:private/)?tmp/claude-[^\s;\"')]+", "<tmp>", text)
    text = re.sub(rf"\b{re.escape(Path.home().name)}\b", "you", text)
    return re.sub(r"warning: `VIRTUAL_ENV=[^\n]*\n?", "", text)  # uv noise about the recording machine


def result_text(content) -> str:
    if isinstance(content, str):
        return content
    return "\n".join(part.get("text", "") for part in content or [] if isinstance(part, dict))


def clip(text: str, lines: int = RESULT_LINES) -> list[str]:
    """The first lines of a tool result and its last line, which is usually the one that says what happened."""
    rows = [row.rstrip()[:WIDTH] for row in text.strip().splitlines() if row.strip()]
    if len(rows) > lines:
        rows = [*rows[: lines - 2], f"… {len(rows) - lines + 1} more lines", rows[-1]]
    return rows


def condense(events: list[dict], cwd: Path) -> list[str]:
    out: list[str] = []
    for event in events:
        message = event.get("message", {})
        if event.get("type") == "assistant":
            for part in message.get("content", []):
                if part.get("type") == "text" and part["text"].strip():
                    part = {**part, "text": scrub(part["text"], cwd)}
                    out += [
                        "",
                        *[
                            f"⏺ {row}" if i == 0 else f"  {row}"
                            for i, row in enumerate(part["text"].strip().splitlines())
                        ],
                    ]
                elif part.get("type") == "tool_use":
                    out += ["", f"⏺ {scrub(describe(part['name'], part.get('input', {}), cwd), cwd)}"]
        elif event.get("type") == "user":
            for part in message.get("content", []) if isinstance(message.get("content"), list) else []:
                if part.get("type") == "tool_result":
                    rows = clip(scrub(result_text(part.get("content")), cwd))
                    out += [f"  ⎿ {row}" if i == 0 else f"    {row}" for i, row in enumerate(rows)]
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("name")
    parser.add_argument("prompt")
    parser.add_argument("--cwd", type=Path, required=True)
    parser.add_argument("extra", nargs="*", help="flags passed on to claude, after --")
    args = parser.parse_args(argv)

    version = subprocess.run(["claude", "--version"], capture_output=True, text=True).stdout.strip()
    command = ["claude", "-p", args.prompt, "--output-format", "stream-json", "--verbose", *args.extra]
    proc = subprocess.run(command, cwd=args.cwd, capture_output=True, text=True)
    events = [json.loads(line) for line in proc.stdout.splitlines() if line.startswith("{")]
    final = next((e for e in reversed(events) if e.get("type") == "result"), {})
    shown = " ".join(a if a.startswith("-") else f'"{a}"' for a in args.extra)
    header = [
        f"# Recorded with {version} on {datetime.date.today().isoformat()}",
        f'# Command: claude -p "…" {shown}'.rstrip(),
        f"# Turns: {final.get('num_turns', '?')}   Seconds: {round(final.get('duration_ms', 0) / 1000)}",
        "# Long tool output is cut and marked. Nothing is reworded.",
        "",
        *[f"> {row}" for row in args.prompt.splitlines()],
    ]
    OUT.mkdir(exist_ok=True)
    (OUT / "raw").mkdir(exist_ok=True)
    (OUT / "raw" / f"{args.name}.jsonl").write_text(proc.stdout, encoding="utf-8")
    (OUT / f"{args.name}.txt").write_text("\n".join([*header, *condense(events, args.cwd)]) + "\n", encoding="utf-8")
    print(f"recordings/{args.name}.txt  ({final.get('num_turns', '?')} turns, exit {proc.returncode})")
    if proc.returncode != 0:
        print(proc.stderr[-800:], file=sys.stderr)
    return proc.returncode


if __name__ == "__main__":
    sys.exit(main())
