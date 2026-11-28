"""Every lab's check must fail on the starting state and pass on the reference solution."""

import importlib.util
import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import lab  # noqa: E402

NUMBERS = sorted(lab.lab_dirs())


def started(tmp_path: Path, number: str) -> Path:
    work = tmp_path / "ledgerly"
    shutil.copytree(lab.WORK, work, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache", "LAB.md", "lab-*"))
    folder = lab.find(number)
    if (folder / "start").is_dir():
        lab.overlay(folder / "start", work)
    shutil.copyfile(folder / "LAB.md", work / "LAB.md")
    lab.run_setup(folder, work)
    return work


def solve(number: str, work: Path) -> None:
    """Lay the reference solution over the lab, or run its apply.py when files alone can't do it."""
    solution = lab.HELD_OUT / "solutions" / number
    if (solution / "apply.py").is_file():
        spec = importlib.util.spec_from_file_location(f"apply_{number}", solution / "apply.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.apply(work)
    else:
        lab.overlay(solution, work)


@pytest.mark.parametrize("number", NUMBERS)
def test_lab_has_brief_check_and_solution(number):
    folder = lab.find(number)
    assert (folder / "LAB.md").read_text(encoding="utf-8").startswith(f"# Lab {number}:")
    assert (lab.HELD_OUT / f"check_{number}.py").is_file()
    assert (lab.HELD_OUT / "solutions" / number).is_dir()


@pytest.mark.parametrize("number", NUMBERS)
def test_check_fails_before_the_work_is_done(tmp_path, number):
    results = lab.run_checks(number, started(tmp_path, number))
    assert not all(r.ok for r in results)


@pytest.mark.parametrize("number", NUMBERS)
def test_check_passes_on_the_reference_solution(tmp_path, number):
    work = started(tmp_path, number)
    solve(number, work)
    failed = [f"{r.name}: {r.hint}" for r in lab.run_checks(number, work) if not r.ok]
    assert not failed, "\n".join(failed)


def test_practice_project_is_clean_on_main():
    """Lab files are added by `lab.py start`, never committed into the practice project."""
    assert not (lab.WORK / "LAB.md").exists()
    assert not list(lab.WORK.glob("lab-*"))


def test_starting_a_lab_twice_keeps_answers(tmp_path, monkeypatch):
    work = started(tmp_path, "08")
    (work / "lab-08-choices.toml").write_text('quick_rename = "low"\n')
    assert lab.start("08", here=True, work=work) == 0
    assert (work / "lab-08-choices.toml").read_text() == 'quick_rename = "low"\n'
