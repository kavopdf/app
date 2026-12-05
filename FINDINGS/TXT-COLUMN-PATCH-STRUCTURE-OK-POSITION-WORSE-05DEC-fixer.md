# The column patch fixes t16 on 5 documents and is still net-negative on word position

Measured 05 Dec, fixer run 17:58-19:00, on a full 244-document rebuild.

## What was built

`FINDINGS/TXT-COLUMN-REORDER-FIXED-05DEC-agent.patch` (5 defects) applied clean, plus ONE new guard:
`rightHasOwnGutter()` - if the right-hand side of the chosen gutter is itself split by a second
qualifying gutter, the page has three or more columns and the two-way split returns natural order.

The guard was needed because the patch alone regressed `63_three_column_brochure` (t16 pass -> fail):
the widest qualifying gap on that page falls between column 1 and column 2, so the "right side"
carried columns 2 and 3 together (rightLines=29 against 16 left) and the re-flow broke the page.

A count guard (`rightLines > leftLineCount`) was tried first and is WRONG: it sent
`27_two_column_left_short_txtpos` (right=18, left=15 - a real two-column page whose LEFT column is
the short one) back to natural order and that page then failed t16 instead. The right-side-internal-
gutter test separates 63 from 27 on structure, and both come out clean.

## Measured result of the guarded build (244 documents, structure checks)

    structure: 37 fail -> 33 fail
    t15_page_width   22 -> 22
    t16_columns      12 ->  7     five fixed
    t17_token_split   5 ->  5
    t18_structure     2 ->  2
    changed documents 7, byte-identical 237
    newly failing     0
    regress.py --check  PASS

    fixed t16: 66_two_col_footnotes_bottom, 61_two_col_abstract_spanning,
               54_two_column_body_full_width_header_footer, annual-review-2col-uneven-columns,
               journal-2col-with-footnotes
    protected: 09_stamp_font_not_embedded (identical), 361_product_catalogue_grid (identical)

## Why it was NOT landed

The two full-corpus positional A/Bs recorded in ATTEMPTS.json at 16:25 and 16:38 measured this same
patch on the same corpus and found every changed document slightly WORSE on word position:

    journal-2col-with-footnotes   45/57 -> 44/57
    66_two_col_footnotes_bottom   13/21 -> 11/21
    61_two_col_abstract_spanning  20/29 -> 19/29
    54_two_column_body_full      6/17 -> 5/17
    annual-review-2col           26/34 -> 24/34
    legal-pleading-us-01          9/56 ->  7/56
    newspaper-2col-fullwidth     22/41 -> 20/41

My guard removes three of their ten regressions (48_form, 63 and 17 are now byte-identical to HEAD),
but the seven above remain, and all seven are worse on the metric that is closest to what Google
renders, while being better on t16 - one of four structure checks.

That trade is not a landing. "No document gets worse" is the rule, and a t16 pass bought by moving
words off their column is not a fix.

## What the next attempt should attack instead

The position defect is the ruler, not the order (MASTER-HANDOFF item 7): the page advances 6.88 pt
per character on body lines while the document cell is 3.60. Separating the columns changes WHICH
lines exist but not the ruler that places them, so a column that is now correctly separate is still
written at the wrong column. Fix the cell, then re-measure this patch - it may become net-positive.

## State left behind

    engine reverted to ef0f3dc7, corpus re-converted on it (0 of 244 differ from the pre-patch run),
    txt stamp restored, regress.py --check PASS.
    The guarded source is kept at /scratch/work/TxtWriter-column-guarded.java (pod-local, not committed).
