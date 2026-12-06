# P2W Fixer - Run Report

**06 Dec 2026 · slot 17:17 → running IST · 23 min**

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
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries ROW_B-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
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
| Working on | `-` - taken from the pending list (58 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

I built the corpus (169/244 and no stamp at run start; finished all 244, stamped engine ebbffd9f8191d9ca in 169 s). regress.py --check went from a 240 s corpus-budget timeout to a 10 s PASS, and measure_gate.py reports READY (243/244 scored). With the gate open I mapped 18_displacement (~39 documents gated on it) and refuted three cheap discriminators the previous run left: w:trHeight hRule (the 6 breakers are 100% atLeast), absolute row height (medians 320 vs 328 twips), page-foot position (all 14 documents single-page), plus a per-row fire-fraction idea (68_journal breaks at 7.00 fires/row, the highest).

Two agents then turned that into a real lead. Agent A (18_dA-04) proved by algebra that lastRowContentTw cannot move - closing the prior run's only untested candidate - gave the mechanism (the patch lifts the cell baseline: right when the row's slack is BELOW the ink, wrong when it is ABOVE, i.e. single-line cells at a tall row's foot), explained why my censuses were flat (on non-ruled tables the writer constructs the row top so deficit/rowH and before/rowH are a constant 0.800, so those censuses measured a constant), and proposed a safe-by-construction guard: fire the tail only when room-below-baseline (rowEdge[r+1]-cellBaseY) exceeds deficitTw, with a cheap instrumented-build test. Agent B (ROW_B-01) pinned the regression the pending list calls first to commit 8fb4f503 (ROW_RUNG_UNDER_TW=10): a rung-only revert restores very-long-single-column-table (38.84 to 2.36) and balance-sheet-and-profit-loss (36.69 to 0.21) but is not gate-clean (51 better / 20 worse) and is load-bearing for mobile-bill's Google check.

Nothing landed because the patch still regresses 6 documents with no TESTED discriminator yet, and the tree already regresses price-list (share5 27.89 measured now vs 2.69 in baseline). Findings: FINDINGS/18-WHOLE-ROW-CHARGE-TRHEIGHT-PAGE-FIREFRACTION-REFUTED-06DEC-relay.md, FINDINGS/18-WHOLE-ROW-CHARGE-DISCRIMINATOR-IS-SLACK-SIDE-06DEC-agent.md, FINDINGS/ROW-RUNG-8FB4F503-PINNED-AS-REGRESSION-06DEC-agent.md.

### The run before this one said

> I built the corpus (169/244 and no stamp at run start; finished all 244 and stamped engine ebbffd9f8191d9ca, 169 s). regress.py --check went from a 240 s corpus-budget timeout to a 10 s PASS, and measure_gate.py reports READY (243/244 scored). With the gate open I mapped the pipeline's biggest blocker, 18_displacement (~39 documents gated on it), and refuted three of the four candidate discriminators the previous run left: the w:trHeight hRule (the 6 breakers are 100% atLeast, same as the fixers), absolute row height (medians 320 vs 328 twips), page-foot position (all 14 documents are single-page), and a new per-row fire-fraction idea (68_journal breaks at 7.00 fires/row, the highest in the set). Nothing landed because the patch fixes 42 and regresses 6 with no visible discriminator, and the tree already regresses price-list (share5 27.89 measured now vs 2.69 in the baseline). The finding is FINDINGS/18-WHOLE-ROW-CHARGE-TRHEIGHT-PAGE-FIREFRACTION-REFUTED-06DEC-relay.md.
>
>
> The whole-row-charge patch had no discriminator in its fire-condition inputs; it left w:trHeight as the cheapest next test, which this run ran and refuted.

## The txt

| | |
|:--|:--|
| Measured | **7 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **224** (91.8%) |
| Failing at least one check | **20** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 15 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-04` | propose a discriminator for the whole-row-charge pat | 17:40 | 17:41 | 1 min |
| `ROW_B-01` | pin the engine commit that regressed very-long-singl | 17:40 | 17:41 | 1 min |

## Timing

| | |
|:--|:--|
| Slot window | 17:17 → running · 23 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 44 |
| Longest silence | **6.8 min** — from 17:33:33, after `lastmessage.py: checking a tool's output` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **10 min** | `###############` |
| build - compiling the engine | **3 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **1 min** | `##` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 58 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

