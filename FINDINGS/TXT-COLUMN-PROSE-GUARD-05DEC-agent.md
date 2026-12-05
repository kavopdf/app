# The column-interleaving guard is a baseline test, and a two-column page fails it

## The measured cause

`pageOrderByColumn` refuses to reorder when the right-hand side shares baselines with the left,
because a product grid's cells sit on the same baselines as its left cells. That guard is right for
a grid and wrong for a page whose two columns are drawn line by line.

Measured on `journal-2col-with-footnotes`, page 1:

    left words 536   right words 168
    left baselines 56   right baselines 20   SHARED 15   (0.75 of the right side)

So 75% of the right column's baselines are shared, the guard fires, and the page comes out
interleaved `9, 57, 9, 57`.

Two earlier suspicions were wrong and are worth recording:

    "a Table on the page abandons the ordering"  - the page has 14 blocks, all TEXT, no table
    "the page has too few paragraphs"            - it has 55

## What was tried and what it did

A prose test on the right column - several words per line, mostly letters - replacing the blunt
baseline guard. Patch: `TXT-COLUMN-PROSE-GUARD-05DEC-agent.patch`.

    journal-2col-with-footnotes      STILL INTERLEAVED   9, 9, 9, 9, 9, 57, 9, 57, ...
    61_two_col_abstract_spanning     partly ordered      27, 34, 28, 24, 41, 37, 13, 13, ...
    66_two_col_footnotes_bottom      FIXED              10, 10, 10, 10, 10, 10, 10, 10
    361_product_catalogue_grid       still a grid       7, 7, 9, 9, 9, 9, 9, 9

So the prose guard is the right idea - it fixes `66_two_col_footnotes_bottom` and leaves the product
grid alone - but `journal-2col` still interleaves, so a second guard upstream is still returning
the natural order for it. The next attempt must find which one.

## Why it is not landed

An engine change cannot be committed without a full-corpus regression, and that does not fit one
300-second call. The patch is saved and applies clean. It is a lead, not a fix.
