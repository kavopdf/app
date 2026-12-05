# 18_displacement: the whole-row charge paid below the baseline moves 8 documents, and does not touch the four regressions

**05 Dec 2026 · fixer slot 18:18 IST · engine in tree · 12 documents measured before and after · NOT LANDED**

## What was tested

The agent finding `18-WHOLE-ROW-CHARGE-0CXE2G04878RY9AA-05DEC-agent.md` named `DocxWriter.java:7200-7205`
(the 27 Nov whole-row charge) as the displacement defect and wrote a diff to pay the shortfall below the
cell's baseline instead of above it. It had a measured mechanism and **no after-state in any renderer**.
This run applied the diff verbatim and measured twelve documents in the LibreOffice proxy, before and
after, on the same tree and corpus.

## The numbers

| | documents |
|---|---:|
| improved | **8** |
| unchanged (to 2 dp) | 4 |
| worse | **0** |

Biggest moves: `price-list-2col-dense-right-aligned` share5 27.89 → 2.69, `bus-timetable-station-left-times-right`
11.40 → 0.27, `74_balance_sheet_indented_subitems` 4.80 → 0.03, `71_invoice_space_aligned_no_rules`
14.32 → 11.23, `363_warranty_card` 13.29 → 10.58, `302_radiology_report` 1.36 → 0.00,
`362_price_list_dense` 0.82 → 0.03, `403_crossword_puzzle` 0.38 → 0.00.

The full table, the patch and the falsification test are in
`patches/whole-row-charge-paid-below-baseline-05dec.{patch,md}`.

The "before" column reproduces `benchmarks/RANKING.csv` to the decimal on all five documents that appear
there (38.84, 36.69, 46.58, 41.48, 0.82), so the instrument is calibrated at both ends of the comparison.

## The finding that matters more than the win

**The four worst `share5` regressions in the corpus are byte-identical before and after** -
`very-long-single-column-table` 38.84, `balance-sheet-and-profit-loss` 36.69, `table-with-no-header-row`
46.58, `boq-tender-bill-of-quantities` 41.48, identical to two decimals in `share1/2/3/5/10`, `median_pt`
and `max_pt`. A 22-line change to the block the agent named moves 8 other documents and does nothing to
these four. So **the whole-row charge is not the mechanism behind the regression list**, and the reading
in `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` that the 27 Nov placement rule is what raised `share5`
holds only for the eight that moved, not for the four at the top of `pending.py`.

Their displacement is much larger than the charge anyway: median 3.84-4.80 pt against the 1.6-3.2 pt the
charge contributes. That is the cumulative-drift shape the four-arm Google run measured on
`table-with-no-header-row` (`18-ROW-RUNG-RUNGS-ARE-COARSE...-04DEC-fixer.md`): ten tall rows 0.58 pt each
too tall, 5.81 pt of excess by the table's foot, and no constant declaration that nulls it. The next run
on those four should be the per-row ramp that finding points at, not another constant.

## Why it is not landed

`regress.py --check` is a corpus-wide claim and needs ~43 min of `score-slice.py`; this slot had ~35 left
after the measurement. Twelve documents is a sample. The patch is saved, measured and falsifiable, and it
is the first entry the next engine commit should take - see `patches/` and `BLOCKERS.md` for the store
that currently blocks the gate.

## Cost

12 documents, 24 converts and 24 renders, about 11 minutes of wall clock in two batches.
