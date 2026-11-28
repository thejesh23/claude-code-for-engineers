# Commands
- Run the tests: uv run pytest
- Run one test: uv run pytest tests/test_split.py -k weighted

# Decisions that are not in the code
- Weighted splits: every share rounds down and the payer takes the leftover units.
- Weights are positive whole numbers. Zero or less is a ValueError.
- ledgerly/legacy/ is still used by finance. Don't copy its style into new code.
