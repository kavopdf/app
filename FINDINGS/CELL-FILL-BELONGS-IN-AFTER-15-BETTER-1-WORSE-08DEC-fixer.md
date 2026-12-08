# The cell-fill belongs in `w:after`, not `w:before`: 15 documents better, 1 worse

**08 Dec 2026, fixer slot 12:00.** Rows 1–9 of `pending.py` (the regression block). Measured on the
engine in the tree, full corpus for the bounds, `p2w.measure_doc` for the probe set. Nothing committed
to the engine: `regress.py --check` refuses on the one document below.

---

## 1. What the tree actually says today (the 07 Dec numbers are stale)

`FINDINGS/ROW1-360-RISE-IS-33863086-AND-THE-60TW-BOUND-07DEC-relay.md` costs attempt 2 as
`deficitTw <= 84`, on the reading that 360's cells trigger at 90–98 tw. **They no longer do.** Dumped
from the engine's own guard on the 08 Dec tree:

| document | triggered deficits (tw) | count |
|---|---|---|
| `360_restaurant_menu` | 40 / 71 / 73 / 74 / 85 | 36 / 6 / 12 / 6 / 2 cells |
| `68_journal_wide_table_spanning` | 74 | 49 cells |
| `362_price_list_dense` | 32, 46 | 252, 3 |
| `16_right_aligned_amounts_txtpos` | 38, 74 | 35, 15 |
| `370_offer_letter` | 83, 117–131 | 1, 12 |

The 90–98 population is gone — `accfd2637` (04 Dec) and the guards after it moved it. So `<= 84`
excludes two cells of 360 and nothing else. **Measured, full corpus, 244 converted / 243 scored:**
`1 better, 4 worse, 238 unchanged`. The 84 bound is refuted on this tree, not confirmed.

## 2. The bound is not the separator — the carrier is

Two probes on the same probe set of 17 documents, each converted with `ConvertOne`, one document per
JVM, and scored with `p2w.measure_doc` against the 15 Nov baseline:

| document | HEAD | raise OFF (`deflim=0`) | fill in `w:after` |
|---|---:|---:|---:|
| `price-list-2col-dense-right-aligned` | 27.89 | 2.69 | **2.69** |
| `75_merged_header_cell_three_columns` | 26.77 | 7.62 | 13.72 |
| `bus-timetable-station-left-times-right` | 11.40 | 0.27 | **0.27** |
| `41_coloured_headings_white_bg` | 14.14 | 14.14 | 14.14 |
| `365_recipe_card` | 13.84 | 13.84 | 13.84 |
| `33_sans_nondefault_body` | 10.73 | 4.49 | 4.73 |
| `payslip-label-left-amount-right` | 10.47 | 5.59 | **0.39** |
| `35_four_typefaces_one_page` | 9.10 | 2.19 | 2.22 |
| `73_marksheet_subject_marks_grade` | 7.95 | 0.00 | 0.00 |
| `79_inr_indian_digit_grouping_table` | 7.77 | 0.74 | 0.78 |
| `370_offer_letter` | 7.63 | 8.58 | **6.94** |
| `68_journal_wide_table_spanning` | 5.29 | 12.09 | 9.60 ✗ |
| `36_embedded_subset_font` | 4.91 | 0.00 | 0.00 |
| `74_balance_sheet_indented_subitems` | 4.80 | 0.03 | 0.03 |
| `16_right_aligned_amounts_txtpos` | 3.83 | 0.00 | 0.00 |
| `362_price_list_dense` | 0.82 | 0.03 | 0.03 |
| `360_restaurant_menu` | 50.18 | 34.43 | 43.75 |

* **raise OFF**: 14 better, 2 worse (`68` +6.80, `370` +0.95).
* **fill in `w:after`**: **15 better, 1 worse** (`68` +4.31). It dominates the off-switch: it keeps
  `370`'s gain and recovers 2.49 of `68`'s loss.

The mechanism is the one the 03 Dec patch already wrote out and nobody landed: `before + LINE_BASE·box`
is the baseline's distance from the row's **top edge**, so `before = rowHeight − box` does not fill the
row, it parks the cell's text at the **foot** of its row and throws away the page's measured baseline.
`w:after` adds the same twips to the cell's content height — which is what the row is laid at — and adds
nothing to the baseline.

## 3. Why it still does not land

`68_journal_wide_table_spanning` 5.29 → 9.60. `regress.py --check` refuses; the patch was reverted.

Its cells are uniform: `rowTw=380 before=295 box=11 deficit=74`, 49 of them. That shape is **identical**
to 16's second population (`rowTw=380 before=294 box=12 deficit=74`, 15 cells) and to 360's
(`before=294/295 box=31/33 deficit=73/74`) — and the fill helps 360 and 16 and hurts 68. So no per-cell
shape (deficit, baseline, box, row height, their ratios) separates them. A magnitude bound cannot work
either: 74 helps 68 and hurts 16.

What does separate them is structure, not geometry: 68's table **spans pages**, so its row heights are a
sum that has to be exact; 360 and 16 are single-page tables where the page's own baseline is
authoritative. That is the next attempt, and it is one guard, not a class name.

## 4. What this run proved about the other pending rows

* `365_recipe_card` (0.02 → 13.84) is **not** the cell-fill. Its 12 rows are rung rows
  (`rowH=300 pitch=300 laidShort=300 rungRepairs=true`). With the rung off it returns to **0.02
  exactly** — the whole rise. The rung cannot be switched off corpus-wide: `ROW_RUNG_UNDER_TW = 0`
  was measured 28 Nov at 4 better / 63 worse, and this run re-confirms 4 of those 63 (79, 35,
  bus-timetable, 362) at their exact published values.
* `79_inr`, `35_four`, `bus-timetable`, `payslip`, `33_sans`, `73_marksheet`, `74_balance`,
  `16_right`, `362_price_list` are **all** the cell-fill, all restored to baseline or better by
  `w:after`, and none of them needs a per-document decision.

## 5. Ready for the next run

One guard in `DocxWriter.java` (the deficit-fill), two edits:

```java
// spacing(...) gains an afterTw; the two return sites carry it instead of a literal "0"
int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
        && !rungToPitch && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
    cellAfterTw = deficitTw;                       // was: cellBeforeTw = rowHeightTw - cellBoxTw;
}
```

The patch text is `FINDINGS/patches/18disp-cell-raise-before-to-after-03DEC.patch`; it does not apply to
HEAD as-is (the `rungToPitch` guard and the `pitchinline` block landed after it), so it has to be
re-cut. Expected on landing, minus whatever the spanning-table guard does to 68: **15 documents better
by 0.69 to 25.20 share5 points, 0 worse.**
