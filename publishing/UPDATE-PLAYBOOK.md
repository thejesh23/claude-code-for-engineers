# The 15-day update

The course promises that it is current. This is how that promise is kept.
One cycle takes one to two hours when nothing big changed.

**Last cycle:** 2026-11-28 (first edition, Claude Code 2.1.332)
**Next cycle due:** 2026-12-13

## Every 15 days

### 1. Find out what changed (10 minutes)

```bash
claude update            # or however Claude Code is installed
uv run tools/freshness.py --write
```

The report lists releases since the last check and every fact in
`course-facts.toml` whose source text is gone from the documentation. A fact
that "changed" may only have been reworded: open the page and read it.

Then read the changelog entries for those releases. Look for anything that
touches: permission modes and auto mode, `claude -p` flags, hooks, deny
rules, skills, subagents, checkpoints, `/` commands named in a lesson, the
default model or effort, and anything about safety.

### 2. Decide (10 minutes)

For each change, one of:

| It is | Do |
|---|---|
| New, and a learner should know | A line in Lesson 20. Nothing else |
| A fact in a lesson is now wrong | Fix the lesson README and script; re-render that lecture |
| Behaviour in a recording would differ | Re-record it; fix the scenes that quote it; re-render |
| A lab or its check is affected | Fix it; `uv run pytest`; re-record if a lecture shows it |
| Old advice is now unnecessary | Move it to the "then and now" table in Lesson 20; cut it from its lesson |

Keep the cycle small. A lecture is re-rendered only when what it says or
shows is wrong.

### 3. Update (30 to 60 minutes)

1. Edit the lessons. Keep on-screen text and narration in step.
2. Re-record changed sessions with `tools/record_session.py`, in a fresh
   clone with the lab started. Scenes quote recordings word for word.
3. Rewrite `lessons/20-what-changed/`: the version, the date, the next date,
   what changed. Rename nothing: the folder and lecture number stay.
   The lecture **title** changes (it carries the version).
4. Set `checked_version` and `checked_on` in `course-facts.toml`; update
   `expect` for facts that were reworded.
5. Update the dates in `README.md` and at the top of this file.
6. `uv run pytest && uv run python tools/check_lessons.py && uv run tools/freshness.py`

### 4. Render and review (20 minutes)

```bash
uv run python tools/render_video.py lessons/20-what-changed
uv run python tools/render_video.py lessons/NN-changed-lesson
uv run python tools/udemy_package.py
```

- Narration: Azure `en-IN-Arjun:DragonHDLatestNeural`; the key is in the
  macOS Keychain item `azure-speech-key`. Render lessons one at a time.
- Read `build/<lesson>/narration-check.json`: every clip is transcribed back
  and compared. Listen to any clip it doubts.
- **The instructor watches every changed lecture before upload.** The course
  says a person reviewed it. That has to stay true.

### 5. Publish (15 minutes)

1. Merge the pull request for the cycle.
2. On Udemy, replace the changed lectures' videos (same lecture slots; never
   reorder), update Lecture 20's title, and wait for processing.
3. If the landing page changed, re-check the list below.
4. Post an educational announcement only when something changed that a
   learner should act on. Not every cycle.

## Udemy rules that have already cost a review

From the first course (see the instructor's notes on course 7450081):

- [ ] The description's **first line** is exactly:
      "This course contains the use of artificial intelligence."
- [ ] **No links** on the landing page or in course messages. Name the
      repository as text. Links go in lecture descriptions and resources.
- [ ] **Settings → Enrollment** is what the instructor wants (Public or
      Private), checked right before every submit. Approval publishes at once.
- [ ] Time claims in the description match the real video length.
- [ ] Videos are 1080p, **stereo**, about -16 LUFS. `udemy_package.py` does this.
- [ ] Uploads through browser automation are capped at 10 MB a file; the
      packager squeezes with a two-pass encode.
- [ ] Captions (VTT) are uploaded by hand, or left to Udemy's auto-captions.
- [ ] Lecture numbers match lesson numbers. Add new lectures at the end of a
      section; never renumber.
- [ ] Course image 750×422, no text. Promo video under two minutes; the
      synthetic voice never claims to be the instructor.
- [ ] While a review is pending, change text only. Don't re-upload lectures.
- [ ] After "Needs fixes": fix, mark each required item fixed, resubmit.

## The Udemy draft

Course id **7464721**, created 2026-11-28, Free, Public enrollment.
**Submitted for review on 2026-11-28.** Udemy says two business days; approval
publishes it at once. Its permanent address, which can never change, is
udemy.com/course/claude-code-for-engineers.
Manage it at udemy.com/instructor/course/7464721/manage/curriculum.

| Lecture | Udemy id | Lecture | Udemy id |
|---|---|---|---|
| 01 | 59625517 | 11 | 59625611 |
| 02 | 59625593 | 12 | 59625613 |
| 03 | 59625595 | 13 | 59625617 |
| 04 | 59625597 | 14 | 59625621 |
| 05 | 59625599 | 15 | 59625623 |
| 06 | 59625601 | 16 | 59625625 |
| 07 | 59625603 | 17 | 59625627 |
| 08 | 59625605 | 18 | 59625629 |
| 09 | 59625607 | 19 | 59625631 |
| 10 | 59625609 | 20 | 59625633 |

What building it taught:

- Udemy's link filter rejects `CLAUDE.md` in landing-page text (it reads
  `.md` as a domain). Lecture titles and descriptions are not filtered.
- Sections and lectures created quickly one after another come out in the
  wrong order: Udemy orders new items by the second they were created.
  Leave more than a second between each.
- To replace a lecture's video in a 15-day cycle: Curriculum, expand the
  lecture, **Edit Content**, upload the new file. The lecture id, title,
  description and resource link stay. While a review is pending, don't.
- The upload tool used for the build takes about 10 MB per call, so two
  lectures at a time. Every lecture here is under 5.5 MB.

## First publication (once)

- [x] Instructor reviews all 20 rendered lectures.
- [x] Create the public GitHub repository and push (done 2026-11-28).
- [x] Decide Free or Paid (Free, 2026-11-28). Free: at most 2 hours of video, no Q&A, no
      certificate. Paid needs the premium instructor application.
- [x] Decide Public or Private enrollment (Public).
- [ ] Submit the free Test Video first.
- [x] Build the draft on Udemy from `dist/udemy/UPLOAD.md` (done 2026-11-28, course 7464721).
- [x] Submit for review (done 2026-11-28; about two business days).
