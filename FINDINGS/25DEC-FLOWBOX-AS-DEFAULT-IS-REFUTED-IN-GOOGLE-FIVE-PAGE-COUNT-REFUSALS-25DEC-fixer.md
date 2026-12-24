# 25 Dec — `defect-group:colour`, attempt 3 of 6: the flow-box arm as a DEFAULT, refuted in Google

Engine at the start and the end: `f909929be1cbc03c`. Arm engine: `f83245aeee3fd56e` (reverted).

## What was tried

The 24 Dec attempt 1 (`FINDINGS/defect-group-colour-24DEC-FLOWBOX-ARM-CLEARS-ONE-DOCUMENT-AND-LOSES-ONE-LO-CHECK-24DEC-fixer.md`)
routed `DocxWriter.anchorBox()` into `flowFromBox()` behind `-Dp2w.flowBox`, measured 5 of 244 moved
documents, and reverted on ONE LibreOffice loss (admit-card `59_shape_anchor`).

OWNERSHIP.md 4t says a LibreOffice regression is ALLOWED when Google improved on the same document,
and on admit-card Google went 42/47 -> 43/47. So the arm was re-made here as the DEFAULT (no
property gate), with a `ThreadLocal FLOWBOX_IN` recursion guard - `flowFromBox`'s own gap rule calls
back into `anchorBox`, and without the guard the two recurse until the stack dies (24 Dec attempt 2
measured 23 of 244 documents dying with StackOverflowError).

## Measured

* built 7 s; corpus converted 244/244 in 4.1 min (6 workers), engine `f83245aeee3fd56e`.
* `word/document.xml` sha256 vs HEAD: **22 of 244 moved** - not the 5 attempt 1 reported. The 24 Dec
  attempt-2 note already said the 5 was wrong; this is the count for the arm without `flowBoxShape`.
* **Google**, all 22, `gcheck.py --tag p2w-flowbox-25dec --suffix fb25 --jobs 4` -> measured 17 of
  22, **5 refused-or-failed**. The five are PAGE-COUNT REFUSALS:

| document | pages rendered | pages in the source |
|---|---:|---:|
| `322_mutual_fund_factsheet` | 2 | 1 |
| `330_cad_drawing_sheet` | 2 | 1 |
| `400_comic_page_speech_bubbles` | 2 | 1 |
| `magazine-2col-pullquote-spanning` | 2 | 1 |
| `Prakashan_Print_Fidelity_Handbook` | 11 | 10 |

That takes the Google refusal count from **0 to 5**, and Stage A says refusals are zero before
anything else. It is not landable on that ground alone.

Of the 17 scored: **`20_numbered_list_separate_column_txtpos` 36/42 -> 42/42 CLEAN** (the one clean
document the arm buys), and gains on 323_credit_card_statement 11 -> 5, 311_fir_police_form 5 -> 3,
331_pid_diagram 9 -> 7, 65_two_col 8 -> 6, 66_two_col 7 -> 6, 69_two_col 11 -> 9, 80_gstin 7 -> 6,
admit-card 5 -> 4, gst-invoice-horizontal 7 -> 6, policy-2col 10 -> 7. Two Google losses:
`Account_Opening_Form_Fillable_filled` 23 -> 24 (`46_text_crossing_rule`) and `eq-matrix-05`
11 -> 12 (`26_text_overlap`).

* **LibreOffice**, all 22 (`gverify.py --lo <name>`): 10 worse, 5 better, 7 unchanged.
  Worse: 311_fir_police_form, 330_cad_drawing_sheet, 400_comic_page_speech_bubbles,
  80_gstin_pan_cin_ifsc_table, Prakashan_Print_Fidelity_Handbook, admit-card,
  gst-invoice-horizontal-rules-only, legal-lineno-table-04, magazine-2col-pullquote-spanning,
  policy-2col-spanning-section-heading.
  Better: 322, 323, 65, 66, 69.
* `regress.py --check`: **REFUSED**.

## What it proves

Routing anchored boxes into flow text is not a corpus-safe lever. The anchored box's geometry is
what holds the page count for five documents: once the text is a flow line the page count moves and
Google refuses the document outright. Any flow-box arm must either keep the box (the 24 Dec attempt 2
`flowBoxShape` half) or gate on a structural condition that excludes those five.

And the 24 Dec attempt-1 sentence "NO GOOGLE REGRESSION" was measured on 5 of the 22 documents the
arm actually moves; it missed all five refusals.

## Reverted

Engine source restored, rebuilt (`f909929be1cbc03c`), corpus reconverted (4.3 min), the Google and
LibreOffice stores restored from HEAD. Release `p2w-flowbox-25dec` keeps the 22 arm `.docx` assets
as the only surviving copy of the bytes these numbers describe.
