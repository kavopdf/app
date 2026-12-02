# Fixer report - 2026-12-02 23:33

```
# P2W Fixer - Run Report

**02 Dec 2026 · slot 23:33 → running IST · 7 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **0** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 8.1 h ago vs nothing re-measures it on a schedule; run window: RUN.json says this run began at 23:33 vs TIMELINE.jsonl records the claim at 22:11, so the window was reset and the duration is short |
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

### The run before this one said

>
>
> **Nothing moved on the corpus because the corpus pass did not run — and the two Google renders that did
> run say the change is worth running it for.**
>
> The carried work was one patch with a Google proof on two documents. I took it the whole way: applied,
> built (`36 s`, engine `e3cd1f96ed3be97a`), converted all 214 documents on it, scored **213 of 213**, and let
> the gate speak. Then I put four documents in front of Google instead of taking the handoff's word for the
> two it had.
>
> - `74_balance_sheet_indented_subitems` **41/42 → 42/42 PASS** — a document that becomes clean in the
> renderer the user opens.
> - `390_wide_data_appendix` **44/47 → 44/47**, failing exactly the three checks it failed at baseline. This
> is the document that refused the unscoped patch at 21:01 (44/47 → 43/47). On the scoped patch it does
> not move at all, which is what the predicate was written to buy.
>
> The gate has one lawful way through: allow a LibreOffice regression when Google improved on the same
> document. It is arithmetic, not discretion — `_net >= 3.96` across the corpus, and every regressing
> document measured. So I measured, on the patched engine, before and after:
>
> - `74_balance_sheet_indented_subitems` **41/42 → 42/42 PASS**. The 21:01 run's claim, reproduced. **+1.00.**
> - `68_journal_wide_table_spanning` **40/42 → 40/42**, same two failures. **0.00.**
> - `salary-slip-corporate` **45/47 → 45/47**, same two. **0.00.**
> - `71_invoice_space_aligned_no_rules` **41/42 → 41/42**, same one. **0.00.**
>
> **One paid, three paid nothing.** Three documents that the patch rewrites cell-by-cell fail
> `18_displacement` identically before and after it. That is not a tolerance question: the half-row cell box
> does not move them in the renderer the user opens. And `68` is the sharpest case — it is one of the twenty
> documents whose *only* stored Google failure is `18_displacement`, the population the patch exists for, and
> its displacement is `med_dy -32.6`, `worst 35.5`. Thirty-two points against a 3.05 pt tolerance.
>
> So the predicate is the defect, not the mechanism. It selects on column count (`cols <= 10 && totalTw <=
> 12000`) when the thing that separates a cell-box document from a page-displacement document is the size of
> the displacement itself. That is the next run's first move, and the FINDINGS file carries the arithmetic
> and the four-minute-per-document loop that produced it.
>
> **The two Google results are not in the tree.** They describe engine `e3cd1f96ed3be97a`, and the tree ends
> this run on `2d7332b40254490c`. A Google result that outlives its engine is the corruption the gate's BLIND
> warning exists to catch, so the numbers live in the FINDINGS file and the JSONs are back at HEAD.
>
> **And the agents.** `delegate_task` still returns synchronously on a scheduled run — it ran inside this turn
> for 180 s and said so in its own note. It earned its keep anyway: a read-only source audit found eight ways
> the predicate admits a table it will get wrong, the sharpest being that horizontal merges are never tested
> (only `vspan`) and that `rowParts == 1` does not mean one line. That audit is committed as
> `FINDINGS/18-DISPLACEMENT-CELLBOX-SCOPED-PREDICATE-SOURCE-AUDIT-02DEC.md`.
>
>
> **Nothing moved because the patch is 3.96 short of what the gate will accept, and this run is the first to
> put a number on that.**
>
> The carried work was one patch with a Google proof on two documents. I took it the whole way instead of
> taking its word for it: applied it, built it (`36 s`, engine `e3cd1f96ed3be97a` — the same binary the
> 21:01 run built), converted all 214 documents on it, scored **213 of 213**, and let the gate speak.
>
> What the gate said, and what the corpus says underneath it:
>
> - **53 documents better, 6 worse, net -139.52 share@5.** The biggest single win is
> `price-list-2col-dense-right-aligned` 27.89 → 13.79. This is not a marginal patch.
> - The six that got worse are **+3.96 share@5 in total**, and the worst of them,
> `71_invoice_space_aligned_no_rules` 26.99 → 28.70, is a 1.71 pt loss against a 14.10 pt win elsewhere.
> - `regress.py --check` refused: six per-document vetoes, no override.
>
> The gate has a lawful way through that — allow a LibreOffice regression when Google improved on the same
> document — and it is written as arithmetic, not discretion:
>
> _net = sum(max(0, g_before[d] - g_after[d]) for d in g_after if d in g_before)
> if _accepted and _net <= sum(b - a for _d, a, b in _accepted):   # 3.96
>
> So the question was never "is this patch good", it was "is its Google improvement at least 3.96". This run
> measured two documents in Google, on the patched engine, end to end:
>
> - `74_balance_sheet_indented_subitems` **42/42 PASS** — the 21:01 run's 41/42 → 42/42 claim, reproduced
> from a separate render. **+1.00.**
> - `68_journal_wide_table_spanning` **40/42, unchanged** — still fails `18_displacement` and
> `59_shape_anchor`, exactly as committed. **0.00.**
>
> `68` is the correction to the handoff, and it is the reason this is a lead and not a landing. It is one of
> the twenty documents whose *only* stored Google failure is `18_displacement` — the population the patch
> exists for — and the patch does nothing for it, while charging it 0.03 in LibreOffice. Its displacement is
> `med_dy -32.6`, `worst 35.5` on page 0: thirty-two points, against a 3.05 pt tolerance. A half-row cell box
> cannot close 32 pt. The predicate is narrow by column count and wide by mechanism: it fires on the
> single-line cells of every table under 10 columns and 600 pt, which is 59 documents, and the documents it
> was aimed at are not all in that set.
>
> So the next run's first move is not another patch. It is to **exclude from the predicate the documents it
> cannot help** — a `18_displacement` of `med_dy` beyond about 10 pt is not a cell-box document — which drops
> `68` and `itr` out of the accept set and turns 3.96 into 3.81, and then to measure the four remaining
> documents in Google. This run proved that costs **four minutes a document**: stage, copy to
> `/scratch/output`, `upload`, `GOOGLEDRIVE_CREATE_FILE` as a Google Doc, export the PDF,
> `gverify --collect <local path>`. The s3url the blocker rows said was missing is not needed — the export
> returns `artifacts[0].workspace_path` and `--collect` takes it.
>
> **And the two Google results are not in the tree.** They describe engine `e3cd1f96ed3be97a`, which is not
> what the tree contains after the revert, so committing them would leave a Google result outliving its
> engine — the exact corruption the gate's BLIND warning exists to catch. They are recorded, with the whole
> movement table, in
> `FINDINGS/18-DISPLACEMENT-CELLBOX-SCOPED-WHOLE-CORPUS-AND-GOOGLE-02DEC.md`.
>
> One more thing this run measured, because the brief asks it: **the agents.** One ran. `delegate_task` still
> returns synchronously on a scheduled run — it ran inside this turn for 180 s and said so in its own note.
> But it earned its keep: a read-only source audit of the patch found eight ways the predicate admits a
> table it will get wrong, the sharpest being that horizontal merges are never tested (only `vspan`) and
> that `rowParts == 1` does not mean one line. That audit is committed as
> `FINDINGS/18-DISPLACEMENT-CELLBOX-SCOPED-PREDICATE-SOURCE-AUDIT-02DEC.md`.
>
> Accounts share 55% of their significant words - **the same blocker, named twice** (the cut is 50%).

Accounts share 23% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **8.1 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 23:33 → running · 7 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 25 |
| Longest silence | **2.5 min** — from 23:37:59, after `corpus-slice: 160 of 214 converted` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **6 min** | `####################` |
| record - attempt, handoff, class rows | **0 min** | `##` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below. DO NOT land the unscoped cell-box patch - it is Google-refuted (390_wide_data_appendix 44/47 -> 43/47). Land the SCOPED one instead: git apply tools/p2w-bench/patches/18-displacement-CELLBOX-SCOPED-NARROW-TABLES-02DEC-relay.patch, build, corpus-convert --ensure -j 8 (1.5 min), score-slice x 6 (~28 min), rank.py, regress.py --check. Its Google proof is already done on both sides: 74_balance_sheet 41/42 -> 42/42 PASS, 390 unchanged check-for-check (FINDINGS/18-DISPLACEMENT-CELLBOX-SCOPED-TO-NARROW-TABLES-GOOGLE-CLEAN-ON-BOTH-SIDES-02DEC-relay.md). Expected blocker: the six narrow-table documents regress +0.03..+1.71 share@5 in LibreOffice, inside the 6.8 noise floor but outside the commit gate's zero tolerance - that is the decision the slot has to make, not a new idea. Second lead if refused: 60_text_column_right_edge solo five, one Google round trip on 302 first (FINDINGS/60_tB-02-SOLO-5-FIRE-UNDER-GOOGLE-HAS-NO-DEJAVU-02DEC-agentB.md).

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
