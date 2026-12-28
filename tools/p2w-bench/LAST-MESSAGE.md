# Fixer report - 2026-12-28 07:02

```
# P2W Fixer - Run Report

**28 Dec 2026 · slot 07:02 → running IST · 1h 06m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **30** |
| **Clean - every check offered, derived by truthnow.py** | **30** of 244 |
| Engine the count describes | 2adf93eb9e144e04 |
| Age of that measurement | 174 min |
| Clean across **all** engines | **30** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **53** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 110 documents |

## Progress

| Check-instances passing | **9862** of 10639 (92.7%) on 244 documents |
| Check-instances still failing | **777** |
| Kept attempts vs documents clean | **47** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **30** of those 0 were scored on the check code in the tree (sha1:7f52ee3e2); the other -30 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | gate watermark: 1 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 07:31 | **reverted** | None/None | ATTEMPT 7/10 (28 Dec, fixer slot 07:02 IST) - THE ASCENT BOX ON THE 9-PAGE FORM WITHOUT THE FOUR autoFlowLines GATES IS REFUTED IN GOOGLE THE SAME WAY ATTEMPT 6 WAS. Attempt 6 (reverted) dropped the one-sheet term from DocxWriter.widgetAuto(), which did TWO things: put the ascent box on every paragr |
| 07:57 | **reverted** | None/None | ATTEMPT 8/10 (28 Dec, fixer slot 07:02 IST) - THE ASCENT BOX SCOPED TO PAGE 1 ONLY (the page that carries every valued widget) IS REFUTED BY THE GOOGLE-SAFE GUARD, NOT BY A LOST CHECK. Attempt 7 proved the box itself costs 25_invisible_text on Account_Opening_Form_Fillable_filled at document scope.  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **2026-12-28 08:06** |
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
| Slot window | 07:02 → running · 1h 06m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 113 |
| Longest silence | **8.9 min** — from 07:57:01, after `pending.py: reading the pending gate` |
| Silences over 2 min | 11 |
| Time with no tool call | **45 min of 63 = 72%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `##` |
| build - compiling the engine | **43 min** | `###############` |
| measure or build - a conversion, screen or compile writes no beacon | **14 min** | `#####` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 62 min, last heartbeat`
- `Stage B defect-group-big:field attempt 7/10: the ascent box on the 9-page form with the four autoFlowLines gat`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 133. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 133 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B: 7 frozen rows still open. Take defect-group-big:table (5/10, nearest the limit) or defect-group-big:column/encoding/field/font (3/10 each). NOTE from 26 Dec attempt 10: the page's own measured flow (ctx.measuring pass, needTw/writtenTw vs pageBudgetTw) is the one quantity that separated the hoist's refusing page; no box predicate did (attempts 7-9). The hoist arm is now SKIPPED at 10/10 - do not re-open it without a new mechanism.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

## Stage, refusal counts, attempts (this run's own section)

**STAGE B.** Google refused **0 of 244**, LibreOffice refused **0 of 244**. The gate is the frozen
snapshot: 68 frozen, **1 still open** - `defect-group-big:field`, now 8/10. `classpick.py` answers
"PENDING FIRST", so Stage C did not open.

| | Google | LibreOffice |
|:--|--:|--:|
| pass every check offered | **30** of 244 | **75** of 244 |
| refused (page count) | **0** | **0** |
| .txt clean | **242** of 244 | |

| arm | built | Google | LibreOffice | verdict |
|:--|:--|:--|:--|:--|
| attempt 7/10 `defect-group-big:field` - ascent box on the 9-page form, four `autoFlowLines()` gates left at HEAD | 244 reconverted, 1 of 244 docxml moved | 24/47 -> **23/47**, lost `25_invisible_text`; med_dy -38.7 -> -10.3 pt | 28/47 unchanged | **reverted** |
| attempt 8/10 `defect-group-big:field` - the same box scoped to page 1 only | 244 reconverted, 1 of 244 docxml moved | 24/47 -> 24/47, no check gained or lost; med_dy -38.7 -> -19.5 pt | 28/47 unchanged | **reverted** (google-safe: `w:before-first-para 1`) |

Rows closed: none. Sub-agents: two deployed and both returned (the guard-safe page-1 variant exists
but is a strict subset of attempt 8's box; the `25_invisible_text` loss is navy text over the navy
logo blocks on page 1, a real occlusion). Engine, corpus cache and both verdict stores are back on
`2adf93eb9e144e04`; `regress.py --check` PASS; txt gate PASS.
