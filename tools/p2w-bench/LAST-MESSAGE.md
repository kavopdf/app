# P2W Fixer - Run Report

**08 Dec 2026 · slot 15:23 → 15:45 IST · 22 min**

(report.py's clock restarts on every beacon, so its minute count is time since the last beat, not the length of the run. The slot was claimed at 15:23 IST and this report was written at 16:43 IST: **80 min of wall clock**, 6 engine builds compiled and measured, 5 attempts recorded.)

> No engine change landed this run. Three patches were in hand and measured; every one was
> refused by `regress.py` for a rise it could not scope away. What survived is the measurement:
> two of those patches make two documents CLEAN, and the finding names the one quantity that is
> missing before either can land.

## Clean count

| | |
|---|---:|
| **.docx documents that became CLEAN this run** | **0** |
| **.txt documents that became CLEAN this run** | **0** |
| Clean in Google, corpus as it stands | 4 |
| Why the first line is 0 | no engine change was committed, so the corpus the user opens is byte-identical to the one this run started on |
| Two documents that WOULD be clean under the refused rung patch | 2 - `41_coloured_headings_white_bg` 19.72 → 0.00 and `59_landscape_mixed_portrait` 14.67 → 0.01 |

## The patches that were in hand, and what happened to each

| patch | in hand at | measured | verdict |
|:--|:--|:--|:--|
| `PATCHES/CELL-FILL-EIGHTH-REPAY-08DEC-unlanded.patch` | start of run, from the 08 Dec run | 12 documents, **every share5 identical to HEAD to the hundredth** | **inert** - its repay branch is guarded by `!cellPlaced`, true for every firing cell, so it is byte-for-byte the old raise. Corrected in the finding. |
| `PATCHES/CELL-FILL-REPAY-PLACED-08DEC-unlanded.patch` (new) | built this run | `price-list-2col-dense-right-aligned` 61.22 → **23.91**, `gst-invoice-3line-items` 1.12 → 1.07, `marksheet-subject-left-marks-right` 10.71 → **11.84** | **refused** - one rise, and it is the whole distance |
| `PATCHES/RUNG-PITCH-GUARD-08DEC-unlanded.patch` (new) | built this run | `41_coloured_headings` 19.72 → **0.00 CLEAN**, `59_landscape` 14.67 → **0.01 CLEAN**, `365_recipe_card` 14.75 → **1.49**, `40_devanagari` 55.65 → 50.25 | **refused** - three rises: 71_invoice 14.05 → 24.50, table-inside-two-column-page 30.72 → 35.87, 300_prescription 3.44 → 4.84 |

**Landed: none of the three as an engine change.** All three are committed to `PATCHES/` and to
`FINDINGS/RUNG-PITCH-DISCRIMINATOR-REFUTED-08DEC-fixer.md`, so the next run re-measures them
instead of re-deriving them.

## Attempts

**5 attempts recorded** with `skip.py`, each a different approach, each with a build, a
before-and-after number on the same instrument, and a one-line reason it failed:

| row | attempt | what it changed | what it measured |
|:--|--:|:--|:--|
| `regression:79_inr_indian_digit_grouping_table` | 4/5 | the saved repay patch, as committed | nothing moved - 12 of 12 identical to HEAD |
| `regression:79_inr_indian_digit_grouping_table` | 5/5 → **SKIPPED** | repay without `!cellPlaced` | price-list 61.22 → 23.91, marksheet 10.71 → 11.84; 79 itself does not move |
| `regression:35_four_typefaces_one_page` | 2/5 | cell fill's outer guard, quarter → eighth of the row | 35 27.15 → 9.53, but five documents rise |
| `regression:365_recipe_card` | 3/5 | `ROW_RUNG_MAX_ROWS` 10 → 4 | 365 14.75 → 1.49, two CLEAN, three rise |
| `regression:365_recipe_card` | 4/5 | rung refused when it leaves the page's own pitch | same four wins, same three rises |

Six engine builds were compiled and measured; the sixth (`rungToPitch` added to the guard) moved
nothing at all and is folded into the finding rather than counted as a sixth attempt.

## What the run proved, and what it did not

**Proved.** The rung's discriminator is not in the table's geometry. A probe on the engine shows
`365_recipe_card` (row 300 / pitch 300 / 5 and 7 rows) and
`71_invoice_space_aligned_no_rules` (row 360 / pitch 360 / 10 rows) arrive at the rung decision
with the same signature and take opposite verdicts; so do `59_landscape` and
`table-inside-two-column-page`. The declared height, the page's pitch, the row count, whether the
rung came through `rungToPitch`, and whether foot room passed do not separate the documents the
rung repairs from the ones it damages.

**Not proved.** Where that separation actually lives. Both this finding and the 08 Dec cell-fill
finding end on the same missing quantity - where the page's own ink sits inside the row - and
neither measured it. That is the next run's first build: one print, two documents, `365` and `71`.

## The gate

`regress.py --check` **PASS** on the tree as committed, both formats, no document worse. It is a
weaker pass than it looks and the report says so: `lo-leg` is BLIND - 244 rows on other engines,
so `RANKING.csv` describes an engine this tree does not contain - and `google-leg` is BLIND, the
newest Google result 0.4 h older than the newest engine source. Every number in this report comes
from `measure1.py` on the engine in the tree, measured before and after in the same run, not from
either table.

## The txt
| | |
|:--|:--|
| Measured | **29 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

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
