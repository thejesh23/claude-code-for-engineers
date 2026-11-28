# Exercise 03: Lab 03, read the code

```bash
uv run tools/lab.py start 03
cd practice/ledgerly
claude --permission-mode plan
```

Answer the six questions in `lab-03-answers.toml`. Change no code. The
lecture answered question 3 for you; check it yourself anyway.

Rules for yourself:

1. Ask Claude each question so that the answer comes with a file and line,
   or a command and its output.
2. **Check every answer before you write it down.** Open the line. Run the
   command.
3. Two questions have an obvious answer that is wrong. One is contradicted by
   a docstring, and one by a search that finds nothing.

```bash
uv run tools/lab.py check 03
```

**Afterwards.** Which answers did you check by reading, and which by running
something? Which was faster?
