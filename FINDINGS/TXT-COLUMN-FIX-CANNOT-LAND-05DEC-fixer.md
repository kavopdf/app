# The column fix cannot land as it stands - measured on the full corpus, twice

**Verdict: NOT LANDED.** The patch applies cleanly and does what it claims on the two documents it was
designed for, but on the full 244-document corpus it makes documents worse and none better, and the
reason is structural rather than a tuning problem. Numbers below.

## What was done

    applied   FINDINGS/TXT-COLUMN-REORDER-FIXED-05DEC-agent.patch   (184 lines, applied clean)
    built     tools/p2w-bench/build-engine.sh                        (39-49 s)
    converted 244/244 documents, 0 failed, with -Dp2w.noDocx=true
    measured  tools/p2w-bench/txt-gate/gate_metrics.py --jobs 4      (244 documents, 0 errors)

The A/B is not against the shipped `baseline.json` - that one is stale for this engine and flags 176
documents for every run, including HEAD. The A/B is **HEAD engine vs patched engine**, both converted
today on the same corpus, same flags, same measurement code:

    /scratch/work/base-txt   HEAD,        gate-run/base.json    244 documents, 0 errors
    /scratch/work/gate-run/txt  patch as shipped, run.json
    /scratch/work/new2       patch + line cap (below), new2.json

## Result 1 - the patch as shipped

    gate FAIL      improved 0      regressed 10      compared 244

    17_three_column_widths_txtpos             rows 12/19 -> 7/19
    48_form_coloured_border_coloured_values   rows 19/19 -> 5/19
    54_two_column_body_full_width_header_footer  rows 6/17 -> 5/17
    61_two_col_abstract_spanning              rows 20/29 -> 19/29
    63_three_column_brochure                  rows 10/16 -> 0/16
    66_two_col_footnotes_bottom               rows 13/21 -> 11/21
    annual-review-2col-uneven-columns         rows 26/34 -> 24/34
    journal-2col-with-footnotes               rows 45/57 -> 44/57
    legal-pleading-us-01                      rows  9/56 -> 7/56
    newspaper-2col-fullwidth-headline         rows 22/41 -> 20/41

## Result 2 - one extra guard: the right side must be the smaller side

    if (rightLines > 0.6f * leftLineCount(paras, gutter)) return natural;

    48_form       right=15 left=18   1.20x  BLOCKED
    63_three_col  right=29 left=16   1.81x  BLOCKED
    17_three_col  right=23 left=19   1.21x  BLOCKED
    54_two_col    right=13 left=16   1.00x  BLOCKED
    newspaper     right=26 left=36   0.72x  BLOCKED
    journal-2col  right=16 left=58   0.28x  still fires
    66_two_col    right=11 left=20   0.55x  still fires

    gate FAIL      improved 0      regressed 7       (10 -> 7, and no new one)

The five that the cap blocks were label/value forms, three-column brochures and a newspaper masthead -
pages where the right-hand "column" is the same size as the left one. The cap is a real improvement to
the patch and is kept in `TXT-COLUMN-FIX-PLUS-LINE-CAP-05DEC-fixer.patch`.

## Result 3 - why the remaining 7 cannot be tuned away

Two distinct causes, both measured, neither a threshold:

**(a) A spanning header or footer is split by the column cut upstream, not by the reorder.**
On `journal-2col-with-footnotes` the broken row added by the patch is exactly one line:

    JOURNAL OF DOCUMENT ENGINEERING VOL. 41, NO. 2, PP. 118-131, 2026      y=54.2

`PdfToWord` hands the writer TWO paragraphs on that baseline - `JOURNAL OF DOCUMENT ENGINEERING` at
x=48.19 (left of the gutter) and `VOL. 41, NO. 2, ...` at x=306.14 (right of it). The reorder puts the
first in the left column and the second in the right column, so a header the page drew as one line
reaches the .txt as two. The same one-line cause accounts for
`66_two_col_footnotes_bottom` 13->11 (its footer `KMF - Quality audit report ... Page 1`),
`61_two_col_abstract_spanning` 20->19 and `annual-review-2col-uneven-columns` 26->24. Four documents,
1-2 rows each, one cause.

**(b) The gate's row metric cannot see the thing this patch fixes.**
`rows_broken` on `journal-2col-with-footnotes` lists the interleaved pairs in BOTH engines:

    The central difficulty is that the gutter is not always visible. A | Prior work has approached ...
    headline, a figure spanning both columns, or a full-width table will | methods sort blocks by ...

Those rows are broken before the patch and broken after it, because a row of a two-column page is two
independent lines that the metric requires to be one .txt line. Fixing the reading order therefore
moves no count at all: 45 -> 44 is the header, and the 12 rows the patch repairs were never counted as
repairable. **`improved 0` is not a tuning failure - it is the metric.**

**(c) Three more documents lose judged pairs rather than rows.**
`27_two_column_left_short_txtpos` (t08 33->29), `55_sidebar_box_beside_body` (t02 38->36, t08 41->37)
and `67_two_col_with_sidebar` (t02 45->43, t08 47->39) shrink their population once the columns stop
interleaving. The pairs that vanish are the interleaved ones - the intended change - but
`gate_compare.py` counts a smaller judged population as a regression, and under the charter a
denominator that shrinks is not a pass.

## What was tried and proved dead

**Box extents are not available in the writer.** The obvious spanning-line test is "the left piece's
drawn extent reaches the gutter"; `PdfToWord.Para.boxes` carries `x` and `length` for exactly that.
Measured on all eight documents: `n=0 reach=0` - `boxes` is empty for every paragraph these pages
produce, so the test cannot run. It was implemented, measured at 0/0 on all eight, and removed.

**A word-count prose test does not separate the cases.** `rightIsProse` returned true for the form, the
brochure and the newspaper masthead as well as for the journal. The 0.6x line cap is what separates
them; prose-ness does not.

## What would make this landable

1. `PdfToWord` must not cut a spanning line at the column boundary - or the reorder must be able to
   emit two pieces on one .txt line. Neither is a threshold; both are code.
2. The txt gate needs a reading-order metric, or the column work will always read as 0 improved. The
   interleaving is visible in the .txt (`9,57,9,57` -> `9,9,9,9` on the first twelve lines of
   `journal-2col-with-footnotes`) and invisible in `rows`, `t02`, `t08`, `t13` and `pushed`.

## The two documents the patch was built for, for the record

    journal-2col-with-footnotes   first 12 line indents  HEAD 9,57,9,57,...   PATCH 9,9,9,9,9,9,9,9,9,9,9,9
    66_two_col_footnotes_bottom   first 12 line indents  HEAD 10,57,10,57,... PATCH 10,10,10,10,10,10,...

The reorder does what it says. It is the surrounding pages, and the metric, that refuse it.
