from pathlib import Path

from helpers import HIDDEN, ORIGINALS, Check, copy_of, run_pytest


def check(work):
    golden = work / "tests" / "test_report_golden.py"
    out = [Check(
        "tests/test_report_golden.py exists", golden.is_file(),
        "Pin the current output with characterization tests before you change anything.",
    )]  # fmt: skip
    ok, tail = run_pytest(work / "tests", work)
    out.append(Check("The project's own tests pass, yours included", ok, tail))
    if golden.is_file():
        with copy_of(work, {"ledgerly/report.py": ORIGINALS / "report_mutant.py"}) as tmp:
            changed = Path(tmp) / "work"
            still_passes, _ = run_pytest(changed / "tests" / "test_report_golden.py", changed)
        out.append(Check(
            "Your golden tests notice when the output changes", not still_passes,
            'The check renamed the "Total" label in a copy of the report, and your golden tests still passed.\n'
            "They are not comparing the output. Pin what render() prints, exactly.",
        ))  # fmt: skip
    for name, label, hint in [
        (
            "test_output_is_identical_for_every_option",
            "The report is identical to the original for 1,488 inputs",
            "Some input prints differently now. Your golden tests missed it: long notes, narrow widths,\n"
            "a settled member, --top larger than the list. Rewind to your last good commit and add that case first.",
        ),
        (
            "test_signature_is_unchanged",
            "render() takes the same arguments",
            "Keep the names and defaults: ledger, width=40, show_notes=True, top=0.",
        ),
        ("test_render_is_small_and_built_from_helpers", "Every function is short, with few branches", ""),
    ]:
        ok, tail = run_pytest(HIDDEN / "test_09.py", work, select=name)
        out.append(Check(label, ok, (hint + "\n" if hint else "") + tail))
    return out
