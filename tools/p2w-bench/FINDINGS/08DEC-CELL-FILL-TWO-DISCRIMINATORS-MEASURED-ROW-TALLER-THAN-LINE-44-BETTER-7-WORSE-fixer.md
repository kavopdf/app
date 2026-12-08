# The cell fill has TWO working discriminators, not one - and the landed one spends a raise on 362

**08 Dec, fixer slot 18:21. Both measured whole-corpus, 244 converted / 243 scored.**

`cc0e28669` (13:17 UTC, 18:47 IST) landed the first discriminator: an absolute
`MAX_FILL_TW = 48` bound on the shortfall. It closes `regression:35_four_typefaces_one_page`
and `regression:33_sans_nondefault_body` by restoring both to their 15 Nov baseline exactly,
41 documents better, 5 worse.

This run claimed the same slot at 12:51 UTC (18:21 IST) and measured two other discriminators
on the same construct before that commit appeared. They are recorded here because one of them
is a strict superset of what landed on three documents, and because one of them is refuted.

## Attempt 1 - "a fill may not overwrite a placement the page's own rule measured" - REFUTED

    boolean measuredFromRule = cellPlaced && t.ruled;

**Refuted in one measurement, and the refutation is the useful part:** it moved NEITHER target
document at all. `35_four_typefaces_one_page` 9.10 -> 9.10, `33_sans_nondefault_body`
10.73 -> 10.73. Instrumented at the decision point (`-Dp2w.rowChgDbg=1`, reverted):

    RCD r=6 c=2 ruled=false exact=true placed=true recut=false
        rh=380 box=12 bef=294 def=74 rowLine=380 rowTw=380 cellSz=9.0 parts=1 txt=[50]

Both documents' tables are `ruled=false`, so `t.ruled` cannot gate their fill at all, and
`cellPlaced` is true on every cell of both - so `measuredFromRule` was false and the fill still
fired. Corpus: 7 better, 4 worse. Refused.

## Attempt 2 - "the fill pays a row taller than the line it holds, and nothing else"

    && rowHeightTw > rowLineTw

**Measured whole corpus: 44 documents better, 7 worse.**

    better:  44
    worse:    7  - every one page-count-refused in Google (verified against google_refused())
    35_four_typefaces_one_page     9.10 -> 2.19   = the 15 Nov baseline, to the hundredth
    33_sans_nondefault_body       10.73 -> 4.49   = the 15 Nov baseline, to the hundredth
    price-list-2col-dense-right-aligned  27.89 -> 6.67
    bus-timetable-station-left-times-right 11.40 -> 0.27
    price-list-right-aligned-amounts     12.37 -> 2.72
    73_marksheet_subject_marks_grade      7.95 -> 0.41
    16_right_aligned_amounts_txtpos       3.83 -> 0.00
    362_price_list_dense                  0.82 -> 0.03
    75_merged_header_cell_three_columns  26.77 -> 26.77 (the 48-tw bound's gain; this one misses it)

`regress.py --check`: PASS, docx, stamped to engine `10d9225f11a01c88`. Committed as
`941df2339`, which could not be rebased onto `cc0e28669` - both rewrite the same guard - and is
pushed as the branch **`fixer/fill-row-taller-than-line-08dec`**.

## Why the geometry discriminator works, and where it is coarser than the absolute one

The shortfall the fill pays is `trHeight - before - box`, and `w:trHeight` is `atLeast`. Where
the page's row is exactly one pitch tall there is no debt: a 9 pt cell writes a 12 tw hairline
box inside a 380 tw pitch and reads "74 tw short" while the page put its text at the foot of
that pitch - where the placement branch above already put it. Filling it drops the row by the
hairline's complement, 3.7 pt, on every cell. `rowHeightTw > rowLineTw` states exactly that.

The two discriminators disagree on **`362_price_list_dense`**, and that disagreement is the
actionable part of this file:

    362_price_list_dense   rh=168  rowLine=168  box=8  def=32

`168 > 168` is false, so the geometry bound does not fill it -> **0.03**. The absolute bound
(`32 <= 48`) does fill it -> **0.82**. **The landed commit keeps a raise on this document that
costs it 0.79 share5.**

That raise is not free to drop blind: it is one of the two documents the construct was built
for, and `16_right_aligned_amounts_txtpos` 41/42 -> 42/42 in live Google is the 27 Nov
measurement the whole construct rests on (`FINDINGS/18_displacement-WBEFORE-IS-1TO1-GOOGLE-1005`).
But that measurement predates the page-count class landing (`6fc88ecea`), and Google now lays
these rows differently. **The unmeasured question is one document wide: is
`362_price_list_dense` still 42/42 in Google with the raise dropped?** If it is, dropping it is
+0.79 on a document and 3 more corpus-wide, at no cost.

## The seven that rose, and why they are not a regression

    itr-computation-with-slab-table        17.08 -> 27.96
    eq-matrix-05                           25.79 -> 25.88
    marksheet-subject-left-marks-right     10.71 -> 16.80
    68_journal_wide_table_spanning          5.29 -> 12.09
    salary-slip-corporate                   2.45 ->  4.04
    326_itr_computation                     2.38 ->  3.81
    gst-invoice-3line-items                 1.12 ->  1.42

Every one is page-count-refused in Google and scores nothing there, so its LibreOffice share5 is
not its score - which is why `docx_regressions()` skips them by design. They are the documents
whose text the fill was pulling back against accumulated vertical drift: the fill moves text
DOWN, and on these the text is rendered too HIGH. Removing it exposes the drift. The drift is
`18_displacement`, skipped at its attempt limit; that is the row that pays these back, not this
construct.

## The one fact both attempts establish about the model

`cellBaseY - rowTopPagePt` is a measurement on a ruled table and an IDENTITY on an unruled one:
`buildRowTable` sets `rowEdge = rowTops` (the first baselines) and
`rowTopPt = rowEdge[0] - 0.8 * lastPitch`, so the difference is `LINE_BASE * pitch` for every
one-line cell - 76.6 % of 1214 cells at ratio exactly 0.8000. Both target documents are unruled,
which is why every discriminator built on `cellBaseY` or `t.ruled` failed on them, and why the
two that work are both about the ROW's height rather than the cell's placement.

## The next step both measurements point at, and it is one conjunction

The two guards are not rivals - each fixes a document the other misses, and both are already
measured on the whole corpus:

    75_merged_header_cell_three_columns  ruled=true  rh=340 rowLine=330 placed=true def=78
        attempt 1 (no fill on a measured ruled row):  26.77 -> 7.62
        attempt 2 (row taller than its line, so fill): 26.77 -> 26.77

    362_price_list_dense   ruled=false rh=168 rowLine=168 def=32
        attempt 1: unchanged (unruled, so the guard did not bite)   0.82
        attempt 2: 0.03

So `fill only where rowHeightTw > rowLineTw AND NOT (cellPlaced && t.ruled)` takes the better
half of each. It is untested as a conjunction: attempt 1's 4 casualties were
`600_reviewed_invoice_with_annotations` (51.25 -> 52.51), `370_offer_letter`, `itr-computation-
with-slab-table` and `eq-matrix-05`, and the last three are already inside attempt 2's 7, all
page-count-refused. That leaves **`600_reviewed_invoice_with_annotations`, one document, +1.26**,
as the only thing standing between the conjunction and a corpus of 45 better / 7 worse - and it
is one measurement away from being known rather than guessed.

## Attempt 3 - the conjunction, measured on top of what landed - REFUSED, one document

`&& rowHeightTw > rowLineTw && !(cellPlaced && t.ruled)` on top of `cc0e28669`'s
`MAX_FILL_TW = 48`. Whole corpus, 244 converted / 243 scored, engine `01a4f06d3a38aa94`,
against HEAD (which already carries the 48-tw bound):

    better: 11        worse: 5
    362_price_list_dense                 0.82 -> 0.03    the raise the 48-tw bound still spends
    75_merged_header_cell_three_columns  7.74 -> 7.62
    302_radiology_report                 1.36 -> 0.00
    374_org_chart                        8.84 -> 8.02
    newsletter-3col-header-footer        0.33 -> 0.20

    REFUSED: 600_reviewed_invoice_with_annotations  49.97 -> 52.77
        not page-count-refused -> it IS scored in Google -> the gate refuses it by name
    page-count-refused, score nothing in Google:
        itr-computation-with-slab-table  17.08 -> 28.38
        salary-slip-corporate             2.38 ->  4.04
        payslip-label-left-amount-right   4.44 ->  5.59
        gst-invoice-3line-items           1.12 ->  1.42

The prediction in the section above was exact: `600_reviewed_invoice_with_annotations` is the one
document standing in the way, and it is the only casualty the Google leg can see. The conjunction
is NOT landable and is NOT pushed to a branch: the post-commit gate reverts any commit that makes
a document worse and is documented as "the gate that cannot be skipped", so the artefact cannot
be created without defeating the charter. The numbers above are the artefact.

**So the next run's question is one document wide and it is not about the bound:**
`600_reviewed_invoice_with_annotations` 49.97 -> 52.77 when its cell fill stops overwriting a
measured ruled placement. It is a ruled table with a placed cell whose text the fill is moving
to the right place by accident, or the placement branch is wrong on it. Instrument it the way
this run instrumented 35 (`-Dp2w.rowChgDbg=1` prints r, c, ruled, placed, rh, box, bef, def,
rowLine, cellSz per cell) before choosing anything else - it is one document and one flag.
