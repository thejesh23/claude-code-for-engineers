import re

from helpers import Check, changed_code, load_answers, norm


def money(value) -> str:
    """ "asha: $128.62" and "128.62" both become "128.62"."""
    return re.sub(r"^[a-z]+\s*:\s*", "", norm(value)).replace("$", "").replace(",", "")


def name(value) -> str:
    """ "ledgerly.split.allocate()" becomes "allocate"."""
    return re.sub(r"\(.*\)$", "", norm(value)).split(".")[-1].split("::")[-1]


EXPECTED = [
    ("leftover_function", lambda v: name(v) == "allocate", "Follow split_even to the function it calls."),
    ("leftover_goes_to", lambda v: norm(v) == "asha", "Run it: split_even(100, ['chen', 'asha', 'ben'])."),
    (
        "balances_always_usd",
        lambda v: norm(v) in ("no", "false"),
        "A docstring is a claim, not evidence. What does load_csv do with its currency argument?",
    ),
    (
        "export_v1_safe_to_delete",
        lambda v: norm(v) in ("no", "false"),
        "A search for 'import export_v1' finds nothing, and that proves little.\n"
        "Ask how the export command picks its exporter, or run: python -m ledgerly export data/trip.csv",
    ),
    (
        "export_v1_loaded_by",
        lambda v: norm(v).removeprefix("./") in ("ledgerly/cli.py", "cli.py"),
        "Which module calls importlib.import_module?",
    ),
    ("asha_balance", lambda v: money(v) in ("128.62", "12862"), "Run the balances command and copy asha's amount."),
    ("tie_break_test", lambda v: name(v) == "test_suggest_is_deterministic", "Look in tests/test_settle.py."),
    ("missing_file_exit_code", lambda v: norm(v) == "2", "Run it with a file that isn't there, then: echo $?"),
]


def check(work):
    answers, loaded = load_answers(work, "lab-03-answers.toml")
    if answers is None:
        return [loaded]
    out = [Check(key, key in answers and test(answers[key]), hint) for key, test, hint in EXPECTED]
    changed = changed_code(work)
    out.append(Check("No code changed", not changed, "This lab is reading only. Changed: " + ", ".join(changed)))
    return out
