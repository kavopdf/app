# Fixer report - 2026-12-02 23:33

```
# P2W Fixer - Run Report

**02 Dec 2026 · slot 23:33 → 23:42 IST · 8 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **0** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 8.2 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (57 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:33 | **lead** | 0/None | full-corpus score pass on the single-line cell-box patch (engine ffff788a): 213/213 measured, rank OK vs baseline, stamped, then regress.py --check named 2 REGRESSION(S) - 71_invoice_space_aligned_no_ |

## Why nothing moved, in this run's own words

> **Nothing moved because the patch this slot was handed has a cost, and this run is the first to name the
> documents that pay it.**
>
> The handoff said: land the single-line cell-box patch, it is "free once the score pass is paid". The
> evidence behind that was `regress.py --check` printing no `docx: N REGRESSION(S)` block. That block was
> absent because the gate was blind, not because nothing regressed: `RANKING.csv` was measured on
> `2d7332b4`, the patched tree is `ffff788a`, and with the two out of step the gate can only say "an
> unmeasured change is not a pass" - it never gets as far as comparing documents.
>
> So this run paid the score pass. `score-slice` x 7 slices, ~30 documents a slice, **213 of 213 measured**
> on `ffff788a45e8e14f` in about 28 minutes; `rank.py` published 213 rows and its own verdict was "OK: no
> regressions against baseline"; `regress.py --stamp --only docx` earned the stamp. Then `regress.py --check`
> ran the comparison that had never run, and named two documents:
>
> - `71_invoice_space_aligned_no_rules` 26.99 -> 28.70 share@5 (+1.71)
> - `purchase-order` 14.34 -> 14.97 share@5 (+0.63)
>
> Both are worse in the renderer the pipeline uses for the gate. Non-negotiable 3 is "no document gets
> worse", not "no document gets worse by less than the noise floor", so the patch was reverted rather than
> committed. The attempt is recorded as a lead, with the measurement, in
> `FINDINGS/18-displacement-CELLBOX-PATCH-COSTS-TWO-DOCUMENTS-MEASURED-02DEC-relay.md`.
>
> **A concurrent run in this same slot reached the same wall from the other side and got further than this
> one did.** `FINDINGS/18-DISPLACEMENT-CELLBOX-SCOPED-WHOLE-CORPUS-AND-GOOGLE-02DEC.md` (22:34) measured the
> *narrower* scoped predicate on engine `e3cd1f96ed3be97a`: 53 documents better, 6 worse, net -139.52
> share@5, and four Google renders of which one paid +1.00 and three paid nothing. Two of its six regressions
> are the two this run named, with identical before/after pairs to the second decimal - so the cost is a
> property of the construct, not of how wide the predicate is drawn. Narrowing the predicate did not remove
> it.
>
> **That is the finding worth more than the patch:** the construct is real and Google-proven on one document
> (`74_balance_sheet_indented_subitems`, 41/42 -> 42/42, reproduced twice on two engines), but the predicate
> selects documents the construct does not help. The next lever is selection, not another full-corpus pass on
> a predicate already known to be refused - and the pass costs 28 minutes of a slot, so it should be spent
> once, on a predicate that has been changed.
>
> **The Google leg was never run by this run and it says so.** `regress.py --check` printed
> `google-leg : BLIND - no Google result is newer than the engine source`. Every number above is LibreOffice,
> a proxy. The one Google datum that exists for this patch is the concurrent run's four renders, and it is
> the datum that closes the patch rather than opening it.

## The txt

| | |
|:--|:--|
| Measured | **8.2 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 23:33 → 23:42 · 8 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 30 |
| Longest silence | **2.5 min** — from 23:37:59, after `corpus-slice: 160 of 214 converted` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **6 min** | `##################` |
| record - attempt, handoff, class rows | **0 min** | `##` |
| report - the report and the chain | **0 min** | `##` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

DO NOT land either cell-box patch. Both are now closed on evidence, not on a clock: the UNSCOPED one (patch 18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC) was measured whole-corpus on engine ffff788a this slot - 213/213 scored, stamped, then regress.py --check named 2 REGRESSION(S): 71_invoice_space_aligned_no_rules 26.99->28.70 and purchase-order 14.34->14.97 share@5 (FINDINGS/18-displacement-CELLBOX-PATCH-COSTS-TWO-DOCUMENTS-MEASURED-02DEC-relay.md); the SCOPED one (patch 18-displacement-CELLBOX-SCOPED-NARROW-TABLES-02DEC-relay) was measured whole-corpus AND in four Google renders on engine e3cd1f96 by the 22:34 run - 6 regressions, +3.96 share@5, one Google document +1.00 and three at 0.00, which is under the gate's 3.96 exemption (FINDINGS/18-DISPLACEMENT-CELLBOX-SCOPED-WHOLE-CORPUS-AND-GOOGLE-02DEC.md). Narrowing the predicate did not remove the cost: the same two documents regress by the same numbers on both engines. THE NEXT MOVE IS SELECTION, NOT ANOTHER PATCH: exclude from the predicate the documents it cannot help (a 18_displacement of med_dy beyond ~10 pt is not a cell-box document - 68_journal_wide_table_spanning is med_dy -32.6, worst 35.5, against a 3.05 pt tolerance), re-derive the accept set, and measure the remainder in Google at ~4 min a document (stage, copy to /scratch/output, upload, GOOGLEDRIVE_CREATE_FILE as a Google doc, export PDF, gverify.py --collect <local path> - the export returns artifacts[0].workspace_path and --collect takes it, no s3key needed). Do NOT spend another 28-minute score pass on a predicate that has not been changed. Second lead if the selection work stalls: 60_text_column_right_edge solo five, one Google round trip on 302_radiology_report first (FINDINGS/60_tB-02-SOLO-5-FIRE-UNDER-GOOGLE-HAS-NO-DEJAVU-02DEC-agentB.md).

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
