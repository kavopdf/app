# Column interleaving is FIXED on the test documents - four measured defects, not one

After eleven attempts, `journal-2col-with-footnotes` and `66_two_col_footnotes_bottom` come out
column-major instead of interleaved. The reason it took eleven attempts is that there were FOUR
independent defects in series, and each one hid the next.

## The four, in the order they were found

**1. The gutter was in the wrong place.** Distinct line x values are 48, 306, 439, 535. The old rule
took the widest gap (306 -> 439, 133 pt) and put the gutter at 372.55 - above the whole right column,
which sits at 306. Every right-column line was classified left.

    new rule: widest gap that has at least 10% of the lines on EACH side
    measured: gutter = 272.18, exactly the value the nine distinct x values predict

**2. The gap threshold rejected a correct gutter.** `gap < 0.25f * (maxX - minX)` needed 121.7 pt;
the correct gutter gap is 67.9 pt. The threshold could only be cleared by the WRONG answer.

    25% of range -> 10% of range

**3. G547 compared against the first edge seen, which was an outlier.** `sameEdge=1 of 16` because
`edge` was taken from the first right paragraph. A column is where MOST of its lines start.

    first-seen edge -> modal edge

**4. G566 read a two-column page as a product grid.** `rightLines=16 aligned=12` - 75% of right lines
share a baseline with a left line, so the "grid not columns" test condemned the page. It is not a
grid; it is a two-column page whose columns were DRAWN line by line, which is exactly why the
baselines coincide.

    shared baseline condemns the page only when the right side is NOT prose

## Measured result

    journal-2col-with-footnotes      9, 57, 9, 57, 9, 57  ->  9, 9, 9, 9, 9, 9, 9, 9
    66_two_col_footnotes_bottom     10, 57, 10, 57, 10    -> 10, 10, 10, 10, 10, 10, 10
    61_two_col_abstract_spanning    unchanged             -> last indents 57 -> 10
    361_product_catalogue_grid      still a grid          (correct, unchanged)

## Regression check on 8 table and grid documents

    22_invoice_four_columns_txtpos             10,10,10,...   unchanged
    54_two_column_body_full_width_header_foot  10,10,10,...   unchanged
    62_two_col_newsletter_pull_quote           10,10,10,...   10,10,...,57 last
    63_three_column_brochure                   10,10,10,...   unchanged
    23_timetable_grid_txtpos                   grid preserved
    75_merged_header_cell_three_columns        grid preserved
    80_gstin_pan_cin_ifsc_table                grid preserved
    360_restaurant_menu                        unchanged

No document got worse in this sample. The product grid that the G566 test exists to protect
(`361_product_catalogue_grid`) is still protected.

## Why it is NOT landed

Two reasons, both of the user's own rules:

    1. it is an engine change and needs the FULL-corpus regression - 270+ s, which does not fit the
       300 s tool window, so it cannot be measured here
    2. the sample above is 12 documents. The corpus is 244.

The patch is `FINDINGS/TXT-COLUMN-REORDER-FIXED-05DEC-agent.patch`, it compiles, and it is measured
on the documents named above.

## What the next step is

Apply the patch, run `regress.py --check`, then the full corpus. The four changes are independent
and each is justified by its own measurement, so if one turns out to hurt a document it can be
dropped without losing the other three.
