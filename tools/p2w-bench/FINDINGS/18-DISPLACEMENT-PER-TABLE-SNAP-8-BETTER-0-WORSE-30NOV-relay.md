# The 15-twip unruled snap, scoped per TABLE: 9 documents move, 8 better, 0 worse, four at zero

**30 Nov 2026 · fixer slot 14:17 → · engine `cb087222b584f145` (patched), `f4ce54f257d15f1c` (HEAD)**

This is the narrowing the 30 Nov `SNAP-COSTS-8` finding asked for: *"a per-TABLE decision (snap only
when the table's pitch is a single repeated value off the grid, and the drift returns to zero across
the table) is the narrowing that has not been tried; a per-ROW one has now been tried twice and costs
more than it buys."*

**It works, and it is not landed. The gate refused it for being unmeasured, not for being wrong.**

## 1. What the patch does

`PATCHES/UNRULED-SNAP-PER-TABLE-30NOV.patch` — two edits to `DocxWriter.java`, both inside the table
row loop.

1. **The decision is taken once per table, before the loop.** Snap only when the table is unruled,
   its row edges are exact, it has at least 8 rows, **every** row sits on one pitch (within 0.05 pt),
   and that pitch is off Google's 15-twip ladder by at most 5 twips (`pTw % 15` in 1-5 or 10-14).
2. **The snap is cumulative and its error is budgeted.** Each row is placed where the ladder puts the
   running total, not where it puts that row alone, and the carried error is refused if it would leave
   +/-7 twips (half a rung). A refused row keeps the page's own height.

The second edit is what the previous two attempts lacked. Without the budget the drift runs away: a
row whose text fills its pitch (`390_wide_data_appendix`, pitch 260 tw, type floor 260) can only be
laid at 270, and the deficit compounds row after row.

## 2. Blast radius: 9 of 214, measured by content hash

Converted the whole corpus on both engines (214 each) and hashed every `.docx` by zip **entry**, not
by file bytes. Nine documents differ. For all nine, the only bytes that differ are `w:trHeight`
values - every rule, border, grid, shape and text value is identical, and no `.txt` was rewritten.

| document | rows | table total, twips | delta |
|---|--:|--:|--:|
| 02_stamp_rotated_15deg_upleft | 16 | 4880 → 4885 | +5 |
| 03_stamp_vertical_90deg | 19 | 5680 → 5685 | +5 |
| 16_right_aligned_amounts_txtpos | 13 | 4940 → 4935 | -5 |
| 22_invoice_four_columns_txtpos | 16 | 6000 → 6000 | 0 |
| 333_datasheet_spec_tables | 26 | 7100 → 7105 | +5 |
| 351_omr_answer_sheet | 15 | 4200 → 4205 | +5 |
| 42_table_coloured_header_alternating_rows | 8 | 3200 → 3205 | +5 |
| bus-timetable-station-left-times-right | 33 | 10824 → 10830 | +6 |
| price-list-right-aligned-amounts | 38 | 11856 → 11856 | 0 |

**Worst table total drift: 6 twips = 0.30 pt.** That is the invariant the budget buys, and it is the
number to check the patch against: no table may change its own total height by more than 7 twips, so
no page budget and no page count can move.

`390_wide_data_appendix` - the +9.5 pt growth case in the 30 Nov finding - **does not appear at all**.
Its pitch is 260 tw, its type floor is 260, and the budget refuses every row, so it comes out identical
to HEAD.

## 3. The measurement, before and after, on the nine

`verify-change.py --before <HEAD docx set> --after <patched docx set> --skip-convert`:

```
better 8 | worse 0 | same 1   (44s)
  BETTER 02_stamp_rotated_15deg_upleft               3.68 ->  0.00
  BETTER 16_right_aligned_amounts_txtpos             3.83 ->  0.00
  BETTER 22_invoice_four_columns_txtpos              3.49 ->  0.00
  BETTER 42_table_coloured_header_alternating_rows   2.39 ->  0.00
  BETTER 333_datasheet_spec_tables                   1.23 ->  0.08
  BETTER bus-timetable-station-left-times-right     11.40 ->  0.27
  BETTER price-list-right-aligned-amounts           12.37 ->  1.89
  BETTER 03_stamp_vertical_90deg                    34.38 -> 16.45
```

Four documents reach `share@5 = 0.00` in the proxy, which is a clean visual match. None gets worse,
and the 8 regressions of the per-row attempt (`68_journal_wide_table_spanning`,
`marksheet-subject-left-marks-right`, `purchase-order`, `76_devanagari_table`,
`itr-computation-with-slab-table`, `salary-slip-corporate`, `370_offer_letter`,
`600_reviewed_invoice_with_annotations`) are **not in the changed set at all** - the per-table test
excludes them before a single row is touched.

## 4. Why it is not committed

`regress.py --check` refuses it, correctly:

```
ENGINE CHANGED (docx): table measured on f4ce54f257d15f1c, the tree is cb087222b584f145
             An unmeasured change is not a pass. Re-measure, then --stamp.
REFUSED. This commit would land a regression or an unmeasured engine.
```

Stamping the docx table means scoring all 214 in the proxy, which `score-slice.py` puts at ~43 minutes
and this slot had already spent on converting the corpus three times (the patch went through two
refuted variants before this one). The tree was reverted to HEAD and the corpus rebuilt on it, so
nothing unmeasured is left in `app/`.

**What the next run does with it:** apply
`PATCHES/UNRULED-SNAP-PER-TABLE-30NOV.patch`, convert, `score-slice.py` to a stamp, then
`regress.py --check`. If that passes, this is 9 documents moved and 4 of them clean in the proxy.
Then `gverify.py` on the eight Google candidates listed above - the four at 0.00 first.

## 5. What this does not claim

It does not claim 16 and 22 are clean in Google. The 29 Nov finding measured 42/42 on both with the
**unguarded** patch; this patch lays 16 as `380, 375, 390, 375, 380, ...` where the unguarded one laid
`375, 390, 375, ...`, because the budget refuses a row whose snap would leave the drift at +/-7. The
two agree on 22 exactly (`375, 390, 375, 375, ...`, total 6000 → 6000). Whether the refused rows cost
16 its 42/42 is a Google question, and the Google path is still the open blocker of 28 Nov 12:15.
