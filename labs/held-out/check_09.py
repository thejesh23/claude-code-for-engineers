from helpers import HIDDEN, Check, run_pytest


def check(work):
    golden = work / "tests" / "test_report_golden.py"
    out = [Check(
        "tests/test_report_golden.py exists", golden.is_file(),
        "Pin the current output with characterization tests before you change anything.",
    )]  # fmt: skip
    ok, tail = run_pytest(work / "tests", work)
    out.append(Check("The project's own tests pass, yours included", ok, tail))
    for name, label, hint in [
        (
            "test_output_is_identical_for_every_option",
            "The report is identical to the original for 1,400 inputs",
            "Some input prints differently now. Your golden tests missed it: long notes, narrow widths,\n"
            "a settled member, --top larger than the list. Rewind to your last good commit and add that case first.",
        ),
        ("test_signature_is_unchanged", "render() takes the same arguments", "Callers pass width, show_notes and top."),
        ("test_render_is_small_and_built_from_helpers", "Every function is short, with few branches", ""),
    ]:
        ok, tail = run_pytest(HIDDEN / "test_09.py", work, select=name)
        out.append(Check(label, ok, (hint + "\n" if hint else "") + tail))
    return out
