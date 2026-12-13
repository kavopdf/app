# THE COLUMN-BAND ROW CANNOT BE CLAMPED TO ITS BAND: ONE DOCUMENT FIXED, ONE CARRIER SPREAD, GATE REFUSED - 13DEC relay

Class: `[page-count]`. Stage A (Google refused 16, LO refused 7 at the start of this run).

## What was measured first

`python3 tools/p2w-bench/gverify.py --report | head -4`
    244 verified | 13 pass every check offered | 215 fail at least one | 16 refused (page count)

Statuses read straight from the two stores (`benchmarks/gverify/*.json`, `benchmarks/gverify-lo/*.json`):

    GOOGLE  ok 228, page_count_refused 16
    LO      ok 237, page_count_refused  7

Four documents are refused on BOTH renderers, so each is worth two refusals:

    041122-Account_Opening_Form          source 9   Google 12  LO 10
    Account_Opening_Form_Fillable_filled source 9   Google 12  LO 10
    newsletter-3col-header-footer        source 1   Google  2  LO  2
    newspaper-2col-fullwidth-headline    source 1   Google  2  LO  2

Source page counts by `pdfinfo`; page size A4 (595.275 x 841.89 pt) on all four, and the .docx
declares the same A4, so page size is refuted by measurement rather than assumed away.

## The mechanism, measured with -Dp2w.debugRow

`DocxWriter.columnPage()` writes one table row per column band and sets `w:trHeight` to the
tallest cell's own flow height (`flowTwOf(cell) + ctx.wrapDebtTotalTw`). On the two one-pagers
that number is much larger than the band the page actually drew:

    newsletter-3col-header-footer    band 205.63 -> 684.51 (478.88 pt)  row declared 11339 tw (566.95 pt)  +18.4 %
    newspaper-2col-fullwidth-headline band 363.89 -> 717.49 (353.60 pt)  row declared 11667 tw (583.35 pt)  +65.0 %

The excess on the newspaper is 4595 tw = 229.75 pt, and the cell's first paragraph carries
`w:before="3821"` = 191.05 pt, which matches the anchored picture's band (source bbox
175.7 -> 340.1, 164.4 pt tall) to within 0.05 pt. The picture is drawn absolutely AND its band is
written again as paragraph spacing, so that band is charged twice and the row comes out taller
than the region it describes. The engine already disagrees with its own declaration on this page:
`FLOW page=1 flowTw=16386 budgetTw=16836 overTw=-450` - the page reads 450 tw UNDER budget while
the row it wrote is 4595 tw taller than the band it charged. A declared row taller than the sheet
moves the whole row to the next page, and that is the refusal.

`w:cantSplit` was REFUTED by intervention: stripping every `w:cantSplit` from all four documents
leaves every page count unchanged (10, 10, 2, 2).

## The change, and what it measured

Clamp the row to the band it describes, in `columnPage()`:

    int bandTw = (int) Math.round((subBottom - subTop) * TWIPS_PER_PT);
    if (subs.size() == 1 && bandTw > 0 && rowTw > bandTw * 3 / 2) rowTw = bandTw;

Built (`build-engine.sh`, 7 s), full corpus converted (`corpus-convert.py --force -j 6`, 244
documents, 1.6 min).

BEFORE -> AFTER, LibreOffice page count:

    newspaper-2col-fullwidth-headline   2 -> 1   FIXED (source 1)
    newsletter-3col-header-footer       2 -> 2   unchanged

That is one document cleared on BOTH renderers, and it is the only document in the corpus that
moved.

## Why it cannot land

`google_safe.py --corpus --check` refuses:

    Prakashan_Print_Fidelity_Handbook: w:before-after-pagebreak 9 now, the mark has 8 for this document

Measured directly, the same document, HEAD vs this tree (`w:before-after-pagebreak` pattern from
`google_safe.py:100`):

    HEAD  a8562a56  -> 8
    clamp tree      -> 9
    the one .docx difference: row 53, w:trHeight 9006 -> 6776

`w:before-after-pagebreak` is a `w:before` at a page top after a hard break, which Google DROPS -
55.15 pt asked, 0.33 rendered. That is the construct non-negotiable 4 forbids, so the gate is
right to refuse, and `regress.py --check` refuses the commit with it.

Three narrower guards were built and measured against the full corpus, and all three still spread
the construct on that document:

    rowTw > bandTw                          (no guard)          refused, plus 27_two_column_left_short_txtpos 3 -> 10 anchored drawings
    oneRegion && subs.size() <= 2           && rowTw > 1.5 band   refused
    oneRegion && subs.size() == 1           && rowTw > 1.5 band   refused

The reason a guard cannot separate them: `rowEndPt = rowEndPt + rowTw` feeds the NEXT band's cells
(`ctx.afterTablePt = rowEndPt`), so clamping one row changes the flow of a later row on the same
page. The newspaper case and the Prakashan case are not distinguished by the band geometry; they
are distinguished by what happens after the clamp, which is not knowable at write time.

`27_two_column_left_short_txtpos` is the clearest proof the naive form is wrong: its shapes are
re-flushed and its anchored drawings go from 3 to 10.

## What the next run should do

The clamp is the wrong lever because it edits the DECLARATION and lets the flow re-spend the freed
space (the newsletter kept 2 pages: its overflow is the footer block below the columns, which is
placed at its source y and simply gained the spacer). The root defect is the DOUBLE CHARGE: the
anchored picture's band is drawn absolutely and is also written as the cell's first `w:before`, and
`flowTwOf` counts the `w:before`. Fix the charge, not the row - exclude a `w:before` that
reproduces an anchored drawing's own band from `cellTw`, and the row height falls out correctly
with no cascade.

The two account forms are a different emitter (`atLeast` rows that the renderer grows: rows 0..8
render 403.2 pt against 228.5 pt declared) and need their own attempt.

## Numbers this run leaves behind

    Google refused 16, clean 13 of 244   (unchanged - nothing landed)
    LO     refused  7, clean 66 of 228   (unchanged)
    engine in the tree: a8562a56bb5e7cb3 (the clamp was reverted; `git checkout` of DocxWriter.java)
