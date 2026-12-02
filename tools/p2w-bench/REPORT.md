# Fixer report - 2026-12-02 08:50

```
# P2W Fixer - Run Report

**02 Dec 2026 · slot 08:50 → running IST · 1h 17m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **0** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 14.8 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (64 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> Arm C was measured on today's tree and it does not land as written: 58 documents better, 9 worse
> against the table the repo publishes today. The engine change was applied, built, converted and
> scored, then reverted. What is committed is the measurement and the settled txt leg.
>
> The class was `18_displacement`, the largest measured debt in the repo (84 documents worse than the
> 15 Nov baseline), and the 07:20 run had already split the two blamed commits into three arms and
> found arm C - cell-fill disabled, row rung left at 10 - clean on the full corpus. That run ran out
> of slot with arm C unlanded and left one blocker: the txt stamp. This run took the lead.
>
> Three measurements, in order.
>
> 1. Arm C's table does not describe this tree. The 07:20 table was taken on engine 0b930c84d8717c6f;
> HEAD is 2d7332b40254490c and HEAD + the patch is d4b5adcfa329eeff. The fingerprint hashes source
> bytes, so the patch alone moves it. Corpus converted (51 s, 214/214) and re-scored on
> d4b5adcfa329eeff: 202 of the 212 documents rank.py expects, in seven 250 s slices, about 28 minutes.
> 324_loan_amortisation_schedule gives no LibreOffice render at all (41 s, 2/2 failures) and is
> skipped on every later call.
>
> 2. The premise the last run recorded is refuted. The 07:20 finding said "no .txt byte can come from
> DocxWriter.java" and proposed a scope.py rule to skip the txt stamp. That is false:
> DocxWriter.orderStamps mutates page.blocks, TxtWriter walks page.blocks, and ReadingOrder.java:61
> calls it before either writer runs. Neutering orderStamps changed 11 of 214 .txt files. scope.py
> already keys it as `both`; the gate refused only because the hunk sits in cellParasTw, a method
> scope.py cannot attribute. So the unblock is a measurement, not a rule: restamp_txt.py --run scored
> all 214 in 147 s and returned 0 newly clean, 0 newly failing, 214 unchanged; --apply left both txt
> CSVs byte-identical, so the ratchet floor is untouched, and the leg is stamped at 78186dcd39d9be72.
>
> 3. Why arm C is not landed. Against benchmarks/RANKING.csv - today's published table, engine
> 2d7332b40254490c - on the same 202 documents, arm C improves 58 and worsens 9:
> 68_journal_wide_table_spanning 5.29 -> 12.09, marksheet-subject-left-marks-right 2.15 -> 8.69,
> purchase-order 14.34 -> 16.63, itr-computation-with-slab-table 38.49 -> 40.71, 76_devanagari_table
> 6.25 -> 8.04, salary-slip-corporate 2.45 -> 4.04, 600_reviewed_invoice_with_annotations 51.25 ->
> 52.77, 370_offer_letter 7.63 -> 8.58, gst-invoice-3line-items 1.12 -> 1.42. The 07:20 rank.py
> verdict was "OK: no regressions against baseline" because the ratchet's floor is the 15 Nov
> baseline, which all nine are still above. Against the tree as it stands today nine documents get
> worse, and "no document gets worse" means today, not six weeks ago.
>
> The gate agreed: docx table covers 202 of the 212 rank.py expects (REFUSED: measured 202
> document(s), the corpus expects 212), and nine measured documents get worse than they are today.
> Committing would have been the exact mistake the gate exists to stop. Committed instead:
> benchmarks/RANKING-ARMC-02DEC-D4B5ADCF.csv (202 rows on d4b5adcfa329eeff) and
> FINDINGS/02DEC-ARM-C-MEASURED-ON-TODAYS-TREE-58-BETTER-9-WORSE-txt-leg-SETTLED-1005-fixer.md.
>
> Next run: apply the patch, build, convert, score the remaining 10 (about 90 s), rank, then decide
> the nine - gverify them arm C against HEAD, except them, or refute arm C - and only then stamp docx.
> The txt leg is done and does not need touching.

### The run before this one said

> Nothing was kept because the change that should have been kept ran out of slot at the last gate leg,
> not because the measurement failed. Three arms of the same two-hunk revert were measured in full.
>
> The class was 18_displacement: the largest debt in the repo. The 05:59 run reverted both hunks the
> 29 Nov study blamed, was refused on 8 documents, and left "measure those 8 in Google" as the next
> step. This run did that first. Eight documents went to a probe folder, Drive converted them, they were
> exported and scored on engine c3d683fab13bc32b: **0 of 8 strictly improve, 1 strictly worsens**
> (text-held-twice-shadow-text 3 -> 4 failing checks). regress.py:367-381 needs g_after < g_before, so
> the escape the 05:59 run left for itself does not exist. The joint revert is dead as a landing and
> should not be re-run. Six of its eight LibreOffice "regressions" are invisible to Google.
>
> So the two hunks were split and each measured:
>
> - **Arm B, row rung 10 -> 0, cell-fill kept.** 61 documents moved; 27 measured: 10 better, 3 worse,
> 14 same. REFUSED.
> - **Arm C, row rung left at 10, cell-fill disabled.** 71 documents moved; 27 measured: 24 better,
> 0 worse, 3 same. Then a full corpus pass, 213/213 scored on engine 0b930c84d8717c6f, and rank.py
> returned `OK: no regressions against baseline`. Debt against the 15 Nov baseline **84 -> 31**,
> mean share5 **7.2034 -> 6.6982**, 72 documents at share5 0.00. Arm C also clears the ten stamp
> documents and the `_txtpos` set outright.
>
> Arm C is the fix. It is not committed because `regress.py --check` refused on the txt leg: editing
> DocxWriter.java moves the txt engine fingerprint as well (e0388ef4306576d8 -> c13b94255f98a3), so the
> gate calls the txt table unmeasured even though no .txt byte can come from that file. The docx leg is
> stamped and passes. The second refusal was a stale Google row - the 8 joint-revert results describe
> engine c3d683, not the tree - and those were restored to HEAD, with the measurements kept under
> FINDINGS/02dec-jointrevert-google/.
>
> That is 21 minutes of scoring ending at minute 75, and the txt leg needs its own measurement. Rushing
> a commit through an unstamped leg is the exact thing the gate exists to stop, so the run stopped.
>
> Next run, in order: apply FINDINGS/02DEC-ARM-C-CELLFILL-DISABLED.patch, build, convert, score five
> slices (55/57/80/18/3 documents, ~21 min), rank, then settle the txt leg - re-measure it, or teach
> scope.py that a DocxWriter-only edit cannot move the txt table - and only then stamp and check.
>
> Zero agents were deployed. delegate_task blocks a scheduled run's turn anyway, measured at 27, 38.7,
> 30.6 and 49 minutes in BLOCKERS.md, and this slot had a 21-minute corpus score that had to finish.
> The two angles were worked serially instead: three arms and one Google measurement, all recorded.
>
>
>
>
> The class was 18_displacement, chosen because it is the largest debt in the repository and because a
> 29 Nov study had already root-caused all 84 documents that are worse than the 15 Nov baseline to two
> commits, with a falsification test that restored 84/84 in document.xml and changed the page count of
> none of the 214. That study never ran a scored corpus pass on the joint revert and explicitly deferred
> the decision to a run that could.
>
> This run ran that pass. It is not a mystery and it is not a blocked gate. The revert does exactly what
> the study said: debt vs the 15 Nov baseline 84 -> 0, and the corpus mean goes 7.2034 -> 3.6705, past
> the 6.1506 baseline rather than back to it. The construct was read out of the .docx bytes before any
> score was spent and matched the study's deltas exactly (+260 tw of trHeight, -13077 tw of cell w:before).
>
> It is not landed because it costs 8 documents against HEAD, by +0.32 to +6.80 share5. regress.py:325
> refuses any document that moves up against the last commit, even when the same change erases 84
> documents of baseline debt. That is the correct refusal: the trade is 84 documents of debt for 8
> documents moved from better-than-baseline to at-baseline, and nobody authorised that trade.
>
> The one escape is regress.py:367-381, which ALLOWS a LibreOffice regression when Google strictly
> improves on the same document. That needs 8 Google measurements (upload, convert, export, collect),
> and the slot reached the wind-down before them. So the number that decides this change is not measured,
> and an unmeasured change is not a pass.
>
> What the next run must do, in this order: apply FINDINGS/02DEC-JOINT-REVERT-PAYS-84-DEBT-TO-ZERO.patch,
> build, convert, score six slices, rank, then gverify those 8 documents in Google. If each strictly
> improves, the change lands and clears the entire debt in one commit. If fewer than 8 do, repair those
> 8 individually rather than abandon the revert - all 8 are table documents and the two hunks being
> reverted are the only two changes in play.
>
> Measured, for the next run's budget: build 41 s, full convert 1.2-1.5 min at -j 8, full score six
> 240 s slices (~26 min). The 11 multi-page documents are the tail: five slices reach 203/213 and the
> sixth spends its whole budget on those 11.
>
>
> The class was `18_displacement` — worth 48.3 clean documents, the largest single check in the
> leverage table, and the only class in the repository with two patches carrying a Google proof that
> the current store still reproduces as their before-state. Both patches applied cleanly, the engine
> built, the corpus converted, and I read the construct back out of the `.docx` bytes before spending
> a score: 412, 416 and 74 carry the exact `w:pgMar w:top` values the 02 Dec run measured, so the
> change reached the output.
>
> It then died at the score, and not for the usual reason. The scorer and the converter disagreed
> about which engine they were building. `corpus-convert.py` runs the compiled engine in the working
> tree. `p2w.py`, which `score-slice.py` drives, takes its engine from a clone of committed HEAD —
> and it re-converts the corpus from that clone, so it throws an uncommitted patch away as well as
> scoring the wrong engine. Four slices, each one building the clone, each one measuring nothing.
>
> That is the mechanical reason two hundred and eighteen attempts have produced no kept change: the
> step that would earn the commit could never see the change it was meant to measure. I fixed it in
> `score-slice.py` and proved the fix by watching the same command build from the working tree
> instead of the clone.
>
> What I would do differently: read `p2w.py`'s engine source before applying a patch, not after four
> slices. What the next run must do: build the engine, convert, record the manifest, then score — in
> that order — and the two displacement patches are already sitting in `tools/p2w-bench/patches/`
> with their proof attached.
>
> Accounts share 15% of their significant words - a different account (the cut is 50%).
>
> Accounts share 22% of their significant words - a different account (the cut is 50%).

Accounts share 22% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **14.8 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 08:50 → running · 1h 17m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 145 |
| Longest silence | **25.6 min** — from 08:55:34, after `corpus-slice: 140 of 214 converted` |
| Silences over 2 min | 4 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **7 min** | `##` |
| fix - diagnose and change the engine | **3 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **56 min** | `################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **7 min** | `##` |

The unattributed row is 9 distinct beat(s) that matched no phase. They said:

- `arm C patch: checking whether the existing table matches this tree`
- `score-slice: slice 1 starting, 213 to go`
- `score-slice: slice 1 starting, 165 to go`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 32 item(s) you can close - run pending.py and take them in its order before the class below. 302_radiology_report is a 60_text_column_right_edge document, not 53: its stored row was stale. Next run: check 53 after any face rename on 313/316/321/370, and 53 reads the .docx so it needs no Google trip. 59-C (check-side, worth 15.1 clean) is still the largest unlanded move.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
