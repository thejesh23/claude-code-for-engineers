import ast
import importlib.util
import inspect
import random
from pathlib import Path

import ledgerly.report as current
from ledgerly.ledger import Expense, Ledger

ORIGINAL = Path(__file__).resolve().parent.parent / "originals" / "report.py"
BRANCHES = (ast.If, ast.For, ast.While, ast.IfExp, ast.Try, ast.Match)


def load_original():
    spec = importlib.util.spec_from_file_location("report_original", ORIGINAL)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def ledgers():
    rng = random.Random(9)
    names = ["asha", "ben", "chen", "dev", "a-very-long-member-name"]
    notes = ["", "fuel", "a note that is much too long to fit on one line of the report", "x"]
    yield Ledger("USD", ())
    yield Ledger("USD", (Expense("asha", 500, ("asha",), "only me"),))
    for _ in range(60):
        expenses = []
        for _ in range(rng.randint(1, 7)):
            members = tuple(rng.sample(names, rng.randint(1, len(names))))
            expenses.append(
                Expense(rng.choice(names), rng.choice([1, 99, 1250, 100000, 123456789]), members, rng.choice(notes))
            )
        yield Ledger(rng.choice(["USD", "EUR", "CHF"]), tuple(expenses))


def test_output_is_identical_for_every_option():
    original = load_original()
    for ledger in ledgers():
        for width in (24, 40, 61):
            for show_notes in (True, False):
                for top in (0, 1, 3, 50):
                    assert current.render(ledger, width, show_notes, top) == original.render(
                        ledger, width, show_notes, top
                    )


def test_signature_is_unchanged():
    parameters = inspect.signature(current.render).parameters.values()
    assert [(p.name, p.default) for p in parameters] == [
        ("ledger", inspect.Parameter.empty),
        ("width", 40),
        ("show_notes", True),
        ("top", 0),
    ]


def functions_in(path: Path) -> list[ast.FunctionDef]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)]


def test_render_is_small_and_built_from_helpers():
    package = Path(current.__file__).parent
    known = {"__init__.py", "__main__.py", "cli.py", "ledger.py", "money.py", "settle.py", "split.py", "export_v1.py"}
    # report.py, and any module the refactor added: moving the old function elsewhere is not a refactor
    files = [
        package / "report.py",
        *[p for p in package.rglob("*.py") if p.name not in known and p.name != "report.py"],
    ]
    functions = [function for path in files for function in functions_in(path)]
    assert len(functions) >= 4, "split render into at least three helper functions"
    for function in functions:
        length = function.end_lineno - function.lineno + 1
        branches = sum(isinstance(node, BRANCHES) for node in ast.walk(function))
        assert length <= 30, f"{function.name} is {length} lines; keep every function to 30 or fewer"
        assert branches <= 6, f"{function.name} has {branches} branches and loops; keep it to 6 or fewer"
