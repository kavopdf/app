# Fixer report - 2026-12-11 19:14

```
# P2W Fixer - Run Report

**11 Dec 2026 · slot 19:14 → running IST · 15 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **33** documents - one class fix finishes each outright |
| 2 checks from clean | 35 documents |
| 3 or more | 137 documents |

## Progress

| Check-instances passing | **8702** of 9482 (91.8%) on 218 documents |
| Check-instances still failing | **780** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 8 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **39** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.99%** — mean 6.71 → 14.77 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **218** re-measured on this engine - **0** of the 218 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **26** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **28** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:24 | **reverted** | None/None | p2w.pitchbox arm (pitch box in w:line, exact): LO 363_warranty_card 7.63->17.57, 300_prescription_rx 4.76->5.62, bus-timetable 8.55->8.85; 5 of 8 unchanged; REFUSED, reverted. FINDINGS/PITCHBOX-W-LINE |
| 19:24 | **reverted** | None/None | p2w.pitchbox arm (pitch box in w:line, exact): LO 363_warranty_card 7.63->17.57, 300_prescription_rx 4.76->5.62, bus-timetable 8.55->8.85; 5 of 8 unchanged; REFUSED, reverted. FINDINGS/PITCHBOX-W-LINE |
| 19:24 | **reverted** | None/None | p2w.pitchbox arm (pitch box in w:line, exact): LO 363_warranty_card 7.63->17.57, 300_prescription_rx 4.76->5.62, bus-timetable 8.55->8.85; 5 of 8 unchanged; REFUSED, reverted. FINDINGS/PITCHBOX-W-LINE |
| 19:25 | **reverted** | None/None | p2w.pitchbox arm (pitch box in w:line, exact): LO 363_warranty_card 7.63->17.57, 300_prescription_rx 4.76->5.62, bus-timetable 8.55->8.85; 5 of 8 unchanged; REFUSED, reverted. FINDINGS/PITCHBOX-W-LINE |
| 19:25 | **reverted** | None/None | p2w.pitchbox arm (pitch box in w:line, exact): LO 363_warranty_card 7.63->17.57, 300_prescription_rx 4.76->5.62, bus-timetable 8.55->8.85; 5 of 8 unchanged; REFUSED, reverted. FINDINGS/PITCHBOX-W-LINE |
| 19:25 | **reverted** | None/None | p2w.pitchbox arm (pitch box in w:line, exact): LO 363_warranty_card 7.63->17.57, 300_prescription_rx 4.76->5.62, bus-timetable 8.55->8.85; 5 of 8 unchanged; REFUSED, reverted. FINDINGS/PITCHBOX-W-LINE |
| 19:25 | **reverted** | None/None | p2w.pitchbox arm (pitch box in w:line, exact): LO 363_warranty_card 7.63->17.57, 300_prescription_rx 4.76->5.62, bus-timetable 8.55->8.85; 5 of 8 unchanged; REFUSED, reverted. FINDINGS/PITCHBOX-W-LINE |
| 19:25 | **reverted** | None/None | p2w.pitchbox arm (pitch box in w:line, exact): LO 363_warranty_card 7.63->17.57, 300_prescription_rx 4.76->5.62, bus-timetable 8.55->8.85; 5 of 8 unchanged; REFUSED, reverted. FINDINGS/PITCHBOX-W-LINE |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **12 min ago** |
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
| Slot window | 19:14 → running · 15 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 47 |
| Longest silence | **7.2 min** — from 19:17:11, after `corpus-slice: 16 of 16 converted` |
| Silences over 2 min | 1 |
| Time with no tool call | **7 min of 14 = 51%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `#########` |
| build - compiling the engine | **1 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `###########` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 252 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
