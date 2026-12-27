# P2W Fixer - Run Report

**28 Dec 2026 · slot 23:15 → running IST · 4h 24m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **30** |
| **Clean - every check offered, derived by truthnow.py** | **30** of 244 |
| Engine the count describes | 04d72245eaacb503 |
| Age of that measurement | 136 min |
| Clean across **all** engines | **30** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **53** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 110 documents |

## Progress

| Check-instances passing | **9861** of 10639 (92.7%) on 244 documents |
| Check-instances still failing | **778** |
| Kept attempts vs documents clean | **47** classes with a kept attempt, **2** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **30** of those 2 were scored on the check code in the tree (sha1:7f52ee3e2); the other -28 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | gate watermark: 2 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.08%** — mean 6.71 → 14.91 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **30** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 00:06 | **reverted** | None/None | ATTEMPT 4/10 (27 Dec, fixer slot 22:59 IST) - THE FORM-WIDGET SCOPE FOR THE AUTO LINE BOX IS REFUTED BY THE DEBT RATCHET EVEN THOUGH IT CLEARS EVERY GOOGLE CHECK. Change: PdfToWord.Report.widgets counts PDAnnotationWidget annotations in readAnnotationAppearances; DocxWriter.docWidgets (set in write( |
| 00:20 | **kept** | None/None | ATTEMPT 7/10 (27 Dec, fixer slot claimed 23:11 IST) - PER-PIECE FACE AND SIZE INSIDE BORDERLESS TABLE CELLS. PdfToWord.CellSpan gains a face; sizeSpansOf/sizeSpansOfGlyphs cut on the glyph's face (after DocxWriter.faceName) as well as its size and accept a split when either differs; the borderless c |
| 02:22 | **kept** | None/None | ATTEMPT 5/10 (28 Dec, fixer slot 00:54 IST) - THE ASCENT BOX: the auto line box's baseline sits one ASCENT (0.905 em) below its top where the hairline-exact box puts it 0.8 of 0.55 pt below its top, so attempt 4's full 1.15 em taken out of w:before moved every baseline down 0.245 em (3.7 pt on 601's |
| 03:25 | **reverted** | None/None | ATTEMPT 6/10 (28 Dec, fixer slot 03:0x IST) - THE WIDGET AUTO SCOPE WIDENED TO EVERY WIDGET-CARRYING DOCUMENT IS REFUTED IN GOOGLE: it removes the one-sheet term from DocxWriter.widgetAuto() (LINE_MODE==0 && docWidgets>0), so the ascent box of attempt 5 also lands on Account_Opening_Form_Fillable_fi |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **2026-12-28 02:12** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 23:15 → running · 4h 24m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 240 |
| Longest silence | **47.2 min** — from 00:09:03, after `fixer released (forced) (dead claim, not this run's)` |
| Silences over 2 min | 11 |
| Time with no tool call | **150 min of 211 = 71%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **22 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **2h 54m** | `###################` |
| other - not attributed to a tool | **10 min** | `#` |

The unattributed row is 17 distinct beat(s) that matched no phase. They said:

- `fixer released (forced) (dead claim, not this run's)`
- `fixer: dead claim cleared by a new claim - ran 103 min, found dead, no beat`
- `score-slice: slice 1 starting, 243 to go`
