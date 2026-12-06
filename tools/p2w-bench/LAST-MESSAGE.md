# Fixer 06 Dec, slot 18:00 -> running IST — one measured attempt, and the instrument that was lying about it

**Queue worked:** t16_columns (the two-column reorder's abstain guards) — the column-fix queue item is
already in the tree (commit 627669db, reverted-then-relanded with the third-column guard), so nothing in
queue items 1-3 was redone. Structure count from STRUCTURE-LAST.json: **31 fail of 244 measured**
(t15_page_width 22, t16_columns 7, t17_token_split 3, t18_structure 2).

| | |
|---|---:|
| Attempts made this run | **1** (t16_columns, 1/3) |
| Rows closed | **0** |
| Documents moved (committed) | **0** |
| Documents a patch in FINDINGS/ moves | **2** (t16 FAIL -> PASS) |
| Remaining pending rows | **59** (53 regression-proxy close by measurement, not work) |
| Skipped rows | **6** (unchanged) |
| Clean in Google | **71** of 244 (236 carry a Google score) |

## What the attempt measured

Five documents fail t16, at three different guards. I put debug prints on every abstain point, built, and
converted each document — that is where the numbers come from:

    magazine-2col-pullquote-spanning  best=6  of rightParas=10  (0.60)  -> modal-edge 0.8 refuses
    315_gazette_notification          best=11 of rightParas=16  (0.69)  -> modal-edge 0.8 refuses
    68_journal_wide_table_spanning    page holds a Table block          -> blanket guard refuses
    report-2col-table-spanning-...    page holds a Table block          -> blanket guard refuses
    65_two_col_full_width_figure...   rightLines=4                      -> floor of 10 refuses

The two modal-edge cases are justified prose with a first-line indent: the right column's left edge moves
one indent step per paragraph, so no edge can hold 80%. `journal-2col`, the document the threshold was
calibrated on, has no indents: best=14 of 16 = 0.875. The patch relaxes the fraction to 0.5 when
`rightIsProse()` is true (62 lines, `FINDINGS/TXT-T16-MODAL-EDGE-PROSE-06DEC-agent.patch`, applies clean).

Measured with **ConvertAll**, the gate's own instrument, on 17 documents — the 2 targets, the other 3 t16
documents, and the 10 documents the 05 Dec attempt regressed:

    better = 2    same = 15    worse = 0

`magazine-2col-pullquote-spanning` and `315_gazette_notification` go t16 FAIL -> PASS; the other 15 are
byte-identical, including every document the previous attempt broke (48_form, 63_three_column, 17_three_column,
legal-pleading, newspaper, 54_two_column, 09_stamp, 361_catalogue).

## Why it is not committed

`regress.py --check` **REFUSED**: a TxtWriter change moves the .txt fingerprint, so the gate wants all 244
.txt regenerated with the new engine first. That is ConvertAll over the corpus, 8-9 minutes; the slot had 5.
The patch and the measurement are in FINDINGS/ so the next run lands it in one step.

## The finding that matters more than the attempt: the instrument disagrees with the gate

`ConvertOne` (the "measure one document end to end" tool the brief recommends) does not call
`PdfToWord.classifyHeadings` or `ReadingOrder.apply`; `ConvertAll` (which builds the corpus the gate reads)
calls both. Measured, same engine, same PDF, `09_stamp_font_not_embedded`: ConvertAll puts `FY 2024-25` on
line 28, ConvertOne on line 44. On the wrong instrument this attempt looked like 3 documents changed and
one of them was a regression; on the right one it is 2 changes and 0 regressions. Any single-document A/B
in this repo has to use ConvertAll until ConvertOne is fixed.

## Corpus against the 15 Nov reference (RANKING.csv vs RANKING-BASELINE.csv, 244 documents)

    mean share5  7.6515 now  vs  6.7140 baseline   (+0.9375)
    worse 84   better 56   same 103   1 not comparable (416_many_tiny_pages, empty in both)

Worst movers: table-with-no-header-row 0.61 -> 46.58, boq-tender-bill-of-quantities 7.10 -> 41.48,
very-long-single-column-table 6.87 -> 38.84, balance-sheet-and-profit-loss 6.20 -> 36.69,
price-list-2col-dense-right-aligned 2.69 -> 27.89. The first four are pinned to engine commit 8fb4f503
(the `ROW_RUNG_UNDER_TW = 10` rung) by FINDINGS/ROW-RUNG-8FB4F503-PINNED-AS-REGRESSION-06DEC-agent.md; the
rung-only revert is 51 better / 20 worse corpus-wide and un-earns mobile-bill's Google 47/47, so it is not
landable as it stands. The fifth (`price-list`) has a verified DocxWriter patch — 27.89 -> 2.69 measured on
this pod — that needs the same 43-minute full score to land.


---

## The tool's own tables (report.py, from committed files only)

# P2W Fixer - Run Report

**06 Dec 2026 · slot 18:00 → running IST · 37 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **9671** of 10283 (94.0%) on 236 documents |
| Check-instances still failing | **612** |
| Kept attempts vs documents clean | **3** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (60 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **1.1 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **224** (91.8%) |
| Failing at least one check | **20** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 15 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 18:00 → running · 37 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 18 |
| Longest silence | **15.1 min** — from 18:22:48, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **14 min** | `###############` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `#######` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 59 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

