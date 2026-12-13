# Fixer report - 2026-12-13 05:15

```
# P2W Fixer - Run Report

**13 Dec 2026 · slot 05:15 → 06:22 IST · 1h 07m**

> **341_shipping_manifest** improved — 4.35 → 5.80. Corpus ratchet clean across 244 documents.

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
| **Self-check** | **3 disagreement(s)** - .txt age: measured 18.1 h ago vs nothing re-measures it on a schedule; subagents: 3 deployed vs no FINDINGS filename carries row--01, pageA-04 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       13 clean of 224 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       13 clean of 228 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **4** — 8 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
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
| 06:05 | **reverted** | 0/20 | six variants of the page-fit construct on the 20 Google refusals, measured through gpage.py; one-sheet auto cleared 8 in Google but cost 300 its LO page, and the row-charge variant cost script-devanag |
| 06:17 | **reverted** | None/None | 13 Dec fixer STAGE A: same arm. Google 2->1 (source 1). CLEARED. |
| 06:17 | **reverted** | None/None | 13 Dec fixer STAGE A: same arm. Google 2->1 (source 1). CLEARED. |
| 06:19 | **kept** | 4/20 | band-gap shave scoped to position (first paragraph after the page's last </w:tbl>) and to real growth (cellGrowPinnedTw*4 >= cellGrowTw), additive fallback to shaveLastGap. Drive gpage.py on a8562a56b |
| 06:20 | **reverted** | None/None | 13 Dec fixer STAGE A: band-gap arm declines - band gap 414 twips against a 6303-twip debt (6.6%). Partial payment refuted by arithmetic on the emitted bytes: 5889 twips would remain, the band still la |
| 06:20 | **reverted** | None/None | 13 Dec fixer STAGE A: band gap 1898 against a 7448-twip debt (25.5%); partial payment leaves 5550 twips. Refuted without a build. |
| 06:22 | **reverted** | None/None | 13 Dec fixer STAGE A: measured the surplus sheet through Drive (gpage.py) - it is EMPTY (0 chars, one 0.5pt mark at page top-left) while page 1 text ends at 351 of 596 pt. Probe: removed the trailing |
| 06:22 | **reverted** | None/None | 13 Dec fixer STAGE A: surplus sheet carries ONE line (73 chars, the exercise line) - a height defect of one line, LO page count already 1. |

## Why nothing moved, in this run's own words

> Four documents stopped being Google page-count refusals; 13 documents are clean. Nothing else moved
> because STAGE A admits only [page-count] rows, and of the 20 refusals this arm could reach only the
> ones whose foot band is placed by a gap after the page's last table AND whose table growth is real.
> The other 16 split by mechanism as PIN 5, EXTRA 3, RESID 2, SQZ 2, NONE 2, BAND 2. A second, wider
> form of the same arm moved 17 documents and made 375_attendance_register worse on the LibreOffice leg
> (2.03 -> 2.40 share@5) for a page Google already renders at its source count, so it was dropped; the
> pinned-ratio scope is what replaced it. The LibreOffice pixel cost on 320 (0.00 -> 5.04) and 341
> (4.35 -> 5.80) is the renderer disagreement the arm trades into and is recorded rather than hidden.

## The txt

| | |
|:--|:--|
| Measured | **18.1 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `row--01` | row-height spec: trHeight is written before the cell | 06:08 | - | - |
| `pageA-04` | row-height spec: trHeight is written before the cell | 06:09 | - | - |
| `pageB-02` | next-run decision tree with the stop/go line for eac | 06:09 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 05:15 → 06:22 · 1h 07m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 219 |
| Longest silence | **13.7 min** — from 05:17:52, after `relay: arm implemented (gap after last table), building` |
| Silences over 2 min | 6 |
| Time with no tool call | **26 min of 67 = 40%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `##` |
| build - compiling the engine | **1 min** | `#` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **47 min** | `#################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 14 distinct beat(s) that matched no phase. They said:

- `fixer released (forced)`
- `dead claim cleared by force release`
- `relay: arm implemented (gap after last table), building`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 244 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
