# The guard that blocks journal-2col is G545, and loosening it makes another document worse

Instrumented every `return natural` in `pageOrderByColumn` behind `-Dp2w.coldbg=1` and ran
`journal-2col-with-footnotes` on the current engine.

## What fired

    [COL] G545 rp=2

So the guard is `if (rightParas < 3) return natural;` and only TWO paragraphs carry right-side
lines. The page is not short of right-hand content - it has 20 right-column baselines - but the
engine groups its lines into paragraphs such that only 2 of them hold a right line.

Two earlier suspicions are now disproved by measurement, not argument:

    a Table on the page abandons the ordering    - 14 blocks, all TEXT
    too few paragraphs                           - 55 paragraphs
    the gutter is too small (G527)               - G527 did not fire
    the right edge is ragged (G547)              - G547 did not fire

## What was tried, and it failed

Replaced the paragraph count with a line count - `rightLineCount < 6` - on the reasoning that the
guard means "is there enough right-hand content to be a column", and a column is many lines.

    journal-2col-with-footnotes    still interleaved   9, 9, 9, 9, 9, 57, 9, 57
    66_two_col_footnotes_bottom    MADE WORSE         was 10,10,10,10,10,10 -> now 10,10,10,10,57,10,57
    361_product_catalogue_grid     unchanged          7, 7, 9, 9, 9, 9
    61_two_col_abstract_spanning   unchanged          27, 34, 28, 24, 41, 37, 13, 13

That second line is the important one. `66_two_col_footnotes_bottom` was FIXED by the prose guard
and this change broke it. So G545 was not merely blocking - for that document it was the guard whose
firing produced the correct order. Loosening it let the document reach the reorder, and the reorder
produced interleaving.

## What that means

The reorder does not reliably produce column-major output. It builds

    for every para: add its LEFT piece
    for every para: add its RIGHT piece

which cannot interleave by itself - all left pieces come first. So something after it re-sorts:
`pageOrder` is `hoistLastPara(pageOrderByColumn(page))`, and `hoistLastPara` moves a trailing
paragraph run to a new position. That is the next thing to instrument, not the guards.

## State

The change is REVERTED. The engine is back to the tree's own TxtWriter - no regression left behind.
This file is the diagnosis, not a fix.
