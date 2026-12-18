# 18 Dec — 041122 declares 9 pages, and every one of them has slack: the flow is not where the three surplus pages are

Fixer slot, 18 Dec 15:35 IST. Stage A (`00_page_count`). Produced by a sub-agent from the document's
own XML, then checked against the two numbers this run had already measured.

## The claim this corrects

The previous run's hand-off said, in its own words:

> Its first run says 041122 declares 3778 / 1365 / 877 / 2645 / 5248 / 3150 pt of flow on pages 1-3 and
> 7-9 of an 842 pt sheet: the writer never charged those blocks against a sheet at all. That, not the
> anchors, is the next hour's work.

Measured from the file, that is not what it declares. The in-flow content of the **whole document** is
**3,591.0 pt — 4.27 pages** — and each of the nine declared pages has *slack*, not surplus: the largest
single page is 836.6 pt of 841.9 usable, and total slack across the nine is 3,986.1 pt. No paragraph or
table overflows any page. So "the writer never charged those blocks against a sheet" cannot be the
mechanism for a document that is 3 pages OVER, and the next run must not spend its hour on it.

## What the document does contain, measured

* **9 pages declared**: 8 × `w:p//w:br[@w:type="page"]`, 0 × `w:pageBreakBefore`, one `w:sectPr`.
* **A4 with all four margins 0**: `w:pgSz w="11906" h="16838"`, usable height 841.9 pt.
* **2,653 anchored drawings** (`wp:anchor`, all `behindDoc="1"`, `wrapNone`, `positionH/V
  relativeFrom="page"`) carried by only **20 paragraphs**; 2,347 of them (88.5 %) sit in five carriers.
  Their vertical extents total **48,417.4 pt = 57.5 page-heights**.
* The three surplus pages are **2,525.7 pt = 5.22 %** of that shape layer — the only construct in the
  file with page-scale magnitude.

The mechanism (how a 5 % leak of an absolutely-positioned layer becomes +3 pages in Google's importer)
is **not determined** from the file, and the report says so rather than guessing.

## The one lever the file gives, with its size

The page 7 table (`w:body` child 400) is **832.45 pt of 841.9 — 5.35 pt of headroom over 24 rows**, so
**0.223 pt of extra row height per row costs the page**. That is the tightest construct in the document
and the only one where a small, general change can move the page count in one direction.

## Reproduce

The agent's full report — per-page flow table, the line model, the method with exact XPath and attribute
names, and the measured-versus-estimated split — is below verbatim. Input: the tree's build of
`041122-Account_Opening_Form.docx` at engine `4c4ab5349244b4f2`, `word/document.xml` `eb49bacc387c0f0b`.

---

# a041122.docx — vertical-flow census and the 9 → 12 page surplus

**File:** `/scratch/input/a041122.docx` (produced by `KavoPDF`, per `docProps/app.xml`, which carries no page count).
**Question:** the source PDF is 9 pages; Google Docs renders 12. Find the three surplus pages in the document's own XML.

**Headline finding (all numbers computed from the file, see tables below):**

1. The writer declares **exactly 9 pages**: 8 explicit `w:br w:type="page"` and 0 `w:pageBreakBefore`. Single section.
2. The **in-flow content of the whole document is 3,591.0 pt — 4.27 pages' worth.** Every one of the 9 declared pages has slack, not surplus. Total slack across the 9 pages is **3,986.1 pt** (≈ 4.7 pages). So the paragraph/table flow cannot produce 12 pages, and cannot even fill 9.
3. What fills the pages is a **layer of 2,653 absolutely-positioned drawings** (`wp:anchor`, all `behindDoc="1"`, `wrapNone`, `positionH/V relativeFrom="page"`), carried by only **20 paragraphs**. Their vertical extents total **48,417.4 pt = 57.5 page-heights**.
4. The three surplus pages = **2,525.7 pt**, which is **5.22 %** of that 48,417.4 pt shape layer. That is the only construct in the file with page-scale magnitude: a ~5 % leak of the shape layer into normal flow produces exactly the observed +3 pages. (Whether Docs' importer leaks it that way is **not determined** from the file — see §7.)

---

## 1. Method, with exact names

Everything below was produced by unzipping with `zipfile` and parsing `word/document.xml` with `lxml.etree`, namespace prefixes as declared in the file:

| prefix | URI |
|---|---|
| `w` | `http://schemas.openxmlformats.org/wordprocessingml/2006/main` |
| `wp` | `http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing` |

### 1.1 Section geometry (`w:sectPr`, the only one, direct child of `w:body`)

```xml
<w:pgSz w:w="11906" w:h="16838"/>
<w:pgMar w:top="0" w:right="0" w:bottom="0" w:left="0" w:header="0" w:footer="0" w:gutter="0"/>
<w:cols w:space="0"/>
<w:docGrid w:linePitch="360"/>
```

* 16838 twips ÷ 20 = **841.9 pt** page height; 11906 twips = 595.3 pt width — A4 portrait.
* All four margins are **0**, so usable height = page height = **841.9 pt** and usable width = **595.3 pt**. There is no top or bottom margin for anything to hide in.
* 1 pt = 20 twips throughout.

### 1.2 Page segmentation

Page *n* was defined as the run of `w:body` children between two page breaks. The break belongs to the last paragraph of the page it ends:

* `w:p//w:br[@w:type="page"]` → 8 hits, at `w:body` child indices **89, 149, 164, 230, 322, 399, 403, 409**.
* `w:p/w:pPr/w:pageBreakBefore` → **0** hits.
* `w:sectPr` count → **1** (no section breaks; pagination is not coming from section boundaries).
* `w:lastRenderedPageBreak` → **0** (the writer cached no layout; nothing in the file states a rendered page count).

⇒ **9 declared pages**, segment sizes (body children per page): 90, 60, 15, 66, 92, 77, 4, 6, 20.

### 1.3 Drawings

* `//wp:anchor` → **2,653**
* `//wp:inline` → **0** (there are no inline drawings at all; the single `word/media/image1.png` is inside one `wp:anchor`)
* Paragraphs carrying at least one `wp:anchor` → **20**, out of 1,273 `w:p` in the document (403 at body level).
* Anchor attributes, all 2,653 identical in kind: `behindDoc="1"` (2,653/2,653), `simplePos="0"`, `wrapNone`, `wp:positionH/@relativeFrom="page"`, `wp:positionV/@relativeFrom="page"`.
* Anchor payload: 2,402 use `a:custGeom` (vector rules/boxes/fills), **189** carry a `wps:txbx` text box (9,353 characters of text live in these), 1 is a `pic:pic`.
* Position/height read from `wp:positionV/wp:posOffset` and `wp:extent/@cy` (EMU ÷ 12700 = pt).

Anchor counts per carrier paragraph (global `w:p` index, 0-based, document order — count, sum of `wp:extent/@cy` in pt):

| global `w:p` idx | body child | anchors | Σ extent (pt) | lands on page |
|---|---|---|---|---|
| 0 | 0 | **646** | 10,281.1 | 1 |
| 247 | 90 | **559** | 9,147.9 | 2 |
| 329 | 150 | 295 | 4,868.3 | 3 |
| 345 | 160 | 29 | 116.0 | 3 |
| 393 | 163 | 95 | 380.0 | 3 |
| 490 | 165 | 229 | 4,897.5 | 4 |
| 531 | 199 | 1 | 4.0 | 4 |
| 553 | 213 | 2 | 8.0 | 4 |
| 587 | 231 | 55 | 2,275.8 | 5 |
| 679 | 323 | 26 | 1,832.8 | 6 |
| 859 | 402 | 26 | 2,928.7 | 7 |
| 861 | 404 | 9 | 1,769.9 | 8 |
| **1069** | **410** | **618** | **9,593.7** | 9 |
| 1070, 1110, 1154, 1185, 1229, 1257 | 411–428 | 4–15 each | 16–60 each | 9 |
| 245 | 88 | 1 | 65.8 | 1 |

Five carrier paragraphs (indices 0, 1069, 247, 329, 490) hold **2,347 of the 2,653 anchors (88.5 %)**.

Measured ink envelope per page: the topmost `posOffset` is **0.0 pt** and the lowest `posOffset + cy` is **841.89 pt** on pages 1–6 and 9, **842.14 pt** on pages 7–8 (2 twips over the page — negligible). So on every page the drawings span the full page height exactly; 15 anchors are full-page-height background rectangles (`cy` = 841.89 pt, `cx` = 595.3–595.5 pt).

### 1.4 The line model (this is the *estimate* half of the report)

For every in-flow paragraph (body-level `w:p`, and `w:p` inside `w:tbl//w:tc`; paragraphs inside `wps:txbx` are excluded — they are inside a drawing and consume no page flow):

* `before` = `w:pPr/w:spacing/@w:before` ÷ 20; `after` = `@w:after` ÷ 20. All 1,273 paragraphs set `@w:after` explicitly (measured: 0 paragraphs inherit the `w:docDefaults` `w:spacing w:after="120"`), so no hidden 6 pt default is being missed.
* Font size: first `w:rPr/w:sz/@w:val` in the paragraph's own runs ÷ 2, else the `w:pStyle` size (`TableText` = 10 pt), else the `w:docDefaults` size (11 pt).
* Line height, from `w:pPr/w:spacing/@w:line` and `@w:lineRule`:
  * `lineRule="exact"` → `line` ÷ 20 (e.g. `line="1"` → 0.05 pt, `line="865"` → 43.25 pt);
  * `lineRule="atLeast"` → max(`line`÷20, 1.2 × size);
  * `lineRule="auto"` → (`line` ÷ 240) × 1.2 × size (so `line="240"` = single spacing);
  * no `w:spacing` → 1.2 × size.
* Line count = ⌈characters ÷ chars-per-line⌉, minimum 1; chars-per-line = 595.3 ÷ (0.5 × size) (half-em average advance). Character counts are the text of the paragraph's own `w:r/w:t` only, i.e. excluding text-box text.
* Table row height = max(`w:trPr/w:trHeight/@w:val` ÷ 20, tallest cell's paragraph flow in that row); `@w:hRule` is `atLeast` on all 88 rows, and all 88 rows also carry `w:trPr/w:cantSplit`, so no row can be split across a page.
* Page flow = Σ paragraph flows + Σ row heights.

Spacing distribution actually present (measured): `exact/1` × 598, `auto/240` × 306, `exact/80` × 190, `exact/24` × 66, `exact/200` × 32, `auto/1` × 27, plus ~90 others. 569 paragraphs carry `w:before` > 0, totalling **5,459.4 pt** of pure space-before. Every run that states a size states `w:sz w:val="2"` (**1 pt**); 2,858 of 4,069 runs state no size and inherit 10 pt (`TableText`) or 11 pt.

---

## 2. Per-page table

Page index by the declared breaks. "Flow" = the line model above. "Surplus" = flow − usable; negative means the page has room left over.

| Page | Flow (pt) | Usable (pt) | Surplus (pt) | Occupancy | Anchors on page | Σ anchor extents (pt) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 224.61 | 841.9 | **−617.29** | 26.68 % | 647 | 10,346.9 |
| 2 | 324.91 | 841.9 | **−516.99** | 38.59 % | 559 | 9,147.9 |
| 3 | 312.10 | 841.9 | **−529.80** | 37.07 % | 419 | 5,364.3 |
| 4 | 292.33 | 841.9 | **−549.57** | 34.72 % | 232 | 4,909.5 |
| 5 | 92.60 | 841.9 | **−749.30** | 11.00 % | 55 | 2,275.8 |
| 6 | 91.25 | 841.9 | **−750.65** | 10.84 % | 26 | 1,832.8 |
| 7 | **836.55** | 841.9 | **−5.35** | **99.36 %** | 26 | 2,928.7 |
| 8 | **799.85** | 841.9 | **−42.05** | **95.01 %** | 9 | 1,769.9 |
| 9 | 616.80 | 841.9 | **−225.10** | 73.26 % | 680 | 9,841.7 |
| **Σ** | **3,591.01** | 7,577.1 (9 pages) | **−3,986.09** | — | 2,653 | 48,417.4 |

**There is no positive surplus on any page.** The declared flow never reaches the usable height; the tightest page (7) is 5.35 pt short and the loosest (6) is 750.65 pt short. The document is 9 pages because 8 hard breaks say so and because 2,653 page-absolute drawings paint each page — not because the text needs 9 pages. Text alone needs **4.27** pages.

Breakdown of the flow, per page (pt): paragraph flow / table flow — 140.76 / 83.85 (p1), 264.31 / 60.60 (p2), 229.10 / 83.00 (p3), 242.93 / 49.40 (p4), 92.60 / 0 (p5), 91.25 / 0 (p6), 4.10 / 832.45 (p7), 59.35 / 740.50 (p8), 505.30 / 111.50 (p9).

---

## 3. Largest contributor per page

"Largest in-flow" is a real flow consumer. "Largest overall" includes the drawing groups, which are not flow but are what the page is made of.

| Page | Largest in-flow construct (pt) | Largest overall construct |
|---:|---|---|
| 1 | 1-row table at `w:body` child 27 — 12.60 | 646 anchors on **`w:p` #0** — Σ 10,281.1 pt |
| 2 | `w:p` #256 (body 99) — 12.65 (11.45 space-before + 1.20 line @1 pt) | 559 anchors on **`w:p` #247** — Σ 9,147.9 pt |
| 3 | **`w:p` #375 (body 161) — 105.55** (73.85 before + 31.70 exact line, `line="634"`, 0 characters of text) | 295 anchors on **`w:p` #329** — Σ 4,868.3 pt |
| 4 | 1-row table at `w:body` child 184 — 12.60 | 229 anchors on **`w:p` #490** — Σ 4,897.5 pt |
| 5 | `w:p` #587 — 1.20 | 55 anchors on **`w:p` #587** — Σ 2,275.8 pt |
| 6 | `w:p` #679 — 1.20 | 26 anchors on **`w:p` #679** — Σ 1,832.8 pt |
| 7 | **24-row table at `w:body` child 400 — 832.45** (max row 231.50) | same table — 832.45 pt (26 anchors on `w:p` #859 = 2,928.7 pt) |
| 8 | **33-row table at `w:body` child 407 — 740.50** (max row 111.00) | same table — 740.50 pt (9 anchors on `w:p` #861 = 1,769.9 pt) |
| 9 | **`w:p` #1168** (body 418) — **144.00** (100.75 before + 43.25 exact line, `line="865"`, 0 chars); next `w:p` #1244 — **130.00** (`line="781"`, 90.95 before); next `w:p` #1194 — 70.00 | 618 anchors on **`w:p` #1069** — Σ 9,593.7 pt |

### Constructs exceeding ~100 pt on a page — named exactly

1. **Table at `w:body` child 400, page 7 — 832.45 pt.** 24 rows, `w:tblW w:w="11455"`, `w:tblInd w:w="456"`, `w:tblLayout fixed`, `w:tblCellMar` all `0`, all rows `hRule="atLeast"` + `cantSplit`. Tallest row = row 22, `w:trHeight w:val="231.5"`→ 231.50 pt (its third cell has 17 paragraphs summing 192.7 pt). This single construct is **98.9 % of the page**.
2. **Table at `w:body` child 407, page 8 — 740.50 pt.** 33 rows, `w:tblW w:w="11000"`, `w:tblInd w:w="460"`, fixed layout, cell margins 0. Tallest row = row 32, `w:trHeight w:val="111.0"` → 111.00 pt (single cell, 8 paragraphs, 101.0 pt). **88.0 % of the page.**
3. **`w:p` #375** (page 3, body child 161) — **105.55 pt** from one empty paragraph: `w:before="1477"` (73.85 pt) plus `w:spacing w:line="634" w:lineRule="exact"` (31.70 pt). No text.
4. **`w:p` #1168** (page 9, body child 418) — **144.00 pt**, empty: `w:before="2015"` (100.75 pt) + `w:line="865" exact` (43.25 pt).
5. **`w:p` #1244** (page 9, body child 426) — **130.00 pt**, empty: `w:before="1819"` (90.95 pt) + `w:line="781" exact` (39.05 pt).
6. **`w:p` #1194** (page 9, body child 423) — **70.00 pt**, empty: `w:before="979"` + `w:line="421" exact`.
7. **Drawing groups** (not flow, listed for completeness because each is many pages' worth of ink): `w:p` #0 → 10,281.1 pt; #1069 → 9,593.7 pt; #247 → 9,147.9 pt; #329 → 4,868.3 pt; #490 → 4,897.5 pt.

Note the pattern in items 3–6: the writer positions text by stacking empty paragraphs with large `w:before` and a large `exact` line height. Those are the document's *only* significant in-flow consumers besides the two big tables.

---

## 4. Why 9 declares and 12 renders — the surplus accounting

The three surplus pages are **2,525.7 pt** (3 × 841.9).

* The flow model produces **3,591.0 pt**, so flow alone explains **4.27** pages and has **3,986.1 pt** of unused room spread over the 9 declared pages. Flow therefore cannot be the source of any extra page: there is nothing overflowing to push.
* The only construct with page-scale magnitude is the drawing layer: **2,653 anchors, Σ extents 48,417.4 pt = 57.5 page-heights**, of which 88.5 % sits on five carrier paragraphs (#0, #1069, #247, #329, #490).
* 2,525.7 pt ÷ 48,417.4 pt = **5.22 %**. In other words: if a renderer honours the `behindDoc` / `wrapNone` / `relativeFrom="page"` intent, the drawings cost nothing and the document is 9 pages; if it converts any ~5 % of those 2,653 shapes into objects that occupy vertical space in the flow, the document grows by exactly the three observed pages.
* The mechanism that makes this so damaging is *coupling*. A drawing only paints the right page while its carrier paragraph stays on that page, because its coordinates are page-relative. Page 1's entire visible content is 646 shapes on the single paragraph `w:p` #0; page 9's is 618 shapes on `w:p` #1069. Move one carrier paragraph down a page and a full page of ink (10,281.1 pt of extents, in the case of #0) is repainted on the wrong page while a blank page appears where it used to be — net +1 page per slip, with no change to any paragraph's height.

The two pages that can tip without any drawing involvement are pages 7 and 8, and they are the tightest by a wide margin:

| Page | Headroom | Rows in the page's table | Headroom per row — any extra per-row height above this tips the page |
|---:|---:|---:|---:|
| 7 | **5.35 pt** | 24 | **0.223 pt/row** |
| 8 | **42.05 pt** | 33 | **1.274 pt/row** |
| 9 | 225.10 pt | 9 (6 small tables) | 25.0 pt/row |

---

## 5. What to change

**The largest surplus is the drawing layer, not any paragraph or table.** 2,653 anchors, all `behindDoc="1"` + `wrapNone` + `relativeFrom="page"`, carried by 20 paragraphs, holding 48,417.4 pt of extents against 3,591.0 pt of actual flow. Second largest, and the first thing that will actually break, is the page-7 table at `w:body` child 400: 832.45 pt of a 841.9 pt page, i.e. 5.35 pt of headroom over 24 rows.

Concretely, in order of leverage:

1. **Get the shape layer out of flow.** The 2,653 anchors carry no flow weight in the file as written; the 12-page render says the consumer is not preserving that. Anything that reduces their number or makes them unambiguously page-fixed helps: e.g. the 15 full-page-height background rectangles (`cy` = 841.89 pt, `cx` = 595.3–595.5 pt) and the 2,402 `custGeom` rules are pure decoration that could be merged per page, cutting the anchor count from 2,653 to roughly 200–400 without changing a pixel of the visible page.
2. **Give pages 7 and 8 real headroom.** Page 7 is 5.35 pt from overflowing, and every one of its 24 rows is `cantSplit`, so a single row that grows moves whole to the next page. Re-deriving `w:trHeight` on `w:body` child 400 (and 407) so the tables total, say, ≤ 780 pt buys ~60 pt of margin.
3. **Do not touch the 8 page breaks to "fix" the count.** The declared count is exactly 9 and it is the only thing making the document 9 pages; but the breaks are also the only thing pinning each carrier paragraph to its page.

**Risk of each change:**

* *Editing or deleting anchors* is the highest-risk edit in this file. The text is in the shapes as well as in the flow (189 text boxes, 9,353 characters) and the shapes are the page: measured ink runs 0.0 → 841.89 pt on every page while the flow occupies 11–99 % of it. Remove a carrier paragraph and a whole page of visible content disappears, even though the flow model's page total barely moves.
* *Shrinking `w:trHeight`* changes only row heights, but those heights were reverse-engineered from the PDF's row grid; the drawings that draw the table's rules are positioned independently by `posOffset`, so a shrunk table will drift out of register with its own borders.
* *Adding a compensating page break* fixes the count arithmetically while leaving the cause in place: the drawings remain page-relative and will re-slip at the next reflow. It also hard-codes 12 into a file whose source is 9.
* *Any* edit here is only safe if pagination does not move, because the shape layer is correct only for the current page assignment of its 20 carrier paragraphs. That coupling, not the 3,591 pt of flow, is what produced the surplus.

---

## 6. Measured vs estimated

**Measured directly from the file (no model involved):**

* `w:pgSz` 11906 × 16838 twips; `w:pgMar` all 0; usable = 841.9 × 595.3 pt; single `w:sectPr`.
* 8 × `w:br w:type="page"` at `w:body` children 89, 149, 164, 230, 322, 399, 403, 409; 0 × `w:pageBreakBefore`; 0 × `w:lastRenderedPageBreak` ⇒ 9 declared pages.
* 2,653 `wp:anchor`, 0 `wp:inline`; 20 paragraphs carry them; all 2,653 are `behindDoc="1"`, `wrapNone`, `relativeFrom="page"`; 2,402 `custGeom`, 189 `wps:txbx` (9,353 chars), 1 `pic:pic`.
* Every `wp:positionV/wp:posOffset` and `wp:extent/@cy`; hence the ink envelope per page (0.0 → 841.89 / 842.14 pt) and the per-page extent sums (10,346.9 / 9,147.9 / 5,364.3 / 4,909.5 / 2,275.8 / 1,832.8 / 2,928.7 / 1,769.9 / 9,841.7 pt).
* All `w:spacing/@w:before`, `@w:after`, `@w:line`, `@w:lineRule`; 569 paragraphs with `w:before` > 0 summing 5,459.4 pt; all 1,273 paragraphs set `@w:after` explicitly.
* All `w:sz` values (1 pt where stated; 2,858 of 4,069 runs state none and inherit 10 or 11 pt); all 88 `w:trHeight` (`hRule="atLeast"`) and 88 `w:cantSplit`; table geometry (`tblW`, `tblInd`, `tblLayout fixed`, `tblCellMar` 0); 26 tables; character counts.
* The two big tables' row counts (24 and 33) and tallest rows (231.50 pt and 111.00 pt).

**Estimated by the line model of §1.4 (do not read these as measured):**

* Lines per paragraph (⌈chars ÷ chars-per-line⌉, chars-per-line = 595.3 ÷ 0.5 × size — a half-em average advance, not a real font metric).
* Line height for `lineRule="auto"` and `atLeast` (1.2 × font size as the single-line height).
* Row height where cell content exceeded `trHeight` (it did on 0 rows of the two big tables: `trHeight` dominated every row).
* Therefore **all per-page flow totals, surpluses, occupancies and headrooms in §2–§5**, and the 3,591.0 pt / 4.27-page total. Measured inputs, modelled arithmetic.

## 7. Not determined

* **Why exactly Google Docs lands on 12.** Nothing in the file states a rendered page count (`docProps/app.xml` holds only `Application: KavoPDF`; no `Pages` property, no `w:lastRenderedPageBreak`). Whether Docs reflows the shape layer, adds cell padding, or drops shapes past some internal limit cannot be observed from the XML. The 2,525.7 pt = 5.22 %-of-extents equivalence in §4 is an arithmetic equivalence, not a traced mechanism.
* **The renderer's actual per-row and per-paragraph metrics.** Only the *threshold* is measured: 0.223 pt of extra height per row tips page 7, 1.274 pt tips page 8.
* **The visual correctness of the shape layer** (whether each of the 2,653 shapes lands where the PDF had it). That needs rendering, which this census does not do.
