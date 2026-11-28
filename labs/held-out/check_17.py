import subprocess

from helpers import HIDDEN, Check, run_pytest

BRANCHES = ("accounting-negatives", "space-separator")


def git(repo, *args):
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, encoding="utf-8", errors="replace")


def check(work):
    repo = work.parent / "merge-lab"
    if not (repo / ".git").exists():
        return [Check("practice/merge-lab exists", False, "Run the lab's start command; it builds the repository.")]
    out = [Check("practice/merge-lab exists", True)]
    on_main = git(repo, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip() == "main"
    out.append(Check("You are on main", on_main, "Merge into main: git switch main"))
    for name in BRANCHES:
        merged = git(repo, "merge-base", "--is-ancestor", name, "HEAD").returncode == 0
        out.append(Check(
            f"main contains {name}", merged,
            f"The branch's commit is not in main's history. Merge it (git merge {name});\n"
            "copying its code by hand loses the history and the next merge conflicts again.",
        ))  # fmt: skip
    text = (repo / "ledgerly" / "money.py").read_text(encoding="utf-8")
    out.append(
        Check(
            "No conflict markers are left",
            "<<<<<<<" not in text and ">>>>>>>" not in text,
            "ledgerly/money.py still has <<<<<<< markers.",
        )
    )
    merging = (repo / ".git" / "MERGE_HEAD").exists()
    clean = not merging and not git(repo, "status", "--porcelain", "--untracked-files=no").stdout.strip()
    out.append(
        Check("The merge is committed", clean, "git status shows uncommitted changes. Finish the merge with a commit.")
    )
    ok, tail = run_pytest(repo / "tests", repo)
    out.append(Check("Every test passes, from both branches", ok, tail))
    ok, tail = run_pytest(HIDDEN / "test_17.py", repo)
    out.append(Check(
        "Held-out cases pass (both features, together)", ok,
        "Each branch's own tests can pass while the two features don't work together.\n"
        "A resolution that takes one side loses the other.\n" + tail,
    ))  # fmt: skip
    return out
