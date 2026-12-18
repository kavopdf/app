# THE CARRIER ROUTE HAS NO INSTANCE IN THE REFUSED DOCUMENTS, AND A NAIVE DUPLICATE-CELL RULE WOULD DELETE 58 DATE FIELDS

18 Dec 2026, :10 relay. Stage A. Google refused **4 of 244**, LibreOffice refused **0 of 244**
(`gverify.py --report`, read at 06:00 UTC and again at the end of the run). Nothing was built and
nothing was landed this run; this file records three measurements taken before a build, each of
which was meant to decide whether an arm was worth building. Two of them say no.

## 1. `18DEC-THE-FOUR-REFUSALS-ARE-FOUR-DIFFERENT-DEFICITS` §"What the next run should do" item 1:
## routing anchored shapes out of a ruled-table cell into the page carrier has ZERO instances

That finding named the asymmetry as "the first thing to measure": `anchorShape` routes a box into
`ctx.shapeCarrier` when `ctx.inColumn` is true (a columnPage cell, `DocxWriter.java:8479`) and does
not when the cell is a ruled table's. Measured on the four refused `.docx` the tree's own engine
emitted (`/scratch/work/p2w/out`, engine `d68eac4fcd2fedff` = the tree), by walking each body and
counting `<w:drawing>` inside `<w:tc>`:

| document | drawings | inside a `w:tc` | body level |
|:--|--:|--:|--:|
| 041122-Account_Opening_Form | 2653 | **0** | 2653 |
| Account_Opening_Form_Fillable_filled | 2656 | **0** | 2656 |
| Prakashan_Print_Fidelity_Handbook | 502 | **0** | 502 |
| eq-matrix-05 | 36 | **0** | 36 |

**The ruled table never carries a drawing at all.** `table()` writes its cells from
`Table.CellPara` text only (`cellParaXml`), so there is no box in a ruled-table cell to route, and
the arm would change not one byte of any of the four documents. Refuted before the build, which is
the point of measuring it first.

What is left of the finding's item 3 ("shapes-only carrier paragraph alone on a sheet") is the
*paragraph*, not the cell: 041122 puts its drawings in 20 top-level paragraphs, of which the
largest carry 646, 618, 559, 295 and 229 boxes and fourteen carry between 1 and 95.

## 2. `eq-matrix-05`'s 36 boxes are NOT off the sheet and NOT inline - so the second page is flow

Measured from the same `.docx` with an XML parse: all 36 are `wp:anchor`, `relativeFrom="page"` on
both axes, heights 0.4-12.5 pt, and their offsets run **y 191.9 to 483.7 pt on a 842 pt sheet**
(the 17-box blocks are y 191.9-235.9 and y 446.3-469.8). Nothing is drawn below the paper and
nothing is inline, so the boxes do not occupy flow of their own.

That agrees with the 18 Dec finding's own ledger (`written 8447 + extra 4560 + pinned 3904 = 16911`
against a 16836 budget, i.e. **75 twips over**) and it means the second sheet is the page's flow,
not the drawings. The same finding already measured that a 1200 tw (60 pt) shave leaves it at two
pages. A deficit of 75 pt cannot be paid by a 60 pt dose, and no dose of `w:before` can find a
deficit the model does not contain - so this row still needs a line-count measurement, not another
shave.

## 3. The duplicate-cell "cheap, provable fix" is 7 cells in ONE column, and the naive rule hits 58 legitimate ones

Counted on `041122-Account_Opening_Form.docx`, per row, comparing each cell's text with its left
neighbour's (whitespace-normalised):

* **65 adjacent repeats**, of which **58 are single characters** - `D`, `M`, `Y` in the form's
  date boxes (row 0: `D` / `M` / `Y` / `Y` / `Y`). Those are the page's own date fields. A rule
  "a row must not carry the same text in two cells" deletes them.
* **7 are long** (73 to 1329 characters), and all seven sit in **one column, 456 tw (22.8 pt)
  wide**, each duplicating a **10636 tw** neighbour: rows 23, 37, 40, 41, 42, 43, 44. The source
  PDF's page 7 has no second text column at that x (540 words, the rightmost word is the page
  number at x 584.1), so the 456 tw column is not a column the page drew.

**And the engine already knows this cell.** `DocxWriter.java` (~10290) documents it by name - "cell
2 is 456 tw (22.8 pt) wide and holds the row's text as seventeen 1 pt paragraphs whose w:before
sums to 4016 tw ... the row comes out 251.5 pt" - and pays it by taking the excess out of the
cell's own paragraph gaps, largest first, rather than by dropping text, because dropping text from
a cell the model says the page drew is a fidelity change and not a page-count one.

So any duplicate-cell rule must be narrow enough to (a) exclude single-character repeats and
(b) exclude a duplicate whose column is wide enough to draw it. Even then the 18 Dec finding
measured its whole value at **84 pt on page 7 of a page that is 209 pt over**, which clears no
page count. It is a fidelity fix worth doing on its own account, not a Stage A fix.

---

## What this run did not do, and why

No engine change, no build, no attempt row in `ATTEMPTS.json`. Three hypotheses were killed by
measuring the bytes rather than by reasoning about the code, and a fourth (the duplicate rule) was
shown to be a fidelity fix that cannot reach the 209 pt. Landing an engine change in the last
minutes of a slot, with neither renderer measured on it, is the failure this repository has paid
for before; the register is explicit that "a page count that did not move is not evidence the pixel
leg is safe". Nothing was landed.

## 4. `pgcensus.py`'s per-page heights are not "flow the writer failed to charge" - page 8's 5248 pt is ONE table

The 04:54 run left this as the next instruction: *"Its first run says 041122 declares 3778 / 1365 /
877 / 2645 / 5248 / 3150 pt of flow on pages 1-3 and 7-9 of an 842 pt sheet: the writer never charged
those blocks against a sheet at all. That, not the anchors, is the next hour's work."* Run again this
slot, the census does print those numbers - and the per-block listing says what they are:

    python3 tools/p2w-bench/pgcensus.py <041122.docx> --page 8
      8 p            0      24  before=0 line=1/exact mark=2 -> 24 tw BR,SZ2
      8 p           12     914  before=674 line=240/auto -> 914 tw DRAW
      8 p          128     547  before=307 line=240/auto -> 547 tw
      8 p            0     133  before=92 line=41/exact mark=2 -> 133 tw SZ2
      8 tbl       2953  103099  rows=33 cantSplit=33 TRH,CANT
      8 p            1     240  before=0 line=240/auto -> 240 tw

**Page 8's 5248 pt is a single `w:tbl` of 33 rows whose `w:trHeight` values sum to 103099 tw.** The
census charges a table whole to the page its page-break carrier sits above, so a table that spans
three sheets is reported as one page's flow. It is not a block the writer forgot to charge against a
sheet; it is a table's own declared row heights, summed.

And the totals do not reconcile with either renderer: the nine per-page figures sum to **20418 pt**,
while LibreOffice lays the document in **9 sheets (7578 pt of paper)** and Google in **12 (10104 pt)**.
A per-page total that is 2.0x to 2.7x the paper both renderers use cannot be read as "this page
declares more than one sheet". Whatever the census is measuring, it over-charges against both legs -
the most likely reason being that it charges `w:trHeight` and the cell paragraphs' own `w:before`
separately, but that is a hypothesis and this run did not prove it.

**What to do before building on it:** take one page, reconcile the census's declared total against
the height the renderer actually laid on that page (`gpage-ink.py` gives the laid extent), and only
then treat a page as over-declared. The anchors finding (attempt 150: stripping all 2653 anchors
still renders 11 pages for a 9-page source) stands; this correction is about the census, not about
that measurement.

## 5. The two agents this run deployed: the census arithmetic, and the signature's real size

Both ran inside this slot on the pipeline's own converted corpus (engine `d68eac4fcd2fedff`, 244
documents converted, stamp written). Numbers below are theirs, quoted; the commands are in
`tools/p2w-bench/ingap-census.py` and the two CSVs beside it.

### 5a. `pgcensus` adds `w:trHeight` to every in-cell paragraph - it is not a writer that failed to charge

`probe-docx/041122-HEAD-268e6cef.docx` reproduces the brief's page-8 figure exactly (103099 tw from
one 33-row, 33-`cantSplit` table). Decomposed from the same XML:

    103099 tw = 14810 (Σ w:trHeight) + 35509 (Σ w:before over 203 in-cell paragraphs)
                + 52780 (203 x 260, the mark box it substitutes for lineRule="exact")

So the census is **double counting**: it charges the rows' declared heights AND every paragraph
inside them, and it replaces each `w:line="1" lineRule="exact"` (0.05 pt) with a 260 tw (13 pt) mark
box. Against the source PDF, measured from page 8's own drawn rules (34 long horizontals, 33 bands,
table height **742.05 pt**): **the docx's Σ trHeight is 740.50 pt - 0.2 % below the page.** The
writer's row geometry is faithful; the census's per-page figure is 6.96x the table's own height and
6.95x the source's, and the document total 20418 pt is 2.70x the 7577 pt LibreOffice lays (9 sheets)
and 2.02x Google's 10104 pt (12 sheets).

**Read as: the "the writer never charged those blocks against a sheet" instruction is withdrawn.**
The declarations are right; what is wrong is the height the writer puts INSIDE the rows - see 5b.

### 5b. The in-cell gap is corpus-wide, and 041122 is only 30th

Ratio = Σ `w:before` over in-cell paragraphs / Σ `w:trHeight`, over every top-level table, on all 244
converted documents (152 have a top-level table; 92 have none):

| n=152 | min | p10 | p25 | median | p75 | p90 | max |
|:--|--:|--:|--:|--:|--:|--:|--:|
| ratio | 0.087 | 0.573 | 0.826 | **1.489** | 2.133 | 3.062 | 9.953 |

**99 of 152 exceed 1.0 and 44 exceed 2.0.** Worst: `375_attendance_register` 9.95 (13 rows, 208 pt of
rows, 2070 pt of in-cell gaps), `390_wide_data_appendix` 8.56, `372_timesheet_grid` 5.65,
`table-across-page-break-repeated-header` 5.24. Of the four refused documents: `eq-matrix-05` **3.88
(8th of 152)**, `041122` **2.27 (30th)**, its filled twin 2.20 (34th), `Prakashan` 1.27 (85th).

And the zero-height carrier paragraphs (`w:line="1" lineRule="exact"` inside a cell) are a *different*
population from the gap leaders - the top five gap documents contain none. Corpus-wide the construct
appears in 60 of the 152 documents, 1845 paragraphs, and **`041122` (568) and the filled twin (560)
hold 61 % of them.**

**What that means for the next arm:** the two 12-page forms are the corpus's outlier in one specific
construct - 568 in-cell one-twip exact paragraphs, each of which a renderer that does not implement
`exact` bills a full line box. That is a *different* lever from `w:before` shaving (which is what every
refused dose arm was), and it is the one the corpus census points at. The engine already documents
that cell (`DocxWriter.java` ~10290) and pays it by compressing gaps; what is untested is whether the
568 paragraphs can be merged into the row's own single line instead of being written as 568 separate
one-twip paragraphs.
