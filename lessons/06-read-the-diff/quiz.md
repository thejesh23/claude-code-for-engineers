# Quiz 06

**1. Which files do you read first in an agent's diff, and why?**

<details><summary>Answer</summary>

The tests. A change to an existing test needs a reason; a loosened or
deleted assertion is the cheapest way to make a suite pass.
</details>

**2. The request was "rename one heading". The diff touches four files and
bumps the version. All tests pass. Merge?**

<details><summary>Answer</summary>

No. That is scope creep. The extra changes may be fine, but nobody asked for
them and nobody reviewed the reasons. Ask for the one change.
</details>

**3. What is wrong with `except Exception: continue` as a fix for "bad rows
crash the program"?**

<details><summary>Answer</summary>

It hides the failure. A row with a bad amount silently disappears from the
ledger, and the totals are wrong with no error.
</details>

**4. Why does a review prompt say "skip style"?**

<details><summary>Answer</summary>

A reviewer asked to find problems always finds something. Without the limit
you get noise, and fixing it adds code nobody needed.
</details>

**5. What does a subagent reviewer give you, and what doesn't it?**

<details><summary>Answer</summary>

Fresh eyes: it hasn't seen the reasoning behind the code. Not a smarter
answer: it is the same model. You still decide.
</details>
