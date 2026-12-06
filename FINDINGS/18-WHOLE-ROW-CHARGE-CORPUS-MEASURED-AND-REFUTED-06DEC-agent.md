# 18_displacement: the whole-row-charge patch measured on all 243 documents - it fixes 8 and regresses 6

**06 Dec 2026 · fixer slot 06:56 IST · engine a2d2f9e350011f02 · NOT LANDED, REVERTED**

The relay's finding (`18-WHOLE-ROW-CHARGE-PATCH-VERIFIED-AND-THE-SCORE-STORE-MIXES-ENGINES-06DEC-relay.md`)
proved the patch on 12 documents and could not afford the corpus pass. This run paid for the corpus pass.

## What was done

    git apply tools/p2w-bench/patches/whole-row-charge-paid-below-baseline-05dec.patch
    javac ... (32 s, clean)
    corpus-slice.py  x3   -> 244 documents converted, stamp engine a2d2f9e350011f02
    score-slice.py   x7   -> 243/243 scored
    rank.py               -> RANKING.csv published, STATE.json verdict "REGRESSION: 1 document worse than baseline"
    regress.py --check    -> REFUSED

## What it fixed - confirmed on the corpus

| document | share5 before | after | delta |
|:--|--:|--:|--:|
| `price-list-2col-dense-right-aligned` | 27.89 | **2.69** | -25.20 |
| `bus-timetable-station-left-times-right` | 11.40 | **0.27** | -11.13 |
| `74_balance_sheet_indented_subitems` | 4.80 | **0.03** | -4.77 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 11.23 | -15.65 |
| `363_warranty_card` | 13.29 | 10.58 | -2.71 |
| `302_radiology_report` | 1.36 | 0.00 | -1.36 |
| `362_price_list_dense` | 0.82 | 0.03 | -0.79 |
| `403_crossword_puzzle` | 0.38 | 0.00 | -0.38 |

## What it broke - six documents, and the patch is responsible

`regress.py --check` lists them against the last commit:

| document | before | after | delta |
|:--|--:|--:|--:|
| `marksheet-subject-left-marks-right` | 10.71 | 17.93 | +7.22 |
| `68_journal_wide_table_spanning` | 5.29 | 9.60 | +4.31 |
| `salary-slip-corporate` | 2.45 | 4.04 | +1.59 |
| `326_itr_computation` | 2.38 | 3.81 | +1.43 |
| `purchase-order` | 14.34 | 15.14 | +0.80 |
| `600_reviewed_invoice_with_annotations` | 51.25 | 51.95 | +0.70 |

**Responsibility was proved, not assumed.** The stored table was measured on an older engine
(`8c2eef47`), so the rises could have been engine drift since. They are not: both large ones were
re-converted and re-scored on this pod with the HEAD engine (patch reverted, engine rebuilt):

    marksheet-subject-left-marks-right   HEAD engine 10.71   patched 17.93
    68_journal_wide_table_spanning       HEAD engine  5.29   patched  9.60

The HEAD numbers reproduce the stored row to the decimal, so the rise belongs to the diff.

Corpus mean share5 across the 244 rows: 6.687 (baseline) -> 6.999 (patched engine). Per document against
`RANKING-BASELINE.csv` on that engine: 59 better, 55 worse, 130 unchanged.

## Why it cannot be landed as written, and what the next attempt should attack

The patch is ONE mechanism - pay the cell's shortfall below its baseline (`cellTailTw`) instead of above
it, and emit a trailing empty paragraph to carry it. There is no sub-part to drop: dropping the tail
paragraph drops the fix with it. So the row is not "land with one change removed"; it is "re-measure a
narrower rule".

The discriminator is already visible in the numbers. The patch fires when `cellPlaced && paras < 2`. The
documents it fixes are price and timetable rows whose cell text sits at the page's baseline; the documents
it breaks are a marksheet and a spanning journal table, where the trailing paragraph pushes the row's
content past its height. A third attempt should refuse to fire when the cell is the LAST row's content or
when `deficitTw` is more than half `rowHeightTw` - both broken documents are that shape - and re-measure
the same corpus.

## State left behind

The patch is reverted; `DocxWriter.java` is at HEAD and the engine rebuilt from it. The converted corpus in
`/scratch/work/p2w/out` and its stamp still name `a2d2f9e350011f02`, so the next run's
`corpus-slice.py --status` will correctly report it stale and rebuild.
