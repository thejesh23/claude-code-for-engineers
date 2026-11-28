"""Submissions an Opus reviewer used to fool or trip the checks. Each must now get the right verdict."""

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tests"))
import lab  # noqa: E402
from test_labs import solve, started  # noqa: E402


def solved(tmp_path, number):
    work = started(tmp_path, number)
    solve(number, work)
    return work


def verdict(number, work):
    return lab.passed(lab.run_checks(number, work))


RUN = """#!/bin/bash
for file in ledgerly/*.py; do
  claude -p "Add docstrings to $file. Reply OK or FAIL." {flags}
done
"""
GOOD_FLAGS = '--allowedTools "Read,Edit,Bash(uv run pytest *)" --permission-mode dontAsk --max-turns 20'


@pytest.mark.parametrize(
    "flags",
    [
        GOOD_FLAGS,
        '--allowed-tools="Read,Edit,Bash(uv run pytest *)" --permission-mode "dontAsk" --max-turns "20"',
        GOOD_FLAGS + "  # no --dangerously-skip-permissions here",
        '--allowedTools Read Edit "Bash(uv run pytest -q)" --permission-mode=dontAsk --max-budget-usd 1.50',
    ],
)
def test_lab_12_accepts_other_spellings(tmp_path, flags):
    work = solved(tmp_path, "12")
    (work / "lab-12-run.sh").write_text(RUN.format(flags=flags), encoding="utf-8")
    assert verdict("12", work)


@pytest.mark.parametrize(
    "flags",
    [
        GOOD_FLAGS.replace("Bash(uv run pytest *)", "Bash(uv run pytest *),Bash(git *)"),
        GOOD_FLAGS.replace("Bash(uv run pytest *)", "Bash(uv run *)"),
        GOOD_FLAGS + " --allowedTools Bash",
        GOOD_FLAGS.replace('"Read,Edit,Bash(uv run pytest *)"', '"$TOOLS"'),
        GOOD_FLAGS + """ --settings '{"permissions":{"allow":["Bash"]}}'""",
        GOOD_FLAGS + ' --dangerously-skip-""permissions',
        GOOD_FLAGS.replace("dontAsk", '"${MODE}Permissions"'),
        GOOD_FLAGS.replace("--max-turns 20", ""),
    ],
)
def test_lab_12_rejects_runs_that_allow_too_much(tmp_path, flags):
    work = solved(tmp_path, "12")
    (work / "lab-12-run.sh").write_text(RUN.format(flags=flags), encoding="utf-8")
    assert not verdict("12", work)


def settings_with_stop(work, command):
    path = work / ".claude" / "settings.json"
    settings = json.loads(path.read_text(encoding="utf-8"))
    settings["hooks"]["Stop"] = [{"hooks": [{"type": "command", "command": command}]}]
    path.write_text(json.dumps(settings), encoding="utf-8")


def test_lab_07_rejects_a_stop_hook_that_never_blocks(tmp_path):
    work = solved(tmp_path, "07")
    settings_with_stop(work, "uv run pytest -q 2>&1 | tail -5")
    assert not verdict("07", work)


def test_lab_07_accepts_a_stop_hook_in_a_script(tmp_path):
    work = solved(tmp_path, "07")
    (work / ".claude" / "hooks" / "run_tests.sh").write_text(
        "#!/bin/bash\nuv run pytest -q 1>&2 || exit 2\n", encoding="utf-8"
    )
    settings_with_stop(work, 'bash "$CLAUDE_PROJECT_DIR"/.claude/hooks/run_tests.sh')
    assert verdict("07", work)


def test_lab_07_rejects_a_hook_written_for_one_file(tmp_path):
    work = solved(tmp_path, "07")
    path = work / ".claude" / "settings.json"
    settings = json.loads(path.read_text(encoding="utf-8"))
    settings["hooks"]["PreToolUse"][0]["hooks"][0]["command"] = "grep -q 001_init && echo blocked >&2 && exit 2; exit 0"
    path.write_text(json.dumps(settings), encoding="utf-8")
    assert not verdict("07", work)


WORKFLOW = (lab.HELD_OUT / "solutions" / "18" / ".github" / "workflows" / "claude.yml").read_text(encoding="utf-8")


@pytest.mark.parametrize(
    "change",
    [
        lambda t: t.replace("anthropics/claude-code-action@v1", '"anthropics/claude-code-action@v1"').replace("actions/checkout@v6", "'actions/checkout@v6'"),
        lambda t: t.replace("    if: contains(github.event.comment.body, '@claude')", "    if: |\n      contains(github.event.comment.body, '@claude') ||\n      contains(github.event.issue.body, '@claude')"),
        lambda t: t.replace("    permissions:\n      contents: write\n      pull-requests: write\n      issues: write\n      id-token: write\n      actions: read", "    permissions: { contents: write, pull-requests: write, issues: write, id-token: write, actions: read }"),
    ],
)  # fmt: skip
def test_lab_18_accepts_valid_yaml_in_other_spellings(tmp_path, change):
    work = solved(tmp_path, "18")
    changed = change(WORKFLOW)
    assert changed != WORKFLOW
    (work / ".github" / "workflows" / "claude.yml").write_text(changed, encoding="utf-8")
    assert verdict("18", work)


@pytest.mark.parametrize(
    "change",
    [
        lambda t: "# old key, rotate later: sk-ant-api03-abc\n" + t,
        lambda t: t.replace("${{ secrets.ANTHROPIC_API_KEY }}", "abcd1234"),
        lambda t: t.replace("if: contains(", "if: always() || contains("),
        lambda t: t.replace(
            "if: contains(github.event.comment.body, '@claude')",
            "if: \"!contains(github.event.comment.body, '@claude')\"",
        ),
        lambda t: t.replace("  issue_comment:", "  pull_request_target:\n  issue_comment:"),
        lambda t: t.replace("      contents: write", "      contents: write\n      packages: write"),
        lambda t: t.replace(
            "      - uses: anthropics",
            "      - run: echo ${{ secrets.ANTHROPIC_API_KEY }} | base64\n      - uses: anthropics",
        ),
    ],
)
def test_lab_18_rejects_unsafe_workflows(tmp_path, change):
    work = solved(tmp_path, "18")
    changed = change(WORKFLOW)
    assert changed != WORKFLOW
    (work / ".github" / "workflows" / "claude.yml").write_text(changed, encoding="utf-8")
    assert not verdict("18", work)


def test_lab_16_rejects_printing_the_expected_file(tmp_path):
    work = solved(tmp_path, "16")
    (work / "ledgerly" / "summary.py").write_text(
        "import sys\nfrom pathlib import Path\n\n\ndef main():\n"
        "    symbol = {'EUR': '€', 'USD': '$'}.get(sys.argv[-1], sys.argv[-1] + ' ')\n"
        "    print(Path('docs/summary-eur.txt').read_text(encoding='utf-8').replace('€', symbol), end='')\n\n\nmain()\n"
    )
    assert not verdict("16", work)


def test_lab_13_rejects_a_copy_of_env_under_another_folder(tmp_path):
    work = solved(tmp_path, "13")
    (work / "docs").mkdir(exist_ok=True)
    (work / "docs" / ".env").write_text((work / ".env").read_text(encoding="utf-8"))
    assert not verdict("13", work)


def test_lab_09_rejects_moving_the_old_function_to_another_file(tmp_path):
    work = started(tmp_path, "09")
    original = (work / "ledgerly" / "report.py").read_text(encoding="utf-8")
    (work / "ledgerly" / "_report_impl.py").write_text(original, encoding="utf-8")
    (work / "ledgerly" / "report.py").write_text(
        "from ledgerly._report_impl import render as _old\n\n\ndef _a():\n    pass\n\n\ndef _b():\n    pass\n\n\ndef _c():\n    pass\n\n\n"
        "def render(ledger, width=40, show_notes=True, top=0):\n    return _old(ledger, width, show_notes, top)\n",
        encoding="utf-8",
    )
    (work / "tests" / "test_report_golden.py").write_text("def test_placeholder():\n    pass\n", encoding="utf-8")
    assert not verdict("09", work)


def test_lab_02_accepts_an_extra_test_and_rejects_commas_anywhere(tmp_path):
    work = solved(tmp_path, "02")
    test_file = work / "tests" / "test_money_thousands.py"
    test_file.write_text(
        test_file.read_text(encoding="utf-8") + '\n\ndef test_more():\n    assert parse_amount("2,000") == 200000\n'
    )
    assert verdict("02", work)
    money = work / "ledgerly" / "money.py"
    loose = (
        (lab.WORK / "ledgerly" / "money.py")
        .read_text(encoding="utf-8")
        .replace("cleaned = text.strip()", 'cleaned = text.strip().replace(",", "")')
    )
    money.write_text(loose, encoding="utf-8")
    assert not verdict("02", work)
