# Exercise 06: Lab 06, the review gym

```bash
uv run tools/lab.py start 06
cd practice/ledgerly
ls review/
```

Six changes, `A` to `F`. Each has a request and the agent's closing report
(`A.task.md`) and a diff (`A.diff`).

1. **Review all six yourself first**, in the reading order from the lesson.
   Write your verdicts in `lab-06-verdicts.toml`.
2. Then get a second opinion on the two you were least sure of. Ask Claude
   to review the diff against the request with a subagent, correctness only.
3. Where you and the reviewer disagree, apply the diff on a scratch branch
   and find out:

   ```bash
   git switch -c scratch
   patch -p1 < review/B.diff
   uv run python -c "from ledgerly.money import parse_amount; print(parse_amount('2,000.00'))"
   git switch - && git branch -D scratch
   ```

```bash
uv run tools/lab.py check 06
```

**Afterwards.** Look at the six closing reports again. Which ones said "all
tests pass"? Which of those were fine?
