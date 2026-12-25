# Fixer report - 2026-12-25 21:59

```
# P2W Fixer - Run Report

**26 Dec 2026 · slot 21:59 → running IST · 2h 38m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 108b18688a15b3fc |
| Age of that measurement | 128 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9818** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **821** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 205 restamped row(s): 205 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-23T20:42:18 (46 h ago); gate watermark: 13 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.70%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 00:25 | **reverted** | 0/244 | ATTEMPT 4/10 (25 Dec 23:5x IST slot) - THE sz 1-7 CASE WITH A NO-REWRAP GUARD, MEASURED INERT IN GOOGLE. Change: DocxWriter.table() after the landed sz>=8 subtraction, borderSubTw = leftBorderTw, and when that is 0 and lbSz>0 the same indTw subtraction is applied ONLY when wrapLinesOf(cell, cellSz,  |
| 22:20 | **reverted** | None/None | ATTEMPT 4/10 (25 Dec, fixer slot 21:0x IST) - THE DECLARATION INSIDE THE 12.75 PT BUCKET (247 tw), THE ONE BUCKET NEVER REQUESTED, IS REAL AND CLEARS NOTHING. Arm -Dp2w.belowBucket=1 in DocxWriter: on a uniform w:trHeight grid longer than ROW_RUNG_MAX_ROWS that Google lays one bucket too tall (laidT |
| 22:35 | **reverted** | None/None | ATTEMPT 2/10 (25 Dec, fixer slot 22:0x IST) - THE EMISSION HALF ALONE (drawnPt, hunk 1 REMOVED), the arm the 23 Dec attempt-1 finding named: it says the sizePt/size split is real but the dose is wrong and the next attempt should drop the glyph-field scaling. Change: FINDINGS/22DEC-041122-THE-TEXT-IS |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> # Why nothing moved, 25 Dec 22:0x IST slot
>
> Two attempts, two rows, both reverted. Neither was a bad measurement - each refuted the arm it was
> given and narrowed the row.
>
> 1. `defect-group-big:font` attempt 2/10 - the emission half alone (`drawnPt()`, hunk 1 removed) of
> the 22 Dec 041122 patch. The 23 Dec attempt-1 finding said the sizePt/size split is real but the
> dose is wrong and named this as the next arm. Measured on the whole corpus: 7 of 244
> `word/document.xml` moved (the two 041122 forms plus five Indic script documents the 2x gate also
> fires on - attempt 1 never measured them). Google: 041122 26->27/47 and its fillable twin
> 24->25/47, both +`42_justification_edges`; `script-tamil-01` 40->39/47, LOST `25_invisible_text`.
> LibreOffice: both 041122 documents page-count REFUSED - 11 and 12 pages against the source's 9 -
> taking LO refusals 0 -> 2, which Stage A forbids outright. So the refusal is a property of the
> patch, not of hunk 1: the text is drawn at 6 pt inside line boxes still built for 1 pt.
>
> 2. `defect-group-big:table` attempt 4/10 (the other fixer run in this slot) - the 12.75 pt
> below-bucket declaration (247 tw). Real, and clears nothing.
>
> Both rows keep their remaining attempts. Snapshot unchanged at 13 open.
>
> What this slot proved: the two arms the ledger named as "next" on these rows do not work, and the
> `sizePt` family is now closed from both sides - with hunk 1 it is 12 pages in Google, without it
> 11/12 pages in LibreOffice.
>
>
>
>
>
>
> Accounts share 6% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-25 21:25** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeT-25` |  | - | - | not recorded |
| `gateC-25` |  | - | - | not recorded |
| `defeA-25` |  | - | - | not recorded |
| `txtA-25` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 21:59 → running · 2h 38m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 85 |
| Longest silence | **73.8 min** — from 22:49:28, after `pending.py: reading the pending gate` |
| Silences over 2 min | 9 |
| Time with no tool call | **141 min of 154 = 91%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **22 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **2h 01m** | `###################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 1 distinct beat(s) that matched no phase. They said:

- `closing out: report committed, 13 frozen rows still owed so the slot stays held`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 147. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 147 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
