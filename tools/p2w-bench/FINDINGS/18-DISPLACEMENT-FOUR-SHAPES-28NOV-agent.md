# 18_displacement IS NOT ONE CONSTRUCT - FOUR MEASURED SHAPES OVER 19 SOLO DOCUMENTS

Subagent measurement, 28 Nov, engine `a05b20eb05fe0fc8`. Local conversions + LibreOffice renders scored
with the repo's own `verify_google.compare`. **The shapes are LibreOffice's shapes** - the committed
`18-displacement-SPLIT-28NOV.md` measured LO against Google at r = -0.162 with 7 of 19 sign flips, so
only the arithmetic parts of this survive as evidence about Google. The fixer run that followed tested
the one arithmetic prediction (shape B) in Google and refuted it; see
`RUNG-AMPLIFICATION-IS-PER-ROW-AND-NO-CONSTANT-FITS-28NOV-fixer.md`.

## Population, from the committed store

108 documents fail `18_displacement`; **19** fail it and nothing else. `DISP-TABLE.csv` attribution over
all 108: `table-row` 58, blank 23, `multipage/pagebreak` 16, `table-short` 6, `other` 5.

## The shapes

| shape | what it is | documents | count |
|:--|:--|:--|--:|
| **A** | one constant shift of the whole table block; header/flow outside the table at ~0 | `bus-timetable`, `price-list-2col-dense`, `72_bank_statement`, (`306` table 2), (`74` partly) | 5 |
| **B** | per-row ramp inside the table, dy linear in row index | `eway-bill` (-0.50/row x2), `306` table 1 (-0.50/row), `table-with-no-header-row`, `two-tables-stacked`, `table-inside-two-column-page` | 5 |
| **C** | column-dependent shift: two dy levels separated by x at the same y | `30_mixed_font_sizes`, `35_four_typefaces`, `10_stamp_as_image`, `balance-sheet-two-columns`, `74_balance_sheet` | 5 |
| **D** | per-run spread with the median already inside tolerance | `71_invoice`, `403_crossword` | 2 |
| **E** | already correct in the local render - fails in Google only | `341_shipping_manifest`, `320_balance_sheet_statutory`, `303_discharge_summary`, `70_magazine_drop_cap` | 4 |

Largest shape is 5 of 19. No single constant is true of A (positive), B (signed either way), C
(column-dependent) and D (spread): the class is many constructs, not one.

## The prediction that was tested and refuted

Shape B's arithmetic: the engine declares a row 0.50 pt under the source pitch (`306` 16.50 against
17.00, `eway-bill` 17.90 against 18.40) and the measured ramp equals the shortfall to the twip. The
proposed change: fire the 10-twip rung only where the declaration exceeds the source pitch.

Tested in Google by the fixer run: `ROW_RUNG_UNDER_TW = 0` makes `306` worse (41/42 -> 40/42, med_dy
-0.4 -> +6.3, worst 6.6 -> 56.3). **Refuted.** The rung's per-row amplification, not its trigger
condition, is the lever; that is the finding the next run starts from.

## Shape A, which the fixer run did not get to

`eway-bill` is a uniform -2.7 pt in Google (stored and re-measured this run, 129 runs, slope ~0) and
`bus-timetable` a uniform +4.2 pt (177 runs). Opposite signs, same shape: a whole-block translation, so
the lever is where the table's top edge is placed (`SPACER_SPEND_FRAC`, `DocxWriter.java:58`, spent at
`:6171`), not the rows. A fraction that moves both in one direction cannot fix both - this shape needs
a measurement that separates "table top edge" from "first baseline above the table" before a constant
is chosen.
