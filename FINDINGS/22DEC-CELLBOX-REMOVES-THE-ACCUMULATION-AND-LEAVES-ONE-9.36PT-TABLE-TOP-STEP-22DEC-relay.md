# THE CELL-BOX ARM REMOVES THE ACCUMULATION AND LEAVES ONE 9.36 PT STEP AT THE TABLE TOP

Attempt 5 on `regression:22_invoice_four_columns_txtpos`, pending row 1. Reverted - it does not
clear `18_displacement`. Patch kept at
`FINDINGS/22DEC-CELLBOX-PITCH-INVARIANT-NOT-LANDED-22DEC-relay.patch`, default OFF
(`-Dp2w.cellbox=1`), because what it produced is the measurement the 20 Dec finding asked for and
the next run should not have to rebuild it to read it.

## The construct

A cell paragraph is written `w:before=B w:line=L w:lineRule="exact"`. Every reader that honours
exact - Word, LibreOffice, this engine's own model - lays `B + L`. Google Docs does not implement
exact: it lays the face's own box and charges `w:before` on top, so the pitch becomes `B + r*size`.
Measured 13 Dec and again 16 Dec: **Times New Roman 1.1500, Liberation Serif 1.1517, Arial 1.1500,
Liberation Sans 1.1500.**

`22_invoice_four_columns_txtpos` writes all 16 rows `before=190 line=190` against `trHeight=380`:
pitch 19.00 pt, and Google lays `9.50 + 1.15 x 9.00 = 19.85 pt`. The 0.85 pt is charged once per
row and accumulates.

**The substitution, not a dose:** `L' = r*size`, `B' = (B+L) - L'`. An exact-honouring reader lays
`B' + L' = B + L`; Google lays `B' + r*size = B' + L' = B + L`. The pitch is identical in all three
and only the split moves. That is why this arm cannot move LibreOffice - unlike every one-em-constant
arm refuted on 16 Dec, which changed the pitch for the readers that were already right.

Applied to 56 of the document's 59 exact spacings (`190/190` -> `173/207`); the pitch census is
unchanged: `380` x40, `346` x8, `324` x4, `333` x4 before and after.

## Measured, Google, before and after

Source `22_invoice_four_columns_txtpos.pdf`, one page, 71 text lines. Renders through
`gmeasure.py --drive` into the experiment folder, displacement by `gdisp.py`.

| | HEAD | cellbox |
|---|---:|---:|
| lines matched | 71 of 71 | 71 of 71 |
| missing | 0 | 0 |
| mean abs(dy) | 15.40 (store `med_dy`) | **10.01** |
| median abs(dy) | 15.40 | **11.23** |
| max abs(dy) | 42.50 (store `worst_dy`) | **16.48** |
| `n_out` | 63 of 71 | still out |

Page count 1 -> 1 in both. Content band 758.5 pt source against 756.8 pt Google.

**The accumulation is gone and the residual is one step.** Per-line dy in document order, cellbox
render:

    pre-table    -0.06  +0.73  +0.36  +0.94  +1.28  +1.28  +2.12   <- correct
    header row   +2.12  +2.12  +2.12  +3.83
    first item   +11.48 +11.48 +11.48 +11.48                      <- THE STEP, +9.36
    items 2..10  +11.48 +11.48 +11.23 +11.23 +11.23 ... +11.73     <- FLAT, no accumulation
    totals       +16.48 +16.18 +15.43 +14.23
    signature    +11.92 +12.26 +6.29
    running foot -5.12  -3.41

Row-to-row pitch is now **exactly 19.00 pt**, matching the source's 19.00 pt, for every item row.
The single defect left is the gap from the header row to the first item: **source 21.67 pt, render
31.03 pt, +9.36 pt.** This is the "+7.07 pt step at the table top" the 20 Dec sub-agent finding
named on `table-with-no-header-row`, now measured at its true size on a second document, and it is
the whole of what remains here: every out-run below it is that one step carried down unchanged.

## Why it is not landed

`18_displacement` tolerance on 9 pt text is `clamp(0.35*9, 1.5, 4.5) = 3.15 pt`. A residual of
11.23 pt median is not a near miss; the check still fails and the document is still not clean. By
the rule that a row closes only by a landing attempt or by attempts that prove it cannot, this is
the fifth attempt and the row is now SKIPPED at 5 of 5.

## What the next run should do

Measure the +9.36 pt, in this order, on the docx this patch emits:

1. **The header row's own height.** Every row in the table is `trHeight 380 atLeast` with cells at
   pitch 380, yet the header row occupies 31.03 pt in Google against a 21.67 pt source gap. A row
   held at `atLeast` is laid at `max(trHeight, content)`, so the header's content is what is 9.36 pt
   over. Read its cell paragraphs, not the row.
2. **The empty spacer paragraph immediately before the table** - `<w:spacing ... w:before="92"
   w:line="41" w:lineRule="exact"/>` with `w:sz w:val="2"` written **only in `w:pPr/w:rPr`**, no
   run. Pitch 6.65 pt. A reader that sizes a paragraph from its paragraph mark gets 6.65 pt; a
   reader that ignores `w:pPr/w:rPr` and takes the style's size gets a full body line. That
   paragraph is the last thing before the table and the step starts at the table's first row.

Test 2 first: it is one attribute, it is inside the same gated post-pass, and if the reader is
ignoring `w:pPr/w:rPr/w:sz` it would put ~9-13 pt exactly where the step is.

## Not re-measured

The LibreOffice leg of this document was not re-measured on the patch. It does not need to be for
the revert - nothing landed - but a run that lands this construct must measure it, because the
claim that the pitch is invariant for LibreOffice is arithmetic about `before+line`, not a
measurement of an LO render.

## Three attempts this run, all measured in Google, all reverted

| # | document | construct | median abs(dy) | max abs(dy) | cleared |
|---|---|---|---:|---:|---|
| 5 | `22_invoice_four_columns_txtpos` | cellbox | 15.40 -> **11.23** | 42.50 -> **16.48** | no |
| 6 | `22_invoice_four_columns_txtpos` | cellbox + spacerun | 11.23 (identical) | 16.48 (identical) | no - **refuted** |
| 7 | `362_price_list_dense` | cellbox | 7.70 -> **4.64** | 11.10 -> **9.47** | no |
| 8 | `52_one_cm_margin_wide_body` | cellbox | 8.00 -> **6.17** | 10.30 -> **8.10** | no |
| 9 | `02_stamp_rotated_15deg_upleft` | cellbox | 27.90 -> **24.45** | 183.60 -> **27.56** | no |

Attempt 6 is the clean negative result: giving every empty spacer paragraph a run carrying its own
`w:sz` changed **nothing** - the Google export was byte-identical to attempt 5's on every metric.
Google already honours the paragraph mark. The 9.36 pt table-top step is **not** the spacer, and the
first candidate named above is therefore spent.

Attempts 7-9 say the arm generalises: four documents, four improvements, no clear, and
`02_stamp_rotated_15deg_upleft` loses 156 pt of its worst displacement (183.60 -> 27.56) - the
largest single move any attempt made this run, though it still carries four other failing checks.

The residual after this arm is a **constant, not a slope**, on every document measured. That is the
shape of the problem that is left: one placement at the top of each table, not a per-row charge.
