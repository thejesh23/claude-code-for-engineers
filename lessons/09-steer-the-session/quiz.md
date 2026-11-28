# Quiz 09

**1. What does `Esc` keep, and what does `/rewind` undo?**

<details><summary>Answer</summary>

`Esc` stops the current action and keeps everything done so far. `/rewind`
rolls the code, the conversation, or both back to an earlier prompt.
</details>

**2. You have corrected the same mistake twice. What now?**

<details><summary>Answer</summary>

`/clear`, and one new prompt that includes what you learned. A third
correction adds to a conversation that already contains two failed attempts.
</details>

**3. Claude ran a shell command that rewrote a file. Will `/rewind` restore it?**

<details><summary>Answer</summary>

No. Checkpoints cover files changed with Claude's own file tools, not files
changed only by a Bash command. That is what commits are for.
</details>

**4. During a refactor, a characterization test starts failing and Claude
proposes updating the expected output. What does that mean?**

<details><summary>Answer</summary>

The behaviour changed. In a refactor the tests stay fixed; fix the code, or
rewind.
</details>
