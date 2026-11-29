# 18_displacement: the row is declared net of its own rule and FILLED - 303 and 342 clear in Google

**29 Nov 2026, fixer slot 16:03 IST.** Engine before `f4ce54f257d15f1c` (HEAD) / after `f91d932a078993fe`.
Patch: `FINDINGS/18-DISPLACEMENT-RULED-PERROW-BORDER-29NOV.patch` (applies clean to HEAD, one file).

## The construct

The two renderers disagree about where a row's rule sits relative to the row box:

| renderer | row height | rule |
|---|---|---|
| LibreOffice | `max(w:trHeight, cell content + rule)` | **inside** |
| Google | `15 * round((w:trHeight + rule) / 15)` twips | **outside** |

Both are measured. The Google form is `18DISPLACEMENT-COUNT-0125`'s fitted law, and `303`'s +0.75 pt is ONE
rule, not two (box 300 tw = 20 rungs, Google lays 315 = 21). The LibreOffice form was re-measured this run on
synthetic single-column ruled tables: trHeight 280 tw with content 197 lays 14.00 pt; the same table with
content 285 lays 14.60 = 14.25 + 0.375; the same pitch with the border at `sz 24` instead of `sz 3` still
lays 14.00, so the declaration binds.

One declaration cannot satisfy both, which is why a height constant flips the sign instead of removing the
error (`18-DISPLACEMENT-UNRULED-SNAP-REFUTED-ON-362-29NOV-fixer.md`). **The way out is to fill the row.** If
the cell's content reaches the row's new bottom edge, LibreOffice's floor `content + rule` equals Google's
`trHeight + rule` and both lay one number. The fill goes in `w:AFTER`, below the line box, so the bottom rule
moves to the row's new edge and the baseline does not move - nothing is stranded. `w:after` is additive in
LibreOffice: declared 270 tw with before 187 + line 10 + after 83 lays 14.40, not 13.50.

The invariant per row, in twips:

```
rule_r     = the row's own rule                 (ruleTwHere, DocxWriter.java:6462)
demand_r   = max(pitch_r, line_r + rule_r)      what the page drew
laid_r     = 15 * round(cumulative demand / 15) - cumulative laid
trHeight_r = laid_r - rule_r                    Google: rung(trHeight + rule) = laid
content_r  = laid_r - rule_r                    LibreOffice: content + rule = laid
cellAfter  = content_r - (before + box), floor 0
```

The rung is taken on the **cumulative** demand. `320`'s pitch is 14.00 pt, not on the 0.75 pt grid, so
per-row rounding ramps +0.25 pt a row; carrying the remainder makes two rows at 14.25 then one at 13.50,
averaging 14.00 with a running error under half a rung.

## Code sites (HEAD)

| what | where |
|---|---|
| row height decided | `DocxWriter.java:6541`, `:6601` the `ROW_RUNG_UNDER_TW` subtraction |
| the row's own rule | `:6462` `ruleTwHere` |
| the height reaches the file | `:6687` `w:trHeight` |
| the rule is drawn | `:5772` `borders(...)` -> `w:tblBorders` at `:6284`; per-cell `w:tcBorders` already at `:6789` |
| cell spacing | `:153` `spacing(...)`, widened to carry `afterTw` |
| flow charge after the table | `:6550` `writtenRowsTw += ...`, now the laid rung |
| last row's anchor | `:7285` `lastRowHeightTw = rowLaidTw` |

Gated on `pitchBinds && rowParts == 1 && !t.hasParas()`, so a table that already lays right is untouched.

## Measurement, before and after, in Google

Before = the committed corpus store at `f4ce54f2`. After = a fresh build at `f91d932a`, imported through
`probe-docx.sh` (Drive -> export PDF -> `verify_google.py`).

| document | before | after | verdict |
|---|---|---|---|
| `303_discharge_summary` | 46/47, med +0.9, worst 3.1 | **47/47 PASS**, worst **1.6** | **CLEARED** |
| `342_packing_list` | 46/47, med +0.4, worst 3.0 | **47/47 PASS**, worst **2.1** | **CLEARED** |
| `320_balance_sheet_statutory` | 46/47, med +7.2, worst 16.2 | 46/47, med **+3.2**, worst 13.4 | improved |
| `gst-invoice-3line-items` | 46/47, med -2.5, worst 3.5 | 46/47, med **-1.9**, worst **3.0** | improved |
| `marksheet-university-consolidated` | 46/47, med -0.6, worst 2.6 | 46/47, med -1.0, worst 2.6 | no change (prediction falsified) |
| `two-tables-stacked-with-no-gap` | 46/47, med -1.2, worst 2.9 | identical to the digit | not engaged |
| `landscape-page-inside-portrait-document` | 46/47, med -1.6, worst 3.1 | 46/47, med -1.5, worst 3.1 | barely engaged |
| `70_magazine_drop_cap_photo_caption` | 41/42, med +2.9, worst 3.1 | identical to the digit | not engaged |
| `74_balance_sheet_indented_subitems` | 42/42, med +0.6, worst 2.5 | 42/42, med +0.3, worst **1.5** | already clean, margin widened |

**Two documents become CLEAN**, both on the only check either was failing. Nothing probed got worse in any
check.

## Where it does not reach

The four unengaged rows are identical to the digit: `!t.hasParas()` fails on `70_magazine` and
`two-tables-stacked-with-no-gap` (rows carry paragraph lists) and `rowParts == 1` fails where a cell wraps.
The construct is narrow by construction - one-line rows in tables with no paragraph list. Of 26 solo
documents that is 2 cleared and 2 near-cleans; the other 20 need the gate widened (a fill per paragraph, not
per cell) or a different carrier.

## Why this is a lead, not a kept attempt

`regress.py --check` refuses an engine change whose corpus was not converted on it, and
`corpus-slice.py --status` read **144 to go** at 9.3 s a document with 6 workers - 22 minutes - which did not
fit after a 25-minute agent, a 144 s build and nine Google round trips. The patch was reverted; the tree is
at `f4ce54f257d15f1c`.

**The next run should not re-derive this.** Apply the patch (clean to HEAD), build, run
`corpus-slice.py` until DONE, run `regress.py --check`, and land it if no document is worse. The two cleared
documents and three improved ones are the prediction that run tests.

## Two things not to repeat

`330_cad_drawing_sheet` is the wrong target: its `18_displacement` is a whole-block move (the `30000` run sits
320 pt below the source before and after the patch) and no table change reaches it. And `320` is two
carriers - the median halved while the worst run barely moved, which is one block placed as a unit. That
block is the next measurement, not the rows.
