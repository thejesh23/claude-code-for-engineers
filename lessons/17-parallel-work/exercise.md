# Exercise 17: Lab 17, two branches

```bash
uv run tools/lab.py start 17
cd practice/merge-lab
git log --oneline --graph --all
git diff main...accounting-negatives
git diff main...space-separator
```

Read both diffs before you start a session. Where will they collide?

```bash
claude
```

1. Ask Claude what each branch changed, and where they conflict.
2. Merge the first branch. It is clean.
3. Merge the second. At the conflict, ask for an explanation of both sides
   before any edit.
4. Run the tests: `uv run pytest`.
5. Try the combination yourself:

   ```bash
   uv run python -c "from ledgerly.money import format_money; print(format_money(-123456, accounting=True, separator=' '))"
   ```

6. Commit the merge.

```bash
cd ../.. && uv run tools/lab.py check 17
```

**Then try a worktree** in the course repository:

```bash
claude -w scratch-idea
```

Look at where it put you (`pwd`, `git branch --show-current`), make a small
change, and exit. Read what Claude Code asks you about the worktree.
