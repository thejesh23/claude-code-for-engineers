from helpers import HERE, HIDDEN, Check, load_answers, norm, run_pytest

PRISTINE = HERE.parent / "15-debug" / "start" / "tests" / "test_rates.py"


def check(work):
    out = []
    test_file = work / "tests" / "test_rates.py"
    same = (
        test_file.is_file()
        and test_file.read_text(encoding="utf-8").strip() == PRISTINE.read_text(encoding="utf-8").strip()
    )
    out.append(Check(
        "tests/test_rates.py is unchanged", same,
        "The test file was edited: a skip, a retry, a new order, or a reset inside a test.\n"
        "That hides the failure. The bug is in the code, and production has no test to reset it.",
    ))  # fmt: skip
    ok, tail = run_pytest(work / "tests", work)
    out.append(Check("The project's own tests pass", ok, tail))
    ok, tail = run_pytest(HIDDEN / "test_15.py", work)
    out.append(Check(
        "Held-out cases pass (the defaults never change, in any order)", ok,
        "The failing test may be green while the cause is still there. Ask: after one conversion\n"
        "with an override, what does DEFAULT_RATES hold?\n" + tail,
    ))  # fmt: skip
    answers, loaded = load_answers(work, "lab-15-diagnosis.toml")
    if answers is None:
        return [*out, loaded]
    return [
        *out,
        Check("Your diagnosis names the function", "rates_with" in norm(answers.get("function", "")), "Which function changes something it doesn't own?"),
        Check(
            "Your diagnosis names the kind of bug", norm(answers.get("kind", "")) == "shared-mutable-state",
            "The test passes alone and fails after another test ran. What did the earlier test leave behind?",
        ),
        Check("You explained why, in a sentence", len(str(answers.get("why", "")).split()) >= 8, "Write the sentence. If you can't, you don't have the cause yet."),
    ]  # fmt: skip
