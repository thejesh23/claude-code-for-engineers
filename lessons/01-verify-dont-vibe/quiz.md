# Quiz 01

**1. What are the four reasons a Claude Code session usually goes wrong?**

<details><summary>Answer</summary>

Claude couldn't see something; it had no check to run; a rule needed to be
enforced instead of requested; a default cost more than the task was worth.
</details>

**2. Why are the lab checks kept outside `practice/ledgerly`?**

<details><summary>Answer</summary>

So they work like CI or a reviewer: you and Claude see the result, not the
test code. A fix written only to satisfy the visible test fails the check.
</details>

**3. Name two old habits the current documentation says you can drop.**

<details><summary>Answer</summary>

Any two of: capitals and IMPORTANT in `CLAUDE.md`; "think harder" in
prompts; managing the context window aggressively; describing the file
layout in `CLAUDE.md`; telling Claude to "keep going".
</details>
