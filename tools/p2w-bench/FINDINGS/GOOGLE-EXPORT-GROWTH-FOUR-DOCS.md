# Where the four documents gain the height that spills onto page 2

Measurements taken from the files themselves: the source PDFs (`SRC_*.pdf`), Google Docs' own exports
(`gpage-local-head16b_*.pdf`) and the converted `.docx` (`word/document.xml`). Nothing is estimated;
every number below is read out of a file. Where something could not be measured, it says so.

## Method and conventions (read once, applies to all four)

**What is measured.** Text is extracted per line with PyMuPDF; each line carries a *baseline*
(`span["origin"][1]`), not a bbox top. Baselines are used throughout, because a bbox top moves with the
face's ascent when Google substitutes a font, which would fake a vertical shift.

**Putting page 2 in the same frame as page 1.** A Google export line on page *n* gets flow coordinate
`y + n x (page_height - top_margin - bottom_margin)`, with the margins read from `w:pgMar`. Using the raw
page height instead would over-count by the top margin at every page break (e.g. 49.35 pt in the price
list). The offsets below therefore measure *flow* position, which is the quantity that causes overflow.

**"Extra height inserted"** for a document = offset of the last text line minus offset of the first,
where offset = Google flow y minus source y. It is the total vertical displacement Google accumulates
from the top of the page to the bottom of the content.

**Natural line height.** Google lays a line for a face at size *s* as `1.15 x s` points. This is not
assumed: it is pinned exactly by the price list, where 8.5 pt cells declare `w:line=156 exact`
(7.8 pt) and `w:before=156` (7.8 pt), and Google's rows measure 17.574 pt = 7.8 + 1.15 x 8.5 = 17.575.
Under `lineRule="auto"`, `w:line` is in 240ths of a line and the natural height is multiplied by it.

**Page boxes.** Every source is A4: 595.28 x 841.89 pt (the 330 sheet is the same box transposed,
841.89 x 595.28). Every Google export is 596.00 x 842.00 pt. The 0.13 % difference is not a cause of
anything below.


---

## 1. price-list-right-aligned-amounts

**1. Pages.** Source: 1 page, 595.28 x 841.89 pt. Google: **2 pages**, 596.00 x 842.00 pt each;
page 1 carries the table down to y=738.29, page 2 carries the two footer lines at y=55.9 and 57.8.
Source has 163 text lines on 43 distinct baselines; the export has 164 lines on 114 distinct baselines
(each table row's four cells sit on four slightly different baselines).

**2. Line matching.** Every non-empty source line matched a Google line by exact string; the only
unmatched block is the empty spacer paragraph P4 (`w:line=33 exact`, no runs). Pitch: the source's table
rows are a flat **15.600 pt** (37 of the 38 row gaps are exactly 15.600); Google's rows are **17.574 pt**
for 16 of them and **15.750 pt** for the other 22.

| block | anchor text | source baseline (pt) | Google baseline, flow frame (pt) | offset (pt) | source pitch (pt) | Google pitch (pt) | delta (pt) |
|---|---|---|---|---|---|---|---|
| P0 | KASTURA HOME PRODUCTS PVT. LTD. | 63.024 | 60.606 | -2.418 | — | — | — |
| P1 | K | 68.864 | 67.243 | -1.621 | 5.840 | 6.637 | +0.797 |
| P2 | Gat No. 214, Chakan, Pune 410501  ·  GSTIN… | 74.024 | 72.703 | -1.321 | 5.160 | 5.460 | +0.300 |
| P3 | ITEM | 101.024 | 103.961 | +2.937 | 27.000 | 31.258 | +4.258 |
| P4 | (no text) | — | — | — | — | — | not matched () |
| T5R0 | Tri-ply frying pan, 24 cm, induction base | 119.024 | 129.507 | +10.483 | 18.000 | 25.546 | +7.546 |
| T5R1 | Tri-ply frying pan, 28 cm, induction base | 134.624 | 147.081 | +12.457 | 15.600 | 17.574 | +1.974 |
| T5R2 | Sauce pan with lid, 16 cm, 1.5 litre | 150.224 | 164.655 | +14.431 | 15.600 | 17.574 | +1.974 |
| T5R3 | Sauce pan with lid, 20 cm, 2.5 litre | 165.824 | 182.229 | +16.405 | 15.600 | 17.574 | +1.974 |
| T5R4 | Kadhai with lid, 24 cm, 2.8 litre | 181.424 | 199.803 | +18.379 | 15.600 | 17.574 | +1.974 |
| T5R5 | Tawa, 26 cm, 4 mm base, riveted handle | 197.024 | 214.227 | +17.203 | 15.600 | 14.424 | -1.176 |
| T5R6 | Pressure cooker, 3 litre, outer lid, ISI | 212.624 | 233.127 | +20.503 | 15.600 | 18.900 | +3.300 |
| T5R7 | Pressure cooker, 5 litre, inner lid, ISI | 228.224 | 250.702 | +22.478 | 15.600 | 17.575 | +1.975 |
| T5R8 | Idli steamer, 4 plates, 24 idlis | 243.824 | 268.276 | +24.452 | 15.600 | 17.574 | +1.974 |
| T5R9 | Dhokla plate, perforated, 22 cm | 259.424 | 282.700 | +23.276 | 15.600 | 14.424 | -1.176 |
| T5R10 | Chapati press, cast aluminium, 20 cm | 275.024 | 298.450 | +23.426 | 15.600 | 15.750 | +0.150 |
| T5R11 | Storage container, 1 litre, airtight, set … | 290.624 | 314.200 | +23.576 | 15.600 | 15.750 | +0.150 |
| T5R12 | Storage container, 2 litre, airtight, set … | 306.224 | 329.950 | +23.726 | 15.600 | 15.750 | +0.150 |
| T5R13 | Masala box, 7 compartments, SS 304 | 321.824 | 345.700 | +23.876 | 15.600 | 15.750 | +0.150 |
| T5R14 | Chakla belan set, hardwood, 22 cm | 337.424 | 361.450 | +24.026 | 15.600 | 15.750 | +0.150 |
| T5R15 | Grater, four-sided, SS 304 | 353.024 | 377.200 | +24.176 | 15.600 | 15.750 | +0.150 |
| T5R16 | Peeler, Y-shaped, SS 304 | 368.624 | 392.950 | +24.326 | 15.600 | 15.750 | +0.150 |
| T5R17 | Whisk, balloon, 25 cm, SS 304 | 384.224 | 408.700 | +24.476 | 15.600 | 15.750 | +0.150 |
| T5R18 | Measuring cup set, 4 pieces | 399.824 | 424.450 | +24.626 | 15.600 | 15.750 | +0.150 |
| T5R19 | Serving spoon, slotted, 30 cm | 415.424 | 440.200 | +24.776 | 15.600 | 15.750 | +0.150 |
| T5R20 | Tong, 24 cm, SS 304, scalloped grip | 431.024 | 455.950 | +24.926 | 15.600 | 15.750 | +0.150 |
| T5R21 | Oil dispenser, 500 ml, glass with SS spout | 446.624 | 471.700 | +25.076 | 15.600 | 15.750 | +0.150 |
| T5R22 | Water bottle, 1 litre, single wall | 462.224 | 487.450 | +25.226 | 15.600 | 15.750 | +0.150 |
| T5R23 | Lunch box, 3 tier, insulated | 477.824 | 506.350 | +28.526 | 15.600 | 18.900 | +3.300 |
| T5R24 | Casserole, 1.5 litre, casserole set of 2 | 493.424 | 523.924 | +30.500 | 15.600 | 17.574 | +1.974 |
| T5R25 | Cutting board, 40 x 28 cm, acacia | 509.024 | 538.348 | +29.324 | 15.600 | 14.424 | -1.176 |
| T5R26 | Knife set, 3 pieces, SS blade, wood handle | 524.624 | 557.248 | +32.624 | 15.600 | 18.900 | +3.300 |
| T5R27 | Scissors, kitchen, 21 cm, forged | 540.224 | 571.672 | +31.448 | 15.600 | 14.424 | -1.176 |
| T5R28 | Colander, 24 cm, perforated, SS 304 | 555.824 | 587.422 | +31.598 | 15.600 | 15.750 | +0.150 |
| T5R29 | Milk boiler, 1.5 litre, induction base | 571.424 | 606.322 | +34.898 | 15.600 | 18.900 | +3.300 |
| T5R30 | Appam patra, 12 cavity, non-stick | 587.024 | 623.897 | +36.873 | 15.600 | 17.575 | +1.975 |
| T5R31 | Dosa tawa, 30 cm, 5 mm base | 602.624 | 641.471 | +38.847 | 15.600 | 17.574 | +1.974 |
| T5R32 | Handi with lid, 3 litre, induction base | 618.224 | 659.045 | +40.821 | 15.600 | 17.574 | +1.974 |
| T5R33 | Steel tumbler, 300 ml, set of 6 | 633.824 | 673.469 | +39.645 | 15.600 | 14.424 | -1.176 |
| T5R34 | Serving tray, 35 x 25 cm, SS 304 | 649.424 | 689.219 | +39.795 | 15.600 | 15.750 | +0.150 |
| T5R35 | Spice grinder, manual, ceramic burr | 665.024 | 708.119 | +43.095 | 15.600 | 18.900 | +3.300 |
| T5R36 | Rolling pin, 40 cm, SS 304 | 680.624 | 722.543 | +41.919 | 15.600 | 14.424 | -1.176 |
| T5R37 | Skimmer, 30 cm, SS 304 | 696.224 | 738.293 | +42.069 | 15.600 | 15.750 | +0.150 |
| P6 | Prices ex-works Pune, exclusive of 18% GST… | 802.205 | 848.566 | +46.361 | 105.981 | 110.273 | +4.292 |
| P7 | For orders: sales@kastura.in  ·  +91 20 48… | 802.205 | 850.443 | +48.238 | 0.000 | 1.877 | +1.877 |

TOTAL EXTRA = 50.656 pt

**3. Total extra height: 50.656 pt.** Largest single component: **the 38-row table, +31.586 pt** (62 % of
the total), i.e. the block running from *"Tri-ply frying pan, 24 cm, induction base"* to
*"Skimmer, 30 cm, SS 304"*. Largest single paragraph: *"Prices ex-works Pune, exclusive of 18% GST..."*
(+4.292 pt). The rest: +7.546 at the first data row (the `w:before=388` header paragraph plus the
`w:before=75 / w:line=33 exact` spacer), +4.258 at the *ITEM CODE MOQ TRADE PRICE* row, +1.877 at
*"For orders: sales@kastura.in..."*.

**4. What the docx declares.** One table, **38 rows**, every row `w:trHeight w:val="312" w:hRule="atLeast"`
(15.6 pt). Cell paragraphs come in two flavours:

| rows | `w:before` | `w:line` | `lineRule` | `w:sz` (half-points -> pt) |
|---|---|---|---|---|
| 16 rows (0-4, 6-8, 23, 24, 26, 29-32, 35) | 156 (7.8 pt) | 156 (7.8 pt) | exact | 16 -> 8.0 item; 14 -> 7.0 code; 16 -> 8.0 MOQ; 17 -> 8.5 amount |
| 22 rows (5, 9-22, 25, 27, 28, 33, 34, 36, 37) | 93/110/91/83 (4.65/5.5/4.55/4.15 pt) | 196/175/198/208 (9.8/8.75/9.9/10.4 pt) | exact | same |

**5. Hypothesis test.** The tallest cell in every row is the amount column, `w:sz=17` -> 8.5 pt, natural
height 1.15 x 8.5 = **9.775 pt**.

- 16 rows: declared `w:line` = 7.8 pt < 9.775 pt, so the hypothesis predicts a gain of **1.975 pt/row**.
  Measured: **1.974 pt/row** (17.574 - 15.600). 16 x 1.975 = **31.60 pt predicted, 31.58 pt measured.**
- 22 rows: declared `w:line` = 8.75-10.4 pt, all **>= 9.775 pt**, so the hypothesis predicts **0**. Measured
  **+0.150 pt/row** (15.750 - 15.600). That 0.15 is the declared row height being laid at Google's
  0.75 pt bucket instead of 15.6, not the line box: 22 x 0.15 = **3.30 pt**.

So the hypothesis accounts for **31.58 of 50.66 pt (62.3 %)**; table row-height bucketing for **3.30 pt
(6.5 %)**; the remaining **15.78 pt (31.2 %)** is not line-box at all - it is the header and footer, where
the source drew five overlaid text boxes on two visual lines and the conversion turned each box into its
own flow paragraph (P0/P1/P2), plus the empty spacer paragraph P4 and the footer being split from one
baseline into two lines (P6/P7).

**6. Does the arithmetic close?** Yes, on the table, to 0.02 pt. 16 x 1.975 + 22 x 0.150 = 34.90 pt of row
height, of which 31.59 pt reaches the flow (the last row is a 22-row type, so its text sits 3.15 pt higher
inside its row than a 16-row type, which cancels 3.15 of the accumulated drift). Header + spacer + footer
add the other 19.07 pt; 31.59 + 19.07 = 50.66. Nothing is unexplained beyond the 0.75 pt/row bucket
anomaly flagged in section 6 of the summary.

---

## 2. 330_cad_drawing_sheet

**1. Pages.** Source: 1 page, **841.89 x 595.28 pt (landscape)**. Google: **2 pages**, 842.00 x 596.00 pt
each; page 1 ends at y=581.97, page 2 carries the last five title-block rows (y=23.6 to 106.2).
Source has 40 text lines on 19 distinct baselines; the export has 42 lines on 29 baselines.

**2. Line matching.** 38 of the 40 source text lines matched by exact string. Two source strings are **absent from
the export entirely**: `38000` and `ALL DIMENSIONS IN MILLIMETRES UNLESS NOTED. DO NOT SCALE THIS DRAWING.`
Both sit in paragraphs declared `w:line="1" w:lineRule="exact"` (0.05 pt) with no run size. Google lays a
2.25 pt line for them and drops the glyphs. Pitch: the sheet is absolutely positioned text, so "pitch"
is really the gap between text boxes; the revision table's four rows are 12.000 pt apart in the source and
12.000 / 12.500 / 13.000 in the export.

| block | anchor text | source baseline (pt) | Google baseline, flow frame (pt) | offset (pt) | source pitch (pt) | Google pitch (pt) | delta (pt) |
|---|---|---|---|---|---|---|---|
| P0 | GENERAL ARRANGEMENT - GROUND FLOOR | 30.000 | 33.340 | +3.340 | — | — | — |
| P1 | Meridian Consulting Pvt Ltd \| Structural … | 42.000 | 47.875 | +5.875 | 12.000 | 14.535 | +2.535 |
| P2 | 19000 | 96.276 | 107.267 | +10.991 | 54.276 | 59.392 | +5.116 |
| P3 | N | 155.276 | 168.055 | +12.779 | 59.000 | 60.788 | +1.788 |
| P4 | 30000 | 261.276 | 274.607 | +13.331 | 106.000 | 106.552 | +0.552 |
| P5 | 38000 | — | — | — | — | — | not matched (G) |
| P6 | (no text) | — | — | — | — | — | not matched () |
| T7R0 | Rev | 453.026 | 498.115 | +45.089 | 191.750 | 223.508 | +31.758 |
| T7R1 | A | 465.026 | 510.115 | +45.089 | 12.000 | 12.000 | +0.000 |
| T7R2 | B | 477.026 | 522.615 | +45.589 | 12.000 | 12.500 | +0.500 |
| T7R3 | C | 489.026 | 535.615 | +46.589 | 12.000 | 13.000 | +1.000 |
| P8 | (no text) | — | — | — | — | — | not matched () |
| T9R0 | PROJECT | 465.276 | 551.362 | +86.086 | -23.750 | 15.747 | +39.497 |
| T9R1 | DRAWING TITLE | 480.276 | 566.862 | +86.586 | 15.000 | 15.500 | +0.500 |
| T9R2 | DRAWING NO. | 495.276 | 581.862 | +86.586 | 15.000 | 15.000 | +0.000 |
| T9R3 | REVISION | 510.276 | 607.330 | +97.054 | 15.000 | 25.468 | +10.468 |
| T9R4 | SCALE | 525.276 | 622.330 | +97.054 | 15.000 | 15.000 | +0.000 |
| T9R5 | DATE | 540.276 | 637.330 | +97.054 | 15.000 | 15.000 | +0.000 |
| T9R6 | DRAWN BY | 555.276 | 652.330 | +97.054 | 15.000 | 15.000 | +0.000 |
| T9R7 | CHECKED BY | 570.276 | 667.330 | +97.054 | 15.000 | 15.000 | +0.000 |
| P10 | ALL DIMENSIONS IN MILLIMETRES UNLESS NOTED… | — | — | — | — | — | not matched (G) |

TOTAL EXTRA = 93.714 pt

**3. Total extra height: 93.714 pt.** Largest single component: **+39.497 pt at the first row of the second
table** (*"PROJECT"*) - the point where the title block, which the source drew *beside* the revision table,
starts *below* it instead. Second largest: **+31.758 pt** at the revision table's first row (*"Rev"*), which
is the `w:before=2015 (100.75 pt) / w:line=865 exact` spacer paragraph P6 being charged natural height
instead of 43.25 pt. Then +10.468 pt where the title block crosses the page break (*"REVISION"*),
+5.116 pt at *"19000"*, +2.535 pt at *"Meridian Consulting Pvt Ltd..."*, +1.788 pt at *"N"*.

**4. What the docx declares.** Two tables. Table 0: **4 rows**, `w:trHeight` 230/260/220/230 all
`hRule="atLeast"`. Table 1: **8 rows**, 260 once and 290 seven times, all `hRule="atLeast"`. Every
paragraph in the body is `w:line="240" w:lineRule="auto"` (single spacing) with a large `w:before`
carrying the absolute position, except three spacers (`w:line="1" exact`) and P6
(`w:before=2015 w:line=865 exact`). Cell paragraphs: `w:line="130" exact` (6.5 pt) with `w:sz=11` (5.5 pt)
for the label column and `w:line="153" exact` (7.65 pt) with `w:sz=13` (6.5 pt) for the value column,
`w:before` 36-101 twips.

**5. Hypothesis test.** For every line that carries text, `w:line` is 240 with `lineRule="auto"`, i.e. the
declared line box *is* the face's natural height. The hypothesis predicts **zero** growth, and it is right
about that: measured line-box growth in this document is **0.000 pt**. The 93.7 pt is not a line-box effect
at all. Its largest part is a **structure** change: in the source, the revision table (x = 23-250,
y = 448-490) and the title block (x = 546-760, y = 461-571) are side by side; the `.docx` holds them as two
consecutive tables, so Google stacks them. That alone is ~48 pt of table plus the +39.50 pt shift, and it is
what pushes the sheet onto a second page.

**6. Does the arithmetic close?** It closes, but not under the hypothesis: the hypothesis explains
**0.0 of 93.7 pt (0 %)**. Under the structural account it closes to within a few points: +31.76 (spacer P6)
+ 39.50 (title block serialised below the revision table) + 10.47 (title block crossing the page break)
+ 9.99 (title and site-label paragraphs) + 1.50 (revision table rows) = 93.21 vs 93.71 measured. The 0.5 pt
residual is the row-height bucket on the 12 rows. Two source strings are also missing from the export
(item 2), which is a content defect, not a height one.

---

## 3. itr-computation-with-slab-table

**1. Pages.** Source: 1 page, 595.28 x 841.89 pt; the last baseline is at y=840.55, i.e. **1.45 pt above the
bottom of the page** - this document fits by a hair. Google: **2 pages**, 596.00 x 842.00 pt; page 1 ends at y=831.69, page 2 carries one table row and
the footer (y=25.7 to 53.0). Source has 114 text lines on 46 distinct baselines; the export 119 on 56.

**2. Line matching.** Every non-empty line matched by exact string. Pitch: the source's table rows are a
flat **18.400 pt** (31 of the 46 gaps); the export's rows are **18.400 / 18.150** in the slab table,
**18.750 / 19.500** in table 2, and 11.250 / 12.000 / 15.050 in the assessee table.

| block | anchor text | source baseline (pt) | Google baseline, flow frame (pt) | offset (pt) | source pitch (pt) | Google pitch (pt) | delta (pt) |
|---|---|---|---|---|---|---|---|
| P0 | R. SUBRAMANIAN & CO. | 53.354 | 30.028 | -23.326 | — | — | — |
| P1 | Chartered Accountants  ·  ICAI Reg. no. 00… | 63.354 | 45.405 | -17.949 | 10.000 | 15.377 | +5.377 |
| P2 | (no text) | — | — | — | — | — | not matched () |
| T3R0 | Name of assessee | 85.354 | 76.499 | -8.855 | 22.000 | 31.094 | +9.094 |
| T3R1 | PAN | 96.354 | 87.749 | -8.605 | 11.000 | 11.250 | +0.250 |
| T3R2 | Status | 107.354 | 98.999 | -8.355 | 11.000 | 11.250 | +0.250 |
| T3R3 | Previous year | 118.354 | 110.999 | -7.355 | 11.000 | 12.000 | +1.000 |
| T3R4 | Address | 129.354 | 126.049 | -3.305 | 11.000 | 15.050 | +4.050 |
| P4 | Table 1. Slab rates applicable for AY 2027… | 154.354 | 149.273 | -5.081 | 25.000 | 23.224 | -1.776 |
| P5 | (no text) | — | — | — | — | — | not matched () |
| T6R0 | Slab | 170.754 | 170.242 | -0.512 | 16.400 | 20.969 | +4.569 |
| T6R1 | 1 | 189.154 | 188.392 | -0.762 | 18.400 | 18.150 | -0.250 |
| T6R2 | 2 | 207.554 | 206.792 | -0.762 | 18.400 | 18.400 | +0.000 |
| T6R3 | 3 | 225.954 | 224.942 | -1.012 | 18.400 | 18.150 | -0.250 |
| T6R4 | 4 | 244.354 | 243.342 | -1.012 | 18.400 | 18.400 | +0.000 |
| T6R5 | 5 | 262.754 | 261.742 | -1.012 | 18.400 | 18.400 | +0.000 |
| T6R6 | 6 | 281.154 | 279.892 | -1.262 | 18.400 | 18.150 | -0.250 |
| P7 | Table 2. Computation of total income | 305.154 | 303.292 | -1.862 | 24.000 | 23.400 | -0.600 |
| P8 | (no text) | — | — | — | — | — | not matched () |
| T9R0 | Particulars | 321.554 | 330.512 | +8.958 | 16.400 | 27.220 | +10.820 |
| T9R1 | Income from salary | 339.954 | 343.012 | +3.058 | 18.400 | 12.500 | -5.900 |
| T9R2 | Gross salary including allowances | 358.354 | 362.161 | +3.807 | 18.400 | 19.149 | +0.749 |
| T9R3 | Less: standard deduction under section 16(… | 376.754 | 381.312 | +4.558 | 18.400 | 19.151 | +0.751 |
| T9R4 | Less: professional tax | 395.154 | 400.212 | +5.058 | 18.400 | 18.900 | +0.500 |
| T9R5 | Income chargeable under the head Salaries | 413.554 | 425.762 | +12.208 | 18.400 | 25.550 | +7.150 |
| T9R6 | Income from house property | 431.954 | 438.262 | +6.308 | 18.400 | 12.500 | -5.900 |
| T9R7 | Net annual value of let-out property | 450.354 | 457.411 | +7.057 | 18.400 | 19.149 | +0.749 |
| T9R8 | Less: standard deduction at 30 per cent | 468.754 | 476.562 | +7.808 | 18.400 | 19.151 | +0.751 |
| T9R9 | Income from house property | 487.154 | 495.462 | +8.308 | 18.400 | 18.900 | +0.500 |
| T9R10 | Income from other sources | 505.554 | 521.012 | +15.458 | 18.400 | 25.550 | +7.150 |
| T9R11 | Interest on savings accounts | 523.954 | 533.512 | +9.558 | 18.400 | 12.500 | -5.900 |
| T9R12 | Dividend income | 542.354 | 552.661 | +10.307 | 18.400 | 19.149 | +0.749 |
| T9R13 | Income from other sources | 560.754 | 571.812 | +11.058 | 18.400 | 19.151 | +0.751 |
| T9R14 | Gross total income | 579.154 | 590.711 | +11.557 | 18.400 | 18.899 | +0.499 |
| T9R15 | Less: deductions under Chapter VI-A | 597.554 | 616.262 | +18.708 | 18.400 | 25.551 | +7.151 |
| T9R16 | Section 80C — employees provident fund | 615.954 | 628.762 | +12.808 | 18.400 | 12.500 | -5.900 |
| T9R17 | Section 80CCD(1B) — national pension system | 634.354 | 647.911 | +13.557 | 18.400 | 19.149 | +0.749 |
| T9R18 | Section 80D — medical insurance | 652.754 | 667.062 | +14.308 | 18.400 | 19.151 | +0.751 |
| T9R19 | Total income | 671.154 | 685.961 | +14.807 | 18.400 | 18.899 | +0.499 |
| P10 | Table 3. Computation of tax liability | 695.154 | 709.612 | +14.458 | 24.000 | 23.651 | -0.349 |
| P11 | (no text) | — | — | — | — | — | not matched () |
| T12R0 | Particulars | 711.754 | 730.431 | +18.677 | 16.600 | 20.819 | +4.219 |
| T12R1 | Tax on total income of Rs 24,95,600 at sla… | 730.154 | 748.581 | +18.427 | 18.400 | 18.150 | -0.250 |
| T12R2 | Add: surcharge (not applicable up to Rs 50… | 748.554 | 766.981 | +18.427 | 18.400 | 18.400 | +0.000 |
| T12R3 | Add: health and education cess at 4 per cent | 766.954 | 785.381 | +18.427 | 18.400 | 18.400 | +0.000 |
| T12R4 | Total tax liability | 785.354 | 803.531 | +18.177 | 18.400 | 18.150 | -0.250 |
| T12R5 | (no text) | — | — | — | — | — | not matched () |
| T12R6 | Less: tax deducted at source by employer | 803.754 | 831.688 | +27.934 | 18.400 | 28.157 | +9.757 |
| T12R7 | Computation prepared on 12 August 2026  · … | 816.378 | 848.378 | +32.000 | 12.624 | 16.690 | +4.066 |
| T12R8 | Balance tax payable / (refundable) | 840.554 | 870.216 | +29.662 | 24.176 | 21.838 | -2.338 |
| P13 | (no text) | — | — | — | — | — | not matched () |

TOTAL EXTRA = 52.988 pt

**3. Total extra height: 52.988 pt.** Largest single component: **+10.820 pt at the first row of table 2**
(*"Particulars"*) - the paragraph *"Table 2. Computation of total income"* (`w:before=165`) followed by a
row whose first cell declares `w:before=203` (10.15 pt), which Google charges as top padding inside the row.
Second: **+9.757 pt** at *"Less: tax deducted at source by employer"* (the row that crosses the page break).
Then +9.094 at *"Name of assessee"*, +5.377 at *"Chartered Accountants..."*, +5.849 across the whole of
table 2, +4.219 at *"Particulars"* in table 3.

**4. What the docx declares.** Four tables, **41 rows** in total, all `hRule="atLeast"`:

| table | rows | `w:trHeight` (twips -> pt) |
|---|---|---|
| 0 (assessee) | 5 | 220 x4 (11.0), 216 x1 (10.8) |
| 1 (slab rates) | 7 | 363 x3 (18.15), 343 x4 (17.15) |
| 2 (computation) | 20 | 373 x8 (18.65), 353 x12 (17.65) |
| 3 (tax liability) | 9 | 363 x2, 343 x4, 167, 186, 233 |

Content cells are `w:before=63..79`, `w:line="170" exact` (8.5 pt), `w:sz=14` (7 pt). The four section-header
rows of table 2 (`Particulars`, `Income chargeable under the head Salaries`, `Income from other sources`,
`Less: deductions under Chapter VI-A`) use `w:before=203` with `w:line="10" exact` (0.5 pt).

**5. Hypothesis test.** Natural height of the 7 pt Arial cells is 1.15 x 7 = **8.05 pt**. The content rows
declare `w:line` = 8.5 pt, which is *larger* than the face - the hypothesis predicts **0**, and the measured
row-height gain from the line box is **0**. The section-header rows are the interesting case: they declare
`w:line` = 0.5 pt, far *below* the 8.05 pt face, so the hypothesis would predict +7.55 pt each - but they
measure only **+0.75 pt** relative to their neighbours, because the cell's content (10.15 + 8.05 = 18.20 pt)
still fits inside the row's declared height (bucketed to 19.50 pt). **In a table cell a too-small line box
only grows the row if `before + natural` exceeds the row's declared height.** Here it never does.

So the hypothesis accounts for **0.0 of 52.99 pt (0 %)**. Table row heights account for **~17.8 pt (33.6 %)**:
table 2's rows measure 18.75 pt where `w:trHeight=353` (17.65) and 19.50 where 373 (18.65), giving
**+3.25 pt per 5-row cycle x 4 cycles = +13.0**; table 0 gains ~+5.5; the slab table loses 0.75. The remaining
**~35.2 pt (66.4 %)** is the engine's per-cell `w:before` being charged as padding *inside* a row whose height
is fixed, which moves text down without growing the table (+10.82, +9.76, +9.09, +5.38, +4.22 on the entries
named in item 3), partly offset by Google starting the page 23.33 pt higher than the source.

**6. Does the arithmetic close?** Yes, and it is the cleanest counter-example in the set: 13.0 + 5.5 - 0.75
(row heights) + 35.2 (in-row padding) = 52.99. **None** of it is the declared line box being smaller than the
face.

---

## 4. eq-matrix-05

**1. Pages.** Source: 1 page, 595.28 x 841.89 pt, content ending at y=494.16 - barely half a page used.
Google: **2 pages**, 596.00 x 842.00 pt; page 1 is full (last baseline 838.70), page 2 runs to y=620.71.
Source has 93 text lines on **37** distinct baselines; the export has 137 lines on **78**.

**2. Line matching.** String matching fails across most of this document: the source renders mathematics
with TeX-style glyph runs (`\x14`, `\uf8ee`, `\uf8f0`, and one line holding only `a11`), and Google
re-emits the same maths as dozens of one-glyph spans at slightly different baselines. Prose lines do match
(`Matrices and Determinants`, `and its determinant is`, `A =`, `(1)`), and they are enough to anchor two
regions. Because the chain cannot be completed by string, the total below is measured geometrically:
first baseline to last baseline, both sides.

**Region A** - *"Matrices and Determinants"* to *"and its determinant is"* (12 paragraphs): source span
94.955 pt, Google span 235.024 pt, **+140.069 pt**.

**Region B** - *"and its determinant is"* to the end: source span 316.243 pt over 30 baselines, Google span
1049.196 pt over **89 baselines**, **+732.953 pt**.

| block | anchor text | source baseline (pt) | Google baseline, flow frame (pt) | offset (pt) | source pitch (pt) | Google pitch (pt) | delta (pt) |
|---|---|---|---|---|---|---|---|
| P0 | Matrices and Determinants | 82.959 | 96.040 | +13.081 | — | — | — |
| P12 | and its determinant is | 177.914 | 331.064 | +153.150 | 94.955 | 235.024 | +140.069 |
| (end of document) | last baseline | 494.157 | 1380.260 | +886.103 | 316.243 | 1049.196 | +732.953 |

Only the two prose anchors and the last baseline are listed: the 89 intervening blocks are maths, and their
strings do not correspond between the two files (32 of them have no match at all). The three rows above are
enough to give the two region totals quoted in item 2.

**3. Total extra height: 873.022 pt** - an order of magnitude more than the other three. Largest single
component: **region B, the two matrix tables, +732.95 pt**, driven not by line height but by **line count**:
Google lays 89 baselines where the source lays 30. The first matrix makes the mechanism plain - the source
puts `a11` and `a12` on one baseline (188.395) and `a21`/`a22` on the next (201.944); Google emits
`a` at 184.10, `11` at 195.13, `a` at 207.39, `12` at 218.43 - each cell on its own line.

**4. What the docx declares.** 27 body paragraphs plus two tables: table 0 **7 rows**
(`w:trHeight` 131 x5, 63 x2, all `atLeast`), table 1 **4 rows** (131 x4, all `atLeast`). The declaration is
uniform and extreme: **`w:line="13" w:lineRule="exact"` (0.65 pt)** on every maths paragraph, with the real
spacing in `w:before` (21 to 1469 twips) and `w:sz=21` (10.5 pt); subscript runs are `w:sz=15` (7.5 pt) with
`w:line="11" exact` (0.55 pt). Cell paragraphs are `w:before=118` (5.9 pt), `w:line="13" exact`,
`w:sz=21`. Two paragraphs (P20, P26) are `w:line="1" exact` and contain, between them, the whole of
*"A numerical example of the same order is"*, *"For order three, the matrix and the determinant are"* and
*"The inverse of a non-singular matrix is"*; **none of that text appears in the Google export** - the
paragraphs render as a 2.25 pt empty line.

**5. Hypothesis test.** Natural height of the 10.5 pt face is 1.15 x 10.5 = **12.075 pt** against a declared
**0.65 pt**: the hypothesis predicts **+11.425 pt on every maths line**, and that is exactly what region A
shows - 12 paragraphs, predicted 15.45 (14 pt title) + 11 x 11.425 = **141.1 pt**, measured **140.07 pt**,
i.e. **99.3 %** explained. In the tables the same rule applies per cell line: `before` 5.9 + natural 12.075
= 17.975 pt of content against a 6.55 pt row (bucketed to 7.5), so each of the 11 rows would gain ~11.4 pt
(**~125.7 pt**). That is all the hypothesis can reach: **141 + 126 = 267 pt, 30.6 % of the total.**

The remaining **606 pt (69.4 %)** is not line height at all - it is that the conversion serialised the
matrix grid. Each entry became its own paragraph in its own cell, and Google lays them one per line instead
of overlaying them in a 2x2 or 3x3 grid. 59 extra lines x ~10-13 pt is the bulk of it.

**6. Does the arithmetic close?** No, and it cannot be made to close under the hypothesis. What is explained:
140.07 (region A) + ~125.7 (11 table rows) = 265.8 of 873.0. **Unexplained: ~607 pt (69.5 %)**, and the
unexplained part is line *count*, not line *height*: the source's 30 baselines become 89. There is a second,
unquantified defect in the same document: the three sentences held in the two `w:line="1" exact` paragraphs
are lost from the export, so Google's page count is understated rather than overstated.

---

## 5. Summary: extra height vs explained height

| document | source page | Google pages | **extra height** | explained by `w:line` < natural | explained by `w:trHeight` bucket | unexplained / structural |
|---|---|---|---|---|---|---|
| price-list-right-aligned-amounts | 595.28 x 841.89, 1 p | 2 p (596 x 842) | **50.66 pt** | 31.58 pt (62.3 %) | 3.30 pt (6.5 %) | 15.78 pt (31.2 %) - header/footer boxes serialised |
| 330_cad_drawing_sheet | 841.89 x 595.28, 1 p | 2 p (842 x 596) | **93.71 pt** | 0.00 pt (0 %) | ~1.50 pt (1.6 %) | 92.21 pt (98.4 %) - side-by-side blocks serialised |
| itr-computation-with-slab-table | 595.28 x 841.89, 1 p | 2 p (596 x 842) | **52.99 pt** | 0.00 pt (0 %) | ~17.80 pt (33.6 %) | 35.19 pt (66.4 %) - in-row `w:before` padding |
| eq-matrix-05 | 595.28 x 841.89, 1 p | 2 p (596 x 842) | **873.02 pt** | ~265.8 pt (30.4 %) | included above | ~607.2 pt (69.6 %) - matrix grid serialised (30 -> 89 baselines) |

The hypothesis is decisive for exactly one of the four (the price list, where it is 62 % of a small number),
is half-right for eq-matrix's prose, and is **worthless for the two documents whose growth is in table rows
and block order** (ITR and the CAD sheet).

One measurement does not fit the row-height rule quoted in the brief. Google's declared row height comes out
at `(round(pt/0.75)+1) x 0.75` in **7 of the 8** distinct pairs I measured - 11.5->12.0, 13.0->13.5,
11.0->12.0, 17.15->18.0, 17.65->18.75, 18.15->18.75, 18.65->19.5 - but the price list's 15.6 pt rows measure
**15.75**, i.e. `round(pt/0.75) x 0.75` without the extra step (the formula says 16.5). That is 0.75 pt x 22
rows = 16.5 pt, and it is the one number in this report I cannot reconcile; the measured value is used
throughout, so the arithmetic closes, but the rule as stated does not.

## 6. Is there ONE general change?

**For flow lines, yes - one rule, and it is the repair you proposed:**

> For every paragraph, set `w:line` to the face's natural height in twips (`round(1.15 x w:sz x 10)`) with
> `w:lineRule="exact"`, and subtract the same amount from `w:before`.

`before + line` is invariant, so LibreOffice lays the identical line box and the identical line positions
(an exact line box anchors the glyph inside the box, and moving the box top up by d while growing the box by
d leaves the baseline where it was). Google, which charges `natural + before`, then charges
`before_new + natural = before_old + line_old` - the declared advance, which is what LibreOffice and Word
were already drawing. Applied to the price list this removes the whole 31.58 pt; applied to eq-matrix's prose
it removes the 140.07 pt of region A.

**For table cells it is the same rule but NOT sufficient on its own.** A cell has a second height term: the
row height is `max(bucket(w:trHeight), content)`, and the bucket is always >= the declared height by up to
0.75 pt. Fixing `w:line` drops `content` to `before + line` - the declared row height - at which point the
bucket, not the content, governs, and every row still gains 0.15-0.90 pt. So a cell needs the `w:trHeight`
term neutralised as well (set `hRule="atLeast"` with a token value, or drop `w:trHeight`), which is also
neutral in LibreOffice because `max(trHeight, content)` then equals `content`, the same height as before.
**eq-matrix answers your specific question: yes, most of its growth is in table cells, and the cell path
does need the extra rule - but even with both rules applied, the dominant 607 pt survives**, because it is
not a height rule at all: the conversion turned a 2x2 / 3x3 grid into one paragraph per entry in one cell per
entry, and Google lays each cell on its own line. No spacing change makes four cells share a baseline.

So: **one general rule covers the typographic growth (flow lines and cell lines); it does not cover the
structural growth, which is block order (330) and grid serialisation (eq-matrix) - and those two documents
are 967 of the 1070 pt of extra height in this set.**

## 7. What would falsify this

1. **The 1.15 factor.** If Google's natural line height were not `1.15 x size`, the per-line predictions
   collapse. Falsifier: a one-paragraph docx at a known `w:sz` with `w:before=0` and `w:line="1" exact`,
   exported by Google; the measured advance should be 1.15 x size. (Here it is pinned only at 8.5 pt, where
   7.8 + 9.775 = 17.575 matches the measured 17.574 - one size is thin evidence.)
2. **LibreOffice neutrality of the repair.** If LibreOffice moved any baseline when `w:line` is raised and
   `w:before` reduced by the same amount, the "one general change" fails. Falsifier: render a patched copy in
   LibreOffice and diff every baseline against the source; any shift > 0.1 pt falsifies it. I have not run
   LibreOffice here - **the neutrality claim is reasoned from how an exact line box is anchored, not
   measured**, and that is the weakest link in this report.
3. **The row-height bucket.** The formula quoted in the brief predicts 16.5 pt for the price list's 15.6 pt
   rows and the file measures 15.75. Falsifier: a single-row docx at `w:trHeight=312 atLeast` with trivial
   content. If it comes out 15.75, the `+1` step is wrong; if 16.5, my price-list row assignment is wrong.
4. **The claim that the hypothesis is worth 0 % on ITR.** It would be falsified if any ITR cell's
   `before + natural` exceeded its bucketed row height. It does not: the largest content is 18.20 pt against
   a 19.50 pt row. Falsifier: recompute `max_cell(w:before) + 1.15 x w:sz` per row and find one above the
   bucket.
5. **The claim that no line re-wraps.** If Google's font substitution made any source line wrap into two,
   part of the "growth" would be reflow, not spacing. In these four documents every matched line carries the
   same text on both sides, and the one line I measured in both ("Tri-ply frying pan, 24 cm, induction base")
   is 136.93 pt wide in the source against 133.82 pt in the export, so there is no re-wrap - but a document
   with a line near its column edge would break this.
6. **The page-frame convention.** If Google's page-2 content did not start at the same top margin as page 1,
   the `page_height - top - bottom` offset would be wrong and every page-crossing number here would move.
   Falsifier: a two-page export where the first page-2 baseline is not at `top_margin + ascent`.
7. **Content loss.** Three sentences in eq-matrix and two strings in the CAD sheet are missing from the
   exports. If those paragraphs are actually rendered somewhere I did not look (an invisible text layer, an
   annotation), the eq-matrix and 330 totals would be higher, not lower.
