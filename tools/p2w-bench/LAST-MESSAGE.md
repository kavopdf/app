# Fixer relay - 12 Dec 2026 · slot 05:20 -> running IST · 13 min

**Stage A.** Both refusal counts were above zero, so `[page-count]` was the only row kind this run
could take. One row was taken and one engine change landed with a Google measurement behind it.
The slot was dead when I arrived: the `:50` run claimed at 23:23Z and then produced no beat, no tool
call and no commit for twenty-eight minutes, with `fixer_last_beat` 105 minutes old from the run before it. It
was released with `--force` at 23:50Z and re-claimed; the evidence is in `BLOCKERS.md`.

**The counts that decide the stage, and which engine they are about.** Refused: Google **22 of 244**,
LibreOffice **7 of 244**. Clean: Google **13 of 244**, LibreOffice **66 of 244** - all of those on
`fd52b32025558764`, the engine the tree held at the start. The tree is now `73963ce9cfcf57b9`, and on
it only **1 of 244** Google rows and **4 of 244** LibreOffice rows have been re-measured: none of
those five is refused, and the Google one is `payslip-label-left-amount-right` at **38 of 42**. The
other 243 Google rows are queued for the `:20 gverify` cron; until they are re-measured, "clean in
Google" is a number about the engine before this change and I do not quote it as this one's.

**The patch, landed as `97aa1f57d`.** A cell's first-paragraph gap cannot pay. On
`payslip-label-left-amount-right` the page's pre-shave height was 15365 tw = 768.3 pt against the
source's own last ink at 769.8 pt - the model was right - and the cell-gap shave then took 3153 tw =
157.6 pt out of the cells' `w:before` and credited it, leaving 3301 tw = 165 pt of slack. The live
Drive render ended page 1 at 841.3 pt of 841.9 and put the last line on page 2: the renderer gave
back none of the 157.6 pt, because space-before on a cell's first paragraph is collapsed. So a
first-in-cell gap is no longer counted or cut, and the guard that abandons a rewrite whose own sum
came out shorter now exempts one that gave up a real gap. That rewrite paid 1902 tw and closed the
page: **Google 2 pages -> 1, 38 of 42; LibreOffice 40 of 42, 1 page, unchanged.** Full corpus, all
244 reconverted on the new engine, `regress.py --check` **PASS** - no document worse in the docx
table, no new document joined the debt. The `.txt` is **233 clean, 11 failing** of 244, unchanged.

**Rows closed: 1. Attempts: 1** - `00_page_count` attempt 27, kept, 1 of 244 moved. Pending is **199**
rows. What is still open: 22 refusals recorded, all on the previous engine, and the other one-page
table-heavy refusals are the same shape - `price-list-2col-dense-right-aligned`,
`price-list-right-aligned-amounts`, `bus-timetable-station-left-times-right`,
`itr-computation-with-slab-table` - the next four Google measurements, in that order. The arithmetic
and the discriminating probe are in
`FINDINGS/THE-PHANTOM-SLACK-IS-THE-CELL-GAP-SHAVE-PAYSLIP-MEASURED-12DEC-relay.md`.

**On the clock.** report.py reads this slot as 8 minutes because the claim was re-stamped when the
dead claim was force-released; the window this run actually worked is 23:46Z to 02:56Z, and that is
the second time today that finding has been paid for.


# P2W Fixer - Run Report

**12 Dec 2026 · slot 05:20 → running IST · 8 min**

> **1 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Clean on an engine that is not in the tree | **13** - not counted above, and not this engine's number |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 1 documents |

## Progress

| Check-instances passing | **38** of 42 (90.5%) on 1 documents |
| Check-instances still failing | **4** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **1** — 1 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-117.36%** — mean 6.71 → 14.59 |
| Regressions | **134** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **1** re-measured on this engine - **221** of the 222 scored are still on an older engine, and **13** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 221 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **22** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:27 | **kept** | 1/244 | payslip-label-left-amount-right: a cell's FIRST-paragraph gap cannot pay. shaveTableGaps credited 3153 tw of w:before that space-before collapses at the top of a cell, so the page was judged 165 pt un |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> The stage is STAGE A and it did not end: Google refused 23, LibreOffice refused 7, read from
> `pagecount.py` at the start and again at the end of the run. Both are above zero, so `[page-count]`
> was the only row kind this run could take, and it took three of them.
>
> Nothing moved because the one construct that clears Google refusals on this class is now measured on
> both legs, and it pays in the renderer that is not primary. `-Dp2w.lineRule=auto` was measured on all
> 23 refusals through Drive by the 02:55 run: 10 cleared, 9 unchanged, 3 worse, and the 3 worse are the
> only multi-sheet documents in the set. This run built the scope that split implies - the construct
> applies when the SOURCE has one page, `result.pages.size() == 1`, the predicate `footPart` already
> uses - converted all 244, and measured the LibreOffice leg on all 23: 22 documents keep their page
> count and `300_prescription_rx` goes from 1 page to 2. So the trade is Google 23 -> 13 and LibreOffice
> 7 -> 8. That is a document made worse, `regress.py --check` refuses it, and it is on a branch instead
> of on main. The reason nothing moved is arithmetic and it is written down, not a blocked tool, not a
> missing permission, and not a clock.
>
> What the run bought instead is three measurements that close three levers, each with a number:
>
> 1. `w:trHeight hRule="exact"` is a hard CLIP in LibreOffice below the content floor - at the 6.55 pt
> the engine writes for 10.5 pt type the row loses its comma and full stop. The 02:55 brief had put
> that lever at the top of the queue and named the LibreOffice probe as its own precondition. The
> probe is committed as `tools/p2w-bench/probe-trheight.py`: one command, no corpus, no Drive.
> 2. A cell's `w:before` is charged in full by BOTH renderers (0 vs 300 twips moved the laid row pitch
> exactly 15.00 pt in each). The 01:58 finding said the CELLGAP arm "paid where Google cannot follow
> it"; it did not, and the change that rested on that claim would have fired the page rewrite on
> pages that fit.
> 3. The one-sheet scope above, with the 23-document table that refuses it.
>
> And one pipeline fix that is landed: a `git pull --rebase` mid-run replaced `ROUND.json` with the
> previous run's released copy, so the re-claim stamped `time.time()` and moved this run's own start
> forward 11 minutes - `runclock.py` read "elapsed 2 min" for a run 14 minutes old. `round.py` now keeps
> the stamp the sandbox already holds, `test_claim_remote.py` case 7 fails on the old line and passes on
> the new one, and the six cases that guard the opposite direction still agree.
>
> What is left on the class is `300_prescription_rx`'s own overflow. Its cells carry a hairline
> `w:line="10" lineRule="exact"` box, LibreOffice honours `exact` and squeezes the row, and the page is
> one page only because of that squeeze. The auto box reveals the real overflow. A document whose
> LibreOffice page is right for the wrong reason is the next arm, and it is a document's defect, not a
> construct's.
>
>
> No document became clean, and no refusal count moved in the store, because the only change that would
> have moved it - the auto line box on all 23 refusals - makes three documents 2 to 6 pages longer, and
> "no document gets worse" outranks a refusal count. That is the whole reason: not a blocked tool, not a
> missing permission, not a clock.
>
> What the run bought instead is the negative result that has been costing every previous run its slot,
> plus one positive measurement. The construct the 11 Dec relay reported as proven on three documents
> does clear 10 of 23; it does not survive the three multi-sheet documents; its failure is not the face
> ratio, and it is not one gap at the foot of a page. It must be scoped to one sheet. And the three
> refusals that break early are one class - table row inflation - whose lever is `w:trHeight`, which
> Google honours and the engine does not write. That is a decision taken on 43 Google renders instead of
> on three, and it is committed, so the next run starts from the lever rather than from the same
> three-document probe.
>
>
>
>
>
>
> Accounts share 20% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **1.2 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 05:20 → running · 8 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 55 |
| Longest silence | **2.5 min** — from 05:20:41, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **2 min of 7 = 32%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `####` |
| build - compiling the engine | **2 min** | `######` |
| fix - diagnose and change the engine | **2 min** | `#######` |
| record - attempt, handoff, class rows | **2 min** | `######` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 199 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*


# P2W Fixer - Run Report

**12 Dec 2026 · slot 05:20 → running IST · 13 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Clean on an engine that is not in the tree | **13** - not counted above, and not this engine's number |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 1 documents |

## Progress

| Check-instances passing | **38** of 42 (90.5%) on 1 documents |
| Check-instances still failing | **4** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-117.36%** — mean 6.71 → 14.59 |
| Regressions | **134** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **1** re-measured on this engine - **221** of the 222 scored are still on an older engine, and **13** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 221 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **22** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:27 | **kept** | 1/244 | payslip-label-left-amount-right: a cell's FIRST-paragraph gap cannot pay. shaveTableGaps credited 3153 tw of w:before that space-before collapses at the top of a cell, so the page was judged 165 pt un |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> The stage is STAGE A and it did not end: Google refused 23, LibreOffice refused 7, read from
> `pagecount.py` at the start and again at the end of the run. Both are above zero, so `[page-count]`
> was the only row kind this run could take, and it took three of them.
>
> Nothing moved because the one construct that clears Google refusals on this class is now measured on
> both legs, and it pays in the renderer that is not primary. `-Dp2w.lineRule=auto` was measured on all
> 23 refusals through Drive by the 02:55 run: 10 cleared, 9 unchanged, 3 worse, and the 3 worse are the
> only multi-sheet documents in the set. This run built the scope that split implies - the construct
> applies when the SOURCE has one page, `result.pages.size() == 1`, the predicate `footPart` already
> uses - converted all 244, and measured the LibreOffice leg on all 23: 22 documents keep their page
> count and `300_prescription_rx` goes from 1 page to 2. So the trade is Google 23 -> 13 and LibreOffice
> 7 -> 8. That is a document made worse, `regress.py --check` refuses it, and it is on a branch instead
> of on main. The reason nothing moved is arithmetic and it is written down, not a blocked tool, not a
> missing permission, and not a clock.
>
> What the run bought instead is three measurements that close three levers, each with a number:
>
> 1. `w:trHeight hRule="exact"` is a hard CLIP in LibreOffice below the content floor - at the 6.55 pt
> the engine writes for 10.5 pt type the row loses its comma and full stop. The 02:55 brief had put
> that lever at the top of the queue and named the LibreOffice probe as its own precondition. The
> probe is committed as `tools/p2w-bench/probe-trheight.py`: one command, no corpus, no Drive.
> 2. A cell's `w:before` is charged in full by BOTH renderers (0 vs 300 twips moved the laid row pitch
> exactly 15.00 pt in each). The 01:58 finding said the CELLGAP arm "paid where Google cannot follow
> it"; it did not, and the change that rested on that claim would have fired the page rewrite on
> pages that fit.
> 3. The one-sheet scope above, with the 23-document table that refuses it.
>
> And one pipeline fix that is landed: a `git pull --rebase` mid-run replaced `ROUND.json` with the
> previous run's released copy, so the re-claim stamped `time.time()` and moved this run's own start
> forward 11 minutes - `runclock.py` read "elapsed 2 min" for a run 14 minutes old. `round.py` now keeps
> the stamp the sandbox already holds, `test_claim_remote.py` case 7 fails on the old line and passes on
> the new one, and the six cases that guard the opposite direction still agree.
>
> What is left on the class is `300_prescription_rx`'s own overflow. Its cells carry a hairline
> `w:line="10" lineRule="exact"` box, LibreOffice honours `exact` and squeezes the row, and the page is
> one page only because of that squeeze. The auto box reveals the real overflow. A document whose
> LibreOffice page is right for the wrong reason is the next arm, and it is a document's defect, not a
> construct's.
>
>
> No document became clean, and no refusal count moved in the store, because the only change that would
> have moved it - the auto line box on all 23 refusals - makes three documents 2 to 6 pages longer, and
> "no document gets worse" outranks a refusal count. That is the whole reason: not a blocked tool, not a
> missing permission, not a clock.
>
> What the run bought instead is the negative result that has been costing every previous run its slot,
> plus one positive measurement. The construct the 11 Dec relay reported as proven on three documents
> does clear 10 of 23; it does not survive the three multi-sheet documents; its failure is not the face
> ratio, and it is not one gap at the foot of a page. It must be scoped to one sheet. And the three
> refusals that break early are one class - table row inflation - whose lever is `w:trHeight`, which
> Google honours and the engine does not write. That is a decision taken on 43 Google renders instead of
> on three, and it is committed, so the next run starts from the lever rather than from the same
> three-document probe.
>
>
>
>
>
>
> Accounts share 20% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **10 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 05:20 → running · 13 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 80 |
| Longest silence | **4.2 min** — from 05:27:54, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **6 min of 13 = 50%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `####` |
| build - compiling the engine | **3 min** | `########` |
| fix - diagnose and change the engine | **2 min** | `######` |
| record - attempt, handoff, class rows | **2 min** | `#####` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 199 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*


# P2W Fixer - Run Report

**12 Dec 2026 · slot 05:20 → running IST · 13 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Clean on an engine that is not in the tree | **13** - not counted above, and not this engine's number |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 1 documents |

## Progress

| Check-instances passing | **38** of 42 (90.5%) on 1 documents |
| Check-instances still failing | **4** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-117.36%** — mean 6.71 → 14.59 |
| Regressions | **134** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **1** re-measured on this engine - **221** of the 222 scored are still on an older engine, and **13** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 221 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **22** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:27 | **kept** | 1/244 | payslip-label-left-amount-right: a cell's FIRST-paragraph gap cannot pay. shaveTableGaps credited 3153 tw of w:before that space-before collapses at the top of a cell, so the page was judged 165 pt un |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> The stage is STAGE A and it did not end: Google refused 23, LibreOffice refused 7, read from
> `pagecount.py` at the start and again at the end of the run. Both are above zero, so `[page-count]`
> was the only row kind this run could take, and it took three of them.
>
> Nothing moved because the one construct that clears Google refusals on this class is now measured on
> both legs, and it pays in the renderer that is not primary. `-Dp2w.lineRule=auto` was measured on all
> 23 refusals through Drive by the 02:55 run: 10 cleared, 9 unchanged, 3 worse, and the 3 worse are the
> only multi-sheet documents in the set. This run built the scope that split implies - the construct
> applies when the SOURCE has one page, `result.pages.size() == 1`, the predicate `footPart` already
> uses - converted all 244, and measured the LibreOffice leg on all 23: 22 documents keep their page
> count and `300_prescription_rx` goes from 1 page to 2. So the trade is Google 23 -> 13 and LibreOffice
> 7 -> 8. That is a document made worse, `regress.py --check` refuses it, and it is on a branch instead
> of on main. The reason nothing moved is arithmetic and it is written down, not a blocked tool, not a
> missing permission, and not a clock.
>
> What the run bought instead is three measurements that close three levers, each with a number:
>
> 1. `w:trHeight hRule="exact"` is a hard CLIP in LibreOffice below the content floor - at the 6.55 pt
> the engine writes for 10.5 pt type the row loses its comma and full stop. The 02:55 brief had put
> that lever at the top of the queue and named the LibreOffice probe as its own precondition. The
> probe is committed as `tools/p2w-bench/probe-trheight.py`: one command, no corpus, no Drive.
> 2. A cell's `w:before` is charged in full by BOTH renderers (0 vs 300 twips moved the laid row pitch
> exactly 15.00 pt in each). The 01:58 finding said the CELLGAP arm "paid where Google cannot follow
> it"; it did not, and the change that rested on that claim would have fired the page rewrite on
> pages that fit.
> 3. The one-sheet scope above, with the 23-document table that refuses it.
>
> And one pipeline fix that is landed: a `git pull --rebase` mid-run replaced `ROUND.json` with the
> previous run's released copy, so the re-claim stamped `time.time()` and moved this run's own start
> forward 11 minutes - `runclock.py` read "elapsed 2 min" for a run 14 minutes old. `round.py` now keeps
> the stamp the sandbox already holds, `test_claim_remote.py` case 7 fails on the old line and passes on
> the new one, and the six cases that guard the opposite direction still agree.
>
> What is left on the class is `300_prescription_rx`'s own overflow. Its cells carry a hairline
> `w:line="10" lineRule="exact"` box, LibreOffice honours `exact` and squeezes the row, and the page is
> one page only because of that squeeze. The auto box reveals the real overflow. A document whose
> LibreOffice page is right for the wrong reason is the next arm, and it is a document's defect, not a
> construct's.
>
>
> No document became clean, and no refusal count moved in the store, because the only change that would
> have moved it - the auto line box on all 23 refusals - makes three documents 2 to 6 pages longer, and
> "no document gets worse" outranks a refusal count. That is the whole reason: not a blocked tool, not a
> missing permission, not a clock.
>
> What the run bought instead is the negative result that has been costing every previous run its slot,
> plus one positive measurement. The construct the 11 Dec relay reported as proven on three documents
> does clear 10 of 23; it does not survive the three multi-sheet documents; its failure is not the face
> ratio, and it is not one gap at the foot of a page. It must be scoped to one sheet. And the three
> refusals that break early are one class - table row inflation - whose lever is `w:trHeight`, which
> Google honours and the engine does not write. That is a decision taken on 43 Google renders instead of
> on three, and it is committed, so the next run starts from the lever rather than from the same
> three-document probe.
>
>
>
>
>
>
> Accounts share 20% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **11 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 05:20 → running · 13 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 80 |
| Longest silence | **4.2 min** — from 05:27:54, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **6 min of 13 = 50%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `####` |
| build - compiling the engine | **3 min** | `########` |
| fix - diagnose and change the engine | **2 min** | `######` |
| record - attempt, handoff, class rows | **2 min** | `#####` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 199 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

