# Fixer report - 2026-12-01 18:59

```
# P2W Fixer - Run Report

**01 Dec 2026 · slot 18:59 → running IST · 56 min**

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
| 19:53 | **lead** | 0/0 | Three engine configurations built and measured in Google on the four solo-18 documents, none kept. (1) Ladder quantisation of w:trHeight with the rounding carried, declaration+placement: 72_bank_state |

## Why nothing moved, in this run's own words

> `18_displacement` is the largest prize left and it has been worked nine times. This run took the two
> leads the previous run left open and built both of them into the engine, converted the corpus on each,
> and measured them in Google on the four documents that fail this check and nothing else. Both are
> refuted, and the refutation is worth more than either would have been: it removes the two hypotheses
> that have been absorbing slots.
>
> **The first is the rung ladder.** Google does lay a table row at the nearest 15 twips to its
> `w:trHeight`; that is measured and it is not in question. But writing the declaration so the rungs
> alternate around the page's pitch — the fix the law implies — moves 72_bank_statement the wrong way
> by 2.5 pt in the median and fixes nothing. On 74 and price-list it moves the right way by 0.9 and
> 1.5 pt of `worst_dy` and neither reaches tolerance. Two documents did not change their declaration at
> all and are identical to a tenth of a point, which is the control that says the pipeline is stable.
>
> **The second is the header's 75 twips.** The previous run measured that 72's first row is laid
> 3.75 pt short of its declaration and called it "worth more than the ladder fix". Giving those 75
> twips back makes the document worse, and so does giving them back on 74. The number that was never
> read is the source's own header pitch: 17.91 pt on 72, not 18.00. The row is not short of the page —
> it is short of its own declaration, and the page is not at the declaration either.
>
> **And the gap that is left is the useful part.** `dy.py` on 72's base render shows the error is a
> slope, `dy = +3.26 + 0.00952*y` with a 0.60 pt residual, +0.12 at the top of the page and +4.19 at
> the bottom against a 3.0 pt tolerance — exactly what seventeen rows of +0.25 pt predicts. So the
> arithmetic of the class is right. But when the engine writes declarations whose mean is 16.985 pt
> against a page pitch of 17.00 — a quarter of a point over the whole table — the render moves 2.5 pt.
> **The render moves five times further than the declarations say.** That gap is not the cell
> placement: the declaration-only build shifts 72 by exactly the same 2.5 pt. It is not the flow
> charge. It is produced by the declaration alone, and nobody has measured where it comes from.
>
> That is what the next run starts from, and it is a cheaper question than either of the two this run
> closed: one document, the engine's own output, `w:trHeight` edited one row at a time, and the render
> read back — which is the measurement the 17:55 probe made for five single rows and never made for a
> table whose declarations were written by the engine.
>
> One measurement worth inheriting besides that: `score-slice.py` does **36 documents per 200 s slice**
> on this pod, so a full 213-document re-score is about 20 minutes, not the 43 the brief quotes. A built
> engine change is landable inside one slot. What this run did not have was a change worth landing.

## Attempts, in the order they were built

| # | what was built | engine | measured in Google | verdict |
|--:|:--|:--|:--|:--|
| 1 | `w:trHeight` quantised to Google's 15-twip rung, rounding carried, declaration **and** placement | `fa4930c879f58aa3` | 72 med −1.0→−3.5 worst 3.5→3.8; 74 1.5→0.6 worst 4.6→3.6; price-list 5.8→5.2 worst 8.8→7.3; bus-timetable and 403 unchanged, identical to a tenth | refuted, reverted |
| 2 | first row of every table declared +75 tw | byte-level probe of the tree's own output | 72 med −1.0→**+2.0** worst 3.5→4.3; 74 1.5→**+5.2** worst 4.6→8.4 | refuted, no patch |
| 3 | the same rung written to `w:trHeight` only, `rowHeightTw` untouched | `9b513c173d621e60` | 72 med −1.0→**−3.5** worst 3.5→4.3 (identical to attempt 1); 74 1.5→0.8 worst 4.6→3.9 | refuted, reverted |

No document became clean in any of the three, and attempts 1 and 3 make `72_bank_statement` worse, so
nothing is applied. Both patches are kept and labelled in `tools/p2w-bench/PATCHES/`
(`LADDER-DITHER-01DEC.patch`, `LADDER-DITHER-DECL-ONLY-01DEC.patch`). The tree is at `2d7332b40254490c`,
the corpus is re-converted and stamped on it, and `regress.py --check` passes in both formats.

## What the next run should do

**One measurement, one document, no engine build.** 72's failure is a slope —
`dy = +3.26 + 0.00952*y`, residual 0.60, +0.12 at the top of the page to +4.19 at the bottom against a
3.0 pt tolerance — which is exactly seventeen rows of +0.25 pt. The rung law predicts it and the engine
cannot reach it: declarations whose mean is 16.985 pt against a 17.00 pt pitch move the render 2.5 pt,
five times their own arithmetic, and the declaration-only build moves it by the same 2.5 pt. **Edit
`w:trHeight` on one row at a time in the engine's own output and read the render back** — the 17:55
probe did that for five single declarations and never for a table whose declarations the engine wrote.

**Plan the slot against 20 minutes, not 43.** `score-slice.py` was measured this run at 36 documents per
200 s slice; 213 documents is six slices. A built engine change is landable inside one slot. What this
run did not have was a change worth landing.

**Do not re-open** the unruled-row cap, the row-pitch dither, the header's 75 twips, or probe F's 42/42.
All four are measured and dead; the last three are in
`FINDINGS/18-LADDER-AND-HEADER-REFUTED-01DEC-fixer.md` with the numbers.

**The txt gap is three documents of one kind** and it is not a writer defect: 14 invented characters on
each Account Opening Form are the letters of a rotated "Authorised signatory" seal, and 88 on Prakashan
are the words of a rotated stamp box. The source's glyph walk and the writer's line model read rotated
text in different orders.

### The run before this one said

>
>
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

Accounts share 26% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **34 min ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **210** (98.1%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

### The run before this one said

>
>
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

Accounts share 26% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **34 min ago** |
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
| Slot window | 18:59 → running · 56 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 45 |
| Longest silence | **15.3 min** — from 19:37:53, after `declaration-only dither built, converting` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **0 min** | `#` |
| fix - diagnose and change the engine | **7 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **36 min** | `##############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| report - the report and the chain | **1 min** | `#` |
| other - not attributed to a tool | **7 min** | `###` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `ladder quantisation written, building`
- `score-slice: slice 1 starting, 213 to go`
- `findings written, running the gate`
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

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
