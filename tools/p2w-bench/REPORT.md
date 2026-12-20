# Fixer report - 2026-12-21 02:17

```
# P2W Fixer - Run Report

**21 Dec 2026 · slot 02:17 → running IST · 1h 00m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **8** |
| Clean on an engine that is not in the tree | **13** - not counted above, and not this engine's number |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **3** documents - one class fix finishes each outright |
| 2 checks from clean | 2 documents |
| 3 or more | 13 documents |

## Progress

| Check-instances passing | **2261** of 2541 (89.0%) on 59 documents |
| Check-instances still failing | **280** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **7 disagreement(s)** - gverify engines: 2 engines over the 185 row(s) that are not this tree's document: a252139c6eb989ca=174, 52aee07e3fb0f26f=11 vs those rows are a sum across builds; 59 row(s) are the tree's document; gverify-lo engines: 2 engines over the 238 row(s) that are not this tree's document: 52aee07e3fb0f26f=234, 7cef7b3b4a2da27c=4 vs those rows are a sum across builds; 6 row(s) are the tree's document; restamped rows: 119 of 158 restamped row(s) do NOT carry the tree's document bytes: 36_embedded_subset_font, 39_small_caps_letter_spacing, newspaper-2col-fullwidth-headline vs those verdicts are inherited for a DIFFERENT document and are not true of this engine - re-measure them |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **8** of the **59** re-measured on this engine - **185** of the 244 scored are still on an older engine, and **13** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 185 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `open:very-long-single-column-table` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 02:17 | **reverted** | None/None | ATTEMPT 5 of 5 - THE BOUND IS rowParts <= 1, AND DROPPING IT TRADES. 1. READ+INSTRUMENTED: every bound of the arm at DocxWriter.java:10417 was made to print on a build kept out of tree. Two writer passes; the second (autoPage=true) is the one whose values reach word/document.xml. Of 75 cells, 35 fai |
| 03:02 | **reverted** | 0/None | ATTEMPT 2 of 3: -Dp2w.autoEm=1.10 (the 20 Dec handoff) measured in Google on all 185 documents whose word/document.xml it changes. Page count held on 182, BROKE on 3 - 12_stamp_across_page_break 2->3, Prakashan_Print_Fidelity_Handbook 10->11, bank-statement-horizontal-rules-only 1->2. Three new refu |
| 03:11 | **reverted** | 0/None | ATTEMPT 3 of 3: -Dp2w.autoEm=1.12, a smaller step than the refuted 1.10, measured in Google on the 3 documents 1.10 newly refused plus the 3 head rows. 12_stamp_across_page_break 3 -> 2 (SAVED), bank-statement-horizontal-rules-only 2 -> 1 (SAVED), Prakashan_Print_Fidelity_Handbook 11 -> 11 (STILL RE |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **2026-12-21 02:35** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `--ag-01` | --agent | 03:06 | - | - |
| `--ag-02` | --agent | 03:06 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 02:17 → running · 1h 00m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 43 |
| Longest silence | **24.4 min** — from 02:34:34, after `heartbeat from a run that does not hold fixer: measuring final 2 docum` |
| Silences over 2 min | 5 |
| Time with no tool call | **50 min of 54 = 93%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `##` |
| fix - diagnose and change the engine | **3 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **38 min** | `#################` |
| other - not attributed to a tool | **5 min** | `##` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `heartbeat from a run that does not hold fixer: measuring final 2 documents through Google`
- `heartbeat from a run that does not hold fixer: re-measuring the 9 rows not current against the tree engine, in`
- `fixer: dead claim cleared by a new claim - ran 22 min, last heartbeat`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 219. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 219 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
