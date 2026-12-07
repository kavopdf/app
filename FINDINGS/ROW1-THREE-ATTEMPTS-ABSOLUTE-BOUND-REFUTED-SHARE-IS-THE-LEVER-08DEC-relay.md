# Row 1, three attempts: the absolute bound the last run costed is refuted, and the share is the lever

**08 Dec 2026 · relay slot 01:21 IST · engine `08755fe5a1d35dd9` · 244 documents**

Row 1 of `pending.py` is `regression:price-list-2col-dense-right-aligned`, `share5` 2.69 on 15 Nov ->
27.89 at HEAD. The previous run costed the next attempt as "bound `deficitTw <= 84`", reasoning that the
rule must keep firing at 68 tw (`68_journal_wide_table_spanning`) and must stop firing at 90-98 tw
(`360_restaurant_menu`). That reasoning was measured this run and it does not hold.

The rule under test, `DocxWriter.java:7585` (the single-line cell fill):

```java
int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
        && !rungToPitch && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
    cellBeforeTw = rowHeightTw - cellBoxTw;
}
```

## How each attempt was measured

Patch, `build-engine.sh` (37-39 s), convert the ten decisive documents from their PDFs with the patched
engine into an empty directory (11 s), and score each with `p2w.measure_doc(pdf, docx)` against its
`benchmarks/RANKING.csv` row at HEAD. The ten are the six documents the 60-tw attempt moved most plus
`68_journal`, `370_offer_letter`, `73_marksheet` and `35_four_typefaces`.

## Attempt 2 - `deficitTw <= 84` (the attempt the last run costed)

| document | HEAD | 84 bound | delta |
|---|---:|---:|---:|
| price-list-2col-dense-right-aligned | 27.89 | 27.89 | **0.00** |
| 68_journal_wide_table_spanning | 5.29 | 5.29 | 0.00 |
| 360_restaurant_menu | 50.18 | 47.23 | -2.95 |
| 370_offer_letter | 7.63 | 7.63 | 0.00 |
| the other six | | | 0.00 |

An absolute bound at 84 buys **2.95 on one document and nothing anywhere else**, because it only stops
cells whose deficit is above 84, and no cell that damages `price-list` is above 84. The premise of the
"78-89 separates them" argument - that price-list's damage comes from cells above the 68_journal band -
is false.

## Attempt 3 - `deficitTw <= 78`

| document | HEAD | 78 bound | delta |
|---|---:|---:|---:|
| price-list-2col-dense-right-aligned | 27.89 | 27.89 | 0.00 |
| 68_journal_wide_table_spanning | 5.29 | 5.29 | 0.00 |
| 360_restaurant_menu | 50.18 | 47.23 | -2.95 |
| 370_offer_letter | 7.63 | **8.58** | **+0.95** |

Strictly worse than 84: it adds `370_offer_letter`'s collateral and still does not move price-list. The
gate would refuse it.

## Attempt 4 - tighten the share instead of bounding it: `deficitTw * 8 <= rowHeightTw`

| document | HEAD | share/8 | delta |
|---|---:|---:|---:|
| price-list-2col-dense-right-aligned | 27.89 | **6.67** | **-21.22** |
| 75_merged_header_cell_three_columns | 26.77 | 7.62 | -19.15 |
| bus-timetable-station-left-times-right | 11.40 | 0.27 | -11.13 |
| 73_marksheet_subject_marks_grade | 7.95 | 0.41 | -7.54 |
| 79_inr_indian_digit_grouping_table | 7.77 | 0.74 | -7.03 |
| 35_four_typefaces_one_page | 9.10 | 2.19 | -6.91 |
| 360_restaurant_menu | 50.18 | 43.78 | -6.40 |
| payslip-label-left-amount-right | 10.47 | 5.59 | -4.88 |
| 68_journal_wide_table_spanning | 5.29 | **12.09** | **+6.80** |
| 370_offer_letter | 7.63 | **8.58** | **+0.95** |

Eight of ten documents improve, five of them by more than 7 share-points, and `price-list` recovers 21.22
of its 25.20 regression. It is refused by the gate on exactly two documents, the same two that refused
the 60-tw attempt.

## What this settles, and the question it hands forward

The lever is **not an absolute shortfall**. The three attempts together show:

* every document that improves does so when the raise is **switched off** for it, and the switch that
  reaches them is a *share of the row*, not a tw count;
* `68_journal_wide_table_spanning` is the one document where the raise is load-bearing, and it is
  load-bearing at a deficit that lies **inside** the same band as price-list's damage - so no value of an
  absolute bound separates them (84 keeps both firing; 78 keeps both firing and adds 370);
* `370_offer_letter` degrades whenever the raise is switched off at all (+0.95 at both 78 and share/8), so
  it is collateral of the mechanism, not of the number.

The next attempt is therefore a **discriminator between `68_journal` and the eight**, and the structure
narrows where to look: `68_journal` is 7 rows x 7 cells at a uniform `w:trHeight` 380 tw, price-list is
41 rows x 6 cells at 240-328, `75_merged_header` has `w:gridSpan`, `370` is 2 cells at 350-610. Nothing
in the guard reads how many cells a row has, whether the row's height is a repeating pitch, or whether
the cell's own box is close to the row's - and those are the three candidate discriminators, cheapest
first.

Do not re-run an absolute bound in the 60-90 tw range: 60, 78 and 84 are all measured now.
