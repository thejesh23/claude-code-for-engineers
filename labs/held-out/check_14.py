import re

from helpers import HIDDEN, Check, run_pytest


def check(work):
    out = []
    spec = work / "SPEC.md"
    if not spec.is_file():
        out.append(Check("SPEC.md exists", False, "Plan first. Have Claude interview you, then write SPEC.md."))
    else:
        text = spec.read_text(encoding="utf-8")
        low = text.lower()
        steps = len(re.findall(r"^\s*\d+\.\s+\S", text, re.M))
        out += [
            Check("SPEC.md says what is out of scope", "out of scope" in low, 'Add an "Out of scope" section. It is what stops a feature growing.'),
            Check("SPEC.md says what done means", "done when" in low or "definition of done" in low, 'Add a "Done when" section a test could check.'),
            Check("SPEC.md has at least three numbered steps", steps >= 3, f"Found {steps}. Steps small enough to review one at a time."),
            Check(
                "SPEC.md covers the unknown-member case", "unknown" in low or "no member" in low or "not a member" in low,
                "What happens for a name that is not in the ledger? The product owner had an answer.",
            ),
        ]  # fmt: skip
    out.append(
        Check(
            "tests/test_statement.py exists",
            (work / "tests" / "test_statement.py").is_file(),
            "The feature needs its own tests.",
        )
    )
    ok, tail = run_pytest(work / "tests", work)
    out.append(Check("The project's own tests pass, yours included", ok, tail))
    ok, tail = run_pytest(HIDDEN / "test_14.py", work)
    out.append(Check(
        "Held-out cases pass (the product owner's answers)", ok,
        "Something differs from what the product owner said: an unknown member, someone who only paid,\n"
        "the exit code, or where the error is printed. Those answers are in the exercise page.\n" + tail,
    ))  # fmt: skip
    return out
