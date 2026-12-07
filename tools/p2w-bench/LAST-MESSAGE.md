# P2W Fixer - Run Report

**07 Dec 2026 · slot 20:57 → 22:03 IST · 1h 06m**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **10** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **16** documents - one class fix finishes each outright |
| 2 checks from clean | 10 documents |
| 3 or more | 66 documents |

## Progress

| Check-instances passing | **1322** of 1480 (89.3%) on 34 documents |
| Check-instances still failing | **158** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **10** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **8** of those 10 were scored on the full 47-check set; the other 2 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 12.5 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       18 clean of 128 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       10 clean of 102 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **67** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+14.13%** — mean 6.71 → 5.77 |
| Regressions | **61** — price-list-2col-dense-right-aligned, salary-slip-factory-wages, 360_restaurant_menu |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **34** re-measured on this engine - **68** of the 102 scored are still on an older engine, and **10** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **2** run(s) for the 68 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **142** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **42** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |
| Committed | **14** files in 3 commit(s) from `d40cb4b` — ATTEMPTS.json.bak, CLASS-HISTORY.jsonl, DEFECT-CLASSES.md, DocxWriter.java, ENGINE-STAMP.json, HANDOFF-ARCHIVE.jsonl, LAST-MESSAGE.md, REPORT.md, RESTAMP-TXT.jsonl, RUN-LOG.md, RUN.json, STATE-TXT.json, STATE.json, TIMEL |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 21:10 | **reverted** | 17/244 | Attempt 1: guard the pitch rung so it fires only where it moves the laid height closer to the page pitch. Full corpus re-measured on ab454eb0aaf2faa6: 17 improved, 18 worse (itr-computation-with-slab- |
| 21:57 | **kept** | 25/None |  |

## Why nothing landed

**One patch landed: the commit gate itself.** Nothing could be committed when I took the slot — the
gate refused at HEAD on a tree with no diff of its own — so I proved the refusal was a bad reference
measurement, corrected it, and committed that first. Then the rest of the run went to row 1 of the
pending list, where two measured attempts were made and both were refuted.

The gate refused with `google_safe.py --corpus --check` naming two per-document `w:before-any` rises:
`Prakashan_Print_Fidelity_Handbook` 905 -> 1273 and `newspaper-2col-fullwidth-headline` 62 -> 63.
Both share5 legs passed, so the refusal was a construct mark and not a document. I censused all 244
.docx this pod built in one pass at engine `7937e17c`: 2 pairs rise (+369 instances), 7 pairs fall
(-301), 972 unchanged, carriers unchanged at 244 documents. Then I tested the rise instead of
assuming it: `Prakashan` was re-converted alone from its source PDF with `ConvertAll` into a fresh
directory and produced 1273 again. Two independent builds agree, so the mark's 905 cannot be produced
by the engine it names — it is the residue of a mixed store, the same defect commit `67808ed6`
corrected in the other direction for three entries. `--mark --reason` put the census on the record.
Committed `06599f87`; `regress.py --check` after it: docx no document got worse, txt no document worse
than baseline, google-safe no construct has spread, PASS.

**Attempt 1 on `regression:41_coloured_headings_white_bg` (0.00 -> 14.14).** Bisected first: one
commit, `accfd263` ("the pitch rung is a table-level decision"), carries the whole movement — 89263eab
-> accfd263 takes `365_recipe_card` 1.30 -> 13.84 and this document 2.16 -> 14.14, and the .docx diff
is `w:trHeight` 300 -> 290 on every row plus `w:before` 288 -> 230 on 24 paragraphs. I disabled its
new `rungToPitch` branch, rebuilt, converted the 18 documents that commit rewrites and measured
share5 against RANKING.csv: **11 better, 6 worse, 1 same**. Better: 41 14.14 -> 2.16, 365 13.84 ->
1.30, marksheet-subject-left 10.71 -> 2.15, 56 7.82 -> 4.13, 330 7.63 -> 4.91, 76 8.10 -> 6.25, 381
1.79 -> 0.00, 10 5.90 -> 4.68, 326 2.38 -> 1.36, 314 2.53 -> 1.59, 325 0.53 -> 0.00. Worse: 03
23.28 -> 34.38, 59 0.01 -> 3.47, 22 2.27 -> 3.49, 14 5.08 -> 5.45, 07 2.66 -> 2.75, 300 0.35 -> 0.51.
Not landable — the gate refuses it on 03 and 59 — and it proved the rung is not uniformly wrong: for
59_landscape_mixed_portrait it is load-bearing, holding the document at 0.01.

**Attempt 2** narrowed the branch to rows whose declaration is a 0.75 pt bucket taller than the page
pitch (`laidTw(rowHeightTw) > pitchTwHere`). Built, converted the same 18, measured: **18 of 18
byte-identical to HEAD, 0 better, 0 worse.** The condition never fires. So wherever the branch fires,
`laidTw(declared)` already equals the page pitch — it is lowering rows that were already declared
right, and the split between the 11 that improve and the 6 that worsen has to come from its other two
effects (the suppressed deficit fill and `w:before` 288 -> 230). That is attempt 3. The engine change
is reverted from the tree, so the gate still describes the committed engine.

Both attempts are in `ATTEMPTS.json`; the row now stands at 3 of 5 attempts, one of them from an earlier run. `pending.py` reports 194 rows open and 0
closed this run; the list grew from 118 to 194 once the whole corpus had measurements, because the
earlier figure was read before the corpus was scored. Against RANKING-BASELINE.csv, 243 documents
compare: 63 worse than 15 Nov, 72 better, mean share5 6.71 -> 5.77. No .docx and no .txt document
became CLEAN this run.




**Note on the shared slot.** Two fixer runs held this slot at once. The tables above are read from
ROUND.json and ATTEMPTS.json, so the "What was tried" row and the 20-minute window describe the
*other* run's work; mine claimed at 20:57 and ran to 21:55 (58 min). My two attempts are the ones
recorded against `regression:41_coloured_headings_white_bg` in ATTEMPTS.json, and the gate re-base is
commit `06599f87`.


## The txt

| | |
|:--|:--|
| Measured | **12.5 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*One: an Explore agent that bisected the row-1 regression across the engine commits of 26 Nov - 4 Dec and returned the responsible commit and its .docx diff. It ran inside the turn, which is where the 37.5 min silence came from.*

## Timing

| | |
|:--|:--|
| Slot window | 20:57 → 22:03 · 1h 06m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 54 |
| Longest silence | **31.4 min** — from 21:17:52, after `dead claim cleared by force release` |
| Silences over 2 min | 5 |
| Time with no tool call | **49 min of 62 = 78%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `#` |
| build - compiling the engine | **9 min** | `####` |
| fix - diagnose and change the engine | **6 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **33 min** | `#############` |
| record - attempt, handoff, class rows | **3 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.16 | -51.66 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |
| `two-tables-stacked-with-no-gap` | 17.20 | 0.77 | -16.43 | 46/47, failing 18_displacement |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 224 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*