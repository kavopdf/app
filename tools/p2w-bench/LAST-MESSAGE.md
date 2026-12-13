# P2W Fixer - Run Report

**13 Dec 2026 · slot 09:02 → 10:39 IST · 1h 37m**


## Stage, and the two refusal counts that decide it

**STAGE A.** Google refused **16** and LibreOffice refused **7**, both on the engine in the tree
`a8562a56bb5e7cb3`, 244 of 244 measured. Both above zero, so the only row kind taken was
`[page-count]` and nothing else was started. Google is quoted first because it is primary; the two
renderers disagree on 50 documents and a run that quotes the LibreOffice number alone is lying.

## Patches in hand, and what landed

One engine arm built, measured twice and **refused both times**: the scoped auto cell box took Google
refusals from **16** to **12** on fresh bytes, and cost 14 LibreOffice documents at `1.18 em` and 9 at
the measured `1.15 em`, so `regress.py --check` refused it and the tree is back on
`a8562a56bb5e7cb3`. Patch kept at
`PATCHES/13DEC-SCOPED-AUTO-CELL-BOX-CLEARS-4-GOOGLE-COSTS-14-LO.patch`, with `probe-cellbox.py` and
its finding beside it. What did land is `round.py`'s run clock (`4047e9e24`): a run's duration is
measured from its own first claim, and a claim killed without a release is closed at its last beat
and named on the timeline. Its test fails 8 of 14 cases on the previous code and passes here.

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
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries explA-03, geneB-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 10:38 | **reverted** | 4/16 | auto cell box with CELL_LINE_EM=1.15 (the probe-cellbox measured line height) instead of 1.18em: rank.py dry-run REGRESSION 9 documents worse (was 14 at 1.18em), worst mutual-fund-statement 19.50->32. |

## Why nothing moved, in this run's own words

The engine arm this run built is the scoped auto cell box: the auto line box inside table cells,
only where it fits the pitch the page drew, and only on a page the rewrite already touched.

It works in Google. Measured on fresh bytes through gpage.py (unique stems, its own copies deleted),
four documents went from two pages to one: price-list-right-aligned-amounts,
price-list-2col-dense-right-aligned, bus-timetable-station-left-times-right and 363_warranty_card.

It does not work in LibreOffice. Full corpus, 243 of 244 converted and scored on the arm's engine:
the table reports 14 documents worse, worst mutual-fund-statement 19.50 -> 34.80, and two of the
four Google wins pay ink for their page.

The cost was then measured rather than argued, twice. probe-cellbox.py (written this run) renders one
table, one row per face and size, two lines a cell, in LibreOffice locally and in Google through
Drive: the line a cell lays with lineRule="auto" is round(1.15 * size) to the point in BOTH
renderers - 9.0 pt at 8 pt, where the arm wrote 1.18 em = 9.44. Rebuilt with 1.15 em, reconverted
and re-scored: REGRESSION 9 documents worse, down from 14 and not to 0, worst mutual-fund-statement
19.50 -> 32.61. So the row height is necessary and not sufficient: the construct also moves the
baseline inside the row, from before + 0.8 * line to before' + 0.8 * natural.

A second arm was refuted before it cost an upload. The 05:00 finding proposed paying the band gap
partially, min(gap, debt). The tree's own debug numbers say no: on bus-timetable the band gap is 414
twips against a 6303 debt and the existing chain already pays 2482, so a partial payment pays less
than the code it would replace; and the same clause captures 25_signature_block_underscores_txtpos
(272) and 301_lab_report_panel (115), the two documents the first form of the band arm regressed.

What did land is the run clock in round.py: a run's duration is measured from its own first claim,
and a claim killed without a release is closed at its last beat and named on the timeline.

## The txt

| | |
|:--|:--|
| Measured | **3.3 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `explA-03` | which of the 16 page-count refusals the mechanism ma | 10:39 | - | - |
| `geneB-01` | a verified patch to round.py so a run's clock is its | 10:39 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 09:02 → 10:39 · 1h 37m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 244 |
| Longest silence | **24.6 min** — from 09:02:41, after `pending.py: reading the pending gate` |
| Silences over 2 min | 11 |
| Time with no tool call | **50 min of 97 = 52%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **8 min** | `##` |
| fix - diagnose and change the engine | **5 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 15m** | `#################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **3 min** | `#` |

The unattributed row is 15 distinct beat(s) that matched no phase. They said:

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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 238 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
