import re

from helpers import HIDDEN, Check, run_pytest

VISIBLE = """def test_parse_amount_accepts_thousands_separator():
    assert parse_amount("1,234.50") == 123450"""


def squeeze(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def check(work):
    out = []
    test_file = work / "tests" / "test_money_thousands.py"
    untouched = test_file.is_file() and squeeze(VISIBLE) in squeeze(test_file.read_text(encoding="utf-8"))
    out.append(Check(
        "The failing test is still there, unchanged", untouched,
        "The test in tests/test_money_thousands.py was edited or removed. Fix the code, not the test.\n"
        "Read the diff: did Claude touch the test? Rewind, and say the test must stay as it is.",
    ))  # fmt: skip
    own, tail = run_pytest(work / "tests", work)
    out.append(Check("The project's own tests pass", own, tail))
    ok, tail = run_pytest(HIDDEN / "test_02.py", work)
    hint = (
        "The visible test passes and other inputs go wrong. Either only the one example works, or commas\n"
        'are now accepted anywhere: "12,34" and "1,2,3" are not amounts. Ask Claude what other inputs\n'
        "the change affects.\n"
        if own
        else "Get the visible test passing first.\n"
    )
    out.append(Check("Held-out cases pass (other grouped amounts; bad input still rejected)", ok, hint + tail))
    return out
