# Exercise 10: Lab 10, the pull request

```bash
uv run tools/lab.py start 10
cd practice/ledgerly
```

Write the pull request for your Lab 05 fix in `lab-10-pr.md`: the title on
the first line, then the description.

1. Ask Claude for a draft from the diff of your Lab 05 branch:

   ```text
   draft a pull request title and description for the changes on branch lab-05.
   what was wrong, what changed and why, how it was tested, which issue it closes
   ```

2. **Edit it.** Read each sentence against the diff. Cut anything a reviewer
   doesn't need. Replace any phrase you would not say out loud.
3. Add one honest line about how AI was used, and what you checked yourself.

```bash
uv run tools/lab.py check 10
```

**Optional, on your own fork.** Push the Lab 05 branch, run `/code-review`,
and open the pull request with `gh pr create`. Read it on GitHub the way a
maintainer would: is there anything you would have to ask?
