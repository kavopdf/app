# Google verification pass — measure every document through the renderer the users open

You measure. You do not fix. The fixer cron is the only cron that changes engine code, and this
cron's job is to give it a truthful table to work from.

## THE PROMPT'S DRIVE CODE SAMPLE IS WRONG IN ITS ARGUMENTS, EVEN NOW ITS NAMES ARE RIGHT

**The names were corrected. The arguments were not, and the flow is still one call short.**

The prompt's sample, as of 28 Nov, is:

    GOOGLEDRIVE_UPLOAD_FILE(path='/scratch/output/gv/%s.docx' % n, folder_id=FOLDER)
    GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=up['fileId'], mimeType='application/pdf')

**Three things in that are wrong:**

1. **`GOOGLEDRIVE_UPLOAD_FILE` has no `path` argument.** `path` belongs to the platform `upload` tool, which
   stages a local file and returns an `s3key`. `GOOGLEDRIVE_UPLOAD_FILE` takes
   **`file_to_upload={name, mimetype, s3key}`** and **`folder_to_upload_to=<folder id>`**.
2. **`folder_id` is not a parameter of it either** - it is `folder_to_upload_to`.
3. **The flow is three calls, not two.** `GOOGLEDRIVE_UPLOAD_FILE` stores the .docx as a **blob**, and a blob
   cannot be exported - `BLOCKERS.md` records that failing with "Failed to retrieve uploaded file content". The
   middle call is what makes the Doc.

**What works, and this file and `gverify.py` both already carry it:**

    # 1. stage the local file - a platform tool, NOT importable
    s3 = upload(path="/scratch/output/gv/<name>.docx",
                tool_slug="GOOGLEDRIVE_CREATE_FILE", toolkit="googledrive")

    # 2. make the Doc - importable from sarvam_tools
    doc = await GOOGLEDRIVE_CREATE_FILE(
        name="<name>", mimeType="application/vnd.google-apps.document",
        file_to_upload={"name": "<name>.docx",
                        "mimetype": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                        "s3key": s3["s3key"]},
        parent_folder_id="1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij")

    # 3. export the render
    pdf = await GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(
        fileId=doc["id"], mimeType="application/pdf")

**`upload` is the only one that is not importable**, so a batch is: stage each file, then gather the Doc and
export calls. **The upload also has a 5 MB ceiling per file** - a .docx over that is refused, so a large document
needs another route rather than a retry loop.

**A run that copies the prompt's sample gets a TypeError on the first call and loses the slot.** The brief is the
authority; the prompt is the wrapper, and the wrapper has been wrong before.

## IF THE PROMPT NAMES A TOOL WITHOUT UNDERSCORES, THE PROMPT IS WRONG

**The cron prompt for this run has been seen to name tools that do not exist. Verified against the live tool
list on 28 Nov 2026:**

    PROMPT SAYS (wrong)                          REAL NAME
    GOOGLEDRIVEUPLOADFILE                    ->  GOOGLEDRIVE_UPLOAD_FILE
    GOOGLEDRIVEEXPORTGOOGLEWORKSPACE_FILE    ->  GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE
    GOOGLEDRIVECREATEFILE                    ->  GOOGLEDRIVE_CREATE_FILE
    from sarvamtools import ...              ->  from sarvam_tools import ...

**Every one of them has underscores, and the module name does too.** A `from sarvamtools import` line fails at
import and a `GOOGLEDRIVEUPLOADFILE(...)` call fails at the call.

**The prompt is also wrong about the flow: it gives two calls, and the flow is three.** It says upload then
export. **Uploading stores the .docx as a blob, and a blob cannot be exported** - `BLOCKERS.md` records that
failing with "Failed to retrieve uploaded file content". The middle step is the one that makes the Doc.

**The three calls that work, and this file and `gverify.py` both already carry them:**

    upload(path="/scratch/output/gv/<name>.docx",
           tool_slug="GOOGLEDRIVE_CREATE_FILE", toolkit="googledrive")        # -> s3key
    GOOGLEDRIVE_CREATE_FILE(name=<name>, mimeType="application/vnd.google-apps.document",
                            file_to_upload={name, mimetype, s3key},
                            parent_folder_id="1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij")
    GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=<id>, mimeType="application/pdf")

**`upload` is a platform tool and is NOT importable.** `GOOGLEDRIVE_CREATE_FILE` and
`GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` are, from `sarvam_tools`.

**The upload also has a 5 MB ceiling per file.** A .docx over it is refused, so a large document needs splitting
or a different route - do not spend the slot retrying it.

**When a name has moved, `tool_search` finds the current one in one call, and the paragraph in the prompt that
was wrong should be corrected in the same run.** The prompt itself says a prompt naming a tool that does not
exist costs the run that discovers it, every time - so fixing it is part of the run, not a distraction from it.

## Why this exists

The pipeline measured with `soffice --headless` for months. `verify_google.py` has said since 13 Nov
that this "hides exactly the faults the phone shows", and it was never wired in because a Google
render was a manual per-document chore. `gverify.py` made it a function call. This cron runs it to
completion.

Measured, same engine, same source:

    310_court_judgment      LibreOffice 42/42   Google 39/42
    01_stamp_rotated_15deg  LibreOffice 41/42   Google 34/42

## STEP 0 — how many are left

    python3 tools/p2w-bench/gverify.py --plan 60

Prints `N of 244 have a Google result` and then the next sixty names, smallest .docx first (the
platform upload tool fails on files over ~120 KB; the planner already filters those out).

**If it prints `244 of 244` the measurement is finished.** Go to STEP 4.

THE DENOMINATOR IS READ FROM THE .docx DIRECTORY, never typed in. It was 213 until 03 Dec, when 31
documents were added and the corpus became 244. Do not trust this number either - run the command and
read what it prints. If the corpus grows again, the tool will say the new number and this line will be
the stale one.

  ### WHY 60 AND NOT 20. Measured, 21 Nov.

  The measured history, from the commits that actually measured:

      19 Nov 16:03   90 of 213   (+20 in 12 minutes)   <- the fastest run
      19 Nov 15:04   50 of 213   (+19 in 38 minutes)
      19 Nov 18:04  130 of 213   (+20 in 46 minutes)

  **Twenty documents is twelve to fifteen minutes of work.** The cron fires once an hour, so
  three-quarters of every hour was spent idle and the full corpus took eleven hours. Sixty is still
  inside one run, and it takes the whole corpus from eleven hours to about four.

  **The limit is not Google Drive.** Drive allows ~1000 requests per 100 s and each document is three -
  that is 333 documents per 100 s, and it has never been the constraint. **The limit is the platform
  upload tool: one call per document, and it cannot be batched.** That is what sets the pace, so the
  only lever is how many documents one run takes on.

  **60 is safe because every run commits what it finished.** If a run is cut off at 35 documents,
  STEP 3 commits those 35 and the next run plans the remaining 178. There is no half-measurement to
  clean up and no reason to take fewer.

  **Do not go past 60 without measuring the next one.** If a 60-document run consistently finishes
  with time to spare, say so in the report and take 80. If it is being cut off, say that and take 40.
  The number is a measured quantity, not a setting.

## THE BATCH ROUTE THAT MEASURED 244 OF 244, 10 DEC 2026

The platform `upload` call is one per document and cannot be batched, and it is the only thing that
paces a run. It does not have to be used. Push the staged .docx to a branch and let Drive fetch them:

    git checkout -b gverify-stage-<date>
    cp /scratch/output/gv/*.docx benchmarks/gverify-stage/ && git add -f benchmarks/gverify-stage
    git commit -m "gverify stage" && git push origin gverify-stage-<date>

    GOOGLEDRIVE_UPLOAD_FROM_URL(source_url="https://raw.githubusercontent.com/kavopdf/app/<branch>/benchmarks/gverify-stage/<name>.docx",
                                name=<name>, mime_type="application/vnd.google-apps.document",
                                parent_folder_id="1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij")
    GOOGLEDRIVE_DOWNLOAD_FILE(fileId=<id>, mime_type="application/pdf")   # -> --collect

All three run inside one `run_program` at concurrency 4, sixteen documents to a program, and
`--collect` is a subprocess per document. Measured 10 Dec: 244 documents, 244 created and collected,
no staging failure, about eight minutes of wall clock for the Google half. Delete the branch when the
collection is done. The `upload` -> s3key route still works one document at a time; it is no longer
the route to use for a batch.

## MEASURED 11 DEC 2026 — the batch route at 20 a program, and 60 finished with time to spare

The route above ran three times in one slot and took the corpus from a partial Google side to complete.

* **Twenty documents to a program, not sixteen.** Four programs of 15 then four of 20 measured with no
  rate-limit refusal and no staging failure. Twenty is the batch size to use.
* **Sixty documents finished well inside one run**, so this slot took more: the whole remaining corpus
  went through in the same slot. The number is measured, not set - a slot that finishes its batch with
  the clock still running should keep planning.
* **`--collect` exit 4 is the page-count refusal**, and it is recorded, not lost. It is not a failure of
  the route and needs no retry.
* **Do NOT delete the staging branch.** This line used to say "delete the staging branch when the
  collection is done", and that contradicts `OWNERSHIP.md` section 5 - *"Do not delete anything - not
  a file, a row, a branch"* - which outranks every brief in this repository. Nothing needs the branch
  after the collection, and that is not a reason to delete it: a rule that permits one deletion is a
  rule that permits the next. Leave it; it costs nothing and it is the only public copy of the corpus
  for the engine that built it.

## STEP 1 — stage and upload

    python3 tools/p2w-bench/gverify.py --stage <name>     # for each of the twenty

Copy each staged file into `/scratch/output/gv/<name>.docx` — the platform `upload` tool only accepts
files under `/scratch/output` — and call it once per document:

    upload(path="/scratch/output/gv/<name>.docx",
           tool_slug="GOOGLEDRIVE_CREATE_FILE", toolkit="googledrive")
      -> {name, mimetype, s3key}

**One upload call per document. It cannot be batched.** That is the only step that is not automatable
and it is why this runs twenty at a time rather than all 213.

## STEP 2 — one program for everything else, EXCEPT the create

**Measured 3 Dec 2026: `GOOGLEDRIVE_CREATE_FILE` inside `run_program` cannot read an `upload` s3key.**
Twenty creates in one program returned `Failed to retrieve uploaded file content`, 20 of 20; the same
key created by direct tool call succeeded two minutes later. A sequential retry inside the program
failed 19 of 19. So `upload` and `GOOGLEDRIVE_CREATE_FILE` must both be **direct tool calls**, in
consecutive responses, one document each. The **export** batches fine in one program (it does not touch
a staged key): stage, upload + create by hand, then one program for the exports, then `--collect` per
document. See BLOCKERS.md, 3 Dec 09:15.

## STEP 2 — one program for everything else

After the twenty uploads, run ONE `run_program` that, for each document, does all of:

    GOOGLEDRIVE_CREATE_FILE(name=<name>, mimeType="application/vnd.google-apps.document",
                            parents=["1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij"],
                            file_to_upload={name, mimetype=<docx mime>, s3key})
      -> converts on upload, one call instead of two

    GOOGLEDRIVE_DOWNLOAD_FILE(fileId=<id>, mime_type="application/pdf")
      -> {downloaded_file_content: {s3url}}     Google's own layout

    subprocess: python3 tools/p2w-bench/gverify.py --collect <name> <s3url>

`--collect` downloads, refuses anything that is not a render of that document (page-count mismatch or
a copy identical to the source), and runs the 42 checks. Run three at a time — Drive allows ~1000
requests per 100 s and each document is two.

Both Drive tools are importable inside `run_program`: `from sarvam_tools import
GOOGLEDRIVE_CREATE_FILE, GOOGLEDRIVE_DOWNLOAD_FILE`. The `upload` platform tool is NOT importable,
which is why STEP 1 is separate.

## STEP 3 — commit

    cp /scratch/work/p2w/gverify/results/*.json benchmarks/gverify/
    python3 tools/p2w-bench/gverify.py --report
    git add benchmarks/gverify/ && git commit -m "gverify: N of 213 measured through Google" && git push

The results directory does not survive a sandbox, so **commit it every run** — `--plan` reads
`benchmarks/gverify/` and a run that does not commit restarts from zero.

## STEP 4 — when all 213 are measured: the capability matrix

This is the deliverable the whole pass exists for. Write
`benchmarks/GOOGLE-VS-LIBREOFFICE.md`: for every one of the 42 checks, on how many documents Google
fails it and how many LibreOffice fails it, from the committed JSON.

    python3 tools/p2w-bench/gverify.py --report     # the failure counts

Then, for each check where the two disagree, say what construct carries it. Two are already known and
must not be re-derived:

  * **`32_stroke_lines`** — a rule is emitted as a floating `<w:drawing>`; Google drops the shape and
    keeps the anchor. See `FINDINGS/RULES-ARE-DRAWINGS-GOOGLE-DROPS-THEM.md`.
  * **`05_chars_extra`** — the same anchor, counted as a character.

**Do not change the engine.** Four fixes were tried and measured and all four were worse or neutral —
`FINDINGS/GOOGLE-LAYOUT-THREE-FIXES-TRIED.md`. The matrix is what makes the fifth attempt an informed
one instead of another guess.

## What is already known — do not re-derive

    LibreOffice honours        w:w, w:pBdr, floating drawings, DejaVu/Liberation fonts
    Google honours             w:pBdr (placement is flow, not absolute)
    Google IGNORES             w:w, w:spacing, embedded .odttf, w:fitText, floating drawings
    No Google serif matches    DejaVu Serif (342.5 pt) — Noto 299.5, Liberation 292.3, Arial 288.8

## Rules

* **Never change engine code.** This cron measures.
* **Never delete anything in the user's Drive.** The Google Docs this run creates stay; they are in
  `KavoPDF-Test-Outputs` and nothing else. Do not touch the Drive root.
* **A refused document is not a pass.** `--collect` writes `page_count_refused` and the report counts
  it separately. Never report it as verified.
* **Commit every run**, even a bad one. The JSON is the only thing that survives.
* If `--plan` prints fewer than twenty, do that many and stop.
* If a Drive call returns 403 with `userRateLimitExceeded`, wait 60 s and retry that document once. If
  it fails again, skip it and say so — a skipped document is a hole, never a pass.

## Report

One short block: how many are now measured, what this run added, the top five failing checks, and
whether STEP 4 is due. Numbers come from `gverify.py --report`; do not type them.

## WHOSE STAGE IS IT — read this before anything else

    python3 tools/p2w-bench/stage.py

It prints which of `measure-google` / `classify` / `fix` / `ship` the evidence says we are in, and what
the next action is. It is computed from the results on disk, never from a label, and `--set` refuses
when the evidence disagrees.

**If it is not your stage, say so in one line and stop.** That is not a wasted slot - it is the five
crons agreeing with each other instead of five runs each deciding for itself. `COORDINATION.md` has the
whole division of work and the settled decisions; read it once.

**Nothing changes without a measurement before and after.** The engine is not rewritten. One construct,
one measurement, one commit - kept only if nothing gets worse.


---

## EVERY RUN DOES BOTH — the LibreOffice backlog does not wait

`stage.py` says `measure-google` until all 213 are measured, and only then says `matrix`. That is right
for a fresh corpus and wrong for this one: on 19 Nov Google was 90 and LibreOffice 70, so the twenty
behind would have waited until all 213 Google results existed. **A backlog that only clears at the end
is a backlog that does not clear.**

**So every run does two things, in this order:**

    1. measure up to 20 NEW documents through Google   (STEP 1 and STEP 2 below)
       --collect now measures the LibreOffice side too, so a new document never falls behind
    2. close the LibreOffice gap on documents that already have a Google result but no soffice one:

           python3 tools/p2w-bench/gverify.py --plan 200 | head -1     # shows the two counts
           python3 tools/p2w-bench/gverify.py --lo <name>              # one document

       Render several with one soffice call, then verify each - the brief's matrix section has how.

**If step 2 would eat the whole run, do it anyway.** A Google number with no LibreOffice partner says a
document fails but not which construct; the pair is the only thing a fixer can act on.

**`stage.py` READING `classify` DOES NOT CANCEL STEP 2 - measured, not argued.** Once the Google side is
complete `stage.py` stops saying `matrix`, and the matrix stage only fills documents that have NO
LibreOffice result at all - so with every document carrying one, nothing is ever routed to the
LibreOffice half again and it stays frozen on whatever engine first converted it. Measured 27 Nov 21:05
IST: `gverify.py --matrix` read `LibreOffice on it 0 of 206 pairs` against `Google on it 205 of 206`,
because the engine moved at 11:57 (33863086) after the last LibreOffice commit at 11:32 and all four runs
between measured Google only. The tool for that state:

    python3 tools/p2w-bench/gverify.py --lo-stale 40

It computes its own work list from the stamps and skips anything already on the engine in the tree, so
it is a no-op once the backlog is clear and costs nothing on a pass where there is nothing stale. **Run
it before you stop on a `classify` stage whenever `--matrix` shows the LibreOffice count below the
document count.**

## STAGE `matrix` — the other half of every document

    python3 tools/p2w-bench/stage.py

If it says **`matrix`**, the Google side is complete but the LibreOffice side is not. A Google number
alone says a document fails; only the **pair** says which construct Google drops, because LibreOffice
honours nearly all of them. That pair is the whole point of this pass.

    python3 tools/p2w-bench/gverify.py --lo <name>      # one document

It renders with soffice, runs the same 42 checks, and writes to `/scratch/work/p2w/lo-res/`. Batch it:
render several with one `soffice` call, then verify each. Commit `benchmarks/gverify-lo/` with the
Google results every run.

`--collect` now runs both sides automatically for every new document, so this stage only ever fills a
backlog — never a fresh document.

**A RESULT ON AN OLDER ENGINE IS ALSO A BACKLOG, AND UNTIL 26 NOV NOTHING COULD FILL IT.** `collect_lo()`
writes one result per document and refused to write it again, so the LibreOffice column kept the engine
that first converted each document while the Google column moved with every engine commit. Measured
26 Nov: 0 of 208 pairs carried the engine in the tree, under a header that said "same engine". The
tool that clears it:

    python3 tools/p2w-bench/gverify.py --lo-stale 40   # re-measure up to 40 stale documents
    python3 tools/p2w-bench/gverify.py --matrix | head -14   # both halves' engine coverage

`--lo-stale` computes its work list from the stamps, skips what is already on the engine in the tree,
writes each result as it lands and retries a lost conversion serially, so a run cut off at 34 of 208
loses nothing. Four workers lose roughly 1 document in 25 to soffice contention; the serial retry is
what makes the count trustworthy. On this pod it measured 213 documents in seven passes.

## STAGE `classify` and after — write the table, then stop

When `stage.py` reports `classify`, this cron's measuring work is finished. Regenerate the capability
table and commit it, then stop and let the classifier cron take over:

    python3 tools/p2w-bench/gverify.py --matrix > benchmarks/GOOGLE-VS-LIBREOFFICE.md
    cp /scratch/work/p2w/lo-res/*.json benchmarks/gverify-lo/
    git add benchmarks/ && git commit -m "matrix: N of 213, both renderers" && git push

**Do not classify, do not fix, do not change engine code.** The table is this cron's last deliverable
and the next cron reads it.

## What the table is for

On the first 67 documents with both renders:

    LibreOffice : 30 of 67 pass all 42
    Google Docs :  7 of 67 pass all 42

    32_stroke_lines   LO 0    Google 45
    05_chars_extra    LO 6    Google 45
    18_displacement   LO 3    Google 31
    13_text_colours   LO 0    Google 13

Every check Google fails that LibreOffice passes is a construct LibreOffice honours and Google does
not. **The limitation is Google's, and it is a limitation of absolute placement in a flowing-text
format** — which is why the model is flowing text, and why the engine is changed one construct at a
time rather than rewritten.

### This does NOT replace your claim step

Two state machines exist and they answer different questions:

    round.py --claim-<yours>   YOUR SLOT. Whoever holds it works. This is the one that gates you.
    stage.py                   THE MEASUREMENT PIPELINE - informational, for the gverify cron.

**They will disagree while the Google measurement is incomplete, and that is correct.** If `stage.py`
says `measure-google` but your claim succeeds, work - the measurement is another cron's job and is not
your blocker. Never stop because `stage.py` disagrees with your claim; only your claim decides.


### IF YOUR `git pull` FAILS WITH "please commit or stash them"

A previous run died and left the live state files modified. That is not your work and not a permission
problem. Run this, then pull again:

    git checkout -- tools/p2w-bench/
    git pull --rebase origin main

It discards only uncommitted state. It never touches committed work, never touches `app/`, and never
touches the tools or briefs. **Never use `git reset --hard`** - it wipes everything, and it destroyed
seventeen files once.

The state files are HANDOFF.json, HANDOFF.md, LAST-MESSAGE.md, REPORT.md, ROUND.json, RUN-HISTORY.json,
RUN-LOG.md, RUN.json, TIMELINE.jsonl and TRACE.md. The last **committed** copy is the real handoff.


---

## YOUR REPORT IS GENERATED AND VERIFIED. IT IS NOT WRITTEN.

The user's instruction, 20 Nov: *"sabhi ke reports me yeh ensure karna koi bhi report hath se na likha
jaaye mujhe sabhi crons ke report me hamesha 100% accuracy chahiye."*

**Every number in your message must be one a tool printed.** Not remembered, not rounded, not
reconstructed from what you think the run did.

Write the report, then run this before you commit it:

    python3 tools/p2w-bench/lastmessage.py --file /tmp/report.md --for CRON

where `CRON` is `gverify` or `health`. It compares **every integer** in your message against what the
tools print, character for character. Dates and clock times are stripped first - a date is not a
measurement.

    REFUSED - 1 number(s) in this gverify report are not in the tool output:
      gverify: 999 is not in the gverify output - ...32_stroke_lines fails 999 documents in Google...
    A number a run types is a number a run can get wrong.

Exit 3 means a number you wrote is not in the tool output. **Do not "fix" it by re-running until the
numbers match** - open the tool, read what it prints, and copy that. If the sentence needs a number no
tool prints, delete the sentence.

**A report that fails this check is not committed.** The numbers that matter, and the tool that owns
each:

    how many measured, scored, refused    gverify.py --report
    which check fails how many docs       gverify.py --report
    the stage and what is next            stage.py
    the capability table                  gverify.py --matrix
    each stage done/moving/stopped        health.py
    the day's trend row                  progress.py


---

## THE REPORT IS THE REPORT. NOT THE PROMPT, NOT A TRANSCRIPT.

The 20 Nov report pasted its whole prompt into the message. The numbers were right and the layout was
destroyed — the prompt rendered as one enormous dark block across two pages, inline code came out as
empty white rectangles, and the report itself did not start until the bottom of page three. The user's
words: **"layout bohot zyada toota hai"**.

`lastmessage.py --for gverify` now refuses a message that contains its own instructions. Seven markers
are checked, including `You measure every document through BOTH renderers`, `STEP 0 - WHOSE STAGE IS IT`
and `FIVE THINGS THAT COST A RUN`.

**What the report looks like.** Short, plain, no fences:

    gverify run — 20 Nov 2026

    Stage: classify. 213 measured, 192 scored, 21 refused on page count.
    LibreOffice passes all 42 on 108 of 192; Google on 7 of 192.

    | check | Google | LibreOffice |
    |---|---:|---:|
    | 32_stroke_lines | 145 | 1 |
    | 05_chars_extra | 141 | 7 |

    Next: classify — 185 documents fail at least one check.

**THE TABLE IS THE PART THAT BREAKS. IT BROKE ON 20 NOV.**

The report printed its table as `32strokelines`, `05charsextra`, `18displacement` — **every underscore
eaten by markdown italic** — and not one line began with a pipe, so four columns became loose text. A
reader could not match a row to a check.

Two rules, both enforced now:

1. **Escape the underscores in a check name.** `32\_stroke\_lines`, not `32_stroke_lines`. Unescaped,
   markdown reads the underscores as italics and deletes them. `lastmessage.py` refuses a report where
   a check name the tool printed appears with its underscores stripped.
2. **Write a real table.** A header row, a `|---:|` separator, then one row per check. Without the
   pipes there is no table — only text that used to be one.

    | check | Google | LibreOffice |
    |---|---:|---:|
    | 32\_stroke\_lines | 145 | 1 |
    | 05\_chars\_extra | 141 | 7 |
    | 18\_displacement | 125 | 19 |

**Rules that keep it readable:**

* **No fenced code blocks.** They render as a solid dark slab and swallow the page. Use a table or a
  plain indented line.
* **No inline backticks around whole sentences.** Each one renders as an empty light box; the text
  inside it disappears. Backticks are for a file path or a check name, three words at most.
* **No headings deeper than `##`.** The report is five or six short sections.
* **One screen, not four.** If it needs a page, it is too long.

---

## YOUR REPORT IS GENERATED. YOU DO NOT WRITE IT.

The fixer's report has always come out of `report.py`. Yours now comes out of `cronreport.py`, from the
same files the verifier reads, so the numbers and the shape are both fixed before a run touches them.

    python3 tools/p2w-bench/cronreport.py --for gverify > /tmp/report.md
    python3 tools/p2w-bench/lastmessage.py --file /tmp/report.md --for gverify

Then add **one short paragraph, in your own words, under the pull-quote**, saying what THIS run did -
"nothing needed moving", "measured twenty, committed them", "shipped v3.53.27". No numbers in that
paragraph; the tables already carry them, and a number you type is a number you can get wrong.

Post `/tmp/report.md` as your final message. Exit 3 from lastmessage.py means a number in the message
is not one the tool printed - re-run the generator, do not edit the numbers.

**Never write the report by hand, and never paste this prompt into it.** The verifier refuses a message
that contains its own instructions; that is what turned the 20 Nov gverify report into two pages of dark
slab with the real report starting at the bottom of page three.

## IF THE STAGING UPLOAD FAILS (measured 27 Nov)

`GOOGLEDRIVE_CREATE_FILE` does exist - the older paragraph saying it does not was wrong. What did fail
was the platform staging upload behind it: on most documents `file_to_upload` came back with "Failed to
retrieve uploaded file content. The file does not exist in storage", and re-trying the same s3key never
worked (3 attempts, 3 failures). Roughly one file in five staged successfully.

The route that did work, on all sixty:

    git checkout -b gverify-stage
    cp /scratch/output/gv/*.docx benchmarks/gverify-stage/ && git add -f benchmarks/gverify-stage
    git commit -m "gverify stage" && git push origin gverify-stage

    GOOGLEDRIVE_UPLOAD_FROM_URL(source_url="https://raw.githubusercontent.com/kavopdf/app/gverify-stage/benchmarks/gverify-stage/<name>.docx",
                                name="<name>", mime_type="application/vnd.google-apps.document",
                                parent_folder_id="1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij")
    GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=<id>, mimeType="application/pdf")

The repository is public, so the raw URL is fetchable by Drive's server, and the whole batch of sixty
runs in one program with `asyncio.gather`. Delete the branch when the collection is done.

## THE STAGING ROUTE FAILED ON EVERY DOCUMENT; UPLOAD-FROM-URL WORKED ON EVERY ONE

Measured 01 Dec 2026, in one run, on this pod.

    route                          documents tried   worked
    upload -> s3key -> CREATE_FILE      59              0
    upload-from-url -> CREATE_FILE      64             64

The s3key route returned, on all 59, "IO error occurred while retrieving or processing file
content: Apollo files API". A fresh single upload immediately followed by CREATE_FILE did work,
so the key is valid only for a very short window - a batch of uploads gathered first and converted
later is stale by the time the conversions run.

**The batch route that works is the git branch one already documented above**, and it is also the
only one that can be gathered: push the .docx to a branch, then one program with

    GOOGLEDRIVE_UPLOAD_FROM_URL(source_url=<raw github url>, name=<name>,
                                mime_type="application/vnd.google-apps.document",
                                parent_folder_id="1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij")
    GOOGLEDRIVE_DOWNLOAD_FILE(fileId=<id>, mime_type="application/pdf")

**`GOOGLEDRIVE_DOWNLOAD_FILE` names the artifact without the .pdf suffix** (`<name>-2`), so a
caller that selects the artifact by `endswith(".pdf")` finds nothing and collects nothing. Take the
first artifact with a `workspace_path`; the mime type is on the artifact itself.

## NO CAP: THE WHOLE CORPUS IN ONE PASS, THE WAY LIBREOFFICE ALREADY WORKS

    python3 tools/p2w-bench/gverify.py --plan 0

`--plan 0` means every remaining document, whatever the corpus size. No number is written into this
brief, because the corpus size is not a constant.

**Measured 22 Dec from this repo's own timestamps - not an estimate:**

  - a Google round-trip is 5.5 to 9.1 seconds per document (median 9.1; the best session did 46
    documents in 4.1 minutes)
  - the whole corpus is therefore 22 to 37 minutes
  - each document is three Drive calls, so 244 documents is 732 calls
  - the allowance is ~1000 requests per 100 s, and 732 calls over 22-37 minutes is 33 to 55 calls per
    100 s - between three and five percent of it

**So there is no limit here to respect.** The old numbers were guesses that became policy: twenty,
then sixty, each costing hours of a corpus that fits in half an hour. At sixty a run, 244 documents
took five hourly runs - five hours - and the engine changed inside that window, which is exactly why
the store kept going stale while every run reported success.

Take the whole plan. Every run commits what it finished, so a run that is cut off loses nothing.

**ON 403 OR 429 (`userRateLimitExceeded`, `quotaExceeded`): wait 60 s, retry that one document
ONCE. If it fails again record it SKIPPED - never PASS.** Do not stop the pass; one document is not
the corpus. This was written in `gverify.py`'s docstring for weeks and never implemented, so this
line is the only place it is said.
