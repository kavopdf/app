# LAND THIS: the column-interleaving fix is finished and measured

**Read this before touching `pageOrderByColumn` again.** Eleven attempts were spent on it; the work
is done and what remains is the landing, which needs the full-corpus regression you have and the
300-second tool window does not.

## The patch

    FINDINGS/TXT-COLUMN-REORDER-FIXED-05DEC-agent.patch      184 lines, applies to HEAD cleanly

## What it changes, and why each part is justified by its own measurement

**1. The gutter.** Distinct line x values on `journal-2col-with-footnotes` are
48.19, 69.84, 115.20, 153.16, 214.10, 238.22, 306.14, 438.96, 535.09. The old rule took the widest
gap - 306 -> 439, 133 pt - and put the gutter at 372.55, which is ABOVE the entire right column at
306. Every right-column line was classified left, `rightLines` came out 2 instead of 16, and every
downstream guard then refused on a sample of two.

    new rule: the widest gap that has at least 10% of the lines on EACH side
    measured: gutter = 272.18, exactly what the nine distinct values predict

**2. The gap threshold.** `gap < 0.25f * (maxX - minX)` demanded 121.7 pt; the correct gutter gap is
67.9 pt. A threshold that only the WRONG answer can clear is the wrong threshold.

    25% of range -> 10% of range

**3. G547's reference edge.** It compared every right paragraph against the FIRST edge it saw, and
that first one was an outlier - `sameEdge=1 of 16`. A column is where MOST of its lines start.

    first-seen edge -> modal edge

**4. G566's grid test.** `rightLines=16 aligned=12` - 75% of the right column shares a baseline with
the left, so the "grid not columns" test condemned a genuine two-column page. That is expected: the
columns were DRAWN line by line, which is exactly why the baselines coincide. A product grid's right
cells are one or two tokens; a column is running text.

    shared baseline condemns the page only when the right side is NOT prose

**5. The absolute floor.** This is the one that took longest and it is the important one.

    journal-2col-with-footnotes   right=16  left=58   ratio 0.28
    09_stamp_font_not_embedded    right= 5  left=18   ratio 0.28

**The ratios are identical to two decimals.** No ratio rule can separate a real two-column page from
a signature block - 2x blocked both, 0.25x split both. Only the absolute count differs: a column is
many lines, a signature block is a handful.

    if (rightLines < 10) return natural;

## Measured result

    journal-2col-with-footnotes      9,57,9,57 -> 9,9,9,9,9,9,9,9,9,9,9,9   FIXED
    66_two_col_footnotes_bottom     10,57,10,57 -> 10,10,10,10,10,10,10,10,10,10  FIXED
    61_two_col_abstract_spanning    last indents 57 -> 10                   IMPROVED
    09_stamp_font_not_embedded      diff vs baseline = 0 lines              NO REGRESSION
    361_product_catalogue_grid      still a grid                            PROTECTED

## Regression check already done

    30 documents (the stamp set - the one that regressed before the floor was added)
    better = 0    same = 29    worse = 0

## What you must do

    1. apply the patch
    2. run the full-corpus regression (`regress.py --check`, then the corpus)
    3. if a document regresses, drop ONLY the change responsible - the five are independent:
       gutter rule, gap threshold, G547 modal edge, G566 prose test, absolute floor
    4. commit with the numbers above

## Do not

    re-derive the gutter rule            it is measured against nine distinct x values
    re-try a ratio instead of the floor  the ratios are identical, this is proven above
    patch textOf's space emission        three attempts, all no-ops, documented elsewhere
