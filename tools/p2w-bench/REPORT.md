# Fixer report - 2026-12-20 16:03

```
# P2W Fixer - Run Report

**20 Dec 2026 · slot 16:03 → running IST · 38 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 1 documents |
| 3 or more | 0 documents |

## Progress

| Check-instances passing | **9786** of 10638 (92.0%) on 244 documents |
| Check-instances still failing | **852** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - gverify-lo engines: 1 engine over the 234 row(s) that are not this tree's document vs 10 row(s) are the tree's document and were measured for it; restamped rows: 172 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-18T08:55:19 (50 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **36** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-124.41%** — mean 6.71 → 15.07 |
| Regressions | **144** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **26** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 16:23 | **reverted** | None/None | ATTEMPT 2 - THE RECORDED BLOCKER IS REMOVED IN PRINCIPLE AND MEASURED, BUT THE REPAIR CANNOT LAND THIS RUN. Attempt 1 proved the row cannot close until 59_shape_anchor is repaired on the un-fitted byt |
| 16:39 | **reverted** | None/None | ATTEMPT 1 - REFUTED: the collapsed line box is not this document's defect. Hypothesis, taken from row 1's repair: the page-level paragraphs carry w:line=13 w:lineRule=exact on 10.5 pt runs, so if Goog |
| 16:39 | **reverted** | None/None | ATTEMPT 3 - THE ROW-SLACK GUARD MAKES THE PAGE OVERFLOW UNREACHABLE, AND THE ARM STILL CLEARS 59. Attempt 2's objection was reach, not effect: the repair rewrites 193 documents and a row with no slack |
| 16:41 | **reverted** | None/None | ATTEMPT 1 - REFUTED AS THE SAME LEVER. This row fails 23_line_pitch, 18_displacement and 17_matched_runs together on a table, which is the family row 1's repair addresses. Built the shipped bytes with |

## Why nothing moved, in this run's own words

> No document became clean this run, and the reason is measured rather than argued.
>
> Row 1 is `regression:table-across-page-break-repeated-header`. Its recorded blocker is that the
> page-fit post-pass must stay on it, because undoing the fit costs `59_shape_anchor` in Google while
> buying 31.86 of pixel score - and OWNERSHIP 4d accepts a worsening in neither direction.
>
> This run removed that blocker on paper and measured it. The un-fitted bytes were built and rendered
> in Google: 44/47, failing 18, 44, 59 - the record reproduced exactly. One general rule was then
> applied - floor every `w:lineRule="exact"` box at the run's natural 1.2 em box and take 0.8 of the
> increase back out of `w:before`, which holds LibreOffice's baseline constant to a twip - and the same
> bytes came back 45/47 with 59 PASS, page count unchanged at 3, share5 2.01 against 32.40 on the
> shipped page-fit bytes.
>
> So the document would be strictly better with the repair and no fit. It was not landed because the
> rule rewrites `word/document.xml` on 193 of 244 documents, and six documents were measured. A dense
> table with no row slack grows 1.47 pt a row and would overflow, turning a clean document into a
> page-count refusal. Shipping that on a six-document sample is the one thing 4d exists to stop.
>
> The repair ships as an idempotent post-pass with its rollout order written down. The document does
> not move today; the measurement that says it can move is committed.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 14:51** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `diagA-01` | locate and explain the 59_shape_anchor failure on th | 16:24 | - | - |
| `riskB-01` | render 18 documents in LibreOffice before and after  | 16:36 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 16:03 → running · 38 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 32 |
| Longest silence | **12.6 min** — from 16:24:11, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **30 min of 37 = 80%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **20 min** | `##############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **5 min** | `###` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `row1 attempt2: probing raw engine bytes in Google to isolate the 59_shape_anchor run`
- `row1 attempt 3 recorded: row-slack guard, page counts hold, 59 clears`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 185. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 185 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
