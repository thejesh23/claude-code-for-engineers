# Quiz 05

**1. Why does Claude sometimes say "done" when the work isn't?**

<details><summary>Answer</summary>

It stops when the work looks done. Without something to run that returns
pass or fail, looking done is all it has to go on.
</details>

**2. Why write the regression test before the fix?**

<details><summary>Answer</summary>

Seeing it fail proves it reproduces the bug. A test written afterwards can
pass even with the bug present.
</details>

**3. How does the lab check know your test reproduces the bug?**

<details><summary>Answer</summary>

It runs your test against the original, unfixed `settle.py`. The test must
fail there, and pass on your code.
</details>

**4. What is the difference between telling Claude "keep going until the
tests pass" and a Stop hook that runs the tests?**

<details><summary>Answer</summary>

With the prompt, Claude decides when it is satisfied. The Stop hook is run
by Claude Code every time Claude tries to end its turn, whatever the model
decided.
</details>
