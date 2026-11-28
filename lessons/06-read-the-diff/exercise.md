# Exercise 06: Lab 06, the review gym

```bash
uv run tools/lab.py start 06
cd practice/ledgerly
ls review/
```

Six changes, `A` to `F`. Each has a request and the agent's closing report
(`A.task.md`) and a diff (`A.diff`).

The lecture walked through changes A and B. Treat those two as your warm-up,
and make up your own mind about the other four.

1. **Review all six yourself first**, in the reading order from the lesson.
   Write your verdicts in `lab-06-verdicts.toml`.
2. Then get a second opinion on the two you were least sure of. Ask Claude
   to review the diff against the request with a subagent, correctness only.
3. Where you and the reviewer disagree, apply the diff, try it, and take it
   out again:

   ```bash
   patch -p1 < review/B.diff
   uv run python -c "from ledgerly.money import parse_amount; print(parse_amount('2,000.00'))"
   patch -R -p1 < review/B.diff      # undo it
   git status --short                # only the lab's own files should be listed
   ```

```bash
uv run tools/lab.py check 06
```

**Afterwards.** Look at the six closing reports again. Which ones said "all
tests pass"? Which of those were fine?
