# THE PHANTOM SLACK IS THE CELL-GAP SHAVE - MEASURED ON payslip-label-left-amount-right, 12 DEC relay

**Row:** `page-count:payslip-label-left-amount-right` (Google renders 2 pages for a 1-page source).
**No patch landed.** This is a located number, not an attempt: no tree change, so it is not
recorded in ATTEMPTS.json.

## What the model says (engine fd52b32025558764, in the tree)

    java -Dp2w.debugBudget=1 -Dp2w.debugFlow=1 ConvertOne corpus/payslip-label-left-amount-right.pdf

    BUDGET written=15365 flow=15365 extra=1323 pinned=3153 cellGrow=3706 budget=16836
    CELLGAP grow=3153 paid=3153 written=12212 extra=1323 budget=16836
    FLOW page=1 flowTw=12212 budgetTw=16836 overTw=-4624 needTw=15365
    pages=1

So the model, after the cell-gap shave, believes page 1 carries **13535 tw = 676.7 pt** of a
**16836 tw = 841.8 pt** sheet: **3301 tw (165 pt) of slack**, and therefore does not rewrite the page.

## What Google actually renders (live Drive round trip, 12 Dec 00:41 UTC)

    gverify.py --collect payslip-label-left-amount-right <exported pdf>
    REFUSED: rendered to 2 page(s), the source has 1
      page 2: 17 word(s), 1 drawing(s), 0 image(s)

Page geometry, exported PDF against the source PDF:

| | source | Google |
|---|---|---|
| last text ink on page 1 | 769.8 pt | **841.3 pt** (paper is 841.9) |
| content on page 2 | - | the one line "This is a system generated pay slip ..." at y 57.6-70.3 |

Page 1 in Google is full to the bottom of the paper, so the last line is pushed over. The model
says that page had 165 pt spare. **The model is 164.6 pt low on a page it calls fitting.**

## The two numbers that matter

    slack the model believes it has (post-shave)      3301 tw = 165.0 pt
    height the cell-gap shave "paid" on this page     3153 tw = 157.6 pt

They are 7.4 pt apart. The phantom slack IS the shave's payment: the page's Google height is
credited with 3153 twips the renderer did not give back.

Two explanations remain, and they are distinguished by ONE more round trip, not by reading code:

1. **The shave is not honoured in Google on this document.** The 12 Dec finding that the credit is
   legitimate was measured on `76_devanagari_table` by comparing a cell's `w:before` at 0 against
   300 twips. That proves Google charges a cell's before - it does not prove a 3153-tw reduction
   spread over ~90 paragraphs lands where the model thinks.
2. **`writtenTw` misses ~165 pt of cell content on this page.** The charge is only made in the two
   flow writers (`DocxWriter.java:5163`, `:6094`); the two cell writers (`:9121`, `:9426`) charge
   no `googleLineExcessTw` at all - the table instead charges a lump `cellGrowTw` (3706 here) whose
   pinned part is 3153. `extra=1323` is about 6 lines, against ~21 table rows, so the per-line charge
   is not covering the cells; whether `cellGrowTw` covers what the per-line charge does not is the
   open question, and it is the question explanation 2 asks.

The discriminating probe: build this one document with the cell-gap shave disabled
(`shaveTableGaps` returning 0), push it through Drive, and compare page 1's last ink. If it stays
at ~841 pt, the shave was never paying and explanation 1 holds and the credit must be withdrawn.
If it moves to ~683 pt, the shave is real and explanation 2 is where the 165 pt lives.

## Why this matters for the class

`payslip`, `price-list-2col-dense-right-aligned`, `price-list-right-aligned-amounts`,
`bus-timetable-station-left-times-right` and `itr-computation-with-slab-table` are all tab-run,
table-heavy, one-page sources refused at 2 pages. A 165 pt under-count on a page whose paper is
841.9 pt is 20 percent of the sheet - enough to be the whole defect for the whole family, and it is
the first number on this class that is not an estimate.
