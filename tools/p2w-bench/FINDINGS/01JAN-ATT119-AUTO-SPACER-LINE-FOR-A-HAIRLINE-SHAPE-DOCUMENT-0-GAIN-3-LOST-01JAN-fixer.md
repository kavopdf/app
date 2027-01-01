# ATTEMPT 119 (1 Jan) - the auto spacer line for a HAIRLINE-shape document: 0 gained, 3 lost

**Class:** 18_displacement (Stage C). **Outcome:** reverted. **Moved:** 28 of 244
`word/document.xml`; all 28 measured in Google; **0 checks gained, 3 documents lost a check**;
Google clean 47 -> 47.

## The construct

Attempt 114 landed the spacer auto line (spacer emitted `w:before = spacerTw - 27`, `w:line = 27`,
`w:lineRule="auto"`) scoped to documents with **no `w:drawing` and no `w:pict` at all** (16 of 244;
2 of the 45 solo-18_displacement documents). The reason for that narrow scope was attempt 112:
the same construct on all 131 spacer documents lost `59_shape_anchor` on 21 documents.

The fold arm this block already runs on **29 more documents** - those whose shapes are all
hairlines (`hasTextBoxShape` false, i.e. no `wp:extent` larger than 2 pt x 2 pt) - pays Google's
exact-line **floor**: `before = spacerTw - 1` plus an exact hairline that Google charges
`max(2.65 pt, 2.29 x declared)`, so Google lays `spacerTw + 1.65 pt`. The auto form lays
`spacerTw - 1.05 pt` (measured: 0.298 pt for the 27-tw auto line). Both are LO-neutral by
construction (`before + line = spacerTw`, and LibreOffice lays the sz=2 paragraph's natural
1.35 pt box either way).

**Change:** in `DocxWriter.java`, `spacerAutoOk` drops the `!contains("<w:drawing") &&
!contains("<w:pict")` clause, so it fires for every document inside the fold block
(`!hasTextBoxShape`).

## What was built and measured

* Engine `00ffaae32d26f2cc`, `corpus-convert.py --force -j 4`: 244/244 converted in 2.2 min.
* **28 of 244** `word/document.xml` moved (the hairline-shape documents with a spacer whose
  `before + line > 27 tw`): 16_right_aligned_amounts_txtpos, 22_invoice_four_columns_txtpos,
  25_signature_block_underscores_txtpos, 29_dot_leaders_txtpos, 302_radiology_report,
  40_devanagari_shaping_font, 41_coloured_headings_white_bg,
  72_bank_statement_no_rules_right_amounts, 73_marksheet_subject_marks_grade,
  74_balance_sheet_indented_subitems, 77_arabic_rtl_document, balance-sheet-and-profit-loss,
  balance-sheet-two-columns-of-figures, boq-tender-bill-of-quantities,
  bus-timetable-station-left-times-right, eq-display-02, eq-fraction-03, form16-part-b,
  itr-computation-with-slab-table, landscape-page-inside-portrait-document,
  one-page-rotated-180-degrees, question-paper-marks-right-margin,
  report-2col-table-spanning-both-columns, table-across-page-break-repeated-header,
  table-with-no-header-row, text-held-twice-shadow-text, two-tables-stacked-with-no-gap,
  very-long-single-column-table.
* All 28 published (release `p2w-att119-spacerauto-hairline-01jan`) and measured in **Google**
  (`gcheck.py --suffix att119`, 28 of 28 scored, 0 refused).

## Result

| | before | after |
|---|---:|---:|
| Google clean (of 244) | 47 | 47 |
| documents gaining a check | - | **0** |
| documents losing a check | - | **3** |

The three losses:

* `boq-tender-bill-of-quantities` -> **59_shape_anchor**
* `bus-timetable-station-left-times-right` -> **46_text_crossing_rule**
* `two-tables-stacked-with-no-gap` -> **59_shape_anchor**

## Why it did not land

NO DOCUMENT GETS WORSE. The 2.7 pt lift puts the spacer exactly where the source drew it, and it
still costs a check on three documents - two on `59_shape_anchor` (the same check attempt 112 lost
on 21) and one on `46_text_crossing_rule`. So **the 2.65 pt exact-line floor is not what these 28
documents were failing**: removing it moves the text the right way and clears nothing.

## What this refutes

The exact-line floor (`max(2.65 pt, 2.29 x declared)`) as the residual cause on the hairline-shape
documents. The pre-table spacer construct of sub-agent B is real (it predicts the block shift), but
the residual on these documents is not the floor and not the 70 % spend fraction.

## State left behind

Engine, corpus and both stores restored to HEAD (`84eaae32edcc7944`, 244/244 reconverted,
`regress.py --check` PASS, no document worse). Attempt recorded in `ATTEMPTS.json` as `reverted`,
0 of 28 moved.
