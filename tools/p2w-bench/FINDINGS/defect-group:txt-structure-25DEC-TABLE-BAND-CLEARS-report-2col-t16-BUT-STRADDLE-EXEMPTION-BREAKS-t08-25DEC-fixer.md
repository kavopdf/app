# 25 Dec - the table kept in its own position by y-band (attempt 5 of defect-group:txt-structure)

Row: `defect-group:txt-structure`, attempt 5 of 6 (25 Dec fixer slot).
Instrument: `txt-structure.py --corpus`, `txt-gate/gate_metrics.py` + `gate_compare.py`
against `txt-gate/baseline.json`, 244 documents, engine in the tree f909929be1cbc03c.

## What was changed

`TxtWriter.pageOrderByColumn()` (app/src/main/java/com/kavopdf/app/engine/TxtWriter.java:784):

1. the `if (b instanceof PdfToWord.Table) return natural;` guard is replaced by a `tables` list.
   A table with a NaN `rowTopPt`, or tables whose `rowTopPt` is not increasing, still returns
   `natural` - the page is emitted exactly as at HEAD in that case.
2. the emission is rebuilt as y-bands: for each band between two table tops, left pieces then
   right pieces of the paragraphs whose `paraTop` falls in the band, and then the table itself.
   The table is therefore emitted **in its own position** instead of appended (attempt 4) or
   refused (HEAD).

Built (8 s), corpus converted 244/244, 12 of 244 `.txt` moved.

## What it measured

`txt-structure.py --corpus`: **26 -> 25** documents failing t15-t18.

- `report-2col-table-spanning-both-columns` `t16_columns` FAIL -> PASS (the one gain).
- no other t16 change.

TXT GATE: **GATE FAILED, 2 documents regressed**

- `report-2col-table-spanning-both-columns` rows 25/35 intact -> **21/35** (4 rows torn:
  y52.5 "DECCAN PRECISION WORKS LLP INTERNAL - NOT FOR CIRCULATION", y175.5, y255.9, y813.5)
- `newsletter-3col-header-footer` rows 25/57 -> **21/57**

That is attempt 4's row loss again (the appended-table arm lost the same 4 rows), plus one
document the appended arm did not touch.

## Arm B - the straddle exemption, and why it cannot be scoped by shape

A straddling paragraph (lines on both sides of the gutter) is split at HEAD on the admitted
path; attempt 4 showed the split is what tears those 4 rows. Arm B added `straddlesOneRow()`:
a straddling paragraph whose left and right lines share a baseline (|dy| <= ROW_TOL*max(size),
the test `appendPara`'s own row weld uses) is emitted whole on every path.

Measured: `report-2col` rows **preserved at 25/35**, t16 still cleared - and the gate FAILS on
**9 documents at t08_line_order**:

| document | lines in order |
|---|---|
| 27_two_column_left_short_txtpos | 33 -> 28 |
| 54_two_column_body_full_width_header_footer | 29 -> 26 |
| 55_sidebar_box_beside_body | 41 -> 37 |
| 61_two_col_abstract_spanning | 39 -> 36 |
| 66_two_col_footnotes_bottom | 31 -> 26 |
| 67_two_col_with_sidebar | 47 -> 41 |
| annual-review-2col-uneven-columns | 44 -> 40 |
| journal-2col-with-footnotes | 68 -> 65 |
| newspaper-2col-fullwidth-headline | 62 -> 58 |

**Why, measured:** instrumented `straddlesOneRow` with `-Dp2w.sdbg` and converted the 9 +
report-2col (11 documents). EVERY straddling paragraph in all 11 prints `L=1 R=1 lines=2`.
Paragraph shape cannot separate a torn row from a running head.

The 9 documents' straddlers are page heads and folios - e.g. 27_two_column_left_short_txtpos
line 37 `The Kunigal Herald  .  14 September 2025  .  Page 1` with a right-hand `Page 1`.
At HEAD the split keeps that right `Page 1` in the right column; emitted whole it is pulled into
the head line and the t08 pair is lost.

## Verdict

NOT LANDED. Both arms regress (OWNERSHIP 4d). TxtWriter.java restored to HEAD, engine rebuilt,
corpus reconverted - 0 of 244 `.txt` differ from HEAD, `txt-structure.py --corpus` back to 26.

## What the next attempt should take

The band emission is the right shape for report-2col (it is the only document in the corpus whose
t16_columns clears on it). What it needs is the straddle exemption scoped to the page's OWN row
band - a straddler that is a running head or a folio (its y in the page's first/last text band,
or a right piece that is only a page number) must keep being split. That rule was not tried.
