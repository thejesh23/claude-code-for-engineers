"""Start and check the course labs.

Usage::

    uv run tools/lab.py list
    uv run tools/lab.py start 05      # copy the lab's files into practice/ledgerly, on a new branch
    uv run tools/lab.py check 05      # run the held-out checks and print pass or fail
    uv run tools/lab.py status

A lab has the number of its lesson. ``start`` puts the brief at
``practice/ledgerly/LAB.md``, so everything Claude needs is inside the
directory you run it in. The checks live in ``labs/held-out/``, outside that
directory, the way CI or a reviewer sits outside your editor.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LABS = ROOT / "labs"
HELD_OUT = LABS / "held-out"
WORK = ROOT / "practice" / "ledgerly"
PROGRESS = ROOT / ".labs-progress.json"


def lab_dirs() -> dict[str, Path]:
    return {p.name[:2]: p for p in sorted(LABS.iterdir()) if p.is_dir() and p.name[:2].isdigit()}


def find(number: str) -> Path:
    labs = lab_dirs()
    key = number.zfill(2)
    if key not in labs:
        sys.exit(f"No lab {number}. Labs: {', '.join(labs)}")
    return labs[key]


def overlay(source: Path, target: Path, keep_answers: bool = False) -> list[str]:
    """Copy every file under ``source`` to the same place under ``target``.

    With ``keep_answers``, a ``lab-*`` answer file that already exists is left alone,
    so starting a lab twice doesn't wipe what the learner wrote.
    """
    copied = []
    for path in sorted(p for p in source.rglob("*") if p.is_file()):
        relative = path.relative_to(source)
        if keep_answers and path.name.startswith("lab-") and (target / relative).exists():
            continue
        (target / relative).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target / relative)
        copied.append(str(relative))
    return copied


def shown(path: Path) -> str:
    return str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path)


def git(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


def run_setup(lab: Path, work: Path) -> None:
    """Some labs need more than files: ``setup.py`` in the lab folder builds it (a git history, say)."""
    script = lab / "setup.py"
    if script.is_file():
        spec = importlib.util.spec_from_file_location(f"setup_{lab.name[:2]}", script)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.setup(work)


def start(number: str, here: bool, work: Path = WORK) -> int:
    lab = find(number)
    branch = f"lab-{lab.name[:2]}"
    if not here and git("rev-parse", "--is-inside-work-tree").returncode == 0:
        if git("status", "--porcelain").stdout.strip():
            print("You have uncommitted changes, probably from the last lab. Keep them on that lab's branch:")
            print('  git add -A && git commit -m "Lab work"')
            print("then run this again. Or pass --here to start the lab on the branch you are on.")
            return 1
        if git("switch", "-c", branch).returncode != 0 and git("switch", branch).returncode != 0:
            print(f"Could not switch to branch {branch}.")
            return 1
        print(f"On branch {branch}.")
    copied = overlay(lab / "start", work, keep_answers=True) if (lab / "start").is_dir() else []
    shutil.copyfile(lab / "LAB.md", work / "LAB.md")
    run_setup(lab, work)
    for name in copied:
        print(f"  added {shown(work)}/{name}")
    print(f"\nThe brief is {shown(work)}/LAB.md. Work in {shown(work)}/, then run:")
    print(f"  uv run tools/lab.py check {lab.name[:2]}")
    return 0


def load_check(number: str):
    path = HELD_OUT / f"check_{number}.py"
    spec = importlib.util.spec_from_file_location(f"check_{number}", path)
    module = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(HELD_OUT))
    spec.loader.exec_module(module)
    return module


def run_checks(number: str, work: Path = WORK) -> list:
    return load_check(number.zfill(2)).check(work)


def check(number: str, work: Path = WORK) -> int:
    lab = find(number)
    results = run_checks(lab.name[:2], work)
    for result in results:
        print(f"{'✔' if result.ok else '✘'} {result.name}")
        if not result.ok and result.hint:
            for line in result.hint.splitlines():
                print(f"    {line}")
    passed = all(r.ok for r in results)
    print(f"\nLab {lab.name[:2]}: {'PASS' if passed else 'not yet'} ({sum(r.ok for r in results)}/{len(results)})")
    progress = json.loads(PROGRESS.read_text()) if PROGRESS.is_file() else {}
    progress[lab.name[:2]] = passed
    PROGRESS.write_text(json.dumps(progress, indent=2, sort_keys=True) + "\n")
    return 0 if passed else 1


def status() -> int:
    progress = json.loads(PROGRESS.read_text()) if PROGRESS.is_file() else {}
    for number, lab in lab_dirs().items():
        mark = {True: "✔ passed", False: "✘ not yet"}.get(progress.get(number), "· not started")
        print(f"{number}  {lab.name[3:]:28} {mark}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    sub.add_parser("status")
    p_start = sub.add_parser("start")
    p_start.add_argument("number")
    p_start.add_argument("--here", action="store_true", help="stay on the current branch")
    p_check = sub.add_parser("check")
    p_check.add_argument("number")
    args = parser.parse_args(argv)
    if args.command in ("list", "status"):
        return status()
    if args.command == "start":
        return start(args.number, args.here)
    return check(args.number)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
