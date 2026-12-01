# Fixer report - 2026-12-01 19:53

```
# P2W Fixer - Run Report

**01 Dec 2026 · slot 19:53 → 20:47 IST · 53 min**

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
| Working on | `-` - taken from the pending list (56 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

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
| 1 | `w:trHeight` quantised to Google's 15-twip rung, rounding carried, declaration **and** placement | `fa4930c879f58aa3` | 72 med -1.0 to -3.5 worst 3.5 to 3.8; 74 1.5 to 0.6 worst 4.6 to 3.6; price-list 5.8 to 5.2 worst 8.8 to 7.3; bus-timetable and 403 unchanged, identical to a tenth | refuted, reverted |
| 2 | first row of every table declared +75 tw | byte-level probe of the tree's own output | 72 med -1.0 to **+2.0** worst 3.5 to 4.3; 74 1.5 to **+5.2** worst 4.6 to 8.4 | refuted, no patch |
| 3 | the same rung written to `w:trHeight` only, `rowHeightTw` untouched | `9b513c173d621e60` | 72 med -1.0 to **-3.5** worst 3.5 to 4.3 (identical to attempt 1); 74 1.5 to 0.8 worst 4.6 to 3.9 | refuted, reverted |

No document became clean in any of the three, and attempts 1 and 3 make `72_bank_statement` worse, so
nothing is applied. Both patches are kept and labelled in `tools/p2w-bench/PATCHES/`
(`LADDER-DITHER-01DEC.patch`, `LADDER-DITHER-DECL-ONLY-01DEC.patch`). The tree is at `2d7332b40254490c`,
the corpus is re-converted and stamped on it, and `regress.py --check` passes in both formats.

## What the next run should do

**One measurement, one document, no engine build.** 72's failure is a slope -
`dy = +3.26 + 0.00952*y`, residual 0.60, +0.12 at the top of the page to +4.19 at the bottom against a
3.0 pt tolerance - which is exactly seventeen rows of +0.25 pt. The rung law predicts it and the engine
cannot reach it: declarations whose mean is 16.985 pt against a 17.00 pt pitch move the render 2.5 pt,
five times their own arithmetic, and the declaration-only build moves it by the same 2.5 pt. **Edit
`w:trHeight` on one row at a time in the engine's own output and read the render back** - the 17:55
probe did that for five single declarations and never for a table whose declarations the engine wrote.

**And take the M2 measurement.** `PATCHES/FURNITURE-ONE-PARAGRAPH-01DEC.patch` is built and its page
count moves 2 to 1 under Google's own rewrite; it has never been in Google. That is four Drive calls and
it is worth two documents that are worth zero today.

**Plan the slot against 20 minutes, not 43.** `score-slice.py` was measured this run at 36 documents per
200 s slice; 213 documents is six slices. A built engine change is landable inside one slot.

**Do not re-open** the unruled-row cap, the row-pitch dither, the header's 75 twips, or probe F's 42/42.
All four are measured and dead.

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

## The txt

| | |
|:--|:--|
| Measured | **1.5 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **210** (98.1%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_pA-01` | root-cause the 8 page_count_refused documents: four  | 20:48 | - | - |
| `00_pB-01` | coalesce the hairline furniture paragraphs onto the  | 20:48 | - | - |

## The two agents, and what they changed

Both ran **inside the turn, not in the background**: `delegate_task` with `background=true` returned
after 1428 s and 1505 s on an unattended run, so the brief's "deploy two, never wait" cost 49 minutes of
a 90-minute slot. Recorded in `BLOCKERS.md` for today. They were the best-value work of the run: the
run's own three engine attempts all failed, and the agents produced the only landable change in the class.

**Agent A** - `FINDINGS/00_pA-01-PAGECOUNT-8-FOUR-MECHANISMS-01DEC.md`. The 8 unscorable documents are
**four** mechanisms: a local page overrun because the writer emits no page break at all; Google **not
implementing `w:lineRule="exact"`** (it rewrites 63 hairline furniture paragraphs to 14.4 pt `auto` on
05_round_company_seal, ~907 pt of phantom flow on an 842 pt page); Google **rewriting
`w:trHeight hRule="exact"` to `atLeast`** (401_trifold, itr-computation); and a measured +0.07 pt/line
accumulation on 350_question_paper. The finding that outranks the eight: **the engine cannot express an
exact line box or a fixed row height to Google at any margin** - which is why a fit-reserve patch priced
at 8.0 documents delivered 0.

**Agent B** - `FINDINGS/00_pB-01-FURNITURE-COALESCED-MEASURED-01DEC.md`, patch in
`PATCHES/FURNITURE-ONE-PARAGRAPH-01DEC.patch`. `anchorShape()` was the last construct emitter still
giving each anchor its own `<w:p>`; coalescing onto the page's carrier takes 05_round_company_seal from
80 top-level paragraphs to 18 (one 63-anchor carrier) and 60_page_border from 62 to 16 (one 47-anchor
carrier), drawing XML **byte-identical**. Across the 48 corpus documents that carry text boxes, 1,288
paragraphs are removed and drawings, text and body order are identical in 48/48. Under Google's rewrite
**both documents go from 2 pages to 1**. Not measured in Google - the sub-agent had no `upload` tool - so
it is a proxy of a proxy.

## Timing

| | |
|:--|:--|
| Slot window | 19:53 → 20:47 · 53 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 11 |
| Longest silence | **26.6 min** — from 20:20:19, after `agent returned, recording its finding` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 1 parked, with the evidence to re-open them |
| Still a wall | `delegate_task` with `background=true` does not run in the background on a scheduled run: it executed INSIDE t |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **51 min** | `#####################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **1 min** | `#` |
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
