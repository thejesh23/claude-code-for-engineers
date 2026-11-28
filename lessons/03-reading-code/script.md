# Video script: Reading unfamiliar code: answers you can check

Target length: about 2 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Reading unfamiliar code
bullets:
- Ask for answers you can check.

> Most of your time as an engineer goes into reading code, not writing it.
> {Claude Code|Clawd Code} reads very well. It is also confident when it is
> wrong. So the skill is asking for answers you can check.

## Scene 2: Three sources
visual: slide
layout: steps
title: What to trust, in order
bullets:
- Running it: the output is a fact
- The code: it is what the program does
- Comments and docs: they were true once

> There are three sources of truth in a codebase. Running it. The output is
> a fact.

> The code. It is what the program does.

> And comments, and documents. They are claims. They were true once. An
> agent reads all three, and can quote a comment as if it were a fact.

## Scene 3: Two ways to ask
visual: slide
layout: cards
title: Ask so the answer can be checked
bullets:
- Weak | "Explain this project." | A summary
- Checkable | "Is this file dead code? Show me the evidence, with file and line." | Evidence

> Here is the weak way to ask. Explain this project. You get a summary. It
> reads well, and you cannot check any of it without reading the code
> yourself.

> And here is a question you can check. Is this file dead code? Show me the
> evidence, with file and line.

## Scene 4: A checkable question
visual: terminal
file: recordings/lab03-dead-code.txt
focus: 1-2 | 3-5
code:
```
> Is ledgerly/legacy/export_v1.py dead code? Nothing has the line
  'import export_v1'. Show me the evidence, with file and line.
⏺ I'll search for every way the module could be referenced, not
  only `import export_v1`.
⏺ Bash(… grep -rnE "importlib|__import__|import_module|…
```

> Here is a better one, from a recorded run. Is this file dead code? Nothing
> imports it by name. Show me the evidence, with file and line.

> Watch what it does. It does not trust the search I suggested. It looks for
> every way a module can be loaded.

## Scene 5: The answer
visual: terminal
file: recordings/lab03-dead-code.txt
focus: 1-2 | 3-6 | 7-8
code:
```
⏺ **No, it isn't dead code. Don't delete it.** `ledgerly/cli.py`
  loads it by name at runtime. …
  - `ledgerly/cli.py:15` registers the module as a string:
    `EXPORTERS = {"v1": "export_v1"}`. …
  - `ledgerly/cli.py:45` builds the module path and imports it:
    `importlib.import_module(f"ledgerly.legacy.{…}")`.
  I didn't run the tests. The conclusion comes from reading the
  code.
```

> The answer is no. It is loaded by name, while the program runs.

> And every claim has a file and a line. Line fifteen. Line forty-five. I can
> open those two lines, and know in ten seconds.

> Then the best part. It says what it did not do. I didn't run the tests.
> Now I know exactly what is left for me to verify.

## Scene 6: Check it
visual: terminal
focus: 1-2 | 3-5
code:
```
$ sed -n 45p ledgerly/cli.py
        exporter = importlib.import_module(f"ledgerly.legacy.{EXPORTERS[args.format]}")
$ uv run python -m ledgerly export data/trip.csv
asha,12862
ben,-9132
```

> So verify. Print line forty-five. There is the import.

> And run the export command. It works, and it uses that file. Reading gave
> us a claim. Running gave us a fact.

## Scene 7: Your turn
visual: slide
title: Your turn: Lab 03
bullets:
- Six questions about Ledgerly
- Two have an obvious answer that is wrong
- Check every answer before you write it down

> Your turn. Lab three has six questions about the practice project.

> Two of them have an obvious answer that is wrong.

> Check every answer before you write it down. Open the line, or run the
> command. Next, the first reason sessions go wrong. Things {Claude|Clawd}
> cannot see.
