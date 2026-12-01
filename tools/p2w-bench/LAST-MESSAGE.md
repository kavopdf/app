# P2W Fixer — 01 Dec 2026, slot 17:55

**I took `18_displacement` and the class turned out to be two different defects. I fixed one of them in Google
and priced the change out of this slot; the other is the lead.** Nothing was kept, and the reason is a measured
cost, not a shortage of attempts.

# P2W Fixer - Run Report

**01 Dec 2026 · slot 17:55 → running IST · 19 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (56 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:13 | **lead** | 0/None | Google lays a table row at the nearest multiple of 0.75pt to w:trHeight (5 probe points, 355 separates nearest from floor); 17.00pt pitch is off-ladder so 340tw rounds to 17.25 on every row and accumu |

## Why nothing moved, in this run's own words

> Nothing moved because the class I took cannot be moved by a declaration change alone, and I proved that in
> Google rather than asserting it.
>
> `18_displacement` was taken because the previous fixer run left a named next measurement and this run made it.
> That measurement changed what the class *is*. The engine asks Google for the correct y — a `p2w.debugCell`
> dump of the placement branch shows `dBase = 0.0` on all 17 rows of `72_bank_statement` — so every hypothesis
> that the request, the cap or the clamp is wrong is dead. What is wrong is Google's side of the contract:
> Google lays a table row at the **nearest multiple of 0.75 pt** to the declared `w:trHeight`, on five probe
> points, and 355 tw separates "nearest" from "floor" cleanly (predicts 17.25, measured 18.00).
>
> That is a real law, and it has a real fix: a 17.00 pt pitch is off that ladder, so 340 tw rounds up on every
> single row and the +0.25 pt accumulates to +4.25 pt by the foot of the table. Alternating the ladder points
> 2:1 around 17.00 makes the error a sawtooth that never grows. Built as a probe and measured in Google Docs on
> the same document: `max|dy|` 3.42 -> 0.83 pt, **41/42 -> 42/42 PASS**.
>
> So why is it a lead and not a kept change? Because the change is corpus-wide and the gate is priced above the
> slot. 2059 of 2394 corpus rows (128 of the 144 documents that carry a table, 86 % of rows) have an off-ladder
> `w:trHeight`, so this is not a narrow edit; the commit gate needs the whole corpus re-measured on the new
> engine, and `score-slice.py` alone is ~43 minutes before `rank.py` and `regress.py --check` can run. Starting
> that at minute 25 of a 90-minute slot would have left the corpus half-measured at the end — and a half-measured
> corpus fails `regress.py --check`, which is the pre-commit hook, which would have blocked this report as well.
>
> The second half of the class is a lead worth more than the half I fixed: the header row on 72 is laid 3.75 pt
> short of its declaration, and that single defect is 3.42 of the 3.42 pt the document fails on. It is
> content-driven, not `trHeight`-driven — either `trHeight` 360 -> 435 or `w:before` 348 -> 423 moves it by
> exactly 3.75 pt and lands it on the source's 18.00 — and I could not find the term that produces 75 twips. I
> did not write a -75 constant into the engine on one document's evidence. That is the next run's first
> measurement, and it is cheap: three probes on one document, about two minutes each.
>
> One bookkeeping fix, recorded because it makes every run distrust its own report: the claim commit carried
> `RUN.json` `attempts: 1` for a run with no attempt records in its window, so the first real attempt read
> "counter 2 vs history 1" and the report printed a self-check disagreement. The counter is now derived from
> the history, which is 1, and the self-check clears.

### The run before this one said

> No document became clean this run, and the reason is a measurement, not a shortage of time.
>
> `60_text_column_right_edge` was the largest class no finding had root-caused - 48 of 206 scored
> documents, five of them failing it and nothing else. I took it because a fix there was worth five
> clean documents with a straight road to the other 43.
>
> The page, the engine and the renderer, read on `302_radiology_report`:
>
> * the page draws its widest body line to **543.74 pt** at 8.5 pt in **DejaVuSerif**;
> * the engine writes `w:rFonts w:ascii="DejaVuSerif"`; `faceName()`'s `BASE14` table maps Liberation,
> Arial, Times and Courier onto faces a reader has, and **DejaVu is not in it**;
> * Google Docs has no DejaVu and substitutes **Arial**, a sans face 14-15 % narrower. The same line
> rendered to **475.60 pt**, 68.1 pt short, and the check fired `under`.
>
> So I tested the obvious fix by measurement rather than by argument - the same .docx, only the family
> name changed, through the real Drive round trip: Georgia 472.94 pt (still fails), **Noto Serif
> 510.55 pt, inside the check's 32.68 pt one-word slack, 42/42**.
>
> That looked like a kept fix. It was not, and finding out why is the run.
>
> The engine was changed to name `Noto Serif`, built, the corpus converted, and the gate passed on both
> legs (docx no document worse, txt 210/214 unchanged, google-safe clean). Then the **engine's own
> output** was measured in Google: **41/42, `60` passing, `53_embedded_faces` newly failing**. The fix
> had moved the failure, not removed it.
>
> A second agent was sent to find out what `53` actually wants. It reads **only** `word/document.xml`
> and `word/styles.xml` (verify_google.py:4773-4834) - never `word/fontTable.xml`, so no package change
> can satisfy it - and it requires that for every family the **source PDF drew with**, the .docx carries
> at least 25 % of that family's characters under the **same normalised name**. `SAME_FACE` forgives six
> renames and deliberately excludes DejaVu.
>
> That closes it: for a DejaVu-drawn document the two checks ask for opposite things.
>
> * keep `DejaVuSerif` -> `53` passes, Google renders 15 % narrow, `60` fails.
> * name a face Google has -> `60` passes, the name no longer matches the source, `53` fails.
>
> **No engine byte can satisfy both.** `60` is measuring the consequence of `53`'s requirement, so the
> defect is in the instrument, not the engine - and the fix is the one the file already made for
> Liberation: admit `dejavuserif -> notoserif` to `SAME_FACE` with the width measurement as the reason,
> then re-measure the five solo-60 documents. That is a before/after on the same renders that this slot
> did not have time to run, so it is written up rather than landed.
>
> Two corrections this run owes the next one:
>
> 1. The `Noto Serif` variant first scored **42/42**. That score was taken **without `--docx`**, and
> line 2164 makes `53` pass vacuously when `--docx` is absent. It was an unmeasured check, not a
> clean document. Any "a font rename made it clean" claim must be scored through `gverify.py
> --collect`, which always passes `--docx`.
> 2. The engine change is **reverted in the tree**. It makes no document clean, and `53` newly firing is
> unmeasured on the other 213, so leaving it in would be an unmeasured Google risk. The measurement
> is the deliverable; the byte is not.
>
> What did move: the class that nobody had root-caused now has a mechanism, a number on the page, and a
> proof that the next move is an instrument change with a named tolerance rather than another engine
> patch. That is the whole of `FINDINGS/60-vs-53-DEJAVU-SERIF-IS-UNSATISFIABLE-01DEC-fixer.md`.
>
>
>
>
>
>
>
>
>
>
> No engine change was made, and that was the decision, not an accident.
>
> The two candidates on the table were both engine changes whose only judge is a Google render, and the
> slot's 90 minutes hold exactly one 43-minute corpus pass. Spending it on a change I could not verify
> in Google would have ended the run with an unmeasured engine change and a gate it cannot pass.
>
> So the run took the pipeline's own blocker first, because it is the thing every future engine change
> waits behind:
>
> 1. The instrument could not close the corpus. `p2w.py` counted only real measurements as progress, so
> a document that fails deterministically stayed "remaining" for ever and `score-slice.py` could
> never print DONE. Measured before/after on 12 real documents: remaining 3 -> remaining 0 with the
> 3 failures named. Committed 7059f34c.
> 2. With that fixed, the full corpus ran on this pod: 213/213, 0 remaining, 0 failures; rank.py
> published 213 rows; regress.py --check PASS in both formats and google-safe clean. Four pending
> ratchet items are closed by it - the whole corpus has now been re-measured on the engine that
> carries their kept fixes, and no document got worse.
> 3. The 18_displacement dither lead, which the last two runs carried, was measured and stopped: it
> cannot fire. For a single-line row `rowLineTw` is `cellLineHere`, the table's average pitch
> (DocxWriter.java:6525/6531), so `rowHeightTw = max(pitch, pitch)` (6571) and the only lever is the
> flat 0.5 pt rung at 6601. Declaring below the pitch - what a dither needs - requires lowering the
> one-line cell's line height, which 6347-6349 records as moving 42 documents' cell text. That is
> the finding, with before-numbers on the five documents the 25 Nov dither finding names.
>
> What did not move: no document, because no engine byte changed. What did move: the gate that stands
> between an engine change and a commit.
>
> Accounts share 14% of their significant words - a different account (the cut is 50%).

Accounts share 18% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **11 min ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **210** (98.1%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 17:55 → running · 19 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 41 |
| Longest silence | **3.8 min** — from 18:09:32, after `probe A: trHeight-5tw on 72 in Google` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `####` |
| build - compiling the engine | **6 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **1 min** | `##` |
| record - attempt, handoff, class rows | **1 min** | `##` |
| other - not attributed to a tool | **4 min** | `######` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `18 B: dumping beforeTw/capTw/baseline on 72`
- `Google loop on 72 to read Google's row pitch`
- `probe A: trHeight-5tw on 72 in Google`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 26 item(s) you can close - run pending.py and take them in its order before the class below. READ THIS BEFORE THE REGRESSION WORK BELOW - THE 84-DOCUMENT REGRESSION IS REAL, AND TWO EARLIER AGENT NOTES ABOUT IT WERE WRONG. 1. share@5px: LOW IS GOOD. It is the share of ink MORE THAN 5 px from where it belongs - p2w.py:1053 returns problem 'none' when share5 <= 1.0, commented 'at most 1 % of ink over 5 px away', and median_pt agrees: rank 1 (041122, share5 98.65) has a 477.6 pt median displacement, rank 213 (412_page_labels_roman, share5 0.0) has 0.0. So a FALL is an improvement and a RISE is a regression. The rank column is sorted worst-first (p2w.py:2033, key=lambda x: -x['share5']), which makes the highest number look best; it is not. cronreport.py and regress.py both had this right and an agent commit briefly inverted them - reverted in 91aedeb. Do not invert them again on the strength of the rank column. 2. THE SPACER IS NOT THE CAUSE of the 84. That is commit 8fb4f503 (27 Nov 02:13), which replaced min(wantTw, roomTw) with 0.70 * wantTw at DocxWriter.java:6171. min(fraction, room) was built, converted and measured on table-with-no-header-row: 47.48 -> 47.48. The files differ, the score does not move by a hundredth. That candidate is spent. 3. THE WINDOW, so nothing has to be re-derived. share5 for table-with-no-header-row was 0.61 at 6582e6a7 (26 Nov 20:47) and 47.48 at 560986db (27 Nov 20:43). Two engine commits sit between them and both are still in the tree, neither reverted: 8fb4f503 and 33863086. Of the 84 documents that got worse, 40 are table-shaped at a mean delta of +9.9 against +3.4 for everything else - that ratio is the evidence for one construct rather than 84 faults, and it is what makes 33863086 worth a slot while the other 44 are not. 3b. WHAT IS STILL UNTESTED: 33863086, 'a single-line cell is written at its row's height', against a document with 78 w:tr rows. Test it the only way that counts - revert that one commit on a built engine, convert, measure share5, and require the number to move before believing anything. 4. THE GATE IS NOT BLIND and does not need fixing for this: it refuses a RISE, which is what a regression is. It did its job on 27 Nov - it refused every commit for nine hours after 33863086 landed because the table was measured on d28ca751 while the tree was a05b20eb. What followed was a MEASUREMENT commit (560986db) that republished the table with the damage in it. 5. THE HOLE THAT IS REAL AND STILL OPEN: a measurement commit is checked only for engine-vs-table agreement, not for table-vs-table. 560986db moved table-with-no-header-row 0.61 -> 47.48 and landed. Whatever a run does about the engine, the measurement commit needs the same ratchet as an engine change. 6. TWO MISTAKES THAT COST TIME, SO THEY ARE NOT REPEATED: ConvertOne takes <in.pdf> <outDir>, not a file path - a file name makes every 'docx' a directory and measure_doc then retries soffice against it for nine minutes. And a mechanism whose arithmetic matches a symptom is not evidence: 160 tw = 8 pt next to a median_pt of 4.8 read like proof and was not. AFTER THAT, the order is unchanged: run corpus-changed.py --record straight after the conversion (the manifest is what lets score-slice.py score only the documents a patch moved - ~30 s instead of ~43 min), then score-slice.py, then rank.py and regress.py --check. READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 26 item(s) you can close - run pending.py and take them in its order before the class below. apply PATCHES/ANNOT-CONTENTS-PRINTING-ONLY-01DEC.patch, build, convert --force, then START score-slice.py BY MINUTE 10 - a fresh pod pays 43 min for 213 docs and the store is not in git

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## What this run decided, and why

**The class.** `18_displacement` — not because `classpick.py` suggested it, but because the 01 Dec 08:06 fixer
run ended with one named next measurement and this run could make it. Its `--leverage` figure of 48.3 is a
weight, not a count; the real ceiling is 21 solo documents, and the class is at least three mechanisms.

**The measurement that changed the question.** A `p2w.debugCell` dump of the placement branch
(`DocxWriter.java:6900-6920`, added and reverted) prints, per cell, the page's own baseline, the row top, and
the baseline the declared `before + LINE_BASE*box` will produce. `dBase = 0.0` on all 17 rows of
`72_bank_statement_no_rules_right_amounts`. The engine asks for the right y. Every "the cap / the clamp / the
request is wrong" hypothesis is dead, including the one left open on 01 Dec.

**What is actually wrong.** Google does not lay a row at the declared `w:trHeight`; it lays it at the nearest
multiple of 0.75 pt. Five probe `.docx` files, one declaration changed each, rendered by Google Docs:

| declared | Google's row pitch |
|:--|--:|
| 335 tw (16.75 pt) | 16.50 pt |
| 340 tw (17.00 pt, the engine's) | 17.25 pt |
| 345 tw (17.25 pt) | 17.25 pt |
| 350 tw (17.50 pt) | 17.25 pt |
| 355 tw (17.75 pt) | 18.00 pt |

355 separates "nearest" from "floor": floor predicts 17.25, measured 18.00. So a page whose pitch is off the
0.75 ladder is laid on the same side every row and the error **accumulates** — 17 rows of +0.25 pt is +4.25 pt
against a 2.98 pt tolerance at 8.5 pt.

**The fix works, and it was measured in Google.** Alternating the ladder points 2:1 around 17.00 keeps the
error a sawtooth instead of a sum. Built as a probe on the engine's own `.docx` and rendered: `max|dy|`
**3.42 to 0.83 pt**, `18_displacement` **FAIL to 42/42 PASS**. The 1:1 arm was the refutation control and moved
the wrong way (`max|dy|` 5.42), which is the model predicting itself.

**Why it is a lead, not a kept change.** 2059 of 2394 corpus rows are off-ladder — 128 of the 144 documents
that carry a table. This is corpus-wide, and the gate needs the whole corpus re-measured on the new engine:
`score-slice.py` alone is ~43 minutes before `rank.py` and `regress.py --check`. Starting that mid-slot would
have left the corpus half-measured, `regress.py --check` failing, and the pre-commit hook would then have
blocked this report too. Recorded `--outcome lead` with the measured reason.

**The bigger half, for the next run.** On 72 the header row is laid 3.75 pt short of its declaration, and that
one defect is 3.42 of the 3.42 pt the document fails on — worth more than the ladder fix. It is content-driven:
either `trHeight` 360 to 435 or `w:before` 348 to 423 moves it by exactly 3.75 pt and lands it on the source's
18.00. I could not find the term that produces 75 twips, and I did not write a minus-75 constant into the engine
on one document's evidence. Three probes on one document, two minutes each, is the next run's first job.

**No parallel worker was deployed, and that is a recorded blocker, not an omission.** Pending items #3 and #8
both carry the measurement: `delegate_task` returns synchronously on a scheduled run and blocks the turn, so
the brief's rule about deploying help in the first ten minutes cannot be met here. The pending item's own
advice — spend the slot on measurements instead — is what this run did, and it produced seven Google-rendered
probes.

**One bookkeeping fix.** The claim commit carried `RUN.json` `attempts: 1` for a run with no attempt records in
its window, so the first real attempt read "counter 2 vs history 1" and the report printed a self-check
disagreement. The counter is now derived from the history (1) and the self-check clears. A self-check that
prints a disagreement on every run that makes an attempt is a self-check runs learn to ignore.

**Pending item #1 is stale and should be closed:** "cannot reach drive for a NEW engine output — the upload call
needs an s3key". The loop works: stage, copy to `/scratch/output`, platform `upload`, `GOOGLEDRIVE_CREATE_FILE`,
export, read with PyMuPDF. Seven probes ran through it in this slot at ~40 s each. The nine probe Docs created
here were deleted; nothing else in Drive was touched.
