# THE LAST PAGE IS COLUMN GEOMETRY, NOT THE ROW STAIRCASE

**19 Dec 2026, fixer slot.** Two agents measured this on the tree's bytes. It corrects the hypothesis
this run started with, and it corrects the one the 00:55 run closed on.

## The staircase is 0.07 of a page. It cannot be the refusal.

The whole of Google's per-row lattice inflation, over all 88 rows, is **63.0 pt**. One sheet is
841.9 pt. Three surplus sheets are 2525.7 pt. So every arm that has dosed the declared row height —
the rung, the bucket, arm I, arm J, arm L — has been dosing 2.5 % of the deficit. That is why they
moved the count by one page and stopped.

## Where the sheets actually go

Ink extent per page on the Google export of `041122` (12 pages) against the source (9):

    pages 1-6   reproduce the source to within 1.0 pt of the last ink row
    page 7      last ink 683.0, source 728.9   - 159.0 pt dead
    page 8      last ink 565.0                 - 277.0 pt dead, no source page
    page 9      last ink 734.0, source 793.1   - 108.0 pt dead
    page 10     last ink 112.0                 - 730.0 pt dead, no source page
    page 12     first ink 636.0                - 636.0 pt of blank above it

    dead band: 1540.0 pt on Google against 347.0 pt on the source = 1193.0 pt wasted

## The mechanism: a non-splitting table pushed, because Google's cells wrap taller

Row rules matched between the Google export (12 pages) and LibreOffice's (9 pages), page 7:

    boundary   Google y   LibreOffice y   excess
    row 1        23.5        23.1         +0.4
    row 2       130.5       107.4        +22.7
    rows 3-18     -           -          +8.2   (~0.5/row: this is the staircase, all of it)
    row 19      487.5       435.1        +21.7
    row 20      560.5       475.9        +32.2
    row 21      618.5       516.8        +17.1
    row 22      675.5       556.9        +16.9

Google is **+118.6 pt** below LibreOffice by row 22. **8.2 pt of that is the staircase; 110.4 pt is
five rows Google lays at content height 17-32 pt taller than LibreOffice lays the same cells in the
same bytes** (52 / 73 / 58 / 57 pt against 30.3 / 40.8 / 40.9 / 40.1).

Table `@400`'s 23rd row is 231.5 pt and `cantSplit`. From 675.5 it needs 909 pt of an 841.9 pt page,
so Google pushes it and everything after it onto page 8. **One push per segment, which is exactly
why segments 7, 8 and 9 each overflow by one sheet.**

Corroborated by the checks that fail on this document: `62_table_columns` **23 against the source's
14**, `66_table_cell_width` **9 against 3**. The columns are not the source's, so the text wraps into
more lines, so every cell is taller, so the table does not fit, so it is pushed.

## The arm that removes the staircase entirely — and still does not clear the refusal

Every `w:trHeight` declared 8 twips under the bucket Google lays (`laidTw(d) = (round(d/15)+1)*15`),
with the bucket taken from the CUMULATIVE row height so the laid total tracks the source total.
Every row keeps its source height; nothing collapses (declared totals within ±0.2 pt of HEAD).

    table @400   24 rows: HEAD declared/laid 832.45/850.50 (8.6 over the page)
                          arm  declared/laid 822.90/832.50 (fits)
    table @407   33 rows: HEAD 740.50/762.75 -> 714.30/727.50
    document             : HEAD 1961.30/2024.25 -> 1902.80/1938.00

    Google     11 / 11 / 11      (041122 12->11, Fillable 12->11, Prakashan 11->11)
    LibreOffice 9 /  9 / 10      (the source counts)

A second variant that also clamped each cell's `w:before` to the room left in its row gave
**byte-for-byte identical pagination** — that lever is inert.

So the staircase can be removed faithfully, in full, and the refusal still stands. Page 7 then breaks
at 674.0 instead of 683.0: **9 pt, exactly the staircase it removed**, with the 110.4 pt of
content-driven growth untouched.

Score, in a temp store so the real one was not touched: `24 / 47`, the same failing set as HEAD's
`24 / 47`. Corpus median 40 passes of its denominator.

**Verdict: do not land.** It is a faithful repair of the thing it targets and it moves no document's
verdict. It would also cost every row of every table 8 twips of declared height — a drift this repo
has already measured as harmful past ten rows (`ROW_RUNG_MAX_ROWS`).

## What the next arm must be

**Not a height arm.** The column geometry of `@400` and `@407`: Google lays 23 columns where the
source has 14, and the cells wrap taller because of it. That is what pushes the non-splitting row.
`62_table_columns` and `66_table_cell_width` are already the two checks that name it, so the work
starts from a detector that already fires rather than from a hypothesis.

Caveat, stated as the agent stated it: the 110.4 pt attribution rests on rule matching at 0.5 pt
tolerance on one page; which cells' text wraps differently was not traced, so "column geometry" is
the best-supported inference, not a proven cause. The first job of the next run is to prove it, not
to build on it.

## And the size bug, from the other agent

`TextPosition.getYScale()` is exactly `Tf x Tm x CTM`, unrounded — the number the page draws.
Measured: `getFontSize()=1.0`, `getFontSizeInPt()=6.0`, `getYScale()=6.0` on this document, and the
model held 1.0. So `PdfToWord:2231` (`g.size = tp.getFontSize()`) is the single wrong expression, and
a one-line patch at `getYScale()` emits `w:sz` 12 and 13 (6 and 6.5 pt) where the source draws
6.0-6.5 — the size bug is genuinely fixable at its source.

**And it must not be landed alone.** With the true sizes the table model lays every one of the 88
rows taller: `041122` goes **Google 12 -> 29, LibreOffice 9 -> 23**; the fillable **12 -> 30**.
Blast radius **21 of 244** `word/document.xml` change, 19 of them with page counts unchanged in
LibreOffice and identical non-space character counts. The size fix and the table-geometry fix have to
arrive together, because the size alone destroys the layout.
