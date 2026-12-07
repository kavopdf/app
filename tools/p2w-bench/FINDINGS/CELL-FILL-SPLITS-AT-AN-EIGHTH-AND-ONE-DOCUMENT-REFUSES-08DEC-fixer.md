# The cell fill splits in two at an eighth of the row: 5 documents win, 1 refuses, and four discriminators fail to save it

Measured 08 Dec 2026, fixer slot, engine built from `9bd8886f` (HEAD). Five builds, each compiled
(34-36 s) and each measured with `tools/p2w-bench/measure1.py` - one document, converted by the
engine in the tree, rendered and scored against its source PDF, the same `share5` the corpus table
carries. The corpus was **not** re-measured this run: `regress.py --check` still passes on HEAD's
table, and the patch is recorded unlanded in
`PATCHES/CELL-FILL-EIGHTH-REPAY-08DEC-unlanded.patch`.

## Why this build and not another

`FINDINGS/CELL-FILL-IS-LOAD-BEARING-ON-NINE-AND-DAMAGING-ON-FORTY-THREE-07DEC-fixer.md` measured
that `33863086`'s cell fill - `cellBeforeTw = rowHeightTw - cellBoxTw`, paid as the cell's
`w:before` - damages 43 documents and repairs 9, and that neither deleting it (43/9) nor relocating
it alone (34/5) nor relocating it with `w:trHeight -= deficit` at the old quarter-of-the-row guard
(45 improved, 7 worse, `newsletter-3col-header-footer` 0.33 -> 86.30 on a 9781 tw row) passes. It
handed forward one build: **the share/8 guard and the `w:after` + `w:trHeight -= deficit` mechanism
together.**

## Build A - share/8 guard, deficit repaid as `w:after`, row gives it back

| document | HEAD | build A | verdict |
|:--|--:|--:|:--|
| price-list-2col-dense-right-aligned | 27.89 | **2.69** | its 15 Nov baseline, exactly |
| bus-timetable-station-left-times-right | 11.40 | **0.27** | its 15 Nov baseline, exactly |
| 75_merged_header_cell_three_columns | 26.77 | **7.62** | |
| newsletter-3col-header-footer | 0.33 | **0.20** | the 9781 tw row is excluded by the guard |
| 370_offer_letter | 7.63 | 8.58 | worse +0.95 |
| 68_journal_wide_table_spanning | 5.29 | 12.09 | worse +6.80 |
| salary-slip-factory-wages | 35.15 | 35.15 | **not this construct at all** |
| 41_coloured_headings_white_bg | 14.14 | 14.14 | **not this construct at all** |

The guard does what it was built to do - `newsletter-3col-header-footer` is excluded by the share
bound rather than by name - and four documents move a long way. It is still refused: the eighth
guard and the repayment reach the SAME population, so `370_offer_letter` and
`68_journal_wide_table_spanning` lose the raise they need and land on exactly the share/8-alone
numbers (8.58 and 12.09). The two fixes the relay run said to combine cover overlapping sets, not
complementary ones.

## Build B - the two populations, split at an eighth of the row

Keep the quarter-of-the-row guard as the OUTER bound, and inside it: repay the deficit as `w:after`
with `w:trHeight -= deficit` when the shortfall is at most an eighth of the row, and keep the old
`w:before` raise when it is more. The first population is the 43 damaged documents; the second is
everything the raise is doing real work on, untouched.

| document | HEAD | build B | verdict |
|:--|--:|--:|:--|
| price-list-2col-dense-right-aligned | 27.89 | **2.69** | baseline, exactly |
| bus-timetable-station-left-times-right | 11.40 | **0.27** | baseline, exactly |
| 75_merged_header_cell_three_columns | 26.77 | **7.62** | |
| itr-computation-with-slab-table | 17.16 | **3.10** | (15 Nov baseline 68.82) |
| gst-invoice-3line-items | 1.12 | **1.07** | |
| eq-matrix-05 | 25.80 | 25.79 | unchanged |
| 68_journal_wide_table_spanning | 5.29 | 5.29 | **recovered** - build A's 12.09 is gone |
| 370_offer_letter | 7.63 | 7.63 | **recovered** |
| salary-slip-corporate | 2.45 | 2.45 | unchanged |
| 326_itr_computation | 2.38 | 2.38 | unchanged |
| 600_reviewed_invoice_with_annotations | 51.25 | 51.25 | unchanged |
| **marksheet-subject-left-marks-right** | **10.71** | **11.84** | **worse +1.13 - the refusal** |

Build B is the best build anyone has measured on this construct: the two documents attempt 2 lost
are recovered exactly, five improve (three to their 15 Nov baseline to the hundredth), and one
document rises. `regress.py` refuses any rise (`c > pv + 1e-9`, `regress.py:349`), with no
tolerance, so **one document is the whole distance between this and a landed patch.**

## What marksheet-subject-left-marks-right says, in its own XML

The mechanism fires on it: `w:before` 140 -> 112, `w:after` 0 -> 28, `w:trHeight` 350 -> 322
(d = 28 tw = 1.4 pt). The text moves 1.4 pt UP, onto the position `yOf()` measured for it, and the
document scores worse. So on this document the page's own measured baseline is NOT where the page
drew the text, and the row's foot - which is what the raise reproduces - is. The raise is right
here for a reason that is not "the page told us so".

## Four discriminators tried, four refusals

| # | guard added to build B's repay branch | price-list | marksheet | verdict |
|--:|:--|--:|--:|:--|
| C | `rowParts == 1` | 27.89 | 10.71 | the winners are multi-paragraph rows; the win is lost, the rise is not fixed |
| D | `t.parasAt(r,c).size() < 2` | 23.91 | 11.84 | ditto - the winners use the multi-paragraph path |
| E | `!cellPlaced` (repay only where `yOf()` gave no baseline) | 27.89 | 10.71 | the winners ARE placed from a measured baseline; every win is lost |
| B | none | 2.69 | 11.84 | best build, one rise |

`rowParts`, the paragraph list and `cellPlaced` all fail the same way: they separate the winners
from the corpus rather than the one refusing document from the winners. The winners are
multi-paragraph cells placed from the page's own measured baseline, which is exactly the shape of
`marksheet-subject-left-marks-right`. **The difference is not in the cell's shape, its paragraph
count, or whether a baseline was measured - it is in whether that baseline is right.**

## Two rows that this construct does not touch at all

`salary-slip-factory-wages` (35.15) and `41_coloured_headings_white_bg` (14.14) measure IDENTICAL
under every build above, including the one that deletes the fill outright. They are not the cell
fill. The 07 Dec finding already attributes `41_coloured_headings_white_bg` and `365_recipe_card`
to `accfd263` (04 Dec, the pitch rung as a table-level decision) and `56_table_indented_from_margin`
to it alone; this run confirms the cell fill is not a second contributor. **Row 1 of `pending.py`
is not a cell-fill row.**

## The next attempt, and it is not another guard

The refusal is one document, and what it proves is that `yOf()` returns a baseline for
`marksheet-subject-left-marks-right` that is worse than the row's foot. That is a statement about
the model, not the writer: either `yOf()` is wrong there (a measurement bug - check it against the
PDF's own text position before anything else), or the page really does draw the cell at the foot and
`cellBaseY` is measuring a neighbour. The next run should print `cellBaseY`, `rowTopPagePt`,
`wantPt` and the row's foot for this document's cells and settle which - that is one build, one
document, and it decides whether build B lands.

## Addendum - the pitch rung `accfd263` is worth ~12 share points on two rows, measured

`pending.py` rows 3 and 4 are `41_coloured_headings_white_bg` (0.00 -> 14.14) and `365_recipe_card`
(0.02 -> 13.84). The 07 Dec finding attributes both to `accfd263` (04 Dec, "the pitch rung is a
table-level decision") as a SECOND step. This run measured the parent commit with
`tools/p2w-bench/probe_at.sh 89263eab`:

| document | 15 Nov baseline | at `89263eab` (parent) | at HEAD | `accfd263` alone |
|:--|--:|--:|--:|--:|
| 41_coloured_headings_white_bg | 0.00 | 2.16 | 14.14 | **+11.98** |
| 365_recipe_card | 0.02 | 1.30 | 13.84 | **+12.54** |

So the two steps are now separated: everything before `accfd263` accounts for 2.16 and 1.30 of the
two rises, and the pitch rung accounts for the other 11.98 and 12.54. `accfd263` is the dominant
term on both, and neither document is the cell fill (both are byte-identical under every build in
this file). The bisect that produced this is three measurements - `ead0d0ef` (0.00 / 0.02, the 15 Nov
baseline reproduced exactly), `9f0a8207` (0.00), `89263eab` (2.16 / 1.30) - and it is the shape the
next run should use on row 1, which is still unattributed.

## Addendum 2 - `yOf()` is RIGHT on the refusing document, so the refusal is not a measurement error

The section above guessed that `cellBaseY` might be measuring a neighbour. It is not, and this
corrects it. `marksheet-subject-left-marks-right` page 1, read from the PDF itself with PyMuPDF:

    row 0  cellBaseY 91.35437  rowTopPagePt 81.75437  wantPt 9.599998
    PDF    span "Name of candidate" origin_y = 91.35   span "KAVITA RAMESH JOSHI" origin_y = 91.35
    row 1  cellBaseY 103.35437                        PDF origin_y = 103.35

The engine's measured baseline and the page's own text origin agree to the hundredth of a point. So
placing the text at `wantPt` is placing it exactly where the page drew it - and that scores **11.84**,
while the raise, which puts it 1.5 pt BELOW the page's own baseline, scores **10.71**.

That is the finding, and it is not a guard problem. On this document `w:before = wantPt -
LINE_BASE*box` leaves our ink about 1.5 pt above the page's ink, and the raise happens to pay that
offset back. On `price-list-2col-dense-right-aligned` the same arithmetic leaves the ink where the
page drew it (27.89 with the raise, 2.69 without) - so the offset is not in the model, it is in the
renderer's baseline for these glyphs at this size (7.6 pt in a 11.5 pt row, box 0.5 pt, the text
filling the row). **The next attempt is to measure where our own glyph's ink lands inside the cell
box** - one document, one build, comparing the rendered ink's top to `w:before + box` - and to decide
whether `LINE_BASE` is the right fraction for a cell whose text nearly fills its row. That is a
writer constant question with a number behind it, and it is the last thing between build B and 43
documents.
