# Fixer report - 2026-12-01 05:29

```
# P2W Fixer - Run Report

**01 Dec 2026 · slot 05:29 → 06:57 IST · 1h 28m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **5731** of 6057 (94.6%) on 140 documents |
| Check-instances still failing | **326** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **59** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 1 vs ATTEMPTS.json history 2; .txt age: measured 7.7 h ago vs nothing re-measures it on a schedule; subagents: 2 deployed vs no FINDINGS filename carries 18_dStatus-01, 18_dHalfpair-02 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 05:29 | **lead** | 0/None | t12_word_invention is a duplicated container, not invented text: TxtWriter dedupes consecutive paragraph lines (TxtWriter.java:565-568) but never hands that ledger to appendTable, so a run the model p |
| 06:52 | **lead** | 0/None | guarded 30NOV patch re-measured: 5 of 6 solo-18 docs worse in LibreOffice (303 0.00->0.62, 341 0.00->7.55), 0 better. HALFPAIR variant built and refuted: 3 worse, 0 better (324 0.00->4.81, 341 0.00->6 |

## Why nothing moved, in this run's own words

> I took `18_displacement` on purpose, not from the rotation. It is the largest docx class in the corpus - 23 documents fail it alone, and 26 more fail it alongside `59_shape_anchor` (which the 24 Nov root-cause says is 18 charged a second time), `60_text_column_right_edge`, `27_text_off_page` and `53_embedded_faces`. No other single construct is attached to that many failures. The question I asked before starting was the one the charter asks: if this works, which documents become CLEAN? The answer was 23.
>
> Nothing moved, and the reason is not that the patch was hard. It is that the patch was already written, already measured in Google, and already known to buy 2 documents - and nobody had priced it against the renderer the gate actually reads.
>
> **What I found.** `PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch` was measured in Google on 30 Nov and made `303_discharge_summary` and `342_packing_list` clean (46/47 -> 47/47). It was then reverted, and the revert reason on record was a stamp mismatch - "table measured on f4ce54f257d15f1c, the tree is 072b500a4f61de28". That reads like a bookkeeping refusal. It is not. Re-measured today with the gate's own scorer, with the harness validated first (HEAD reproduces `RANKING.csv` for 303 exactly at 1.31 / 0.0 / 1.92), the patch makes **5 of the 6 documents that fail 18_displacement alone worse in LibreOffice and none better**: 303 0.00 -> 0.62, 320 0.00 -> 0.47, 342 0.00 -> 2.08, 341 0.00 -> 7.55, 306 1.11 -> 1.64. `regress.py` refuses a share@5px that goes up. So the 43-minute rescore the 30 Nov handoff budgeted for would have ended in REFUSED, not in a commit, and the next run would have spent its slot discovering that.
>
> **Then I tried the obvious repair, and it failed for a structural reason.** A half-pair, no-fill-back variant (`PATCHES/ROW-BORDER-PAIR-HALFPAIR-01DEC.patch`) is three times better than the 30NOV patch on 303 and still no better than HEAD, and over six documents it is 3 worse, 0 better, 3 unchanged (324 0.00 -> 4.81, 341 0.00 -> 6.92). Reading the rule positions out of the LibreOffice PDFs explains why, and this is the part worth carrying forward: **LibreOffice charges half the border pair only when the cell content is the binding term, and nothing when the `w:trHeight` floor binds; Google charges the full pair always.** With `M = max(trHeight, content)` the two renderers differ by at least half a pair per row whatever the engine writes. There is no `w:trHeight` value that satisfies both. HEAD's floor binds on 303, which is why HEAD is already exact in LibreOffice there (pitch 15.00 pt, the source's own 15.00 pt) and why every subtraction is a pure loss.
>
> That is a closed line, and closing it is the result. The lead it leaves is a different construct, not a different constant: take the pair out of the row's border-box entirely - a borderless row plus a drawn rule - so there is no pair for either renderer to charge. Neither agent tested it. That is where the next run should start, and it should start with one document.
>
> **And I fixed an instrument, because the instrument was telling runs to do the thing I just refuted.** The handoff's next-run block still said "LAND THE GUARDED PATCH - it is Google-verified and nothing else is this close. Do NOT spend the slot re-verifying it." I rewrote it with today's measurement. While doing that, the self-check flagged my own findings file as "not in the repository" - and it was tracked. The check joined every path to `tools/p2w-bench/`, but `FINDINGS/` has lived at the repo root since 27 Nov (152 tracked files); `tools/p2w-bench/FINDINGS/` is the older archive. So the check reported a false positive on every `FINDINGS/` reference the handoff made, including the one that mattered. A self-check that cries wolf is one runs learn to skip. Fixed to resolve against the repo root first, then `HERE`. Measured: disagreements 4 -> 3, `next-run evidence` 1 -> 0. Negative control, checked outside the edited file: a genuinely missing path is still reported.
>
> **What I did not do.** I did not commit an engine change, so no document moved and no attempt is recorded as kept. The half-pair patch is on disk as evidence and not applied, because applying it would fail the gate. And I could not measure Google directly - neither agent had a Drive round trip - so every Google number above is quoted from committed findings rather than re-derived. The one worth re-taking: whether 303 and 342 are still clean in Google on the current engine `a05b20eb`. The only Google evidence is on the deleted engine `072b500a4f61de28`, and HEAD's `b78ac1bf` reverted the `cellBeforeTw` line the patch fed, so the recorded result describes a `.docx` HEAD can no longer produce. That is a one-document measurement and it should be first, because if it fails, the +2 that justified the whole patch was never real.

## Two instruments were lying, and both were fixed and measured

**1. The handoff told the next run to land the patch I had just refuted.** The next-run block still said
*"LAND THE GUARDED PATCH - it is Google-verified and nothing else is this close. Do NOT spend the slot
re-verifying it."* Rewritten in `HANDOFF.json` with today's measurement, so the next run does not spend
90 minutes landing a change the gate will refuse.

**2. The self-check cried wolf on every `FINDINGS/` reference.** It joined every path to
`tools/p2w-bench/`, but `FINDINGS/` has lived at the repo root since 27 Nov (152 tracked files);
`tools/p2w-bench/FINDINGS/` is the older archive (604 files, up to 26 Nov). It therefore reported a false
positive on the 30 Nov Google finding, which was tracked all along. A self-check that cries wolf is one
runs learn to skip. It now resolves against the repo root first, then `HERE`.

Measured, not asserted: self-check disagreements **4 -> 3** from that fix alone, and **4 -> 2** after also
rewriting the stale charter (`charter.py --write` - the charter claimed 48 clean where the store says 51).
Negative control, run outside the edited file: a genuinely missing path is still reported.

## The open lead, stated so the next run can take it

Take the border pair out of the row's border-box entirely - a borderless row plus a drawn rule - so there
is no pair for either renderer to charge. Untested by anyone. Start with one document: if it works, which
documents become clean?

And before anything else, one cheap measurement: is `303_discharge_summary` still clean in Google on the
current engine `a05b20eb`? The only Google evidence for the guarded patch is on the deleted engine
`072b500a4f61de28`, and HEAD's `b78ac1bf` reverted the `cellBeforeTw` line that patch fed, so the recorded
result describes a `.docx` HEAD can no longer produce. If that fails, the +2 that justified the patch was
never real.

## The txt

| | |
|:--|:--|
| Measured | **7.7 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dStatus-01` | Determine the exact status of the guarded 30NOV row- | 00:30 | - | - |
| `18_dHalfpair-02` | Build and measure a half-pair, no-fill-back variant  | 00:31 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 05:29 → 06:57 · 1h 28m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 51 |
| Longest silence | **49.1 min** — from 06:03:51, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **5 min** | `#` |
| fix - diagnose and change the engine | **49 min** | `############` |
| measure or build - a conversion, screen or compile writes no beacon | **28 min** | `#######` |
| report - the report and the chain | **2 min** | `#` |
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
