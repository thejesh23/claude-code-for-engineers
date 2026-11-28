# Quiz 02

**1. What are the three phases of the loop?**

<details><summary>Answer</summary>

Gather context, take action, verify results. They repeat and blend together.
</details>

**2. In the recorded run, a shell command was refused and Claude switched to
the Edit tool. Was that the model or the harness?**

<details><summary>Answer</summary>

The refusal was the harness: Claude Code's permission check. Choosing
another way to make the edit was the model.
</details>

**3. The visible test passes. Why might the lab check still fail?**

<details><summary>Answer</summary>

The check runs held-out cases: other grouped amounts, and bad input that
must still be rejected. A fix written for one example fails them. It also
fails if the test file itself was edited.
</details>

**4. What should you read before you believe "done"?**

<details><summary>Answer</summary>

The diff, and the evidence: the command that was run and its output.
</details>
