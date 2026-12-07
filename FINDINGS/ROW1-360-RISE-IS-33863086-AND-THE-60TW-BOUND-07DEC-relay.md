# 360_restaurant_menu's rise is 33863086, and the cell-fill rule needs an absolute bound, not a share

Run: 07 Dec 22:12 relay. Row 1 of `pending.py`. Measured on the engine in the tree, every number below
is a `p2w.measure_doc` reading against `RANKING-BASELINE.csv` (15 Nov).

## 1. The rise is one commit, pinned by bisect, not by reading subjects

Six checkpoints, each a full engine build in a separate clone (`/scratch/work/BIS`) and a convert of the
two documents, scored with the repo's own instrument:

| commit | date | 360_restaurant_menu share5 | 41_coloured_headings_white_bg |
|---|---|---|---|
| f6ab6874 (the 15 Nov baseline state) | 17 Nov | **34.43** | 0.00 |
| 7112d766 | 21 Nov 00:11 | 34.43 | 0.00 |
| 85b8735f | 25 Nov 02:06 | 34.43 | 0.00 |
| 9f0a8207 | 26 Nov 02:54 | 34.43 | 0.00 |
| aa496ebe | 26 Nov 10:20 | 34.43 | 0.00 |
| ee5a00d6 | 26 Nov 17:47 | 34.43 | 0.00 |
| 8fb4f503 | 27 Nov 02:13 | 34.43 | 0.00 |
| **33863086** | **27 Nov 11:57** | **50.18** | **2.16** |
| d8b3f356 (HEAD) | 07 Dec | 50.18 | 14.14 |

So the whole +15.75 on `360_restaurant_menu` is `33863086` — *"a single-line cell is written at its row's
height, because Google lays the cell"*. The row's own file said the baseline was right and a commit made
it worse; the bisect says the same, and names the commit. `8fb4f503`, the lead in the earlier read of this
window, is ruled out by measurement: it is still 34.43.

The baseline is not the error. `f6ab6874` reproduces `RANKING-BASELINE.csv` to the digit on both
documents, so the row cannot be closed by re-basing.

## 2. The rule is right and its bound is wrong

`33863086` raises a single-line cell's `w:before` to fill its row when the shortfall is at most a quarter
of the row. The quarter is what the rule was scoped by, and it is too wide:

| document | triggered deficits (tw) | share of row | the rule was landed for it? |
|---|---|---|---|
| 362_price_list_dense | 32 | 19 % | yes (41/42 -> 42/42) |
| 16_right_aligned_amounts_txtpos | 38 | 10 % | yes (41/42 -> 42/42) |
| 36_embedded_subset_font | 40 | 10 % | yes |
| 68_journal_wide_table_spanning | 77 | — | load-bearing (see 4) |
| **360_restaurant_menu** | **90-98, 20 cells** | **20-24 %** | **no — this is the damage** |
| 402_calendar_month_grid | 895 | 73 % | no, and already excluded |

Deficits measured by reading the engine's own `.docx` at `8fb4f503` (pre-rule): each `w:tr`'s
`w:trHeight` minus its cells' first `w:before` minus the 8-tw hairline box, over the cells the rule's
own guard admits (`vspan<=1`, non-empty, `trHeight>0`).

A quarter of a row does not separate a row measured slightly short from a row that is a different row.
An absolute shortfall does, and the gap is more than 2x: 32-40 tw where the rule earns its keep against
90-98 tw on 360.

## 3. Attempt 1: bound the deficit at 60 tw (`deficitTw <= 60`)

`deficitTw * 4 <= rowHeightTw` **and** `deficitTw <= 60`. Full corpus: 244 converted, 243 scored on
engine `8f813080b146edf8`.

**24 documents better, 2 worse.** Better, against HEAD:

| document | HEAD | patched | delta |
|---|---|---|---|
| price-list-2col-dense-right-aligned | 27.89 | 6.67 | -21.22 |
| 75_merged_header_cell_three_columns | 26.77 | 7.52 | -19.25 |
| bus-timetable-station-left-times-right | 11.40 | 0.27 | -11.13 |
| 73_marksheet_subject_marks_grade | 7.95 | 0.41 | -7.54 |
| 35_four_typefaces_one_page | 9.10 | 2.19 | -6.91 |
| 360_restaurant_menu | 50.18 | 43.78 | -6.40 |
| 33_sans_nondefault_body | 10.73 | 4.49 | -6.24 |
| payslip-label-left-amount-right | 10.47 | 4.41 | -6.06 |
| 79_inr_indian_digit_grouping_table | 7.77 | 2.31 | -5.46 |
| 36_embedded_subset_font | 4.91 | 0.00 | -4.91 |
| 74_balance_sheet_indented_subitems | 4.80 | 0.17 | -4.63 |
| 16_right_aligned_amounts_txtpos | 3.83 | 0.00 | -3.83 |

Worse: `68_journal_wide_table_spanning` 5.29 -> 12.09 (+6.80) and `370_offer_letter` 7.63 -> 8.58 (+0.95).
`regress.py --check` REFUSED on those two, so the patch was **not landed** — reverted, tree clean at
`d8b3f356` + this file.

## 4. Why 60 tw is the wrong number, and what the next attempt is

68's triggered deficits are **77 tw** — above 60, so the 60 bound stops raising its cells and it falls
apart (+6.80). The rule is load-bearing there. 360's are 90-98. So the separating bound is not 60, it is
somewhere in **78-89 tw**: high enough to keep 68 at 77, low enough to leave 360's 20 cells alone.

Attempt 2, ready to run and already costed: same one-line bound at `deficitTw <= 84` (4.2 pt). Expect the
24 wins above, 68 unchanged, and 360 still ~43.78 rather than 34.43 — the bound removes 360's 20 raises,
and attempt 1 shows that recovers only 6.40 of the 15.75, so **the rest of 360's rise is not this rule**.
That residual is the next question on this row, not this patch.

`370_offer_letter` has zero triggered deficits at `8fb4f503`, so its +0.95 in attempt 1 is collateral and
its mechanism is still unknown — check it against attempt 2 before believing the bound is clean.

Patch text: `/scratch/work/deficit60.patch` (25 lines, one guard). Measured table:
`/scratch/work/RANKING-deficit60.csv`.
