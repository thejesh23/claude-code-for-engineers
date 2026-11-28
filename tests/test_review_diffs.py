"""The Lab 06 diffs are generated from the practice project and must stay in step with it."""

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_committed_diffs_match_the_generator():
    spec = importlib.util.spec_from_file_location("make_review_diffs", ROOT / "labs/held-out/make_review_diffs.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for name, text in module.files().items():
        assert (module.OUT / name).read_text(encoding="utf-8") == text, f"{name} is stale; run make_review_diffs.py"
