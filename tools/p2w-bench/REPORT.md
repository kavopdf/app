# Fixer report - 2026-12-01 06:52

```
# P2W Fixer - Run Report

**01 Dec 2026 · slot 06:52 → running IST · 0 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **5731** of 6057 (94.6%) on 140 documents |
| Check-instances still failing | **326** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **59** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - .txt age: measured 7.6 h ago vs nothing re-measures it on a schedule; run window: RUN.json says this run began at 06:52 vs TIMELINE.jsonl records the claim at 03:19, so the window was reset and the duration is short; charter: FIXER-BRIEF says: today       48 clean of 206 scored in Google;  209 clean of 214 in txt vs the stores say: ['today       51 clean of 206 scored in Google;  209 clean of 214 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **40** of the **140** re-measured on this engine - **66** of the 206 scored are still on an older engine, and **11** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **2** run(s) for the 66 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (64 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 06:52 | **lead** | 0/None | guarded 30NOV patch re-measured: 5 of 6 solo-18 docs worse in LibreOffice (303 0.00->0.62, 341 0.00->7.55), 0 better. HALFPAIR variant built and refuted: 3 worse, 0 better (324 0.00->4.81, 341 0.00->6 |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>

## The txt

| | |
|:--|:--|
| Measured | **7.6 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 06:52 → running · 0 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 9 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: run pending.py and take its order before the class below. *** DO NOT LAND THE GUARDED PATCH. THIS SUPERSEDES THE 30 NOV INSTRUCTION. *** 01 Dec measured PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch with the gate's own scorer (benchmarks/p2w.py::measure_doc, harness validated - HEAD reproduces RANKING.csv for 303 exactly at 1.31/0.0/1.92) on the 6 documents that fail 18_displacement alone on engine a05b20eb05fe0fc8: share@5px went UP on 5 of 6 and down on none - 303 0.00->0.62, 320 0.00->0.47, 342 0.00->2.08 (leaves the clean band), 341 0.00->7.55 (max_pt 2.40->23.52), 306 1.11->1.64, 325 0.00->0.00. regress.py refuses "share@5px went UP for any document", so the 43-minute rescore the 30 Nov note budgeted for will end in REFUSED, not in a commit. The +2 Google cleans (303, 342) are real but they are bought with 5 LibreOffice regressions, which is 0 documents clean at the gate. The 30 Nov note's price was wrong: the rescore is not the only cost, it is the cost that finds the regression. A HALF-PAIR, NO-FILL-BACK variant was built and also refuted: PATCHES/ROW-BORDER-PAIR-HALFPAIR-01DEC.patch (104 lines, applies clean to HEAD) gives 3 worse, 0 better, 3 unchanged over the same 6 (324 0.00->4.81, 341 0.00->6.92, 306 1.11->1.74). Its one-document result on 303 is 3x better than the 30NOV patch and no better than HEAD (share1 1.31->2.10, share5 0.0, max_pt 1.92). THE LINE IS CLOSED, and here is why, so nobody reopens it: LibreOffice charges half the border pair only when the cell CONTENT is the binding term and nothing when the w:trHeight floor binds; Google charges the full pair always. With M = max(trHeight, content) the two renderers differ by at least half a pair per row whatever the engine writes, so no w:trHeight value satisfies both. HEAD's floor binds on 303, which is why HEAD is already exact in LibreOffice (pitch 15.00 pt = the source's own) and any subtraction is a pure loss there. Full measurement: FINDINGS/18D-ROW-PITCH-NO-DECLARATION-SATISFIES-BOTH-RENDERERS-01DEC.md. THE OPEN LEAD is a different construct, not a different constant: remove the border pair from the row's border-box entirely - a borderless row plus a drawn rule - so there is no pair for either renderer to charge. Nobody has tested it. Ask before you start: if it works, which documents become clean? Also unmeasured and worth one document: whether 303 and 342 are still clean in Google on the CURRENT engine. The only Google evidence is on the deleted engine 072b500a4f61de28, and HEAD's b78ac1bf reverted the cellBeforeTw line the 30NOV patch fed (303's cell w:before is 274 tw at HEAD+patch against 219 tw on that old base), so the recorded Google result describes a .docx HEAD can no longer produce.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
