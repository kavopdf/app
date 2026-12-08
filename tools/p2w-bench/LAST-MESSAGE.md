# Fixer run 08 Dec - one construct found, measured twice, landed neither time

08 Dec 2026 · slot 12:55 → running IST · 15 min

**Verdict: 0 patches landed, 0 rows closed, 1 row exhausted.** The row was
`regression:41_coloured_headings_white_bg`, item 1 of `pending.py`. I found the construct that decides
it in Google and measured two fixes for it in the renderer the user opens. One of them takes the
document from 36/42 to 41/42 and puts it back on one page. Neither could be committed, and the reason
is a named pair of documents, not a dead end.

## Patches in hand, and what happened to each

| patch | what it changes | Google, doc 41 | gate |
|:--|:--|:--|:--|
| **A** - declared line = the renderer's box | `hairlinePt()` returns `LINE_FACTOR` em instead of `HAIRLINE_EM` | **36/42 -> 41/42**, page count 2 -> 1 | **REFUSED** by `google-safe`: `marksheet-subject-left-marks-right` 5 -> 9 `w:drawing`, `report-2col-table-spanning-both-columns` 2 -> 35 |
| **B** - hairline kept, natural box only in the arithmetic | `geomPt`/`prevGeomPt` in `flowRow` and `flowFromBox` | **36/42 -> 37/42**, `23_line_pitch` fixed, page count still 2 | not run - B does not fix the page |
| **landed** | - | - | **none** |

The LibreOffice leg of A was clean: `docx: no document got worse, and no new one joined the debt`, all
244 converted. The refusal was `google-safe` alone - overflow discharged as anchored text boxes on two
documents is a construct Google does not honour, and refusing it is correct.

## The construct, in one paragraph

`DocxWriter` declares every flowed line as a **hairline** box (`HAIRLINE_EM = 0.069`, so `w:line="13"`
on a 13 pt run) and solves the pitch in that hairline. Google lays the run's own line box - measured on
this sheet, 15.3 pt for a 13 pt run, about 1.18 em. `LINE_BASE * (real box - hairline)` of every
advance is therefore never paid, and it compounds: the drift on this one page is +11.7 pt at the first
line, +148.4 pt at the last body line, and the running footer lands alone on page 2 at y=0.7.

## Rows

| | |
|:--|:--|
| Rows closed | **0** |
| Rows exhausted and moved to SKIPPED | **1** - `regression:41_coloured_headings_white_bg`, attempt 5 of 5 |
| Rows still pending | **276** (was 277) |
| Rows skipped in the queue, revisited at the end of the last cycle | **2** |
| Attempts made this run | **1**, on `regression:41_coloured_headings_white_bg` |
| Documents that moved | **1** - doc 41 in Google, 36/42 -> 41/42, uncommitted because the change is refused |
| Documents that became CLEAN, .docx | **0** |
| Documents that became CLEAN, .txt | **0** |
| Structure count (`STRUCTURE-LAST.json`) | **27 failing of 244 measured**, of which `t18_structure` **2** |

## share5 against RANKING-BASELINE.csv

No engine change was committed, so **no document's `share5` moved this run** - the table below is the
standing comparison and is unchanged. Read it as the debt, not as this run's work.

## Progress

| | |
|:--|:--|
| Check-instances passing | **2061** of 2322 (88.8%) on 54 documents |
| Check-instances still failing | **261** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       0 clean of 53 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       0 clean of 54 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **67** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+14.13%** — mean 6.71 → 5.77 |
| Regressions | **61** (a rise over 0.05 on share5) — price-list-2col-dense-right-aligned, salary-slip-factory-wages, 360_restaurant_menu |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **54** re-measured on this engine - **0** of the 54 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **190** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **42** — improved, not fixed |
| Classes solved | 0 of 28 clear — 28 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

**One patch was measured, twice, and neither variant could be committed - and the reason is a real
construct, not a dead end.**

The row was `regression:41_coloured_headings_white_bg` (item 1 of `pending.py`, attempt 5 of 5). Its
Google state at HEAD was 36/42: `01_page_count` 1->2, `23_line_pitch` 18.0 -> 23.7, plus
`18_displacement`, `32_stroke_lines`, `44_header_footer`, `55_orientation_mix`. The running footer sat
alone on page 2.

The construct: `DocxWriter` declares every flowed line as a **hairline** (`HAIRLINE_EM = 0.069`, so
`w:line="13"` = 0.65 pt on a 13 pt run) and solves the pitch in that hairline. Google lays the run's
own line box - measured on this document, 15.3 pt for a 13 pt run, ~1.18 em. So
`LINE_BASE * (real box - hairline)` of every advance is never paid, and it compounds: the drift on
this one sheet is +11.7 pt at the first line, +148.4 pt at the last body line, and the footer goes off
the paper.

**Variant A** - declare the line as the box the renderer lays (`LINE_FACTOR` = 1.15 em). Google:
**36/42 -> 41/42, page count 2 -> 1**, only `18_displacement` left. The full-corpus gate refused it on
`google-safe`, not on `share5`: no document got worse in LibreOffice, but
`marksheet-subject-left-marks-right` went 5 -> 9 `w:drawing` and
`report-2col-table-spanning-both-columns` 2 -> 35 - overflow discharged as anchored text boxes, a
construct Google does not honour. That refusal is correct.

**Variant B** - keep the hairline declared, use the natural box only in the placement arithmetic.
Google: **37/42**, `23_line_pitch` fixed, page count still 2. The page count needs the declaration, not
only the arithmetic.

So the answer this run buys is precise: **the hairline line box is the page-count regression on 41, and
the guard that would let it land is in `fitPage` / `BREAK_WHEN_UNFITTABLE`, not in the box.** The two
victims are named and the next question is one `-Dp2w.debugFlow` run away. Written up in
`tools/p2w-bench/FINDINGS/08DEC-HAIRLINE-LINE-BOX-IS-THE-PAGE-COUNT-REGRESSION-fixer.md`.

## The txt

| | |
|:--|:--|
| Measured | **52 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 12:55 → running · 15 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 36 |
| Longest silence | **10.7 min** — from 12:56:26, after `attempt.py: recording an attempt` |
| Silences over 2 min | 1 |
| Time with no tool call | **10 min of 15 = 71%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `##` |
| build - compiling the engine | **2 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `################` |

## What the next run should do

1. **Do not repeat variant A unguarded.** It is measured and refused, and its two victims are named.
   The open question is one `-Dp2w.debugFlow` run: with A built, does `fitPage` see the overrun on
   `report-2col-table-spanning-both-columns`, and does the 35-drawing path come from the
   `afterTablePt` branch of `flowFromBox` or from its `pitch` branch?
2. The full write-up is in `tools/p2w-bench/FINDINGS/08DEC-HAIRLINE-LINE-BOX-IS-THE-PAGE-COUNT-REGRESSION-fixer.md`.
3. `pending.py` row 2 is `regression:365_recipe_card` (1 of 5 attempts, 0.02 -> 13.84). The
   `regress.py` note on this run puts it on the same two commits as doc 41, so the same construct is
   worth trying there first.
