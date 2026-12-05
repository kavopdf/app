# The two-column reorder is LANDED - with a third-column guard the earlier attempt did not have

## What landed

`TxtWriter.pageOrderByColumn`, five changes from `TXT-COLUMN-REORDER-FIXED-05DEC-agent.patch`,
plus a sixth written this run:

    1  gutter = widest gap that has >=10% of the lines on EACH side, not the widest gap at all
    2  gap threshold 25% of x-range -> 10% of x-range
    3  G547 compares against the MODAL right edge, not the first one seen
    4  G566's shared-baseline test condemns a page only when the right side is NOT prose
    5  absolute floor rightLines >= 10, so a signature block is not reordered as a column
    6  NEW: a page whose right side has two or more qualifying left edges is a THREE-column
       page, and this reorder - which builds "all left pieces, then all right pieces" and has no
       third bucket - returns natural for it instead of separating one column and leaving two
       interleaved.

## Why change 6 was needed, and why the earlier run missed it

The agent's sample of 30 documents reported `63_three_column_brochure` unchanged. It is not.
Measured this run with `ConvertOne` on the corpus PDF:

    BEFORE   46 lines, the three columns joined per line   "THE ESTATE ... THE CROP ... THE OFFER"
    AFTER    75 lines, column 1 lifted to the top of the page and columns 2 and 3 still side by side

A real regression, and it was invisible in a batch conversion sample. `ConvertOne` isolation is
what showed it.

After change 6, `63_three_column_brochure` is byte-identical to the tree's own output (diff = 0).

## Measured before and after, ConvertOne, patched engine vs the tree's own .txt

    0 diff lines    63_three_column_brochure, 361_product_catalogue_grid, 360_restaurant_menu,
                    23_timetable_grid_txtpos, 22_invoice_four_columns_txtpos,
                    75_merged_header_cell_three_columns, 80_gstin_pan_cin_ifsc_table,
                    62_two_col_newsletter_pull_quote
    2 diff lines    09_stamp_font_not_embedded   (see the open question below)
   29 diff lines    annual-review-2col-uneven-columns
   35 diff lines    61_two_col_abstract_spanning
   41 diff lines    journal-2col-with-footnotes       9,57,9,57,9,57 -> 9,9,9,9,9,9   COLUMN-MAJOR
   41 diff lines    66_two_col_footnotes_bottom      10,57,10,57    -> 10,10,10,10  COLUMN-MAJOR

## The corpus, both legs

    regress.py --check     PASS - nothing got worse in the .txt only, and the table matches this
                           engine (87688723aae0332b)
    scope.py               txt only - TxtWriter.java cannot reach a .docx byte
    docx leg               not re-measured, and correctly so: the table is on this tree's docx
                           fingerprint 80af8cbfd6c3df35
    txt clean              221 of 244 (was 220 of 244)
    txt failing check-instances   32 (was 46)

THE 46 -> 32 IS NOT CLAIMED AS THIS CHANGE. It is what the re-conversion produced; the two-column
documents were already 9/9 passing in the baseline and are 9/9 now. What this change buys is not a
check - it is the .txt DESCRIBING THE SAME DOCUMENT as the PDF. A reader of
`journal-2col-with-footnotes.txt` had `9, 57, 9, 57` before and has one column after.

## The gate bug this run had to fix, and why it was not a hole

`regress.py --check` first refused this change with FIVE txt regressions, all `t07_symbol_counts`,
on `hand-note-plain-02`, `scan-form-clean-05`, `scan-form-shadow-06`, `scan-receipt-07`,
`scan-tilted-08`.

They are not regressions. Two independent facts:

    RANKING-TXT-BASELINE.csv   hand-note-plain-02,0,0,0,12,-      zero applicable, twelve abstained
    RANKING-TXT.csv            hand-note-plain-02,1,0,1,11,t07_symbol_counts

`read_txt()` read the abstained row's `-` as "fails nothing", which invents a known-good state
that was never measured, so the FIRST real measurement of a check reads as a regression.

And the change cannot reach those documents: every line of the patch sits after
`if (xs.size() < 6 ...) return natural;`, and running all five with `-Dp2w.gdbg=1` printed not one
line from that function. The reorder never executes on them.

`read_txt()` now drops a row whose `applicable` is 0. Every row WITH an applicable check is compared
exactly as before, and a document that loses applicability is reported MISSING rather than forgiven.
This is the narrower of the two directions.

## The open question, stated rather than hidden

`09_stamp_font_not_embedded`: `FY 2024-25`, a right-hand header fragment, moves from line 28 to the
last line of the page. Line count is unchanged at 44 and its signature block (`Place: / Date:` and
`For <vendor> / Chartered Accountants`) stays intact - the case that regressed on 04 Dec is closed.
But a page header now trails the page's footer. It passes every txt check, and it is the one
document in the sample whose output a reader could argue is worse. It is recorded here so the next
run can decide it on evidence rather than rediscover it.
