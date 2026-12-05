# The column fix as shipped regresses 10 documents - measured, not argued

Landed nothing. The patch in `TXT-COLUMN-REORDER-FIXED-05DEC-agent.patch` applies clean and does fix
what it claims, but it breaks row integrity on ten other documents. Numbers below.

## Why the previous claim did not catch it

`LAND-THIS-COLUMN-FIX` was measured on INDENT SEQUENCES and on a 30-document stamp set. The gate that
decides whether a commit may land is `txt-gate/regress-txt-gate.sh`, whose first metric is ROW
INTEGRITY - does a row the page drew arrive as one .txt line. A column reorder that is right about the
indent can still split a full-width header into two lines, and that is what happened.

## The control that had to be run first

`txt-gate/baseline.json` (committed 05 Dec 12:39) is STALE for this pod: measured against it, the
UNPATCHED tree reports 176 of 244 documents regressed, all on `[t02] population` and `rows`.
So the shipped baseline cannot judge this patch. The only valid comparison is patched-vs-HEAD built
from the same tree on the same pod, which is what follows.

## Measured, full corpus, patched vs HEAD (same pod, same corpus, same build)

    documents whose .txt changed at all     11 of 244
    regressed on row integrity              10
    improved on row integrity                0
    gate verdict                            FAIL

    17_three_column_widths_txtpos               rows 12/19 ->  7/19
    48_form_coloured_border_coloured_values     rows 19/19 ->  5/19
    54_two_column_body_full_width_header_footer rows  6/17 ->  5/17
    61_two_col_abstract_spanning                rows 20/29 -> 19/29
    63_three_column_brochure                    rows 10/16 ->  0/16
    66_two_col_footnotes_bottom                 rows 13/21 -> 11/21
    annual-review-2col-uneven-columns           rows 26/34 -> 24/34
    journal-2col-with-footnotes                 rows 45/57 -> 44/57
    legal-pleading-us-01                        rows  9/56 ->  7/56
    newspaper-2col-fullwidth-headline           rows 22/41 -> 20/41

## The discriminator the patch was missing

Debug (`-Dp2w.gdbg=1`) on those eleven documents, `[RL]` line:

    aligned/rightLines on the ten that regress   0.91 - 1.00   (23/23, 14/15, 12/13, 10/11, 29/29)
    aligned/rightLines on journal-2col           0.75         (12/16)

Every right line sitting on a left line's baseline is a ROW - a table row, a form's label/value pair,
a running header or footer. journal-2col is the only one where the right side is genuinely an
independent flow, and it is the only one below 0.85.

## The change that was tested on top

    if (aligned > 0.85f * rightLines) return natural;

Measured on the same eleven documents:

    seven of the ten regressions GONE, back to their HEAD row counts exactly
    17_three_column 12/19, 48_form 19/19, 54_two_col 6/17, 61_two_col 20/29,
    63_three_col 10/16, 66_two_col 13/21, legal-pleading 9/56, one-page-rotated 17/30

    still worse:  annual-review-2col 26 -> 24, newspaper-2col 22 -> 20, journal-2col 45 -> 44

And the intended fix still holds:

    journal-2col-with-footnotes indents   HEAD    9,9,9,9,9,57,9,57,9,57,9,57
                                          patched 9,9,9,9,9, 9,9, 9,9, 9,9, 9,9

## Why it was still not landed

Three documents remain worse, and every one of the three loses a FULL-WIDTH line, not a column line:

    journal-2col   y54.2   JOURNAL OF DOCUMENT ENGINEERING VOL. 41, NO. 2, PP. 118-131, 2026
    annual-review  y57.4   KAVERI MILLS LIMITED CIN L17111TN1948PLC000412
    newspaper      y45.7   VOL. CXII - No. 47 MUMBAI - TUESDAY, 3 NOVEMBER 2026 - 16 PAGES

A line that spans ACROSS the gutter belongs to neither column and must be left in place. The reorder
has no such test, so it splits them. That is the sixth defect, it is independent of the other five,
and it is the next change to make:

    a line whose x < gutter and whose right edge > gutter is excluded from both sides and emitted
    in natural order, on its own row, at its own indent

With that test the three remaining losses have no cause left. Until it is measured, this patch does
not land - `regress.py --check` and the txt gate both refuse it, correctly.

## What is proven and can be reused

    the five changes ARE individually correct about the gutter, the threshold, the modal edge,
      the prose test and the absolute floor - journal-2col's 9,57 alternation is gone
    the 0.85 aligned rule recovers 7 documents and costs none
    the shipped txt-gate baseline is stale and must be re-recorded before it can judge anything
