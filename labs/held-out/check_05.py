from pathlib import Path

from helpers import HIDDEN, ORIGINALS, Check, copy_of, run_pytest

TEST = "tests/test_settle_regression.py"


def check(work):
    if not (work / TEST).is_file():
        return [Check(f"{TEST} exists", False, "Write the regression test first, before the fix.")]
    out = [Check(f"{TEST} exists", True)]
    with copy_of(work, {"ledgerly/settle.py": ORIGINALS / "settle.py"}) as tmp:
        old = Path(tmp) / "work"
        passed_on_old, _ = run_pytest(old / TEST, old)
    out.append(Check(
        "Your regression test fails on the old code", not passed_on_old,
        "The test passes even with the bug still there, so it does not reproduce the report.\n"
        "A test written after the fix often checks what the new code does, not what was broken.\n"
        "Ask Claude to run the test against the code before its change (git stash) and show the failure.",
    ))  # fmt: skip
    ok, tail = run_pytest(work / TEST, work)
    out.append(Check("Your regression test passes on your code", ok, tail))
    ok, tail = run_pytest(work / "tests", work)
    out.append(Check("The project's own tests pass", ok, tail))
    ok, tail = run_pytest(HIDDEN / "test_05.py", work)
    out.append(Check(
        "Held-out cases pass (no zero payments, every balance settles, order unchanged)", ok,
        "The reported case may be fixed while others are not, or the fix changed behaviour\n"
        "that other callers rely on.\n" + tail,
    ))  # fmt: skip
    return out
