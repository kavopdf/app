# P2W Fixer - Run Report

**06 Dec 2026 · slot 21:27 → running IST · 1h 35m**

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
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  231 clean of 244 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  229 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (51 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:01 | **error** | 0/None | Indic cluster join: corpus re-measured on patched engine f6f6002b (243/243 scored), regress --check REFUSED - docx share5 up on script-tamil-01 4.04->5.24 and script-telugu-03 3.67->3.74. Cause isolat |

## Why nothing moved, in this run's own words

> The queue's top item was a `.docx` patch that had already passed the `.txt` gate on 06 Dec and never got its
> docx rescore: `TXT-INDIC-CLUSTER-SPLIT-ATTEMPT2-PASSES-TXT-GATE-06DEC-fixer.patch`. It got one this run —
> applied, compiled, whole corpus re-converted (244) and scored 243/243 on engine `f6f6002b87422bb1`, `rank.py`
> publishing with `verdict 'OK: no regressions against baseline'` — and `regress.py --check` refused it on two
> documents: `script-tamil-01` share@5 4.04 → 5.24 and `script-telugu-03` 3.67 → 3.74.
>
> The cause was isolated instead of assumed. The patch has two parts and the 06 Dec finding suspected the wrong
> one: measured on `script-tamil-01` with `probe.score_share5`, the patch reads 5.24 WITH the `glyphText` space
> guard and 5.28 without it. The guard helps; the join is the whole damage — welding the two Paras into one moves
> the second fragment's glyphs from their own `left` to the first's, and share5 counts exactly that displacement.
>
> So the join was rewritten where it is right and cannot touch a docx byte: `TxtWriter.weldContinuation()`. It was
> measured twice against the `.txt` gate and refused both times — 181 regressions with a ruler guard, 179 with the
> Para's drawn box as the guard (`|p.left - held.right| <= 1.0`). It improves one document (`eq-inline-01` rows
> 9 -> 10) and breaks row integrity on four (`01_stamp_rotated_15deg_upright` 37/38 -> 36/38,
> `041122-Account_Opening_Form` 433/589 -> 431/589, `04_stamp_180deg_upside_down` 23/24 -> 22/24). The premise is
> what fails, not the guard: two Paras on one baseline are overwhelmingly the CELLS of a table row, not two halves
> of one word, and a row's cells are drawn edge to edge so box adjacency cannot separate them.
>
> Nothing was committed to the engine, and the measurement artifacts were put back: the `RANKING.csv` published
> this run describes an engine that is not the tree.

### The run before this one said

>
>
>

Accounts share 3% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **5.5 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **229** (93.9%) |
| Failing at least one check | **15** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 11 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 21:27 → running · 1h 35m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 180 |
| Longest silence | **37.8 min** — from 22:21:38, after `p2w.py: scoring Prakashan_Print_Fidelity_Han (12 in this pass)` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **13 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 03m** | `###############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **16 min** | `####` |

The unattributed row is 15 distinct beat(s) that matched no phase. They said:

- `relay: applying the Indic-cluster patch (txt gate PASS, needs docx rescore)`
- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 207 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 51 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*


## Patches in hand, and which one landed

| Patch | In hand | Landed | Why |
|:--|:--|:--|:--|
| `TXT-INDIC-CLUSTER-SPLIT-ATTEMPT2-PASSES-TXT-GATE-06DEC-fixer.patch` | yes | **no** | `regress.py --check` REFUSED: docx share@5 up on `script-tamil-01` 4.04 -> 5.24 and `script-telugu-03` 3.67 -> 3.74, measured 243/243 on engine `f6f6002b87422bb1` |
| `TXT-WELD-CROSS-PARA-REFUTED-06DEC-relay.patch` (built this run) | yes | **no** | `.txt` gate FAILED twice: 181 regressed (ruler guard), 179 regressed (Para box guard) |

`.docx` documents that became CLEAN this run: **0**. `.txt` documents that became CLEAN this run: **0**.
Attempts: **2**. Both patches are kept with their numbers in
`FINDINGS/INDIC-JOIN-IS-A-DOCX-REGRESSION-AND-THE-TXT-WELD-IS-REFUTED-06DEC-relay.md`.

## Why no subagents, and why the release is forced

Two agents were not deployed: the slot went to the patch already in hand, and HARD RULE 1 puts committing
it ahead of everything else. Two agents editing `PdfToWord`/`TxtWriter` in parallel with a full-corpus
rescore running here would have produced three patches competing for one 244-document measurement, which is
the double-claim shape this pipeline has already been bitten by. `round.py --release-fixer` therefore refuses
(0 agents) and the slot is released with `--force`, with that reason on the record.
