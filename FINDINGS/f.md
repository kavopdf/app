# 18_displacement: the below-baseline patch measured on all 243 documents - 40 improved, 6 worse, 27 to share5 < 1 - and Google still refuses it

**07 Dec 2026 · relay fixer slot 01:29 IST · engine with the patch `dbeb88f53cc9e7b5` · 243 documents
converted and scored · NOT LANDED, REVERTED**

## Why this run spent its slot here

`pending.py` item 3 (`18-WHOLE-ROW-CHARGE-PATCH-VERIFIED-AND-THE-SCORE-STORE-MIXES-ENGINES-06DEC-relay.md`)
held a patch that a previous run had verified on one document and could not land, because the corpus pass
that would certify it had never been done on a single engine. That is a patch in hand, so it went first.

## What was run, in full

    git apply tools/p2w-bench/patches/whole-row-charge-paid-below-baseline-05dec.patch
    bash tools/p2w-bench/pod-prep.sh                    # engine compiled, 12 sources + ConvertAll
    corpus-slice.py --budget 250                        # 244 converted, stamp engine dbeb88f53cc9e7b5
    score-slice.py --budget 250  x6                     # 0 -> 53 -> 105 -> 153 -> 213 -> 237 -> 243 of 243
    rank.py                                             # published; STATE.json verdict 'REGRESSION: 1'

This is the first time this patch has been measured on the whole corpus on ONE engine. The 06 Dec run
found the score store mixing two engines; this run's store is single-engine (`dbeb88f53cc9e7b5`, 243
scored, `rank.py` accepted the stamp).

## The measurement: `share5`, patched engine against `benchmarks/RANKING.csv` at HEAD

Same tree, same corpus, the only difference is the diff. `share5` is the fraction of text pixels more than
5 pt from where the source put them, so a fall is improvement.

| | documents |
|:--|--:|
| compared | 243 |
| **improved** (share5 down by > 0.05 pt) | **40** |
| **worse** (share5 up by > 0.05 pt) | **6** |
| unchanged | 197 |
| improved by 5 pt or more | 11 |
| **improved to share5 < 1 (visually near-perfect in the proxy)** | **27** |

Largest improvements:

| document | share5 before | after |
|:--|--:|--:|
| price-list-2col-dense-right-aligned | 27.89 | **2.69** |
| 75_merged_header_cell_three_columns | 26.77 | 13.72 |
| bus-timetable-station-left-times-right | 11.40 | **0.27** |
| price-list-right-aligned-amounts | 12.37 | 1.79 |
| payslip-label-left-amount-right | 10.47 | **0.40** |
| 03_stamp_vertical_90deg | 23.28 | 14.10 |
| 73_marksheet_subject_marks_grade | 7.95 | **0.00** |
| 79_inr_indian_digit_grouping_table | 7.77 | 0.78 |

Every regression, in full - this is the list `regress.py --check` refuses on:

| document | share5 before | after |
|:--|--:|--:|
| marksheet-subject-left-marks-right | 10.71 | **17.93** |
| 68_journal_wide_table_spanning | 5.29 | 9.60 |
| salary-slip-corporate | 2.45 | 4.04 |
| 326_itr_computation | 2.38 | 3.81 |
| purchase-order | 14.34 | 15.14 |
| 600_reviewed_invoice_with_annotations | 51.25 | 51.95 |

None of the six crossed up from below share5 = 1, so the damage is spread, not concentrated in one
document - which is the signature of a rule that is wrong for a population, not of one document needing a
special case.

## Why it is not landed anyway: the proxy is not the arbiter

This is the largest proxy win in the ledger - 40 documents better, 27 of them to share5 < 1 - and it is
still a net zero in Google, which the 05 Dec run measured on the 15 documents its instrumented engine
named as carrying fired cells (`FINDINGS/18-WHOLE-ROW-CHARGE-REFUTED-IN-GOOGLE-05DEC-fixer.md`):

* `74_balance_sheet_indented_subitems` 41/42 FAIL 18 -> **42/42 PASS**
* `362_price_list_dense` **42/42 PASS -> 41/42 FAIL 18**
* the other thirteen unchanged, `price-list-2col-dense-right-aligned` and `bus-timetable-...` still
  FAIL 18 with `n_out` 218 and 155 - the two documents this run's proxy improves most.

So the proxy's best rows are exactly the documents Google does not move. `share5` measures distance from
the source's ink; `18_displacement` measures whether text landed where the page put it, and the two
disagree on this construct. **A patch that improves 27 documents' pixel alignment and changes no check
verdict has not moved a document towards clean** - and it breaks one that was clean, which rule 3
forbids.

The arm B refutation in the 05 Dec finding says the same thing from the other side: writing no trailing
paragraph at all and merely skipping the 27 Nov rule where the page placed the cell also breaks
`362_price_list_dense`. The regression is not the tail paragraph; it is not overwriting a placed cell's
baseline with the foot of its row. **The 27 Nov whole-row charge is load-bearing.**

## What this settles, and what would overturn it

* Settled: the patch's population effect is 40 up / 6 down on the proxy, and net zero with one Google
  regression on the check. Do not re-apply this diff expecting a win.
* Settled: `share5` and `18_displacement` are not the same question for this construct, so a future
  attempt must be judged on the check, not on `RANKING.csv` alone.
* Would overturn it: a Google re-measure of the six regressed documents showing their `18_displacement`
  verdicts unchanged (the check is binary; the proxy's 10.71 -> 17.93 may be below its floor). Even then
  the 05 Dec Google row for `362_price_list_dense` stands against landing it.

## The next attempt this hands over

Unchanged from the 05 Dec finding, and now with a corpus-wide before/after to test against: something
that separates `74_balance_sheet_indented_subitems` (foot placement wrong, `n_out` 15) from
`362_price_list_dense` (foot placement right, `n_out` 0) - the per-cell `err = (before + 0.8*box)/20 -
(cellBaseY - rowTopPagePt)` gated on `|err|` over the check's 1.5 pt floor. Four probes with
`probe-docx.sh` decide it in about four minutes, and the six documents in the table above are now known
falsifiers to add to those probes.
