# Video script: Verify what the tests can't see

Target length: about 2 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Verify what the tests can't see
bullets:
- "All tests pass" means the tests pass.

> All tests pass. That sentence means the tests pass. Whether the program
> works is another question. Tests only answer the part someone wrote a test
> for.

## Scene 2: The task
visual: terminal
focus: 1-6 | 7-8
code:
```
$ cat docs/summary-eur.txt
MEMBER            PAID       SHARE
asha           €258.75     €130.13
ben             €61.30     €152.62
…
TOTAL          €465.05     €465.05
$ uv run pytest -q
27 passed in 0.02s
```

> Finance wants one more row in a summary command. A total. And they sent
> what the output should look like, in euros.

> The command has unit tests. They pass. So. Two recorded runs, of the same
> task.

## Scene 3: Run one
visual: terminal
file: recordings/lab16-tests-only.txt
focus: 1-2 | 3-6
code:
```
> Add a TOTAL row at the bottom of the summary in
  ledgerly/summary.py, with a test. …
⏺ Edit(ledgerly/summary.py) …
⏺ Edit(tests/test_summary.py) …
⏺ I added a TOTAL row to the summary and a test for it. `uv run
  pytest` passes (28 tests).
```

> Run one. Add a total row, with a test.

> Two edits. A new test. Twenty-eight pass. A good, careful answer to what
> was asked.

## Scene 4: The real output
visual: terminal
focus: 1 | 2-5
code:
```
$ uv run tools/lab.py check 16
✔ The project's own tests pass
✘ The command prints exactly what finance asked for, in euros
      prints:   'asha           $258.75     $130.13'
      expected: 'asha           €258.75     €130.13'
```

> Now the check. It runs the real command.

> Dollar signs. The ledger is in euros. The command was ignoring the
> currency all along. No test covered it, so no test failed. And nobody ran
> the command.

## Scene 5: Run two
visual: terminal
file: recordings/lab16-run-the-command.txt
focus: 1-5 | 6-8
code:
```
> Add a TOTAL row at the bottom of the summary … Done means that
  'uv run python -m ledgerly.summary data/trip.csv --currency EUR'
  prints exactly what is in docs/summary-eur.txt. Run the command,
  compare its output with that file character for character, and
  show me the comparison. …
⏺ I added the TOTAL row, and the command's output now matches
  `docs/summary-eur.txt` exactly. `cmp` reports the files
  identical and `diff` finds no differences.
```

> Run two. The same task. But now, done means the command prints exactly
> this file. Run it. Compare, character for character. And show me the
> comparison.

> And the output matches. Compare says identical.

## Scene 6: What it found
visual: terminal
file: recordings/lab16-run-the-command.txt
focus: 1-3 | 4-5
code:
```
  - **Currency fix:** `--currency` was parsed but never used when
    printing, so amounts came out as `$`. `render()` now takes a
    `currency` argument, and `main()` passes `args.currency` to it.
  … I didn't run the test suite, so I can't say whether any
  existing tests are affected.
```

> And look what it found on the way. The currency flag was parsed and never
> used. A bug nobody asked about, found because the check was the real
> thing.

> One more line. I didn't run the test suite. This time it did the opposite.
> So you want both. The tests, and the real run.

## Scene 7: Checks you can run
visual: slide
layout: cards
title: The check is running it
bullets:
- A command | Run it. Compare with a saved file.
- An API | Start it. Send the request. Compare the response.
- A web page | Open it in a browser. A screenshot next to the mockup.

> So what is the check for your program? For a command. Run it, and compare
> with a saved file.

> For an A P I. Start it, and send the request.

> For a web page. Open it in a browser, and look at a screenshot next to the
> mockup. There is a built in command for this, called verify. It builds and
> runs your app, and does not fall back to the tests.

## Scene 8: Your turn
visual: slide
title: Your turn: Lab 16
bullets:
- Define done as the real output
- Ask to see the comparison
- Keep the output as evidence

> Your turn. Lab sixteen. Define done as the real output.

> Ask to see the comparison, not a sentence saying it matches.

> And keep the output as evidence. Next. Two sessions at once.
