# Fixer report - 2026-12-08 15:23

```
# P2W Fixer - Run Report

**08 Dec 2026 · slot 15:23 → 15:45 IST · 22 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **4** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **13** documents - one class fix finishes each outright |
| 2 checks from clean | 6 documents |
| 3 or more | 55 documents |

## Progress

| Check-instances passing | **3032** of 3360 (90.2%) on 78 documents |
| Check-instances still failing | **328** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **4** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 4 were scored on the full 47-check set; the other 4 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       0 clean of 54 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       4 clean of 78 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **64** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+14.81%** — mean 6.71 → 5.72 |
| Regressions | **62** (a rise over 0.05 on share5) — price-list-2col-dense-right-aligned, salary-slip-factory-wages, 360_restaurant_menu |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **4** of the **78** re-measured on this engine - **0** of the 78 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **166** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **39** — improved, not fixed |
| Classes solved | 0 of 28 clear — 28 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 15:37 | **reverted** | 0/None | the saved PATCHES/CELL-FILL-EIGHTH-REPAY-08DEC-unlanded.patch as committed: 12 documents measured, every share5 identical to HEAD to the hundredth. Its repay branch is guarded by !cellPlaced, which is true for every firing cell, so the branch never runs and the patch is the old raise. Inert, not ref |
| 15:40 | **reverted** | 2/None | repay without !cellPlaced: price-list-2col-dense-right-aligned 61.22 -> 23.91 and gst-invoice-3line-items 1.12 -> 1.07, but marksheet-subject-left-marks-right 10.71 -> 11.84. 79 itself does not move (7.75 both ways). Refused: one rise. PATCHES/CELL-FILL-REPAY-PLACED-08DEC-unlanded.patch |
| 15:42 | **reverted** | 1/None | cell fill's OUTER guard tightened from a quarter of the row to an eighth: 35 27.15 -> 9.53, 79 7.75 -> 2.12, but five documents rise - price-list 61.22 -> 74.55, 68_journal 9.60 -> 16.37, marksheet 10.71 -> 16.80, 370_offer_letter 7.63 -> 8.58, gst-invoice 1.12 -> 1.46. A trade, refused. |
| 15:44 | **reverted** | 4/None | ROW_RUNG_MAX_ROWS 10 -> 4: 365 14.75 -> 1.49, 41_coloured 19.72 -> 4.72, 59_landscape 14.67 -> 0.01, 40_devanagari 55.65 -> 50.25; 71_invoice 14.05 -> 24.50, table-inside-2col 30.72 -> 35.87, 300_prescription 3.44 -> 4.05 rise. The row count is not the discriminator. |
| 15:48 | **reverted** | 4/None | rung refused when subtracting it would leave the row off the page's own pitch: 41_coloured 19.72 -> 0.00 CLEAN and 59_landscape 14.67 -> 0.01 CLEAN, 365 14.75 -> 1.49, 40_devanagari 55.65 -> 50.25, and the same three rises. Probe on the engine: 365 (row 300 pitch 300 keepRows 5,7) and 71 (row 360 pi |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>

## The txt

| | |
|:--|:--|
| Measured | **29 min ago** |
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
| Slot window | 15:23 → 15:45 · 22 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 66 |
| Longest silence | **9.0 min** — from 15:29:25, after `relay: slot claimed, building the engine to measure the cell-fill patc` |
| Silences over 2 min | 2 |
| Time with no tool call | **14 min of 22 = 67%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `##` |
| build - compiling the engine | **3 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **14 min** | `################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.08 | -51.74 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |
| `two-tables-stacked-with-no-gap` | 17.20 | 0.77 | -16.43 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 277 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
