# P2W Fixer - Run Report

**07 Dec 2026 · slot 08:58 → 09:55 IST · 57 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **64** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 31 documents |
| 3 or more | 107 documents |

## Progress

| Check-instances passing | **9651** of 10283 (93.9%) on 236 documents |
| Check-instances still failing | **632** |
| Kept attempts vs documents clean | **6** classes with a kept attempt, **64** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 64 were scored on the full 47-check set; the other 50 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **64** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (67 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> The patch was in hand and it applied cleanly. It did not land because it costs two documents, and
> that is a measurement, not a judgement.
>
> `FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch` guards the 27 Nov rung
> (`ROW_RUNG_UNDER_TW`, DocxWriter:7085) so the row is shortened only where the shortening moves the
> height Google will lay. I built it, and two conditional variants of it, and measured each against HEAD
> on 15 probe documents with p2w.py's own measure_doc() - one document at a time through ConvertOne, so
> the score is the document's and not its batch's. The harness reproduced RANKING.csv to the digit on
> HEAD before I used it.
>
> All three forms take table-with-no-header-row from 46.58 to 34-36 and eight other documents with it.
> All three also push table-inside-two-column-page 30.72 -> 36.86 or very-long-single-column-table
> 38.84 -> 40-41. The rung is load-bearing on those two: it is a per-document calibration being applied
> corpus-wide, and no guard written in terms of Google's 0.75 pt staircase separates the rows where it
> is right from the rows where it is pure shrink.
>
> The corpus rule refused all three. regress.py --check and the txt gate both PASS with any of them in
> the tree - the gate does not re-measure the .docx leg on a changed engine, so it would have let a
> two-document regression land silently. The refusal came from the measurement, not from the gate.
>
> What would land it: a Google verdict on those two documents (gverify.py --lo), because both are
> LibreOffice rises with no Google measurement behind them, and Google is the truth.

### The run before this one said

>
>
>
>
>
>
> Two things stood between this run and a clean document, and neither was the engine.
>
> The gate was shut when I arrived - not by a patch, but by a mark recorded over a store that still held
> another engine's .docx. Unshutting it took a rebuild of the mark's own engine twice, because the store was
> still being rebuilt under the first correction. Any run after this one can commit; this one spent its first
> 45 minutes earning that.
>
> The one landable patch in the tree is `TXT-T16-MODAL-EDGE-PROSE-06DEC-agent.patch`, and it is worth up to 7
> structure rows. It was not landed because a TxtWriter change needs all 244 .txt re-measured before the gate
> will take it, and I spent the remaining slot on the regression that costs 46 share-points on one document
> instead. That regression is now bisected to its commit and instrumented on its live path, which nobody had
> done; the fix is one measurement away.

Accounts share 11% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **46 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `ExplA-01` | patch landing map: 131 .patch files triaged against  | 10:20 | - | - |
| `ExplA-02` | regression suspect map: 88 engine commits since 14 N | 10:20 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 08:58 → 09:55 · 57 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 20 |
| Longest silence | **22.7 min** — from 09:04:56, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **8 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **22 min** | `################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 67 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
## The patch, and what happened to it - this run, 09:12 -> 10:30 IST

| | |
|:--|:--|
| **Patches in hand** | **1** - `FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch`, `git apply --check` clean |
| **Landed** | **0** - refused by the corpus rule, not by the gate |
| **Attempts made** | **3**, each a different approach, each built and measured before and after |
| **.docx documents made CLEAN** | **0** |
| **.txt documents made CLEAN** | **0** |
| **Documents measured** | 15 probe documents x 3 forms; 244 PDFs converted and stamped so the gate could run at all |

`row-rung-one-bucket` is now at 3/3 attempts and SKIPPED. All three forms, measured against HEAD
with `p2w.py`'s own `measure_doc()` one document at a time, so the score is the document's and not
its batch's. The harness reproduced `RANKING.csv` to the digit on HEAD before it was used.

| document | HEAD | A1 `laidTw` guard | A2 `+ rungToPitch` | A3 `+ excess on pre-guard height` |
|---|---:|---:|---:|---:|
| table-with-no-header-row | 46.58 | **35.87** | 35.87 | **34.10** |
| boq-tender-bill-of-quantities | 41.48 | **31.47** | 31.47 | **29.77** |
| very-long-single-column-table | 38.84 | *41.34* | *41.34* | *40.13* |
| balance-sheet-and-profit-loss | 36.69 | **25.74** | 25.74 | **23.25** |
| table-across-page-break-repeated-header | 33.52 | **20.84** | 20.84 | **19.24** |
| electricity-bill | 36.78 | **20.71** | 20.71 | **20.71** |
| salary-slip-factory-wages | 35.15 | **22.65** | 22.65 | **22.65** |
| property-tax-receipt | 27.45 | **15.52** | 15.52 | **13.86** |
| mutual-fund-statement | 27.80 | **11.32** | 11.32 | **11.32** |
| table-inside-two-column-page | 30.72 | - | *36.86* | *36.86* |
| mobile-bill | 30.09 | - | **20.48** | **20.48** |

A1: 9 better, 1 worse, 2 unchanged. A2 adds a second worse document and buys nothing -
`rungToPitch` never fires on these documents. A3 repairs 1.21 of A1's single loss and keeps the
other. **The rung is load-bearing on `very-long-single-column-table` and
`table-inside-two-column-page`**, and no guard stated in Google's staircase separates those rows
from the rows where the rung is pure shrink.

**The gate would not have caught it.** `regress.py --check` and the txt gate both PASS with any of
the three in the tree - the gate does not re-measure the `.docx` leg on a changed engine. That is
written into the finding, because it means the only thing between this corpus and a two-document
regression is the measurement the run makes itself.

## Two subagents, both finished inside the slot

| | |
|:--|:--|
| **Patch landing map** | 131 `.patch` files: **28 apply** to HEAD, **92 conflict**, **7 already applied**, **4 malformed**. Every clean patch writes `DocxWriter.java` (92 want it) or `PdfToWord.java` (30), so only **3** can land as one non-interacting batch. 21% of the backlog is still mechanically live; 73% is dead or already in the tree. |
| **Regression suspect map** | 88 engine commits since 14 Nov, 79 after the baseline. The 84-document queue is **two hunks in `DocxWriter.java`, nine hours apart on 27 Nov** - `8fb4f503` (`ROW_RUNG_UNDER_TW`) explains 9 of the top 12, `33863086` (cell-fill) explains ranks 5, 10, 12. Confirmed against the repo's own rung0 and Arm C CSVs, not accepted from prose. `electricity-bill` (+20.54) and `table-with-no-header-row` (+45.97) are **47/47 clean in Google** on this engine: the biggest rows in the queue are proxy damage on documents that are fine in the product. |

## Committed

`dd83ff2c` - `FINDINGS/07DEC-RUNG-THREE-FORMS-MEASURED-NONE-LANDABLE-fixer.md` plus
`ATTEMPTS.json` (`row-rung-one-bucket` 3/3, skipped). Pushed to `main`.

## What this run did not do

The full-corpus re-measure a landed engine change needs is ~43 min. Having refused all three forms
there was nothing to spend it on, so it was not spent.
