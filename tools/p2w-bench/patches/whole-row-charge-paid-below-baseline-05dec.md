# whole-row charge: pay the shortfall BELOW the cell's baseline, not above it

05 Dec 2026 · fixer slot 18:18 IST · engine in tree + this diff · **MEASURED, IMPROVED, NOT LANDED**

    git apply tools/p2w-bench/patches/whole-row-charge-paid-below-baseline-05dec.patch

## The rule it changes

`DocxWriter.java:7200-7205`, introduced 27 Nov (`33863086`, "a single-line cell is written at its
row's height, because Google lays the cell"):

```java
int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
        && !rungToPitch && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
    cellBeforeTw = rowHeightTw - cellBoxTw;   // the whole row's height, as w:before
}
```

It puts the baseline at the **foot of the row** whatever the page drew, and it fires even where
`cellBaseY - rowTopPagePt` had just measured the page's own baseline two blocks earlier.

## The patch

Where the cell was PLACED from its own measured baseline (`cellPlaced`) and holds one paragraph, the
shortfall is paid **below** the baseline as a zero-text trailing paragraph carrying the height, instead
of above it as `w:before`. The row's laid height is unchanged - the shortfall is still paid as cell
content - but the text stays on the page's baseline. Cells the page did not measure, and cells holding
two or more paragraphs, keep the old form.

Written by agent `0CXE2G04878RY9AA` (see `FINDINGS/18-WHOLE-ROW-CHARGE-0CXE2G04878RY9AA-05DEC-agent.md`);
it was measured from the engine's own declarations and had **no after-state in any renderer**. This run
supplied the after-state.

## Measured before and after, LibreOffice proxy, `benchmarks/p2w.py measure_doc`

Same tree, same corpus, the only difference is the diff above. `share5` is the fraction of text pixels
more than 5 pt from where the source put them, so a fall is improvement.

| document | share5 before | share5 after | delta | median_pt | max_pt |
|:--|--:|--:|--:|:--|:--|
| `price-list-2col-dense-right-aligned` | 27.89 | **2.69** | −25.20 | 2.40 → 0.96 | 8.64 → 7.20 |
| `bus-timetable-station-left-times-right` | 11.40 | **0.27** | −11.13 | 1.92 → 0.96 | 12.96 → 12.96 |
| `74_balance_sheet_indented_subitems` | 4.80 | **0.03** | −4.77 | 1.44 → 0.96 | 5.28 → 3.36 |
| `71_invoice_space_aligned_no_rules` | 14.32 | **11.23** | −3.09 | 2.40 → 1.92 | 6.24 → 6.24 |
| `363_warranty_card` | 13.29 | **10.58** | −2.71 | 2.40 → 2.40 | 5.76 → 4.32 |
| `302_radiology_report` | 1.36 | **0.00** | −1.36 | 1.44 → 0.96 | 3.84 → 1.92 |
| `362_price_list_dense` | 0.82 | **0.03** | −0.79 | 1.44 → 0.96 | 4.80 → 3.36 |
| `403_crossword_puzzle` | 0.38 | **0.00** | −0.38 | 1.44 → 1.44 | 4.80 → 2.88 |
| `very-long-single-column-table` | 38.84 | 38.84 | 0.00 | 3.84 | 15.36 |
| `balance-sheet-and-profit-loss` | 36.69 | 36.69 | 0.00 | 4.80 | 12.00 |
| `table-with-no-header-row` | 46.58 | 46.58 | 0.00 | 4.80 | 16.80 |
| `boq-tender-bill-of-quantities` | 41.48 | 41.48 | 0.00 | 4.80 | 16.32 |

**8 of 12 improved, 4 unchanged to two decimals, 0 worse.** The four unchanged are the four worst
`share5` regressions in the corpus, and they are unchanged because the rule does not fire on them at all
(`cellPlaced` false, or the cell holds two or more paragraphs) - so the whole-row charge is **not** what
moved those four. That refutes the reading that the 27 Nov placement rule explains the regression list.

The instrument is calibrated: the "before" column reproduces `benchmarks/RANKING.csv` to the decimal on
all five documents that appear there (38.84, 36.69, 46.58, 41.48, 0.82).

## Why it is not landed

The engine change needs `regress.py --check` (corpus-wide, ~43 min of `score-slice.py`) before it can be
committed, and this slot did not have 43 minutes left after the measurement. Twelve documents is a
sample, not the corpus, and "no document gets worse" is a corpus claim.

**Next run's first job:** apply this diff, `corpus-slice.py` then `score-slice.py --until-done`, `rank.py`,
`regress.py --stamp --only docx`, `regress.py --check`, then commit. Expect the corpus mean share5 to fall
and `price-list-2col-dense-right-aligned` / `bus-timetable-station-left-times-right` to leave the ranking
top. Read `BLOCKERS.md` first: `ratchet.py` currently reads a store the instrument does not have.

## What would falsify it

A corpus pass in which any document's `share5` rises, or `26_text_overlap` / `t04_structure` moves in
Google, since the change writes an empty paragraph into every affected cell.
