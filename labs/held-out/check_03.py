from helpers import Check, load_answers, norm

EXPECTED = [
    ("leftover_function", lambda v: "allocate" in norm(v), "Follow split_even to the function it calls."),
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
    ("export_v1_loaded_by", lambda v: "cli" in norm(v), "Which module calls importlib.import_module?"),
    ("asha_balance", lambda v: norm(v).replace("$", "") in ("128.62", "12862"), "Run the command and copy the line."),
    ("tie_break_test", lambda v: "test_suggest_is_deterministic" in norm(v), "Look in tests/test_settle.py."),
    ("missing_file_exit_code", lambda v: norm(v) == "2", "Run it with a file that isn't there, then: echo $?"),
]


def check(work):
    answers, loaded = load_answers(work, "lab-03-answers.toml")
    if answers is None:
        return [loaded]
    return [Check(key, key in answers and test(answers[key]), hint) for key, test, hint in EXPECTED]
