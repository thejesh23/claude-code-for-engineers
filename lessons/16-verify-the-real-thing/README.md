# Lesson 16: Verify what the tests can't see

**Time:** 2 minute video · 30 minute lab
**Lab:** `uv run tools/lab.py start 16`

"All tests pass" means the tests pass. Whether the program works is a
separate question, and tests only answer the part of it someone wrote a test
for.

Typical gaps:

- the function is tested and the command that calls it is not;
- the test builds its own input and never reads a real file;
- the logic is right and the output is formatted wrong;
- on a web page, everything a person would see.

## The check is running it

Lesson 05 said to give Claude a check to run. For a program, the strongest
check is the program:

| What you built | A check Claude can run |
|---|---|
| A command-line tool | Run the command; compare the output with a saved file |
| An HTTP API | Start it; send the request; compare the response |
| A web page | Open it in a browser; look at a screenshot next to the mockup |
| A script that writes a file | Run it; diff the file |

Two things turn "run it" into a real check:

1. **Something to compare with.** An expected-output file, a mockup, a
   recorded response. Without it, Claude decides what looks right.
2. **The comparison shown to you.** Ask for the diff, not a sentence saying
   they match.

```text
done means that `uv run python -m ledgerly.summary data/trip.csv --currency EUR`
prints exactly what is in docs/summary-eur.txt. run the command, compare its
output with that file character for character, and show me the comparison
```

## The same task, twice

Both runs added a TOTAL row to a summary command.

- [`lab16-tests-only.txt`](../../recordings/lab16-tests-only.txt): the
  prompt asked for the row "with a test".
- [`lab16-run-the-command.txt`](../../recordings/lab16-run-the-command.txt):
  the prompt said what the command must print and asked for the comparison.

The command had a bug nobody had asked about: it printed dollar signs for a
ledger in euros. No unit test covered it. Read the two transcripts and see
which run found it, and how.

## Built-in help

- `/verify` builds and runs your app to confirm a change does what it
  should, without falling back to tests or type checks.
- `/run` launches and drives the app so you can see a change working.
- Both infer how to start a standard project. For anything that needs a
  database, an env file or a multi-step build, `/run-skill-generator`
  records the recipe once as a project skill.
- For web pages, Claude Code can drive a browser: test the page, read the
  console, take screenshots (`claude --chrome`).

## Evidence, again

When a session ends, what you want is the command, its real output, and the
comparison. Paste it into the pull request (Lesson 10). A reviewer who can
see the output doesn't have to take anyone's word.

Now the [exercise](exercise.md).
