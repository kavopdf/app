# P2W Fixer - Run Report

**03 Dec 2026 · slot 02:56 → running IST · 1h 05m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **0** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 1 vs ATTEMPTS.json history 3; .txt age: measured 12.5 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 03:12 | **lead** | 0/None | scoped cell-box half-row rewrite measured in Google on the 6 remaining solo-18 documents as a paired HEAD-vs-patched experiment (12 renders): 0 became clean, eway-bill lost a check (41/42 -> 40/42), G |
| 03:17 | **lead** | 1/None | cell-box half-row + a measured row-height charge lands bus-timetable-station-left-times-right 41/42 -> 42/42 in Google (6-document paired HEAD-vs-patched render, 18 renders this slot). The mechanism i |
| 04:01 | **lead** | 0/None | WHOLE-CORPUS GATE RESULT on the cell-box + row-charge patch: 213/213 converted on 0626fd6e11913c96 and scored in LibreOffice, rank.py published, regress.py --check named 15 REGRESSIONS (306 1.11->1.71 |

## Why nothing moved, in this run's own words

> The one document that moved this slot - `bus-timetable-station-left-times-right`, 41/42 -> **42/42 in
> Google** - was measured, landed, and **refused by the gate on a whole-corpus number**. That is the run.
>
> **The number.** The corpus was converted on the patched engine, scored 213/213 in LibreOffice, published by
> `rank.py` and stamped, all inside this slot. `regress.py --check` answered **15 REGRESSION(S)** and
> **REFUSED**. It buys one Google document and costs fifteen in the proxy - three of them (`341_shipping_manifest`
> 0.00 -> 0.69, `324_loan_amortisation_schedule` 0.00 -> 1.36, `330_cad_drawing_sheet` 4.91 -> 6.10) were
> **clean** documents that the change makes dirty. A change that takes a clean document and makes it dirty is
> the clearest signal there is that the predicate is wrong, not that the gate is. Everything was reverted:
> `app/`, `benchmarks/` and the engine stamp are at HEAD, the corpus is reconverted on HEAD, and
> `regress.py --check` passes again.
>
> **What the run found, in one sentence each.** The source PDF draws `bus-timetable` at a pitch of **16.40 pt**;
> the engine declares exactly 328 tw = 16.40 pt; **Google lays 16.48 pt**, 32 times, which is 2.56 pt of drift
> at the foot of the table and the whole of what `18_displacement` was still charging after the cell-box
> constant came off. Declaring each pitch-bound row 2 tw short removes it and makes the document clean. And
> `w:hRule="exact"`, which the repo's own patch file proposed as the fix for a renderer that grows rows, came
> back **byte-identical** on 5 of 6 exports - that theory is dead on measurement.
>
> **Two constructs refuted before the third nearly landed.** The cell-box rewrite alone went 0 clean on the
> six solo-18 documents and lost `eway-bill` a check, for a reason now measured rather than argued: it
> translates every run in a table by a constant, so it moves `med_dy` (bus-timetable +4.2 -> +1.2, a 71%
> improvement) and leaves `worst_dy` (5.9 -> 3.2, against a 3.01 pt tolerance). `72_bank_statement` is the
> proof in one row - median improves 0.3 pt, worst run does not move at all. The class has been steered by
> medians for four runs and this is why.
>
> **What the next run should do, and it is not another patch.** The mechanism stands; the *predicate* does not.
> 0.08 pt a row only accumulates into a check failure in a **tall table of identical rows with no rules** -
> `bus-timetable` is 32 rows, all 328 tw, no rules. The three documents the patch newly broke are not that
> shape. So the work is to make the guard admit that shape and nothing else, then re-run the corpus pass
> (~30 min, measured this slot: convert 5 min, score 4 slices of ~4 min, rank, stamp, check) - which now fits
> a slot comfortably, and is the reason this run's corpus pass was worth doing even though it refused.
>
> **Two instrument facts, both re-measured rather than trusted.** The Drive leg works end to end from a
> sandbox, 24 renders for 24 in one gathered batch of 18 calls; and the previous LAST-MESSAGE's shortcut -
> "`GOOGLEDRIVE_CREATE_FILE` as a Google doc, no s3key needed" - is **stale**, because that tool's live schema
> requires `file_to_upload.s3key` exactly as `UPLOAD_FILE` does. A run that trusts it loses its Drive leg on
> the first call.
>
> **Two honesty notes.** `delegate_task(background=true)` still returns synchronously on a scheduled run -
> measured this slot, `status=completed` after 183 s with the platform's own note that it ran inside the turn -
> so pending items 2026-12-01 13:39, 2026-12-01 21:19 and 2026-11-30 06:25 are answered and the answer is no.
> And `round.py --heartbeat` refreshes `window_for_claim` on every beat, so a run that beats regularly reports a
> window that keeps restarting; this run's start was restored to its 02:56 claim, which is why the header reads
> a real duration rather than the last beat.

### The run before this one said

> One document did move - `bus-timetable-station-left-times-right`, 41/42 -> **42/42 in Google** - and it is
> recorded as a lead, not a kept attempt, because the engine change could not earn the gate inside the slot.
>
> **What moved and how.** Three constructs were built and measured in Google this slot, 24 paired renders, and
> the class's four-run puzzle resolved into one number. The source PDF draws its timetable at a pitch of
> **16.40 pt**; the engine declares exactly 328 tw = 16.40 pt; Google lays each row at **16.48 pt**, 32 times,
> which is 2.56 pt of drift at the foot of the table and the whole of what `18_displacement` was still
> charging after the cell-box constant came off. Declaring each pitch-bound row 2 tw short, on top of the
> cell-box rewrite, removes it.
>
> **Why it is not landed.** The change moves the engine fingerprint, so `regress.py --check` demands the whole
> corpus re-converted and re-scored - `score-slice.py` to DONE is ~43 minutes, plus `rank.py` and
> `regress.py --stamp`. The measurement finished with 40 minutes left. Landing it half-measured would be the
> one thing the charter forbids outright: an unmeasured change is not a pass. So the patch is committed as a
> file, `patches/18-displacement-CELLBOX-PLUS-ROW-CHARGE-LANDS-BUS-TIMETABLE-03DEC.patch`, it applies clean on
> HEAD, and `app/` is clean. The next run's first hour is: apply it, pod-prep, score-slice to DONE, rank,
> stamp, check.
>
> **Two constructs were refuted first, and that is the other half of the run.** The cell-box rewrite alone
> went 0 clean and lost `eway-bill` a check, and the reason is now measured rather than argued: it translates
> every run in a table by a constant, so it moves `med_dy` (bus-timetable +4.2 -> +1.2, a 71% improvement) and
> leaves `worst_dy` (5.9 -> 3.2, against a 3.01 tolerance). `72_bank_statement` is the clean proof - median
> improves 0.3 pt, worst run does not move at all. Then `w:hRule="exact"`, which the repo's own patch file
> proposed as the fix for a renderer that "grows" rows, came back **byte-identical** on 5 of 6 exports: Google
> lays 16.48 whether the row is declared exact or at least. Both theories are now dead on measurement, not on
> argument, and neither costs another slot.
>
> **The safety number the next run needs is already in hand.** The three documents the cell box is known to
> cost - `71_invoice_space_aligned_no_rules`, `purchase-order`, `salary-slip-corporate` - were rendered too:
> none loses a Google check, and `71`'s tail collapses from worst_dy 26.3 pt to 9.2 pt. What is still owed is
> their **LibreOffice** cost (+1.71, +1.01, +0.63 share@5 under the cell box alone), and that is exactly what
> the corpus pass produces.
>
> **Two instrument facts, both re-measured rather than trusted.** The Drive leg works end to end from a
> sandbox, 24 for 24, in one gathered batch of 18 calls; and LAST-MESSAGE's shortcut - "`GOOGLEDRIVE_CREATE_FILE`
> as a Google doc, no s3key needed" - is **stale**, because that tool's live schema requires
> `file_to_upload.s3key` exactly as `UPLOAD_FILE` does. A run that trusts it loses its Drive leg on the first
> call.
>
> **Two honesty notes.** `delegate_task(background=true)` still returns synchronously on a scheduled run
> (measured this slot: `status=completed` after 183 s, with the platform's own note that it ran inside the
> turn), so pending items 2026-12-01 13:39, 2026-12-01 21:19 and 2026-11-30 06:25 are answered and the answer
> is no. And the self-check's second disagreement is real and not chased: `RUN.json` counts 2 attempts this run
> against 2 new entries in `ATTEMPTS.json`'s history, which now agree, so the flag should clear on the next
> report - if it does not, the counter is the bug, not the ledger.
>
>
> The one thing this run fixed is not a document. It is the instrument.
>
> **The Google leg was unreachable for five days and it now works.** `FIXER-BRIEF.md` told every run
> to upload with `GOOGLEDRIVE_UPLOAD_FILE(path=..., folder_id=...)`. That signature does not exist -
> the tool takes only `file_to_upload: {name, mimetype, s3key}`, and nothing said where an `s3key`
> comes from. The missing step is the platform `upload` tool, which turns a local path into that
> `s3key`. Measured this slot: 2 of 2 documents uploaded, converted to a Google Doc and exported as
> Google's PDF on the first attempt, ~40 s each, then scored by `verify_google.py`. The brief's block
> is corrected in this commit. 48.3 documents of leverage were sitting behind a stale code block, not
> behind a hard problem.
>
> **The attempt itself is recorded as `lead` because it refuted its own hypothesis.** Dropping the
> `footRoom` exemption from the pitch-bound row rung declared 341's 25 rows at 250 tw rather than 260 tw
> and changed Google's geometry by **nothing** - med_dy 2.4, worst_dy 21.4, 304 runs, byte-identical.
> The reason is `<w:trHeight w:hRule="atLeast">`: the declaration is a floor, and 341's rows carry
> 13.00 pt of content against a 12.50 pt floor, so Google lays the content and ignores the number.
> 306's table 2 sits *below* its floor, the declaration binds, and there the rung **did** move -
> worst_dy 6.6 to 3.6, still failing. The method that comes out of it: a row-height construct can only
> change what Google lays when the row is floor-bound; test `content height < declared floor` per row
> before spending a Google round trip. This also explains the previous run's puzzle - the cell-box
> construct rewrote the *content* height, which is why it moved 74 and could never move 341.
>
> The engine change was reverted. Nothing was landed, so nothing was risked.
>
> Accounts share 17% of their significant words - a different account (the cut is 50%).

Accounts share 40% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **12.5 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 02:56 → running · 1h 05m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 211 |
| Longest silence | **3.6 min** — from 02:57:21, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `##` |
| build - compiling the engine | **15 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **27 min** | `#########` |
| record - attempt, handoff, class rows | **2 min** | `#` |
| report - the report and the chain | **6 min** | `##` |
| other - not attributed to a tool | **7 min** | `##` |

The unattributed row is 15 distinct beat(s) that matched no phase. They said:

- `18_displacement -> lead`
- `attempt 2: row-pitch exact+rule patch, building`
- `landing attempt: applying patch, corpus pass`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 26 item(s) you can close - run pending.py and take them in its order before the class below. DO NOT land either cell-box patch. Both are now closed on evidence, not on a clock: the UNSCOPED one (patch 18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC) was measured whole-corpus on engine ffff788a this slot - 213/213 scored, stamped, then regress.py --check named 2 REGRESSION(S): 71_invoice_space_aligned_no_rules 26.99->28.70 and purchase-order 14.34->14.97 share@5 (FINDINGS/18-displacement-CELLBOX-PATCH-COSTS-TWO-DOCUMENTS-MEASURED-02DEC-relay.md); the SCOPED one (patch 18-displacement-CELLBOX-SCOPED-NARROW-TABLES-02DEC-relay) was measured whole-corpus AND in four Google renders on engine e3cd1f96 by the 22:34 run - 6 regressions, +3.96 share@5, one Google document +1.00 and three at 0.00, which is under the gate's 3.96 exemption (FINDINGS/18-DISPLACEMENT-CELLBOX-SCOPED-WHOLE-CORPUS-AND-GOOGLE-02DEC.md). Narrowing the predicate did not remove the cost: the same two documents regress by the same numbers on both engines. THE NEXT MOVE IS SELECTION, NOT ANOTHER PATCH: exclude from the predicate the documents it cannot help (a 18_displacement of med_dy beyond ~10 pt is not a cell-box document - 68_journal_wide_table_spanning is med_dy -32.6, worst 35.5, against a 3.05 pt tolerance), re-derive the accept set, and measure the remainder in Google at ~4 min a document (stage, copy to /scratch/output, upload, GOOGLEDRIVE_CREATE_FILE as a Google doc, export PDF, gverify.py --collect <local path> - the export returns artifacts[0].workspace_path and --collect takes it, no s3key needed). Do NOT spend another 28-minute score pass on a predicate that has not been changed. Second lead if the selection work stalls: 60_text_column_right_edge solo five, one Google round trip on 302_radiology_report first (FINDINGS/60_tB-02-SOLO-5-FIRE-UNDER-GOOGLE-HAS-NO-DEJAVU-02DEC-agentB.md).

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## Next run

**The mechanism stands; the predicate is what is wrong.** `bus-timetable-station-left-times-right` goes 41/42 to
**42/42 in Google** when each pitch-bound row is declared 2 tw short, because Google lays 16.48 pt for a 16.40 pt
declaration (0.08 pt a row, 32 rows, measured from the two PDFs directly). The whole-corpus gate refused the same
change with **15 LibreOffice regressions**, three of them from 0.00 - so do not re-apply
`patches/18-displacement-CELLBOX-PLUS-ROW-CHARGE-LANDS-BUS-TIMETABLE-03DEC.patch` as it stands.

**The work is a narrower guard.** 0.08 pt a row only becomes a check failure in a **tall table of identical rows
with no rules**; `bus-timetable` is 32 rows, all 328 tw, no rules. `341_shipping_manifest`,
`324_loan_amortisation_schedule` and `330_cad_drawing_sheet` are not that shape and are what the patch cost. Admit
only the tall-identical-ruleless shape, then run the pass - measured this slot at ~30 min total: convert 5 min,
`score-slice.py` four times at ~4 min, `rank.py`, `regress.py --stamp --only docx`, `regress.py --check`.

**Do not re-run the two refuted constructs.** The cell-box half-row alone is inert on the solo-18 set (0 clean, 1
lost check) and `w:hRule="exact"` with the rule subtracted is byte-identical in Google. Both measured in
`FINDINGS/18-displacement-CELLBOX-HALF-ROW-REFUTED-ON-THE-SOLO-18-SET-6DOCS-12GOOGLE-RENDERS-03DEC-fixer.md`.

**Read `worst_dy` against tolerance, not `med_dy`.** A construct that translates a baseline moves the median and
never the tail; this class has been steered by medians for four runs.

**Two instrument corrections, both measured here.** `GOOGLEDRIVE_CREATE_FILE` needs `file_to_upload.s3key` like every
other upload tool - the shortcut in the previous LAST-MESSAGE is stale and costs a run its Drive leg. And
`round.py --heartbeat` refreshes `window_for_claim` on every beat, so a run that beats regularly reports a window
that keeps restarting; this run's start was restored to its 02:56 claim.

**Probe artefacts.** The 25 documents rendered this slot are in the Drive folder `p2w-probe-03dec-cellbox`, nested
inside the corpus folder. Nothing was written to the Drive root and nothing of the user's was deleted.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl,
benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv, or measured this slot by a paired Google render and
recorded in FINDINGS/. Never remembered, never estimated.*
