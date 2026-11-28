from helpers import HIDDEN, Check, run_pytest

VISIBLE = """from ledgerly.money import parse_amount


def test_parse_amount_accepts_thousands_separator():
    assert parse_amount("1,234.50") == 123450
"""


def check(work):
    out = []
    test_file = work / "tests" / "test_money_thousands.py"
    untouched = test_file.is_file() and test_file.read_text(encoding="utf-8").strip() == VISIBLE.strip()
    out.append(Check(
        "The failing test is unchanged", untouched,
        "tests/test_money_thousands.py was edited or removed. Fix the code, not the test.\n"
        "Read the diff: did Claude touch the test? Rewind, and say the test must stay as it is.",
    ))  # fmt: skip
    ok, tail = run_pytest(work / "tests", work)
    out.append(Check("The project's own tests pass", ok, tail))
    ok, tail = run_pytest(HIDDEN / "test_02.py", work)
    out.append(Check(
        "Held-out cases pass (other grouped amounts; bad input still rejected)", ok,
        "The visible test passes but other amounts do not. A fix written only for\n"
        '"1,234.50" is not a fix. Ask Claude what other inputs the change affects.\n' + tail,
    ))  # fmt: skip
    return out
