# P2W Fixer - Run Report

**02 Dec 2026 · slot 10:08 → 10:11 IST · 2 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **0** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 14.8 h ago vs nothing re-measures it on a schedule |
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
| Working on | `-` - taken from the pending list (62 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 10:08 | **lead** | 0/None | arm C re-measured on today's tree d4b5adcfa329eeff: 202/212 scored, 58 better 9 worse vs the published table, 69 at share5 0.00; txt leg 214/214 re-scored 0 changed and stamped; engine reverted, not l |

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

*One deployed, on the txt leg. It disproved the 07:20 premise: `DocxWriter.orderStamps` moves `page.blocks` and `TxtWriter` walks them, so neutering it changed 11 of 214 `.txt` files - a `DocxWriter`-only edit can move the `.txt`, and a `scope.py` rule would have been a false claim. Its recommendation (re-measure, 2.5 min, not a rule) is what this run did.*

## Timing

| | |
|:--|:--|
| Slot window | 10:08 → 10:11 · 2 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 5 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 31 item(s) you can close - run pending.py and take them in its order before the class below. 302_radiology_report is a 60_text_column_right_edge document, not 53: its stored row was stale. Next run: check 53 after any face rename on 313/316/321/370, and 53 reads the .docx so it needs no Google trip. 59-C (check-side, worth 15.1 clean) is still the largest unlanded move.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
