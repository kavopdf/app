# P2W Fixer - Run Report

**13 Dec 2026 · slot 09:02 → running IST · 1h 11m**


## Stage, and the two refusal counts that decide it

**STAGE A.** Google refused **16** and LibreOffice refused **7**, both on the engine in the tree
`a8562a56bb5e7cb3`, 244 of 244 measured. Both above zero, so the only row kind taken was
`[page-count]` and nothing else was started. Google is quoted first because it is primary; the two
disagree on 50 documents and a run that quotes the LibreOffice number alone is lying.

## Patches in hand, and what landed

One engine arm built, measured and **refused**: the scoped auto cell box took Google refusals from
**16** to **12** on fresh bytes and made **14** LibreOffice documents worse, so `regress.py --check`
refused it and the tree is back on `a8562a56bb5e7cb3`. The patch is kept at
`PATCHES/13DEC-SCOPED-AUTO-CELL-BOX-CLEARS-4-GOOGLE-COSTS-14-LO.patch` and the finding beside it.
What did land is `round.py`'s run clock (`4047e9e24`): a run's duration is measured from its own
first claim, and a claim killed without a release is closed at its last beat and named on the
timeline. Its test, `test_run_window.py`, fails 8 of 14 cases on the previous code and passes here.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9117** of 9932 (91.8%) on 228 documents |
| Check-instances still failing | **815** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.41%** — mean 6.71 → 14.66 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **228** re-measured on this engine - **0** of the 228 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **16** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 10:11 | **reverted** | 4/16 | scoped auto cell box (before'=before+line-1.18em, line=240 auto, cells only where the box fits the drawn pitch, rewritten pages only): Google refusals 16->12 measured through gpage.py on fresh bytes ( |

## Why nothing moved, in this run's own words

The engine arm this run built is the scoped auto cell box: the auto line box inside table cells,
only where `1.18 em` fits the pitch the page drew, and only on a page the rewrite already touched.
It is the one lever the 13 Dec mechanism map left open for the row-growth population.

It works in Google. Measured on fresh bytes through `gpage.py` (unique stems, its own copies
deleted), four documents went from two pages to one: `price-list-right-aligned-amounts`,
`price-list-2col-dense-right-aligned`, `bus-timetable-station-left-times-right` and
`363_warranty_card`. Two of those four then stopped being refused and started being scored.

It does not work in LibreOffice. Full corpus, 243 of 244 converted and scored on the arm's engine:
the table reports **14 documents worse**, worst `mutual-fund-statement` 19.50 -> 34.80, and two of
the four Google wins pay ink for their page (`price-list-right-aligned-amounts` 2.08 -> 14.10,
`price-list-2col-dense-right-aligned` 2.66 -> 13.55). `regress.py --check` refused the commit and
there is no override, so the tree is back on the engine it started with.

The cost is one number, and the render found it. LibreOffice on `price-list-right-aligned-amounts`,
HEAD against the arm, same pod and same soffice: the row pitch is 15.6 pt in both, and the table
sits 2 pt higher by row 35 - the rows shrink two twips each. With `before' = 123` the row lays
`123 + natural = 310` where the page drew 312, so LibreOffice's natural line at `sz=16` is 187
twips, `r = 1.169`, and the arm's `1.18 em = 189` is two twips over. Every row loses those two
twips and the ink walks up the page.

That names its own fix: `before' = before + line - r*size`, with the face's own `r`. LibreOffice
then lays `before + line` exactly and no ink moves at all, while Google still gains
`(1.18 - r)*size` - 1.6 twips a row instead of 33, which keeps 57 of the 61 pt of relief. What is
missing is a table of `r` per face: the transformed cells carry Arial, Times New Roman, DejaVuSans,
Effra, DejaVuSerif, Courier New and Noto-Serif paragraphs, and `calibrate.py` has measured `r` for
five substitute faces only, Arial's size-dependent. The next attempt is `probe-cellbox.py` in the
shape of `probe-trheight.py`: one table, one row per (face, size), `lineRule="auto"`, and read `r`
off the row pitch in both renderers.

A second arm was refuted before it cost an upload. The 05:00 finding proposed paying the band gap
partially, `min(gap, debt)`. The tree's own debug numbers say no: on `bus-timetable` the band gap is
414 twips against a 6303 debt and the existing chain already pays 2482, so a partial payment pays
less than the code it would replace; and the same clause captures
`25_signature_block_underscores_txtpos` (272) and `301_lab_report_panel` (115), the two documents
the first form of the band arm was measured into regressing. No ratio, no absolute value and no
clause separates those pairs.

## The txt

| | |
|:--|:--|
| Measured | **2.9 h ago** |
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
| Slot window | 09:02 → running · 1h 11m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 170 |
| Longest silence | **24.6 min** — from 09:02:41, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Time with no tool call | **36 min of 70 = 52%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **8 min** | `###` |
| fix - diagnose and change the engine | **3 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **55 min** | `#################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 10 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 199 to go`
- `score-slice: slice 1 starting, 159 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 237 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
