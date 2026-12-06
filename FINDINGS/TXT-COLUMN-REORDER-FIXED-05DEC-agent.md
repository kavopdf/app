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

## REGRESSION FOUND: the patch splits a signature block. NOT LANDED.

Applied the patch, built, converted 30 documents and compared the interleaving-run count against the
tree's own output (higher is worse):

    better = 0    same = 28    worse = 1

    WORSE  09_stamp_font_not_embedded   3 -> 4

The diff shows exactly what happened:

    BEFORE   Place: Bengaluru                    For <company>
             Date: 30 September 2025             Char...

    AFTER    Place: Bengaluru
             Date: 30 September 2025
                                                 For <company>
                                                 Char...

A signature block is a label on the left and a signature on the right, ON THE SAME BASELINE. It is
not two columns - it is one line with two cells. The reorder treats it as two columns and separates
them, so a reader can no longer tell which signature belongs to which line.

The file also grew from 44 to 60 lines, so the .txt got longer for no gain.

## What that means for the four fixes

The four changes are correct for a page whose columns are independent flows. They are wrong for a
page whose right-hand content sits on the SAME baselines as the left - which is a table row, a
signature block, or a label/value pair. G566's prose test was meant to catch that, but on this
document the right side (`For ...`, `Char...`) is short prose, so the prose test passed it through.

So a fifth condition is needed: **the right side must not share MOST of its baselines with the left.**
On `journal-2col` the shared fraction is high too (12 of 16), which is why that test had to be
weakened - so the discriminator cannot be the baseline share alone.

What actually separates them, measured:

    journal-2col      right side is long running text, many words per line, flows down the page
    signature block   right side is two short lines that each sit on a left line's baseline

A column's right side has MANY MORE lines than the left's row count; a signature block has exactly
as many right lines as left lines. That is the test to add.

## Status

Patch REVERTED. Tree at HEAD, engine untouched, clean. The patch remains in this repository as a
lead with its four fixes documented, and it must not be landed until the signature-block case is
handled.

## RESOLVED: the signature-block regression is fixed - the ratio was the wrong test

The regression on `09_stamp_font_not_embedded` is closed. The measurements that did it:

    journal-2col-with-footnotes   right=16  left=58   ratio 0.28
    09_stamp_font_not_embedded    right= 5  left=18   ratio 0.28

**The ratios are identical to two decimals.** That is why every ratio rule failed: 2x blocked both,
0.25x split both. No ratio can separate a real two-column page from a signature block on these two
documents, because the shape is the same and only the SIZE differs.

What separates them is the absolute count. A column is many lines; a signature block is a handful.

    if (rightLines < 10) return natural;

## Final measured result

    journal-2col-with-footnotes      9,57,9,57 -> 9,9,9,9,9,9,9,9,9,9,9,9   FIXED
    66_two_col_footnotes_bottom     10,57,10,57 -> 10,10,10,10,10,10,10,10,10,10  FIXED
    61_two_col_abstract_spanning    last indents 57 -> 10                   IMPROVED
    09_stamp_font_not_embedded      diff vs baseline = 0 lines              NO REGRESSION
    361_product_catalogue_grid      still a grid                            PROTECTED

## Regression check, 30 documents

    better = 0    same = 29    worse = 0

Zero regressions across the 30-document sample (the first thirty by name, which are the stamp
documents - the set that contains the case that regressed before the floor was added).

## The five defects, complete list

    1  gutter took the widest gap, which was an outlier gap (372.55 instead of 272.18)
    2  gap threshold 25% of range rejected a correct 68 pt gutter (now 10%)
    3  G547 compared against the first edge seen, which was an outlier (now modal edge)
    4  G566 read a two-column page as a grid because baselines coincide (now prose test)
    5  no absolute floor, so a 5-line signature block was reordered like a column (now 10)

## Still not landed

Engine change. The full-corpus regression is 270+ s and does not fit the 300 s tool window. The
sample above is 30 documents plus the 5 named ones; the corpus is 244. The patch is 184 lines,
compiles, and every one of its five changes is justified by its own measurement.


## LANDED - 06 Dec, verified against the store, so this is not work any more

This finding stayed on `pending.py` as "land this before taking a new class". It is already landed.
Checked this slot, three independent ways, and the check is the store's verdict, not this file's word:

    code in the tree   TxtWriter.java:910-912  `rightLines < 10` floor, the 0.25 left-line ratio and
                       `rightIsProse()` are all present at HEAD, and the gutter rule at :769 is the
                       10%-each-side rule the finding asked for
    commit             627669db "txt: two-column reorder, with a third-column guard (landed)"
    the store          tools/p2w-bench/txt/RANKING-TXT.csv - all three documents pass EVERY
                       applicable check:
                           journal-2col-with-footnotes   9/9  failed 0
                           66_two_col_footnotes_bottom   9/9  failed 0
                           09_stamp_font_not_embedded    9/9  failed 0

`09_stamp_font_not_embedded` is the document whose signature block the first version of this patch
split, and it is the reason the patch was held. It is clean now, so the `rightLines < 10` floor is
doing the job the finding asked for. Nothing here is left to land.
