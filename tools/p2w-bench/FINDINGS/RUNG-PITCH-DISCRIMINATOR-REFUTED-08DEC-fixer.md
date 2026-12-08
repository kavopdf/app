# The rung is worth two clean documents, and this block's own variables cannot tell which documents want it

Measured 08 Dec 2026, fixer slot, engine built from HEAD (`7fd7ead1`). Every number below is
`tools/p2w-bench/measure1.py` - one document, converted by the engine in the tree, rendered and
scored against its source PDF, the same `share5` the corpus table carries. HEAD was measured the
same way in the same run, so the deltas are like for like. Nothing here was measured on the
LibreOffice corpus table, and nothing here re-published it.

## Why this row

`pending.py` row 1 is `regression:365_recipe_card` (share5 0.02 -> 13.84). Two agents and the
07 Dec finding agree it is `accfd263` (04 Dec, "the pitch rung is a table-level decision"), not the
cell fill. The rung subtracts `ROW_RUNG_UNDER_TW` (10 tw = 0.5 pt) from a table row's declared
height, which is right when the declaration is one rung too tall and wrong when the declaration
already IS the page's pitch - there the row is laid 0.5 pt short and the shortfall accumulates
down the table.

## Build A - `ROW_RUNG_MAX_ROWS` 10 -> 4

| document | HEAD | A | |
|:--|--:|--:|:--|
| 365_recipe_card | 14.75 | **1.49** | |
| 41_coloured_headings_white_bg | 19.72 | **4.72** | |
| 59_landscape_mixed_portrait | 14.67 | **0.01** | clean |
| 40_devanagari_shaping_font | 55.65 | **50.25** | |
| 71_invoice_space_aligned_no_rules | 14.05 | 24.50 | **worse +10.45** |
| table-inside-two-column-page | 30.72 | 35.87 | **worse +5.15** |
| 300_prescription_rx | 3.44 | 4.05 | **worse +0.61** |
| 303_discharge_summary | 0.00 | 0.00 | |

Four documents better, three worse. The row count is not the discriminator: 365 (5 and 7 rows)
and 71 (10 rows) both take the rung and want opposite things.

## Build B - the rung is refused when it would leave the page's own pitch

`if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW && keepRows <= ROW_RUNG_MAX_ROWS
&& Math.abs(rowHeightTw - pitchTwHere) > 1)`. Patch: `PATCHES/RUNG-PITCH-GUARD-08DEC-unlanded.patch`.

| document | HEAD | B | |
|:--|--:|--:|:--|
| 41_coloured_headings_white_bg | 19.72 | **0.00** | **CLEAN** |
| 59_landscape_mixed_portrait | 14.67 | **0.01** | **CLEAN** |
| 365_recipe_card | 14.75 | **1.49** | |
| 40_devanagari_shaping_font | 55.65 | **50.25** | |
| 71_invoice_space_aligned_no_rules | 14.05 | 24.50 | **worse** |
| table-inside-two-column-page | 30.72 | 35.87 | **worse** |
| 300_prescription_rx | 3.44 | 4.84 | **worse** |
| 303_discharge_summary | 0.00 | 0.00 | |

Two documents become CLEAN and two more move a long way, for three rises. `regress.py` refuses any
rise, so this cannot land as it stands. Adding `rungToPitch` to the guard (build C) changes nothing
at all - the same seven numbers to the hundredth.

## The probe, and why the obvious discriminator is not there

A temporary print in the rung decision, one conversion per document, `-Dp2w.rungprobe`:

```
365_recipe_card            row=300 pitch=300 keepRows=5  binds=true foot=true toPitch=true   IMPROVES
                           row=300 pitch=300 keepRows=7  binds=true foot=true toPitch=true
41_coloured_headings       row=360 pitch=360 keepRows=3/4/5 binds=true foot=true toPitch=true IMPROVES
59_landscape               row=360 pitch=360 keepRows=6  binds=true foot=true toPitch=true   IMPROVES
71_invoice_space_aligned   row=360 pitch=360 keepRows=10 binds=true foot=true toPitch=true   WORSENS
table-inside-two-column    row=360 pitch=360 keepRows=6  binds=true foot=true toPitch=false  WORSENS
                           row=380 pitch=380 keepRows=6  binds=true foot=true toPitch=false
300_prescription_rx        row=180 pitch=180 keepRows=4  binds=true foot=true toPitch=true   WORSENS
                           row=340 pitch=340 keepRows=5  binds=true foot=true toPitch=false
```

365 (`row 300 pitch 300 keepRows 5,7 toPitch=true`) and 71 (`row 360 pitch 360 keepRows 10
toPitch=true`) carry **the same signature and opposite verdicts**. So do 59 and table-inside. The
variables this block computes - the declared height, the page's pitch, the row count, whether the
rung came through `rungToPitch`, whether foot room passed - do not separate the documents the rung
repairs from the documents it damages. Every one of them is at `row == pitch`, which is exactly the
condition the rung is supposed to be wrong for, and on four documents it is not wrong.

`rungRepairs()` is therefore too permissive in a way this run could not narrow: with `row == pitch`
it accepts the rung, lays the row 0.5 pt short, and on some documents that shortfall is the whole
defect while on others the page's own ink sits below the row top by enough that the rung cancels it.
The missing quantity is not in the table's geometry - it is where the page's ink sits inside the
row, the same quantity the cell-fill finding (`CELL-FILL-SPLITS-AT-AN-EIGHTH...`) ended on. **The
next run should measure that one number for 365 and for 71 and stop guessing at the guard.**

## The saved cell-fill patch is a no-op, and that is a correction

`PATCHES/CELL-FILL-EIGHTH-REPAY-08DEC-unlanded.patch` as committed guards its repay branch with
`!cellPlaced`. Built and measured on twelve documents, **every share5 is identical to HEAD to the
hundredth** - `cellPlaced` is true for every cell the fill fires on, so the repay branch never runs
and the patch is byte-for-byte the old raise. Anyone re-measuring that file will conclude the
construct does nothing; it is the guard, not the construct.

Removing `!cellPlaced` (build D, `PATCHES/CELL-FILL-REPAY-PLACED-08DEC-unlanded.patch`) is the
build the 08 Dec finding called B, and it reproduces: `price-list-2col-dense-right-aligned`
61.22 -> **23.91**, `gst-invoice-3line-items` 1.12 -> 1.07, everything else unchanged, and
`marksheet-subject-left-marks-right` 10.71 -> **11.84** - one rise, and it is the whole distance
between that patch and a landing. `79_inr_indian_digit_grouping_table` does not move (7.75 both
ways), so it is not row 2's lever either.

## What the next run should not re-derive

* The row count is not the rung's discriminator (build A).
* `row == pitch` is not the rung's discriminator (build B), and `rungToPitch` is not either (C).
* The saved repay patch is inert because of `!cellPlaced` (build E); the construct is live without it.
* Tightening the cell fill's OUTER guard from a quarter of the row to an eighth fixes 79 (7.75 ->
  2.12) and 35 (27.15 -> 9.53) and raises five others - `price-list` 61.22 -> 74.55,
  `68_journal_wide_table_spanning` 9.60 -> 16.37, `marksheet` 10.71 -> 16.80, `370_offer_letter`
  7.63 -> 8.58, `gst-invoice` 1.12 -> 1.46. A trade, refused.
