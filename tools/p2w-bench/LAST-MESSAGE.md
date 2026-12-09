# P2W Fixer - Run Report

**10 Dec 2026 · slot 00:55 → 02:18 IST · 1h 23m**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **10** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **24** documents - one class fix finishes each outright |
| 2 checks from clean | 14 documents |
| 3 or more | 75 documents |

## Progress

| Check-instances passing | **4823** of 5280 (91.3%) on 123 documents |
| Check-instances still failing | **457** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **10** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 10 were scored on the full 47-check set; the other 10 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **75** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+38.99%** — mean 6.71 → 4.10 |
| Regressions | **35** (a rise over 0.05 on share5) — salary-slip-factory-wages, 41_coloured_headings_white_bg, 365_recipe_card |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **10** of the **123** re-measured on this engine - **0** of the 123 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 27 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **121** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **48** — improved, not fixed |
| Classes solved | 0 of 33 clear — 33 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> The only patch in hand was `09DEC-THE-LADDER-KEEPS-THE-REWRITE.patch`, saved by the previous run
> unmeasured. Hard Rule 1 made applying it the job. I applied it, rebuilt the engine, reconverted all
> 244 documents with the rebuilt binary and re-scored all 243 non-exempt documents. It is a regression
> at corpus scale: 125 documents worse, 6 better, 45 documents lost their share5 <= 1.0 status and none
> gained it. The 300-twip reserve that makes `353_admit_card` fit on one page in Google is the same
> reserve that squeezes the pitch of the other 55 scored documents - it moves 55 documents Google does
> not refuse, which is exactly what `regress.py --check` exists to refuse. `rank.py` independently
> returns `REGRESSION: 59 document(s) worse than baseline`. The patch is therefore reverted, not
> committed, and the 46-line diff stays in FINDINGS as a `.patch` with its full measured table beside it.
> No document became clean in Google: 10 clean and 121 refused, both unchanged.

## The txt

| | |
|:--|:--|
| Measured | **2.1 h ago** |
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
| Slot window | 00:55 → 02:18 · 1h 23m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 217 |
| Longest silence | **19.9 min** — from 01:44:44, after `score-slice: scoring, 136 s in` |
| Silences over 2 min | 7 |
| Time with no tool call | **62 min of 83 = 75%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `##` |
| build - compiling the engine | **8 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 02m** | `##################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 20.07 | -61.57 | page count did not match |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 285 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## This run in numbers

**Patches in hand: 1. Landed: 0. Reverted: 1.** The patch was
`09DEC-THE-LADDER-KEEPS-THE-REWRITE.patch`, applied, built and measured on the full corpus; it is a
regression and was reverted, so the tree and `benchmarks/RANKING.csv` are unchanged from HEAD.

| | |
|:--|:--|
| Rows closed this run | **0** - the page-count row took its 5th of 6 attempts and stays open |
| Attempts made | **1**, on `defect-group:page-count` (now 5/6) - report.py's Progress counter above reads 0 because `skip.py` records the count in ATTEMPTS.json without a history entry; ATTEMPTS.json is the record, not the counter |
| Rows skipped this run | **0** - nothing reached its attempt limit |
| Rows still pending | **216** - 39 closeable by a patch, 152 blocked on a Google measurement, 26 with no verdict |
| Documents moved in the committed table | **0** - the patch that would have moved them was reverted |
| Structure count | **28** of 244 documents fail a structure check - `t15_page_width` 21, `t16_columns` 7, `t18_structure` 2 |

## The patch, and the per-document share5 against RANKING-BASELINE.csv

The committed table against `benchmarks/RANKING-BASELINE.csv` (15 Nov): **75 documents improved,
35 regressed, 133 unchanged** of 243 compared. Best improvements: `415_inline_images` 89.04 -> 0.00,
`one-page-rotated-180-degrees` 81.64 -> 20.07, `checkbox-acroform-08` 59.75 -> 0.32. Worst
regressions: `salary-slip-factory-wages` 18.09 -> 35.15, `41_coloured_headings_white_bg` 0.00 -> 14.14,
`365_recipe_card` 0.02 -> 13.84.

The rejected patch's table against the same baseline: **125 documents worse, 50 better, 68 unchanged**
of 243 compared; 60 of the worse ones rise by more than the 6.8 pt noise floor. Its worst movers against
the baseline were `legal-indian-court-03` 0.01 -> 94.04, `newsletter-3col-header-footer` 3.45 -> 90.37,
`newspaper-2col-fullwidth-headline` 3.46 -> 89.20. Against HEAD's own table it is 125 worse / 6 better;
55 of the worse are documents Google does not refuse, so `regress.py --check` cannot pass it.
The full table is committed beside the finding as
`FINDINGS/LADDER-KEEPS-THE-REWRITE-FULL-CORPUS-10DEC.csv`.

## Documents clean

**.docx: 0 became clean this run.** Google's own count is unchanged at **10 clean of 244, 121 refused**
on engine `0ef903d28c9bf6dd` - the refusal count is the number that has to reach zero and it did not
move. **.txt: 0 became clean this run**, unchanged at 233 of 244.

## Duration

**1h 20m** - claimed 00:55 IST, still running. One attempt: applied the saved patch, rebuilt, converted
all 244, scored all 243, compared per document, reverted. The 80 minutes are mostly the full-corpus
conversion and score, which is the cost of measuring a page-count change honestly.
