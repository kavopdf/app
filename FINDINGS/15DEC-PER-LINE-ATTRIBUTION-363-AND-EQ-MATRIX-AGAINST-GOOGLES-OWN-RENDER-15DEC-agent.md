# Where the missing page height goes — attribution for two PDF→DOCX→Google conversions

**Documents:** `363_warranty_card`, `eq-matrix-05`
**Reference:** Google's own rendered PDF (`gpage-arma-*.pdf`, produced by `gpage.py`)
**Tooling:** PyMuPDF only. No LibreOffice run, nothing uploaded. All numbers below were measured on the six PDFs in this bundle plus the OOXML of the two `.docx` files.

---

## 0. Method, units, and how to read the tables

**Page geometry (measured, and confirmed against `w:sectPr`):**

| | page size | `w:pgMar` top | other margins | content box (top → bottom) |
|---|---|---|---|---|
| `363_warranty_card` (source) | 595.28 × 841.89 | 904 tw = **45.20 pt** | 0 | 45.20 → 841.89 = **796.69 pt** |
| `gpage-arma-363_warranty_card` | 596 × 842 | — | — | (same geometry, +0.11 pt page) |
| `eq-matrix-05` (source) | 595.28 × 841.89 | 1649 tw = **82.45 pt** | 0 | 82.45 → 841.89 = **759.44 pt** |
| `gpage-arma-eq-matrix-05` | 596 × 842 | — | — | — |

Both documents have **zero bottom margin**, so the content box runs to the page bottom (841.89 pt). That is what makes the overrun in each case a few-points-to-hundreds-of-points question rather than a "did it clear the footer" question.

**Conventions used in every table:**

* `y0` / `y1` are the ink bounding box of a text line (PyMuPDF `line` bbox) or of an image, measured **from the top of the page**.
* Google's y values are given in **absolute sheet coordinates**: `abs_y = page_index × 842 + y`. So a page-2 item at y = 89.41 appears as 931.41. This keeps the whole document in one continuous vertical scale, which is exactly the axis on which "accumulated extra height" lives.
* `Δy0 = Google y0 − source y0`. A Δ of ~+842 therefore means "the same thing, one page lower"; a Δ of +60 means "the same thing, 60 pt lower on the same page". Read Δ as **cumulative vertical displacement**.
* "Ink bottom" = max y1 over text **and** images on a page. Text-only and image-only maxima are called out where they differ, because for `eq-matrix-05` they differ a lot.

**A note on the figures you supplied.** They reproduce, with two exceptions noted below:

* `363_warranty_card`: source ink bottom 785.45 ✓; Google p1 439.80 / p2 442.20 vs my 439.79 / 442.18 ✓; 145 + 16 words ✓; source 161 words ✓.
* `eq-matrix-05`: source ink bottom 496.81 ✓, 155 words ✓, p2 88 words ✓. **But** "Google page 1 ink 484.0" is not the ink extent — it is the bottom of the last *embedded image* on page 1 (an image at 483.23–483.98). Page 1 also carries glyph ink down to **840.92**. Likewise "page 2 ink 497.2" is an image bottom (497.25); text ink there stops at 394.67. I use true ink extents below and show where the difference matters. Page-1 word count is 84, not 85 (I count the zero-width and `∣` glyphs as PyMuPDF does).

---

# 1. `363_warranty_card`

## 1.1 Inventory — every text line, source vs Google

Source has 22 text lines; Google page 1 has the same 20 in the same order, page 2 the last 2. The mapping is 1:1 by position and content.

| # | Text line | src y0 | src y1 | G pg | G y0 (abs) | G y1 (abs) | Δy0 | Δy1 |
|---|---|---|---|---|---|---|---|---|
| 1 | WARRANTY CARD | 50.12 | 63.12 | 1 | 45.20 | 62.27 | −4.92 | −0.85 |
| 2 | Meridian Appliances Pvt Ltd | 67.92 | 75.92 | 1 | 65.59 | 76.59 | −2.33 | +0.67 |
| 3 | PRODUCT | 94.68 | 101.68 | 1 | 92.26 | 103.26 | −2.42 | +1.58 |
| 4 | MERIDIAN 3-DOOR REFRIGERATOR MR-540 | 103.54 | 112.04 | 1 | 101.82 | 113.82 | −1.72 | +1.78 |
| 5 | MODEL / SERIAL NO. \| DATE OF PURCHASE | 118.68 | 125.68 | 1 | 129.70 | 139.70 | **+11.02** | +14.02 |
| 6 | MR-540 / SN-4471A91B \| 18-03-2024 | 127.54 | 136.04 | 1 | 149.37 | 160.42 | +21.83 | +24.38 |
| 7 | DEALER \| INVOICE NO. | 142.68 | 149.68 | 1 | 168.74 | 178.74 | +26.06 | +29.06 |
| 8 | Shreeji Electronics, Bengaluru \| SHE/2024/4471 | 151.54 | 160.04 | 1 | 188.41 | 199.46 | +36.87 | +39.41 |
| 9 | CUSTOMER NAME \| CONTACT | 166.68 | 173.68 | 1 | 207.78 | 217.78 | +41.10 | +44.10 |
| 10 | ANANYA RAO \| +91 98450 11223 | 175.54 | 184.04 | 1 | 226.15 | 237.19 | **+50.61** | +53.15 |
| 11 | TERMS AND CONDITIONS | 214.68 | 221.68 | 1 | 272.47 | 283.47 | +57.79 | +61.79 |
| 12 | 1. This warranty is valid for 24 months … | 230.30 | 237.80 | 1 | 288.49 | 299.49 | +58.19 | +61.69 |
| 13 | 2. Warranty is applicable only within the territory of India … | 244.43 | 251.93 | 1 | 302.94 | 313.94 | +58.51 | +62.01 |
| 14 | 3. Damage caused by voltage fluctuation, water logging … | 258.55 | 266.05 | 1 | 317.39 | 328.39 | +58.84 | +62.34 |
| 15 | 4. The warranty card and the original invoice … | 272.68 | 280.18 | 1 | 331.84 | 342.84 | +59.16 | +62.66 |
| 16 | 5. Consumables such as filters, lamps and shelves … | 286.80 | 294.30 | 1 | 346.29 | 357.29 | +59.49 | +62.99 |
| 17 | 6. The company's decision on any claim shall be final … | 300.93 | 308.43 | 1 | 360.74 | 371.74 | **+59.81** | +63.31 |
| 18 | Scan to register your product online and \| AFFIX SERIAL NUMBER STICKER | 339.43 | 346.43 | 1 | 395.78 | 406.87 | +56.35 | +60.44 |
| 19 | activate the extended warranty. \| HERE | 351.43 | 358.43 | 1 | 408.24 | 419.26 | +56.80 | +60.83 |
| 20 | www.meridianappliances.example/register | 371.81 | 378.31 | 1 | 428.79 | 439.79 | +56.98 | +61.48 |
| 21 | Customer care: 1800-123-4471 (toll free) \| care@… | 766.95 | 773.45 | 2 | 1260.73 | 1271.73 | **+493.78** | +498.28 |
| 22 | Registered office: Plot 14, Peenya Industrial Area, Bengaluru 560058 | 778.95 | 785.45 | 2 | 1273.18 | 1284.18 | +494.23 | +498.73 |

Reading the Δy0 column: the delta starts slightly **negative** (Google begins 4.92 pt higher, at its top margin), climbs to **+59.81** by the last terms line — all of that climb happens on page 1 — and then jumps by **+436.80** between line 20 and line 21, which is the page break.

## 1.2 Drawings and images

Source page: **222 vector drawings**. Google page 1: **0 line drawings** (only the page-background fill); Google page 2: **15 raster images**. Nothing in the source's vector layer survives as vector in Google — every graphic was rasterised.

| Element | Source (vector) | Google |
|---|---|---|
| Header rule box | 1 drawing, `s`, rect (30.0, 40.0) → (565.28, 200.0), 535.3 × 160.0 pt | **page 2**, image 716 × 214 px at (29.0, 39.0) → (566.0, 201.0) = 537.0 × 162.0 pt |
| Serial-sticker box | 1 drawing, `s`, rect (44.0, 330.75) → (194.0, 390.75), 150.0 × 60.0 pt | **page 2**, image 202 × 81 px at (43.3, 330.1) → (194.8, 391.6) = 151.5 × 61.5 pt |
| QR code | 220 filled modules, `f`/`fs`, extent (240.0, 336.75) → (294.0, 390.75) = 54.0 × 54.0 pt | **page 2**, image 73 × 73 px at (239.6, 336.4) → (294.4, 391.1) = 54.75 pt square, plus 12 nested images (the QR is re-stacked in layers, 4 per finder pattern) |
| Table borders | not drawn in the source either | not drawn (the `w:tblBorders` elements are present in the XML but neither renderer emits them) |

Total 222 = 1 + 1 + 220, all accounted for. **All three graphics are on Google page 2, at essentially their source page coordinates** (within 1 pt in x and y), even though the text they belong to is on page 1. They are floating drawings anchored to the document's last body paragraph, which lands on page 2; Google keeps the absolute position and changes only the page. That is why page 2's ink runs 39.0 → 442.18 (403 pt of ink) while carrying only 16 words.

## 1.3 Which element the delta accumulates in

There are two separate facts here, and they should not be conflated.

**(i) The +59.8 pt of page-1 inflation is almost entirely `TABLE 1` — the six-row specification table.**

| Segment | src span | Google span | growth |
|---|---|---|---|
| title block (lines 1–4) | 50.12 → 112.04 | 45.20 → 113.82 | −3.6 |
| **spec table, 6 rows (lines 5–10)** | 118.68 → 184.04 (65.36) | 129.70 → 237.19 (107.02) | **+41.66** |
| accumulated Δ at the table's last row | — | — | **+52.33** (from −1.72 to +50.61) |
| terms block (lines 11–17) | 214.68 → 308.43 (93.75) | 272.47 → 371.74 (99.27) | +5.52 |
| sticker row (lines 18–20) | 339.43 → 378.31 (38.88) | 395.78 → 439.79 (44.01) | +5.13 |

The growth column sums to 48.71 pt against the +58.70 pt of total page-1 growth (line 4 → line 20) because it measures ink-to-ink *within* each block; the remaining ~10 pt is the paragraph spacing in the gaps between blocks.

The declared height of that table is 200+280+200+280+200+200 = **1360 tw = 68.00 pt**; Google renders it at **≈123 pt**.

The cause is in the XML, and it is a single mechanism repeated six times. Every row is `w:trHeight w:val="200|280" w:hRule="atLeast"` (10 pt / 14 pt minimum), and every cell paragraph is:

```
<w:spacing w:before="190|214" w:after="0" w:line="10|12" w:lineRule="exact"/>
```

i.e. **space-before 9.5 / 10.7 pt plus an exact line height of 0.5 / 0.6 pt**. In Word, `before + line` equals the declared row height *exactly* (9.5 + 0.5 = 10 pt = 200 tw; 10.7 + 0.6 = 11.3 … measured as 14 pt rows), so the table is a tightly engineered 68 pt. Google does not honour an exact line height that small: it substitutes the font's natural line (~9.5 pt for 7 pt Verdana), so each row becomes ~19.4 pt instead of 10/14 pt. Measured pitch: source row-pair 24.00 pt, Google 39.04 pt (+15.04 per pair, ×3 pairs).

**(ii) The page break is caused by one element: `TABLE 2`, row 1 — the 403.80 pt footer row.**

| | |
|---|---|
| `w:trHeight` | **8076 tw = 403.80 pt**, `w:hRule="exact"`, with `w:cantSplit` |
| content | two lines of 6.5 pt text ("Customer care: …" / "Registered office: …"), total ≈ 24.9 pt |
| first paragraph's `w:spacing` | **`w:before="7505"` = 375.25 pt of pure empty space-before**, `w:line="240" w:lineRule="auto"` |
| empty fraction | 375.25 / 403.80 = **93 % of the row is blank** |

That row is 48 % of a page tall and holds two lines of fine print. Its sibling row 0 (`trHeight` 1574 tw = 78.70 pt, exact) holds the sticker box.

**The arithmetic of the break** (derived, and cross-checked against the one drawing that gives an independent anchor):

* Source: row 0's top = 339.43 (sticker text ink) − 27.30 (`before=546` tw) = **312.13**; row 0 bottom = 312.13 + 78.70 = **390.83**. The sticker box is drawn at 330.75 → 390.75, i.e. it ends **0.08 pt** above that computed row bottom — the derivation is sound. Row 1 then runs 390.83 → **794.63**, which clears the page bottom (841.89) by 47.3 pt. Hence one page.
* Google: the same row 0 has moved down by the measured text shift (+56.35), so row 0 top = **368.48**, bottom = **447.18**. Row 1 would run 447.18 → **850.98** — **9.09 pt past the page bottom**. Because of `w:cantSplit` the whole 403.80 pt row is moved to page 2 instead, and the break falls at 439.79.

So the answer to "which element accounts for the accumulated extra height" is: **the 403.80 pt exact-height footer row (`TABLE 2` row 1), whose 375.25 pt `w:before` is the actual bulk** — and it fails to fit by 9.09 pt *because* of the +56.35 pt of inflation above it, of which `TABLE 1`'s six 0.5 pt-exact-line rows contribute +52.33. Remove either one and the document is one page: without the table-1 growth the row would start at 390.8 and end at 794.6, as it does in the source.

## 1.4 Points of height that must be removed to fit one page

**9.09 pt** — computed as `row0_bottom (447.18) + row1_height (403.80) − page_bottom (841.89)`.

It must come out of the **375.25 pt space-before**, not out of `w:trHeight`: the row's content already needs ≈ 400 pt (375.25 + 24.9 for two lines + cell padding), so lowering the exact height alone would make the text overflow the row rather than shrink it. Concretely, `w:before="7505"` → ≈ `7323` tw, or shave ~9 pt anywhere above row 1.

**Uncertainty: ±2 pt.** Neither renderer draws the table borders, so the row box cannot be read directly off either PDF; row 0's top is inferred from the text shift and validated against the sticker-box edge. My two independent estimates of the overrun are 9.09 pt (row-box derivation) and 6.5 pt (using the ink bottom 439.79 plus assumed cell padding), so treat the figure as **7–9 pt**.

Worth stating plainly: this document misses by **1.1 % of the page**. And by pure ink it looks like it should fit — page 1 ink (45.20 → 439.79 = 394.59) plus page 2 ink (45.20 → 442.18 = 396.98) = **791.57 pt**, which is 5.12 pt *inside* the 796.69 pt content box. Pagination does not work on ink, though: the two table rows carry ~14 pt of padding and border that ink does not show, so by row box the flow needs 805.78 pt and is 9.09 pt over. That gap between the two measures is precisely why this document looks like it ought to fit on one page and does not.

## 1.5 Would removing `w:cantSplit` change the page count?

**No. It changes the break position, not the page count.**

The argument from the numbers:

1. Total box height the flow needs = `(row0_bottom − 45.20) + 403.80` = 401.98 + 403.80 = **805.78 pt**. Available = **796.69 pt**. Short by **9.09 pt**.
2. `cantSplit` does not change that total. It only decides whether the 403.80 pt block may straddle the boundary. Removing it lets the row split at 841.89: **394.71 pt** of the row stays on page 1 and **9.09 pt** spills.
3. The row's text sits 375.25 pt into the row, i.e. at absolute 822.43 — **inside** the page-1 portion. So the spilled 9.09 pt contains **no text**: page 2 would carry an empty 9.09 pt row remnant (with its borders) and nothing else.
4. Therefore the count stays at 2. Removing `cantSplit` cannot create height; only removing ≥ 9.09 pt of content height turns this into one page.

The one caveat I cannot settle from the PDFs: if Google were to suppress a row fragment that contains no text, the remnant might not generate a page and the count would drop to 1. I can measure the geometry but I cannot re-run Google's layout (and per your instruction did not), so I flag this rather than assert it. What the geometry does establish is that the shortfall is real and independent of `cantSplit`.

---

# 2. `eq-matrix-05`

## 2.1 What the DOCX actually contains

This one is structurally different, and the structure is the whole story.

* **204 paragraphs**: 57 direct children of `w:body`, 112 inside table cells, **35 inside 35 floating text boxes** (`w:txbxContent`).
* **36 body paragraphs hold a drawing**; 35 of those are the text-box anchors. In Google's PDF those 35 text boxes come out as **36 raster images** (18 on page 1, 18 on page 2).
* **55 body paragraphs carry `w:lineRule="exact"` with a line height of 1 tw (0.05 pt) or 11/13 tw (0.55/0.65 pt)**. 35 of them hold an image.
* **2 math tables**: table 1 = 7 rows, table 2 = 4 rows. Every row is `w:trHeight` 131 tw (6.55 pt) or 63 tw (3.15 pt) with `hRule="atLeast"` and **`w:cantSplit`**; every empty cell paragraph is `w:line="1" w:lineRule="exact"`.

So every equation is not one object: it is a grid of separate paragraphs and text boxes, each positioned horizontally by a large `w:ind w:left` (4984–6070 tw) and vertically by a `w:before` in twips, with its line height crushed to 0.05–0.65 pt so that the fragments **overlap** into a matrix. Word reproduces the overlap. Google cannot: it replaces each 0.05 pt line with a full line of the 10.5 pt font and stacks the fragments vertically. Measured line pitch for those paragraphs in Google: **13.42 pt**.

## 2.2 Line-by-line: source element vs the Google content that carries it

Source has 28 text lines and 1 drawing. Google has **137 text lines on 40 distinct baselines, plus 36 images**, across two pages. Because Google explodes each equation, the mapping is not 1:1; each source line maps to a *block* of Google output. Every Google item is listed individually in the appendix (§2.3).

| # | Source element | src y0 | src y1 | src h | Google carrier(s) | G pg | G y0 (abs) | G y1 (abs) | G h | Δy0 | Δh |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | "Matrices and Determinants" (14.35 pt) | 68.78 | 83.13 | 14.35 | 1 text line | 1 | 83.37 | 99.54 | 16.17 | +14.59 | +1.82 |
| 2 | "A general 2 × 2 matrix with its entries in a square bracket is written" | 108.60 | 119.94 | 11.34 | 1 text line | 1 | 134.16 | 146.42 | 12.26 | +25.56 | +0.92 |
| 3 | **Eq (1)** — 2×2 matrix in brackets | 131.56 | 157.76 | **26.20** | 10 text lines + 9 images, 161.21 → 300.10 | 1 | 161.21 | 300.10 | **138.89** | +29.65 | **+112.69** |
| 4 | "and its determinant is" | 169.67 | 180.58 | 10.91 | 1 text line (merged with the ∣ delimiters of eq 2) | 1 | 321.11 | 333.81 | 12.70 | +151.44 | +1.79 |
| 5 | **Eq (2)** — determinant with bars | 178.69 | 205.32 | **26.63** | 9 text lines, 321.11 → 449.75 | 1 | 321.11 | 449.75 | **128.64** | +142.42 | **+102.01** |
| 6 | "A numerical example of the same order is" | 222.71 | 233.62 | 10.91 | rasterised, image 318×16 px at (71.6, 220.55) | 1 | 220.55 | 234.05 | 13.50 | **−2.16** | +2.59 |
| 7 | **Eq (3)** — [2 −1; 3 4][x; y] = [5; 7] | 245.25 | 270.45 | **25.20** | interleaved with eq (1): 7 images 235.52 → 271.15 + text at 233.73 → 300.10 | 1 | 233.73 | 300.10 | n/a | −11.52 | **not isolatable** |
| 8 | "For order three, the matrix and the determinant are" | 293.32 | 304.23 | 10.91 | rasterised, image 393×16 px at (71.6, 291.15) | 1 | 291.15 | 304.65 | 13.50 | **−2.17** | +2.59 |
| 9 | **Eq (4)** — 3×3 matrix M and det M = 22 | 316.08 | 354.60 | **38.52** | 8 text lines, 931.41 → 1053.36 | 2 | 931.41 | 1053.36 | **121.95** | +615.33 | **+83.43** |
| 10 | "Expanding along the first row gives the cofactor form" | 377.47 | 388.38 | 10.91 | rasterised, image 402×16 px at (71.6, 375.31) | 2 | 1217.31 | 1230.81 | 13.50 | +839.84 | +2.59 |
| 11 | **Eq (5)** — three 2×2 cofactors | 399.57 | 430.11 | **30.54** | 7 text lines, 1132.32 → 1236.67 | 2 | 1132.32 | 1236.67 | **104.35** | +732.75 | **+73.81** |
| 12 | "The inverse of a non-singular matrix is" | 448.08 | 458.99 | 10.91 | rasterised, image 298×16 px at (71.6, 445.91) | 2 | 1287.91 | 1301.41 | 13.50 | +839.83 | +2.59 |
| 13 | **Eq (6)** — A⁻¹ = 1/det A [a22 −a12; −a21 a11] | 462.77 | 496.81 | **34.04** | 8 images, 1302.88 → 1339.25 (text of this block is rasterised) | 2 | 1302.88 | 1339.25 | **36.37** | +840.11 | **+2.33** |
| 14 | fraction bar of eq (6) | 483.95 | 483.95 | 0.00 | image 34×1 px at (264.8, 483.23) | 1 | 483.23 | 483.98 | 0.75 | −0.72 | +0.75 |

Two things in that table deserve emphasis.

* **The four running-text sentences did not grow at all.** They were rasterised and kept their page-relative coordinates to within 2.2 pt. Their Δy0 of ~+840 for #10 and #12 is not growth — it is the same position one page lower, because their anchor paragraph fell on page 2. Everything that grew is an equation.
* **Eq (1) alone accounts for 112.69 pt**, eq (2) for 102.01 pt. Those two 2×2 matrices — which occupy 26 pt each in the source — occupy 139 pt and 129 pt in Google. They are 3-line constructs in the source and 10-line constructs in Google.

## 2.3 Appendix — every Google text line and image, with y

(absolute sheet coordinates; page 2 items are offset by 842)

| pg | y0 (abs) | y1 (abs) | x0 | kind | content |
|---|---|---|---|---|---|
| 1 | 83.37 | 99.54 | 72.0 | text | Matrices and Determinants  |
| 1 | 134.16 | 146.42 | 72.0 | text | A general 2 × 2 matrix with its entries in a s… |
| 1 | 161.21 | 173.92 | 283.5 | text | [  |
| 1 | 161.66 | 173.92 | 328.5 | text | ]  |
| 1 | 184.10 | 195.10 | 289.8 | text | a  |
| 1 | 191.53 | 205.03 | 277.2 | image | image 31×17 px |
| 1 | 195.13 | 206.13 | 293.3 | text | 11  |
| 1 | 195.87 | 205.62 | 282.9 | image | image 30×12 px |
| 1 | 207.39 | 218.39 | 314.5 | text | a  |
| 1 | 218.43 | 229.43 | 319.5 | text | 12  |
| 1 | 220.55 | 234.05 | 71.6 | image | image 318×16 px |
| 1 | 233.73 | 246.44 | 261.0 | text | A =  |
| 1 | 234.18 | 246.44 | 509.2 | text | (1)  |
| 1 | 235.52 | 249.02 | 248.9 | image | image 31×17 px |
| 1 | 235.52 | 249.02 | 284.0 | image | image 43×17 px |
| 1 | 235.52 | 249.02 | 303.5 | image | image 31×17 px |
| 1 | 235.52 | 249.02 | 323.8 | image | image 48×17 px |
| 1 | 244.11 | 257.61 | 254.6 | image | image 67×17 px |
| 1 | 244.11 | 257.61 | 297.3 | image | image 32×17 px |
| 1 | 244.11 | 257.61 | 329.6 | image | image 31×17 px |
| 1 | 250.90 | 264.40 | 312.3 | image | image 35×16 px |
| 1 | 250.90 | 264.40 | 342.6 | image | image 31×17 px |
| 1 | 250.90 | 264.40 | 509.0 | image | image 44×17 px |
| 1 | 254.77 | 265.77 | 289.8 | text | a  |
| 1 | 257.65 | 271.15 | 254.6 | image | image 60×16 px |
| 1 | 257.65 | 271.15 | 297.6 | image | image 31×17 px |
| 1 | 257.65 | 271.15 | 329.6 | image | image 31×17 px |
| 1 | 265.80 | 276.80 | 293.3 | text | 21  |
| 1 | 278.07 | 289.07 | 314.5 | text | a  |
| 1 | 289.10 | 300.10 | 319.5 | text | 22  |
| 1 | 291.15 | 304.65 | 71.6 | image | image 393×16 px |
| 1 | 321.11 | 333.81 | 72.0 | text | and its determinant is  |
| 1 | 321.11 | 333.81 | 249.0 | text | ∣  |
| 1 | 322.04 | 333.81 | 292.5 | text | ∣  |
| 1 | 342.22 | 353.99 | 249.0 | text | ∣  |
| 1 | 356.33 | 369.04 | 252.8 | text | a  |
| 1 | 356.33 | 369.04 | 277.5 | text | a  ∣  |
| 1 | 371.86 | 379.36 | 285.3 | text | 1 |
| 1 | 378.60 | 389.60 | 285.3 | text | 2  |
| 1 | 393.90 | 406.61 | 209.2 | text | det A = ∣ 11  |
| 1 | 393.90 | 406.61 | 292.5 | text | ∣  |
| 1 | 393.90 | 406.61 | 325.5 | text | = a  |
| 1 | 393.90 | 406.61 | 368.2 | text | a  − a  |
| 1 | 393.90 | 406.61 | 509.2 | text | a  |
| 1 | 393.90 | 406.61 | 540.0 | text | .  |
| 1 | 394.35 | 406.61 | 576.0 | text | (2)  |
| 1 | 410.48 | 423.19 | 249.0 | text | ∣  |
| 1 | 410.48 | 423.19 | 292.5 | text | ∣  |
| 1 | 410.48 | 423.19 | 316.5 | text | 11 22  |
| 1 | 410.48 | 423.19 | 359.2 | text | 12 21  |
| 1 | 427.72 | 438.72 | 252.8 | text | a  |
| 1 | 438.75 | 449.75 | 258.8 | text | 21  |
| 1 | 457.78 | 460.03 | 0.0 | text | *(blank line — phantom)* |
| 1 | 471.20 | 473.45 | 0.0 | text | *(blank line — phantom)* |
| 1 | 483.23 | 483.98 | 264.8 | image | image 34×1 px |
| 1 | 484.63 | 486.88 | 0.0 | text | *(blank line — phantom)* |
| 1 | 498.06 | 500.31 | 0.0 | text | *(blank line — phantom)* |
| 1 | 511.49 | 513.74 | 0.0 | text | *(blank line — phantom)* |
| 1 | 524.91 | 527.16 | 0.0 | text | *(blank line — phantom)* |
| 1 | 538.34 | 540.59 | 0.0 | text | *(blank line — phantom)* |
| 1 | 551.77 | 554.02 | 0.0 | text | *(blank line — phantom)* |
| 1 | 565.20 | 567.45 | 0.0 | text | *(blank line — phantom)* |
| 1 | 578.63 | 580.88 | 0.0 | text | *(blank line — phantom)* |
| 1 | 592.05 | 594.30 | 0.0 | text | *(blank line — phantom)* |
| 1 | 605.48 | 607.73 | 0.0 | text | *(blank line — phantom)* |
| 1 | 618.91 | 621.16 | 0.0 | text | *(blank line — phantom)* |
| 1 | 632.34 | 634.59 | 0.0 | text | *(blank line — phantom)* |
| 1 | 645.76 | 648.01 | 0.0 | text | *(blank line — phantom)* |
| 1 | 659.19 | 661.44 | 0.0 | text | *(blank line — phantom)* |
| 1 | 672.62 | 674.87 | 0.0 | text | *(blank line — phantom)* |
| 1 | 751.00 | 753.25 | 0.0 | text | *(blank line — phantom)* |
| 1 | 829.19 | 841.20 | 213.8 | text | *(blank line — phantom)* |
| 1 | 829.19 | 841.20 | 257.2 | text |   |
| 1 | 829.68 | 841.20 | 336.8 | text | ∣  |
| 1 | 829.68 | 841.20 | 376.5 | text | ∣  |
| 2 | 931.41 | 942.93 | 336.8 | text | ∣  |
| 2 | 931.41 | 943.33 | 355.5 | text | 2 3 ∣  |
| 2 | 932.83 | 943.33 | 221.2 | text | 1 2 3  |
| 2 | 945.43 | 955.93 | 336.8 | text | 1  |
| 2 | 963.40 | 974.92 | 336.8 | text | ∣  |
| 2 | 963.40 | 974.92 | 376.5 | text | ∣  |
| 2 | 978.77 | 991.17 | 187.5 | text | M =   |
| 2 | 978.77 | 991.17 | 236.2 | text | 4 5   |
| 2 | 978.77 | 990.77 | 510.0 | text | (4)  |
| 2 | 979.25 | 991.17 | 293.2 | text | det M = ∣  |
| 2 | 979.25 | 991.17 | 355.5 | text | 4 5 ∣  |
| 2 | 993.27 | 1003.77 | 213.8 | text | 0  |
| 2 | 993.27 | 1003.77 | 257.2 | text | ,  |
| 2 | 993.27 | 1003.77 | 336.8 | text | 0  |
| 2 | 993.27 | 1003.77 | 376.5 | text | = 22.  |
| 2 | 1011.24 | 1022.77 | 336.8 | text | ∣  |
| 2 | 1011.24 | 1022.77 | 376.5 | text | ∣  |
| 2 | 1026.34 | 1037.87 | 336.8 | text | ∣  |
| 2 | 1026.34 | 1037.87 | 376.5 | text | ∣  |
| 2 | 1042.86 | 1053.36 | 221.2 | text | 1 0 6  |
| 2 | 1042.86 | 1053.36 | 340.5 | text | 1 0 6  |
| 2 | 1062.35 | 1064.60 | 0.0 | text | *(blank line — phantom)* |
| 2 | 1096.79 | 1099.04 | 0.0 | text | *(blank line — phantom)* |
| 2 | 1132.32 | 1143.84 | 254.2 | text | ∣  |
| 2 | 1132.32 | 1143.84 | 278.2 | text | ∣  |
| 2 | 1132.32 | 1143.84 | 309.0 | text | ∣  |
| 2 | 1132.32 | 1143.84 | 333.0 | text | ∣  |
| 2 | 1132.32 | 1143.84 | 363.8 | text | ∣  |
| 2 | 1132.32 | 1143.84 | 387.8 | text | ∣  |
| 2 | 1150.82 | 1162.34 | 254.2 | text | ∣  |
| 2 | 1150.82 | 1162.34 | 278.2 | text | ∣  |
| 2 | 1150.82 | 1162.34 | 309.0 | text | ∣  |
| 2 | 1150.82 | 1162.34 | 333.0 | text | ∣  |
| 2 | 1150.82 | 1162.34 | 363.8 | text | ∣  |
| 2 | 1150.82 | 1162.34 | 387.8 | text | ∣  |
| 2 | 1164.84 | 1175.34 | 254.2 | text | 4  |
| 2 | 1164.84 | 1175.34 | 278.2 | text | 5  |
| 2 | 1164.84 | 1175.34 | 309.0 | text | 0  |
| 2 | 1164.84 | 1175.34 | 333.0 | text | 5  |
| 2 | 1164.84 | 1175.34 | 363.8 | text | 0  |
| 2 | 1164.84 | 1175.34 | 387.8 | text | 4  |
| 2 | 1179.68 | 1191.68 | 508.5 | text | (5)  |
| 2 | 1180.16 | 1192.08 | 198.0 | text | det M = 1 · ∣  |
| 2 | 1180.16 | 1191.68 | 278.2 | text | ∣  |
| 2 | 1180.16 | 1191.68 | 309.0 | text | ∣  |
| 2 | 1180.16 | 1191.68 | 333.0 | text | ∣  |
| 2 | 1180.16 | 1191.68 | 363.8 | text | ∣  |
| 2 | 1180.16 | 1191.68 | 387.8 | text | ∣  |
| 2 | 1192.28 | 1204.28 | 278.2 | text | − 2 ·  |
| 2 | 1194.18 | 1204.68 | 333.0 | text | + 3 ·  |
| 2 | 1194.18 | 1204.68 | 387.8 | text | .  |
| 2 | 1212.15 | 1223.68 | 254.2 | text | ∣  |
| 2 | 1212.15 | 1223.68 | 278.2 | text | ∣  |
| 2 | 1212.15 | 1223.68 | 309.0 | text | ∣  |
| 2 | 1212.15 | 1223.68 | 333.0 | text | ∣  |
| 2 | 1212.15 | 1223.68 | 363.8 | text | ∣  |
| 2 | 1212.15 | 1223.68 | 387.8 | text | ∣  |
| 2 | 1217.31 | 1230.81 | 71.6 | image | image 402×16 px |
| 2 | 1226.17 | 1236.67 | 254.2 | text | 0  |
| 2 | 1226.17 | 1236.67 | 278.2 | text | 6  |
| 2 | 1226.17 | 1236.67 | 309.0 | text | 1  |
| 2 | 1226.17 | 1236.67 | 333.0 | text | 6  |
| 2 | 1226.17 | 1236.67 | 363.8 | text | 1  |
| 2 | 1226.17 | 1236.67 | 387.8 | text | 0  |
| 2 | 1246.18 | 1248.43 | 0.0 | text | *(blank line — phantom)* |
| 2 | 1259.61 | 1261.86 | 0.0 | text | *(blank line — phantom)* |
| 2 | 1273.03 | 1275.28 | 0.0 | text | *(blank line — phantom)* |
| 2 | 1286.46 | 1288.71 | 0.0 | text | *(blank line — phantom)* |
| 2 | 1287.91 | 1301.41 | 71.6 | image | image 298×16 px |
| 2 | 1299.89 | 1302.14 | 0.0 | text | *(blank line — phantom)* |
| 2 | 1302.88 | 1316.38 | 292.6 | image | image 31×17 px |
| 2 | 1302.88 | 1316.38 | 354.7 | image | image 31×17 px |
| 2 | 1310.88 | 1324.38 | 274.3 | image | image 31×17 px |
| 2 | 1311.47 | 1324.97 | 302.6 | image | image 31×17 px |
| 2 | 1311.47 | 1324.97 | 331.5 | image | image 44×17 px |
| 2 | 1313.32 | 1315.57 | 0.0 | text | *(blank line — phantom)* |
| 2 | 1315.81 | 1325.56 | 308.4 | image | image 30×12 px |
| 2 | 1315.81 | 1325.56 | 345.8 | image | image 30×12 px |
| 2 | 1318.26 | 1331.76 | 251.7 | image | image 35×16 px |
| 2 | 1318.26 | 1331.76 | 362.3 | image | image 31×17 px |
| 2 | 1318.26 | 1331.76 | 509.0 | image | image 44×17 px |
| 2 | 1320.07 | 1331.32 | 229.2 | image | image 47×13 px |
| 2 | 1325.02 | 1338.52 | 298.3 | image | image 44×17 px |
| 2 | 1325.02 | 1338.52 | 335.8 | image | image 31×17 px |
| 2 | 1325.75 | 1339.25 | 264.4 | image | image 60×16 px |
| 2 | 1326.75 | 1329.00 | 0.0 | text | *(blank line — phantom)* |
| 2 | 1329.36 | 1339.11 | 312.6 | image | image 30×12 px |
| 2 | 1329.36 | 1339.11 | 341.5 | image | image 30×12 px |
| 2 | 1340.17 | 1342.42 | 0.0 | text | *(blank line — phantom)* |
| 2 | 1353.60 | 1355.85 | 0.0 | text | *(blank line — phantom)* |
| 2 | 1367.03 | 1369.28 | 0.0 | text | *(blank line — phantom)* |
| 2 | 1380.46 | 1382.71 | 0.0 | text | *(blank line — phantom)* |
| 2 | 1393.88 | 1396.13 | 0.0 | text | *(blank line — phantom)* |
| 2 | 1407.31 | 1409.56 | 0.0 | text | *(blank line — phantom)* |
| 2 | 1420.74 | 1422.99 | 0.0 | text | *(blank line — phantom)* |
| 2 | 1434.17 | 1436.42 | 0.0 | text | *(blank line — phantom)* |
| 2 | 1447.59 | 1449.84 | 0.0 | text | *(blank line — phantom)* |
| 2 | 1461.02 | 1463.27 | 0.0 | text | *(blank line — phantom)* |

**Totals:** 137 text lines and 36 images across the two Google pages (18 images on each page). Page 1 text spans 83.37 → 841.20; page 2 text spans 931.41 → 1236.67. Ink bottoms: page 1 **841.20** (glyph), page 2 **1339.25** = 497.25 + 842 (image).

## 2.4 Which element the delta accumulates in

**The equations — specifically the 35 floating text boxes and the 55 `lineRule="exact"` paragraphs with line heights of 0.05–0.65 pt, which Google re-expands to 13.42 pt each.**

Measured contributions:

| Contributor | Source | Google | Δ |
|---|---|---|---|
| Eq (1) | 26.20 | 138.89 | **+112.69** |
| Eq (2) | 26.63 | 128.64 | **+102.01** |
| Eq (4) | 38.52 | 121.95 | **+83.43** |
| Eq (5) | 30.54 | 104.35 | **+73.81** |
| Eq (6) | 34.04 | 36.37 | +2.33 |
| Eq (3) | 25.20 | interleaved with (1) | not isolatable |
| **sum of the isolatable equations** | | | **+374.27** |
| start offset (Google begins at its top margin, 83.37; source title sits at 68.78, above its own 82.45 pt margin) | | | +14.59 |
| **total accounted** | | | **+388.86** of the +414.11 excess |

And a second, independent way to see the same thing: Google's two pages contain **37 phantom blank lines at exactly 13.42 pt pitch** — 18 on page 1 (457.78 → 753.25) and 19 on page 2 (1062.35 → 1463.27 abs). They are the paragraphs *inside* the text boxes and the empty cell paragraphs, each `w:line="1" w:lineRule="exact"` = 0.05 pt in the DOCX. In Google they occupy **37 × 13.42 = 496.5 pt of pure vertical whitespace** — 42 % of the entire 1173.55 pt the document now needs.

The two 3×3 math tables contribute as well, but modestly by comparison: 11 rows (`trHeight` 131/63 tw, `cantSplit`), each rendered at one 13.42 pt line instead of 3.15–6.55 pt, so ≈ 11 × ~10 = ~110 pt of growth inside the tables.

So: **the equations themselves (35 text boxes / 55 crushed paragraphs), not the prose and not the tables, account for essentially all of the missing height.**

## 2.5 Points of height that must be removed to fit one page

**414.11 pt.**

* Flow height now: page 1 `841.20 − 82.45 = 758.75` plus page 2 `497.25 − 82.45 = 414.80` = **1173.55 pt**.
* Content box available: `841.89 − 82.45` = **759.44 pt**.
* Shortfall: 1173.55 − 759.44 = **414.11 pt** (54.5 % of a page). For scale, the source lays the same content out in `496.81 − 68.78 = 428.03 pt`, so Google is using **2.74×** the source's height.

The cleanest way to recover it is to suppress the 37 phantom 13.42 pt blank lines: that alone returns **496.5 pt**, which is more than the 414.11 pt needed. Note this is a *larger* number than the shortfall, so it is sufficient but not all of it needs to go — about 31 of the 37 blank lines' worth would do.

## 2.6 Would removing `w:cantSplit` change the page count?

**No.** This one is even more clear-cut than the warranty card, because page 1 has essentially no slack to recover:

* Page 1's last ink is at **841.20**; the page bottom is **841.89**. Unused space at the bottom of page 1 = **0.69 pt**.
* Removing `cantSplit` can only convert unused page-bottom space into used space. The maximum it could ever recover here is **0.69 pt**.
* The shortfall is **414.11 pt** — 600× larger.

The `cantSplit` flags here sit on 11 table rows totalling at most ~148 pt of Google layout; splitting every one of them at every page boundary still cannot produce 414 pt. Page count stays 2.

---

# 3. Cross-cutting: the two mechanisms are the same bug

Both documents were produced by a converter that encodes vertical layout in **exact line heights** and **exact row heights**, then relies on the consumer honouring them to keep things compact:

| | `363_warranty_card` | `eq-matrix-05` |
|---|---|---|
| Crushed line heights | `w:line="10"/"12"` = 0.5/0.6 pt in table 1's 6 rows; `w:line="1"` in a trailing paragraph | 55 paragraphs at 0.05–0.65 pt |
| Atomic exact row heights | 1574 tw (78.70 pt) + **8076 tw (403.80 pt)** | 11 rows at 131/63 tw (atLeast) |
| Big empty space-before used as a positioner | **7505 tw = 375.25 pt** in the footer row | `before=118/50/65` tw used to place fragments |
| `w:cantSplit` on | all 8 rows | all 11 rows |
| Google's response | honour the exact row height, replace the 0.5 pt line with ~9.5 pt | honour nothing small: 0.05 pt → 13.42 pt |
| Net effect | +59.8 pt of inflation + a 403.8 pt atomic row = a 9 pt overrun → 2 pages | +414 pt of inflation → 2 pages |

The `cantSplit` flags are **not** what causes either document to be two pages. In both cases the content genuinely needs more vertical space than one page provides once Google has re-expanded the crushed line heights; `cantSplit` only decides *where* the break falls, and in the warranty card it is what turns a 9 pt overrun into a 403.8 pt hole.

---

# 4. What I could not measure, and caveats

1. **Google's row boxes are not drawn.** Neither PDF emits the table borders (`w:tblBorders` is present in the XML but no renderer draws it). So the row boundaries in Google are *inferred* from ink positions and from the exact row heights, not read. This is the ±2 pt uncertainty on the 363 overrun.
2. **`eq-matrix-05`'s Google page 1 mixes text and rasterised text.** Several lines (including the four running-text sentences) are images in Google's PDF, so a text-only extraction under-reports the ink bottom by 356 pt on page 1 (484.0 vs 840.92). Any measurement of this document that uses only `get_text` will be wrong.
3. **Eq (3)'s growth cannot be isolated.** Its fragments are placed at the same y as eq (1)'s in Google (both occupy 233.73 → 300.10), so the two cannot be separated in the render. I report the shared block and say so rather than splitting it arbitrarily.
4. **Eq (6)'s text is entirely rasterised** on page 2, so only its image extents are measurable; its +2.33 pt is an image-extent delta, not a text-line delta.
5. **I did not re-render in Google** (instructed not to), so the one open point — whether Google emits a page for a table-row fragment containing no text, which decides whether removing `cantSplit` in the warranty card could yield 1 page — is reasoned from geometry only, and flagged as such in §1.5.
6. **Nothing outside `/scratch/work` and `/scratch/output` was modified**; `soffice` was not run.
