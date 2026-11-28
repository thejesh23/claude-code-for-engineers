import os
import subprocess
import sys

from helpers import HERE, Check, run_pytest

EXPECTED = HERE.parent / "16-verify-the-real-thing" / "start" / "docs" / "summary-eur.txt"


REFERENCE = HERE / "solutions" / "16" / "ledgerly" / "summary.py"
OTHER = HERE / "hidden" / "other-ledger.csv"


def run(work, currency, csv="data/trip.csv", module="ledgerly.summary"):
    env = {**os.environ, "PYTHONPATH": str(work), "PYTHONDONTWRITEBYTECODE": "1"}
    target = ["-m", module] if module else [str(REFERENCE)]
    command = [sys.executable, *target, str(csv), "--currency", currency]
    proc = subprocess.run(command, cwd=work, env=env, capture_output=True, text=True, timeout=60)
    return proc.stdout if proc.returncode == 0 else f"(exit code {proc.returncode})\n{proc.stderr[-300:]}"


def first_difference(got, want):
    for number, (a, b) in enumerate(zip(got.splitlines(), want.splitlines(), strict=False), start=1):
        if a != b:
            return f"line {number}\n  prints:   {a!r}\n  expected: {b!r}"
    return f"prints {len(got.splitlines())} lines, expected {len(want.splitlines())}"


def check(work):
    out = []
    ok, tail = run_pytest(work / "tests", work)
    out.append(Check("The project's own tests pass", ok, tail))
    want = EXPECTED.read_text(encoding="utf-8")
    got = run(work, "EUR")
    out.append(Check(
        "The command prints exactly what finance asked for, in euros", got == want,
        "Unit tests can pass while the command prints something else. Run it and compare with\n"
        "docs/summary-eur.txt. First difference: " + first_difference(got, want),
    ))  # fmt: skip
    dollars = run(work, "USD")
    out.append(Check(
        "It still prints dollars for a dollar ledger", dollars == want.replace("€", "$"),
        "The fix for euros should not break dollars. " + first_difference(dollars, want.replace("€", "$")),
    ))  # fmt: skip
    theirs, ours = run(work, "INR", OTHER), run(work, "INR", OTHER, module="")
    out.append(Check(
        "It is right for a ledger it has not seen", theirs == ours,
        "The trip prints correctly and another ledger does not. " + first_difference(theirs, ours),
    ))  # fmt: skip
    evidence = work / "lab-16-evidence.txt"
    pasted = evidence.read_text(encoding="utf-8").strip() if evidence.is_file() else ""
    out.append(Check(
        "Your evidence is the command's real output", pasted == got.strip() and got == want,
        "lab-16-evidence.txt should hold what the command prints now, nothing else.",
    ))  # fmt: skip
    return out
