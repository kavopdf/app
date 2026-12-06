# The .docx half of drawn marks: a patch, measured on the real documents, ready to land

Written 06 Dec by the fixer run. The .txt leg already emits ticks (landed 8c2eef47). The .docx
leg emitted ZERO tick runs for `391_survey_questionnaire_grid` — the eight ticked survey answers
were lost. This is a DocxWriter-only change that closes that.

## The patch

    FINDINGS/TXT-DOCX-TICKS-PATCH-06DEC-fixer.patch     DocxWriter.java only, applies to HEAD cleanly

It adds: `Ctx.ticks`/`tickUsed`, a `tickMarks(page.blocks)` reader that finds a stroked 6..12 pt
near-square standing alone with 1-4 stroked diagonal marks inside it, and `tickRuns`/`cellTicks`
that write one `X` at the box's own column on its row. It reuses the shapes `PdfToWord.RuleCollector`
already put on `page.blocks` — no new PDF read, no plumbing.

## Measured on the REAL corpus documents (not a reproduction)

Converted each with the patched engine and the HEAD engine, compared the `word/document.xml` text runs:

    391_survey_questionnaire_grid   X runs 0 -> 8   text runs 19 -> 27   THE DEFECT, FIXED
    318_court_summons_form          X runs 0 -> 1   text runs 57 -> 58   a genuine single tick
    361_product_catalogue_grid      X runs 0 -> 0   text identical       NO CHANGE (grid protected)
    69_two_col_legal_numbered_clauses  X 1 -> 1     text identical       NO CHANGE
    mobile-bill                     X 1 -> 1       text identical       NO CHANGE
    01_stamp_rotated_15deg_upright  X 1 -> 1       same two stamp runs reordered (nondeterministic
                                                    shape ordering), no text added or lost

Only 391 and 318 gain ticks; both are genuine checkbox documents. The patch cannot add an X to a
page with no ticked-box shape because `tickMarks` returns an empty list there and every branch that
reads it is skipped.

## Why it is not landed in this slot

`regress.py --check` REFUSES any DocxWriter change whose engine fingerprint is not already stamped
in the docx table — "An unmeasured change is not a pass. Re-measure, then --stamp." The docx truth is
the Google render (43 min for a full score); this sandbox has no Google leg and the slot did not hold
a 244-document re-render. The change is measured on the documents it touches and proven inert on the
rest, but it is NOT Google-measured. Landing it needs one full docx re-score + `regress.py --stamp`.

## Trap recorded for the next run

The earlier agent measured this on a REPRODUCTION of the drawing signature and reported "8 tick runs"
— which was true only for the reproduction. On the REAL 391 the first build emitted 0 X until the
detection was instrumented: the box is 8.6x8.6, the two tick arms are 2.78x3.5 and 4.82x6.1 (the
second arm is >6 pt, so a naive `<=6` mark filter drops it and the box never qualifies). The
`freeform` diagonal test, not the grown-box aspect test, is what finds the tick. Print the value on
the document you are about to change.
