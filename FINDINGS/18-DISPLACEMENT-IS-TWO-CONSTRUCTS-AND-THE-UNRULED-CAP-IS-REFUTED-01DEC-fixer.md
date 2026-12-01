# 18_displacement is at least two constructs, and the unruled-row cap is refuted

**Measured 01 Dec 2026, fixer run 08:06 IST, engine `a05b20eb05fe0fc8` (patch tried as `a2b8d672b2766570`, reverted).**

## 1. The 48.8 in `classpick.py --leverage` is a weight, not a count

`--leverage` prints `18_displacement  48.8` and the natural reading is "fixing this makes 48.8 documents
clean". It does not. The number is `sum(1 / len(failed))` over every document that fails the check: a
document that fails five checks contributes 0.2, and a document that fails only this one contributes 1.0.
No engine filter is applied, so documents measured on an older engine are counted at full value.

Recomputed from `benchmarks/gverify/*.json` on 01 Dec:

| quantity | value |
|:--|:--|
| documents that fail `18_displacement` at all | 106 |
| documents whose **only** failing check is `18_displacement` | **21** |
| of those, measured on the engine in the tree (`a05b20eb05fe0fc8`) | **20** |

**The ceiling for this class is ~21 CLEAN documents, not 48.8.** Anyone choosing this class on the
printed number is choosing it on a number that does not exist.

## 2. The 21 solo documents are at least three mechanisms, not one

Each solo-18 document's `.docx` was read from `word/document.xml` and classified by the borders on the
page that carries its worst displacement.

| mechanism | what the page does | documents | count |
|:--|:--|:--|:--|
| **A** ruled rows | horizontal `single` borders on the table | 303_discharge_summary, 306_clinical_protocol_synopsis, 320_balance_sheet_statutory, 325_demat_holdings_statement, 341_shipping_manifest, 342_packing_list, table-with-no-header-row, two-tables-stacked-with-no-gap, landscape-page-inside-portrait-document, marksheet-university-consolidated, gst-invoice-3line-items, eway-bill, marksheet-subject-left-marks-right, table-inside-two-column-page | **14** |
| **B** unruled rows | every border `nil`, `w:trHeight` already the page pitch | 403_crossword_puzzle, 71_invoice_space_aligned_no_rules, 72_bank_statement_no_rules_right_amounts, 74_balance_sheet_indented_subitems, bus-timetable-station-left-times-right, price-list-2col-dense-right-aligned | **6** |
| **C** no table at all | no `<w:tbl>` in the document | 70_magazine_drop_cap_photo_caption | **1** |

A class that is three mechanisms is three classes, and the largest one is A (14), not the class as named.

## 3. Why A and B cannot be the same fix

**A.** In a ruled row Google lays `declared w:trHeight + the top/bottom border pair`; LibreOffice lays
`max(declared, content + pair)`. The pair is 0.75 pt at `sz=3`, so on 303_discharge_summary (5 rows,
15.00 pt page pitch) rows 2-5 sit 0.75/1.50/2.25/3.00 pt low and the tail runs leave tolerance
(`worst_dy 3.1`, `_tol(8) = 2.8`). Subtracting the pair from the declaration was tried and measured
refused on 30 Nov (`PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch`, `ATTEMPTS.json:897`: 5 of 6 solo-18
documents worse in LibreOffice, 0 better) - because the declaration that is right for Google is exactly
0.75 pt wrong for LibreOffice, and no single number is right for both. The only escape is to stop
declaring the pair: write the horizontal sides `nil` and let the existing shape pass draw each rule at its
own measured `rowEdge`. `DocxWriter.borders()` already supports both owners per side (`sideDrawn[]`), so
the change is a policy flip plus the height arithmetic that reads it (`ruleTwHere`).

**B.** No pair is charged at all, so the A argument does not apply. 72_bank_statement already declares
`w:trHeight 340` = 17.00 pt against a 17.00 pt page pitch and still reads `med_dy -1.0, worst_dy 3.5`.

## 4. The B hypothesis was tested in Google and REFUTED

**Hypothesis.** `cellPlaced` (`DocxWriter.java` 6915-6919) caps the requested `w:before` at
`min(rowHeightTw, contentTwHere) - boxTw`, which holds the cell baseline at `0.8*box + (content - box)`
regardless of the baseline the PDF actually drew. The proposed change was to cap at the descent instead of
the whole box - `content - (1 - LINE_BASE)*box`, which is 0.8*box more room and still ends the descent
exactly on the row's foot - guarded to `ruleTwHere == 0` so ruled rows stayed byte-identical.

**Prediction, written before the run:** on 72_bank_statement, `med_dy -1.0 -> within ±0.3`,
`worst_dy 3.5 -> <= 1.0`, and the document goes 42/42. On 74_balance_sheet, `worst_dy 4.6 -> <= 1.5`.
On bus-timetable and price-list, no change (they are off the 15-twip ladder).

**Result, measured in Google Docs, not LibreOffice.** All six B documents were converted, uploaded,
converted to a Google Doc, exported as PDF and scored with `verify_google.py`:

| document | before (engine a05b20) | after (engine a2b8d6) | 18_displacement |
|:--|:--|:--|:--|
| 72_bank_statement_no_rules_right_amounts | 41/42, med_dy -1.0, worst_dy 3.5 | 41/42, med_dy -1.0, worst_dy 3.5 | still fails |
| 74_balance_sheet_indented_subitems | 41/42 | 41/42 | still fails |
| bus-timetable-station-left-times-right | 41/42 | 41/42 | still fails |
| price-list-2col-dense-right-aligned | 41/42 | 41/42 | still fails |
| 71_invoice_space_aligned_no_rules | 41/42 | 41/42 | still fails |
| 403_crossword_puzzle | 41/42 | 41/42 | still fails |

**All six are identical to the tenth of a point, on every one of the 663 matched runs.** 72: `med_dy -1.0`,
`worst_dy 3.5`, 80 runs, before and after. 74: `1.5 / 4.6`, 54 runs. bus-timetable: `4.2 / 5.9`, 177.
price-list: `5.8 / 8.8`, 253. 71_invoice: `2.9 / 26.3`, 72. 403_crossword: `-7.7 / 10.6`, 27.

That is not a small effect; it is no effect, and a result that exact says one of two things: `capTw` never
bound on these pages (the requested `beforeTw` was already under the old cap), or the branch never ran at
all. Both have the same consequence for the next run: **`capTw` is not the cause of the unruled-row
displacement**, and the baseline is held by something above it - the `wantPt <= roomPt` guard at 6911, the
`cellSz` gate above it, or the row's own `rowLineTw`. A cap that never binds cannot be the cause.

The patch was reverted. `regress.py --check` passes on the reverted tree.

## 5. What the next run should take from this

- The number to choose on for this construct is **21**, and the branch worth the slot is **A, 14
  documents**, not B.
- A's patch is a *policy* change with a wide blast radius (every ruled table in the corpus) and it must be
  measured on the whole corpus in Google, not on six documents. Do not start it inside a 90-minute slot
  that also has to score 213 documents; the scoring alone is ~12 minutes at the measured 5 s/document and
  the Google re-measure is a separate ~40.
- B is not dead, but the mechanism is *not* the cap. The next measurement to make is the one this run did
  not make: dump, for 72's worst page, the requested `beforeTw`, the applied `capTw`, and the resulting
  baseline for each cell, and see which of the three differs from the PDF's own baseline. One document,
  no patch, ten minutes.
- C (one document, no table) is not this construct at all and should be reclassified out of it.
