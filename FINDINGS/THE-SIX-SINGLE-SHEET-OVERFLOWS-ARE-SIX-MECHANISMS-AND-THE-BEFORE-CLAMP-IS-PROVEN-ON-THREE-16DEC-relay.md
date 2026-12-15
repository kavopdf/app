# SIX SINGLE-SHEET GOOGLE PAGE-COUNT OVERFLOWS — mechanical cause, per document

**16 Dec 2026 · read-only diagnosis · nothing under `/scratch/work/CS` was modified; no git command
that writes was run · the engine was built and run from a copy of the clone in `/scratch/work/B`**

Owner of this pipeline: `tools/p2w-bench/OWNERSHIP.md`, read first. It outranks this brief. It says
(§5) *never let a number lie*, *never write a rule for one specific document*, *do not use a
construct Google does not honour*. This file follows those three, and every number below says which
tool printed it.

---

## 0. What was actually run, and what each number therefore is

| what | how |
|---|---|
| corpus | `bash tools/p2w-bench/corpus-fetch.sh` → `corpus: 244 PDFs, 244 scored in RANKING.csv, 0 missing` |
| engine | `bash tools/p2w-bench/build-engine.sh` on the tree at `4a4116c` (a copy at `/scratch/work/B`) → `engine built - ConvertAll ready (7s)`; JDK 17 from `jdk-fetch.sh` |
| the six `.docx` | converted with `ConvertAll` under `-Dp2w.debugFlow=1 -Dp2w.debugRow=1`; every `FLOW`, `AUTOPAGE`, `AUTOPAGE-FINAL`, `CELLGAP`, `FOOTERGAP`, `SHAVE` line below is that run's stdout |
| **Google's own layout** | `gpage.py`'s own route (`GOOGLEDRIVE_UPLOAD_FROM_URL` → `COPY_FILE_ADVANCED` to `application/vnd.google-apps.document` → `EXPORT_GOOGLE_WORKSPACE_FILE` → delete), run from `run_program` on release `p2w-relay15dec-a4`, suffix `diag16dec`. All six returned **2 pages**. Exports left at `/scratch/work/gpage-diag16dec-<stem>.pdf`. Drive copies deleted in `finally`, as `gpage.py` does. |
| attribution of that render | the release assets are the documents diagnosed: `word/document.xml` of each release asset is **byte-identical** to the local build (sha256 `a553f8f6e3cd`, `5d4c76ee7069`, `f8180b4ed88d`, `6f9988f6e860`, `fdf2a9e2384e`, `9534e27718de`), and the asset sizes equal the local sizes (15736 / 9513 / 8481 / 7529 / 8673 / 6448). |
| source PDFs | `pymupdf` on the six corpus PDFs — last text block, ink bottom, page box |
| LibreOffice | `soffice --headless --convert-to pdf` on the same six `.docx` — **all six are 1 page in LO** |
| `share@5` | a re-implementation of the pipeline's metric (source ink px with no render ink within 5 px, 150 dpi, ink threshold 68). Validated against constructed rigid shifts of the source page: **4 px → 0.00 %, 6 px → 18.93 %, 10 px → 38.03 %, 20 px → 93.52 %.** Absolute values differ from the store's (different DPI/alignment), so only base-vs-arm comparisons below are used. |

**Not measured, and it matters:** the **Google page count of any modified arm**. From this pod a
modified `.docx` cannot be put in front of Google Docs: `GOOGLEDRIVE_UPLOAD_FILE` /
`CREATE_FILE` / `RESUMABLE_UPLOAD` / `UPLOAD_UPDATE_FILE` all take an `s3key` produced by this
session's own download path (the 403 `gpage-local.py` documents), `UPLOAD_FROM_URL` needs a published
release asset, and this run may not publish one. So every "would clear" below is **arithmetic on
Google's measured layout**, and is labelled as such.

---

## 1. The numbers

Paper and margins from `word/sectPr` (`w:pgSz`, `w:pgMar`); Google's geometry from the export; the
engine's own judged height from the `FLOW`/`AUTOPAGE` lines of my conversion.

| document | usable band (pt)<br>= pgSz − top − bottom | engine's judged height (pt)<br>`writtenTw`/20 | budget the engine compares against (tw)<br>= page height − 2 | page-1 room at the break (pt) | gap in front of the surplus block (pt) | surplus block drawn on page 2 (pt) | **deficit (pt)** | **deficit (tw)** | deciding construct |
|---|---|---|---|---|---|---|---|---|---|
| 300_prescription_rx | 828.7 | 833.2 | 16836 | 40.57 | 68.55 | 30.31 | **58.29** | **1166** | `w:spacing w:before="1371"` |
| 330_cad_drawing_sheet | 575.5 | 587.3 | 11904 | 10.00 | 0.00 | 70.10 | **60.10** | **1202** | row set: 5 × `w:trHeight 230–290 atLeast` |
| eq-matrix-05 | 759.5 | 422.4 | 16836 | 0.80 | 0.00 | 531.86 | **531.06** | **10621** | 35 × carrier `w:p` with `w:line="1" w:lineRule="exact"` |
| itr-computation-with-slab-table | 822.5 | 821.8 | 16836 | 7.81 | 0.00 | 35.37 | **27.56** | **551** | row set: 2 rows (+ a trailing empty `w:p`) |
| price-list-right-aligned-amounts | 792.5 | 809.4 | 16836 | 56.85 | 94.90 | 12.87 | **50.92** | **1018** | `w:spacing w:before="1898"` |
| script-devanagari-heavy-08 | 775.4 | 639.5 | 16836 | 29.18 | 17.90 | 17.12 | **5.84** | **117** | `w:spacing w:before="358"` |

Definitions, so each cell can be re-derived:

* **room** = paper height − bottom margin − the last flow mark on Google's page 1.
* **surplus block** = (last mark on Google's page 2) − (first mark on Google's page 2) — what is
  actually drawn on the surplus sheet.
* **deficit** = gap + surplus block − room. That is the height the page must give up for the block to
  stay on sheet 1.

**The one number common to all six, and the one the engine never looks at.** `DocxWriter.java:2266`
sets

```java
ctx.budgetTw = (int) Math.max(1L, Math.round(ph * TWIPS_PER_PT) - PAGE_ROUNDING_TW);
```

`ph` is the **page** height, so the budget is the whole sheet: 16836 tw on an A4 sheet whose `w:pgMar
w:top` is 264, 387, 987, 1330 or 1649 tw, and 11904 on the landscape sheet whose top margin is 395.
The flow cannot use the top margin. So the engine believes in 264–1649 tw of room that no line can
occupy. Three of the six (`300` +90 tw, `330` +235 tw, `price-list` +336 tw) have a judged height
that **already exceeds the usable band** — the model is right about those pages and the budget hides
it. This is the model-level defect underneath all six; it is not the construct that decides any
single break, and fixing it alone moves no ink and clears no page.

---

## 2. Per document

### 2.1 `300_prescription_rx` — deficit 1166 tw (58.29 pt)

**What is on the surplus page.** Google page 2 carries three things, in flow order: the two-line
disclaimer

> "Not valid for medico-legal purposes. Please carry this prescription to the pharmacy along with a
> photo ID. Medicines once sold are not returnable."

drawn at y 11.48–22.48 and 20.93–31.93 (2 lines, 6.5 pt type, **23 words** — the store's count), then
a 2.25 pt paragraph mark at 39.54–41.79, then the signature image, a 600×200 px `wp:anchor` with
`wrapNone` `behindDoc="1"` `relativeFrom="page"`, drawn at **647.89–692.14 pt** — its own absolute y
(`w:posOffset V = 8228200` EMU = 647.87 pt), unchanged by the break. The last *drawn* mark on the
surplus sheet is that image, at 692.14 pt; the last *flow* element is the empty carrier paragraph
whose only content is that anchor.

**How much.** Engine, my run: `FLOW page=1 flowTw=16071 budgetTw=16836 overTw=-765 needTw=16071
writtenTw=16664` and `AUTOPAGE-FINAL spacing=16400`. So the model claims 16664 tw (833.2 pt) of flow
and 172 tw of slack against a 16836 budget. Google's page 1 flow ends at 801.43 pt, leaving 40.57 pt.
The disclaimer's `w:spacing w:before` is **1371 tw (68.55 pt)**; with its 11 pt line box that is
79.55 pt against 40.57 pt of room. Whole trailing block (three elements, 30.31 pt) → **deficit 58.29
pt = 1166 tw**.

**Deciding construct.** `w:spacing w:before="1371"` on body child 15 (`w:spacing` on the disclaimer
paragraph). Not a `w:trHeight`, not the anchor: the anchor is page-positioned and costs no flow
height in either renderer.

**Real or invented.** **Real.** The source PDF page 1 draws that disclaimer at 786.95–802.45 pt — it
is the source's own last ink (source ink bottom 802.45 of 841.89). The engine is pushing real content
off the sheet. The carrier paragraph is engine-constructed, but it is not what forces the break and
its image is drawn from the source at its source y.

### 2.2 `330_cad_drawing_sheet` — deficit 1202 tw (60.10 pt)

**What is on the surplus page.** Five title-block table rows, in flow order: `REVISION  C`
(23.58–33.68), `SCALE  1:200`, `DATE  18-03-2024`, `DRAWN BY  S. BOSE`, and last **`CHECKED BY
R. IYER`** at 83.58–93.68 — plus a horizontal rule drawing at 19–95 and a page-anchored image at
575.84–582.59 (again at its own absolute y, not flow).

**How much.** Engine: `FOOTERGAP grow=1640 gave=0 auto=11746 budget=11904`, `AUTOPAGE exact=11339
google=12105 extra=766 budget=11904`, `FLOW flowTw=11523 budgetTw=11904 overTw=-381 writtenTw=11746`.
Page 1's room on Google is 10.00 pt (last text 574.36–584.47, drawings to 586.00 of a 596 pt sheet).
The five rows are laid at a 15.0 pt pitch; page 2's flow is 70.10 pt. **Deficit 60.10 pt = 1202 tw.**

**Deciding construct.** The **table's row set simply not fitting**. Rows carry `w:trHeight
w:val="230"…"290" w:hRule="atLeast"`; the first row that does not fit needs 15 pt and the page has
10 pt.

**Real or invented.** **Real.** The source draws all five rows at 505.34–571.84 pt on page 1.

### 2.3 `eq-matrix-05` — deficit 10621 tw (531.06 pt)

**What is on the surplus page.** Matrix content, in flow order from y 89.41 down to 621.27 pt, and
the last flow line on the sheet is a matrix entry row at **619.02–621.27** (the `∣ 4 ∣ 5 ∣ 0 ∣ 5 ∣ 0 ∣
4` row of the cofactor expansion). 49 words, 17 images, 1 drawing — the store's counts.

**How much.** Engine: `CELLGAP grow=3904 paid=0 written=8447 extra=4560 budget=16836`, `AUTOSCOPE
box=316 cellGrow=3904 total=4220`, `AUTOPAGE exact=8447 google=13007 extra=4560`, `AUTOPAGE
ABANDONED - the rewrite paid nothing`, `FLOW flowTw=8425 budgetTw=16836 overTw=-8411 writtenTw=8447`.
Google's page 1 flow ends at 449.75 pt and page 2 carries 531.86 pt. **Deficit 531.06 pt = 10621 tw** —
an order of magnitude worse than the other five.

**Deciding construct.** Not a gap and not a row: **35 paragraphs that contain nothing but a
`wp:anchor` drawing with `wrapNone`**, each written `w:line="1" w:lineRule="exact"` (body children
20–36, 38, 40–56; the equation pieces live in the anchor's `w:txbxContent`, so the paragraph has no
flow text). The engine charges each **1 twip**; `flowTwOf` (`DocxWriter.java:4386`) sums `w:before`
and `w:line` and sees 35 tw for the lot. Google **ignores `lineRule="exact"`** and lays a line box for
each: measured from the export, the 17 on page 1 span 449.75 → 841.20 pt (23.0 pt each) and the 17 on
page 2 span 394.67 → 621.27 pt (13.3 pt each). The model charges 1.75 pt for what Google spends
~500 pt on.

**Real or invented.** **Real content, invented cost.** The source draws this page to 496.81 pt and
every mark on the surplus sheet is source content — but Google lays the same document about 2.6×
taller than the source, and the height it adds is the carrier line boxes. There is no trailing empty
paragraph and no stray mark.

### 2.4 `itr-computation-with-slab-table` — deficit 551 tw (27.56 pt)

**What is on the surplus page.** Two table rows and the trailing paragraph: `Less: advance tax paid
10,000.00` (26.07–36.07, second line of row 7, whose first line is the footer `Computation prepared
on 12 August 2026 · AY 2027-28`), then **`Balance tax payable / (refundable)  13,427.20`** at
40.07–50.07, then a 2.25 pt paragraph mark at 51.35–53.60. The last thing on the sheet is that mark.

**How much.** Engine: `FOOTERGAP grow=6619 gave=0 auto=17081 budget=16836`, `AUTOPAGE exact=16773
google=17639 extra=866 budget=16836`, `SHAVE over=409 left=0 writtenTw=16436`, `FLOW flowTw=17019
budgetTw=16836 overTw=183 needTw=17288 writtenTw=16436`. Note `overTw=183` — the model's own flow
**is** over its `needTw`, and the shave brought it back to 16436 tw (821.8 pt) against a usable band
of 822.5 pt: 15 tw of margin. Page 1's room on Google is 7.81 pt; the row that breaks lays 17.84 pt.
**Deficit 27.56 pt = 551 tw.**

**Deciding construct.** The **row set not fitting** (rows 7 and 8, `w:trHeight 343` and `233`,
`hRule="atLeast"`).

**Real or invented.** **Mixed, and the invented part is not the cause.** The two rows are real source
content (source page 1 draws them at 816.41–823.81 and 834.81–842.21). The trailing empty paragraph
(body child 13, `w:line="80" w:lineRule="exact"`) is engine-invented and sits last on the surplus
sheet, but it costs 2.25 pt of the 35.37 pt drawn there — removing it would not clear the page.

### 2.5 `price-list-right-aligned-amounts` — deficit 1018 tw (50.92 pt)

**What is on the surplus page.** One block, two lines: **`Prices ex-works Pune, exclusive of 18% GST.
Freight and insurance extra.`** at 47.67–58.67 and `For orders: sales@kastura.in · +91 20 4890 2211`
at 49.54–60.54 — the second overlapping the first because it is written `w:line="10"
w:lineRule="auto"` (0.04 of a line), which Google lays at half a point. Nothing else is on the sheet.

**How much.** Engine: `FOOTERGAP grow=7448 gave=0 auto=16187 budget=16836`, `AUTOPAGE exact=16056
google=17133 extra=1077 budget=16836`, `FLOW flowTw=16056 budgetTw=16836 overTw=-780 writtenTw=16187`.
Page 1's room on Google is 56.85 pt (the table's bottom rule ends at 785.15). The footer's
`w:spacing w:before` is **1898 tw (94.90 pt)**; with the 12.87 pt block that is 107.77 pt against
56.85. **Deficit 50.92 pt = 1018 tw.**

**Deciding construct.** `w:spacing w:before="1898"` on body child 6.

**Real or invented.** **Real.** The source draws the footer at 796.77–803.77 pt on page 1 — its own
last ink.

### 2.6 `script-devanagari-heavy-08` — deficit 117 tw (5.84 pt)

**What is on the surplus page.** Exactly one line, at 66.49–83.61 pt:

> "अभ्यास: उपर्युक्त शब्दों को तीन बार लिखिए और प्रत्येक का एक वाक्य बनाइए।"

**13 words** — the store's count. It is the document's last paragraph (body child 12).

**How much.** Engine: `FLOW page=1 flowTw=12896 budgetTw=16836 overTw=-3940 needTw=12896
writtenTw=12791`, `AUTOPAGE-FINAL spacing=11461` — the model believes there are **197 pt of room**.
Google: page 1's last line is the last table row at 795.71–812.82, leaving 29.18 pt. The paragraph's
`w:spacing w:before` is **358 tw (17.90 pt)**; with its 17.12 pt line box that is 35.02 pt against
29.18. **Deficit 5.84 pt = 117 tw** — the smallest of the six, and the one a rule of 6 pt would clear.

**Deciding construct.** `w:spacing w:before="358"` on body child 12 — **and the proof that the gap,
not the line box, is what breaks the page**: the line box alone (17.12 pt) fits the 29.18 pt of room,
and Google then places the paragraph at 66.49 pt, i.e. at exactly the declared top margin (1330 tw =
66.5 pt), because it **discards the 358-tw gap at the top of a new sheet**. The gap forces the break
and then draws nothing.

**Real or invented.** **Real.** The source draws that line at 630.60–641.60 pt on page 1.

---

## 3. The recommended general rule

> **A `w:spacing w:before` must never be written larger than the room the page has left for the
> element it precedes. Write `before = min(before, room − the element's own line box)` — i.e. a gap
> that would cross the bottom of the sheet is written as the room that is left, not at its full
> value.**

**Why this is the construct and not a per-document patch.** Google honours `w:before` 1:1 in the
break decision and then **discards it at the top of the new sheet**. That is measured on all six
exports: the first mark of every surplus page sits at the declared top margin (script 66.49 vs 1330 tw
= 66.5; 300 11.48 vs 264 tw = 13.2; price-list 47.67 vs 987 tw = 49.35; itr 18.23 vs 387 tw = 19.35;
330 23.58 vs 395 tw = 19.75; eq-matrix 89.41 vs 1649 tw = 82.45 — the last three are table rows, so
their cell inset accounts for the few points). So an unclamped gap **buys a whole sheet and draws
nothing**: the ink above it does not move, the gap itself is never spent, and only the block it
precedes changes page. The rule is a statement about any page in any document — "the gap in front of
an element that would cross the page bottom" — not about these six.

**Which of the six it would fix, and by how much** (arithmetic on Google's measured layout; the
Google render of the clamped arm is the missing measurement, see §0):

| document | gap now (tw) | gap the rule writes (tw) | deficit it removes | fixed? |
|---|---|---|---|---|
| 300_prescription_rx | 1371 | ≤ 205 | 1166 tw (58.29 pt) | yes |
| price-list-right-aligned-amounts | 1898 | ≤ 879 | 1018 tw (50.92 pt) | yes |
| script-devanagari-heavy-08 | 358 | ≤ 241 | 117 tw (5.84 pt) | yes |
| 330_cad_drawing_sheet | none | — | — | **no** — the overflow is a row set, no gap to clamp |
| itr-computation-with-slab-table | none | — | — | **no** — row set (+ 2.25 pt of invented mark) |
| eq-matrix-05 | none | — | — | **no** — 531 pt of carrier line boxes, not gaps |

So: **3 of 6** (`300`, `price-list`, `script`). The other three need the two mechanisms this rule
does not touch: the row set that does not fit (`330`, `itr`) and the carrier paragraph's line box
(`eq-matrix`).

### The ink cost — measured

Arms built and rendered: the six `.docx` with that one `w:before` integer replaced, rendered by
`soffice`, and scored against the source with the re-implemented `share@5`.

| document | base `share@5` | clamped arm `share@5` | what moved in the render |
|---|---|---|---|
| 300_prescription_rx | **4.94 %** | **4.94 %** | disclaimer 822.60 → 764.30 pt |
| price-list-right-aligned-amounts | **4.28 %** | **4.28 %** | footer 793.00 → 742.10 pt |
| script-devanagari-heavy-08 | **2.08 %** | **2.08 %** | last line 631.40 → 625.50 pt (7.9 px) |

**No ink cost on the pipeline's own metric.** The reason is structural and worth stating exactly:
the clamp changes the gap in front of the **last** flow block on the page, so nothing is drawn below
it — every mark above it keeps its y, and only the block itself moves, upward, by the clamped amount.
That is why this is not the refuted "shave": the brief's `w:before` shave cost `share@5` 1.69 → 47.36
on `script-devanagari-heavy-08` because it took space from gaps with ink underneath them, moving the
page. The repo's own arm table already records the distinction — "the last-gap shaves that take space
from below the last content line (300 and 59 identical to three significant figures at 1531 and at
4000)".

**Two honest qualifications on that zero.**

1. On `300` the zero is real and robust: the moved block is dark text (1557 source ink px in its
   band) and after the clamp its ink is still inside the 5 px tolerance, because the page-anchored
   signature image draws that band anyway.
2. On `price-list` and `script` the zero is partly the metric's blindness: the block the rule moves
   is drawn in a grey **lighter than the pipeline's ink threshold of 68** — the source's last line of
   `script-devanagari-heavy-08` has minimum pixel value **68** and the footer of
   `price-list-right-aligned-amounts` **91**, so neither contributes a single source ink pixel
   (`px<68` = 0 in both bands). `share@5` could not register those two blocks moving even if they
   moved off the sheet entirely. The rule does move them in the render (measured above); the metric
   does not see them.

### Evidence against, and the alternative I measured and rejected

* **The rule is a compensation, not a correction.** It does not make the model right: the engine will
  still charge `w:before`/`w:line` at their declarations, still budget the whole sheet
  (`DocxWriter.java:2266`), and still lay a cell paragraph's line at its declared `w:line`. A page
  that is over for a *different* reason stays over, and `330`, `itr`, `eq-matrix` prove it.
* **The clamp is bounded by the room, which the engine does not currently know.** Because the budget
  is the sheet and not the band, the engine's own "room" is 264–1649 tw too large on these six. The
  rule is only correct once the budget is `page height − w:top − w:bottom`. The two changes belong
  together; the budget change alone moves no ink and clears no page (measured: the model's judged
  height exceeds the band on only three of the six).
* **The obvious general alternative was measured and it is worse.** *Fold the anchor into the
  paragraph above, so an anchor-only paragraph stops costing a line box* — the rule that addresses
  `eq-matrix`'s 531 pt. Built for `eq-matrix` (33 of its 35 carriers folded, drawings preserved),
  rendered: `share@5` **25.08 % → 46.31 %**, because LibreOffice lays each such box at the declared
  1 twip and 33 of them together still shift the page by 4.7 pt (6.3 px > 5 px). On `300` and `330`
  (one carrier each) the same fold was free on `share@5` (4.94 → 4.94, 7.58 → 7.58), but neither page's
  overflow is a carrier: `300`'s is a 68.55 pt gap and `330`'s is five table rows, so the fold cannot
  be the construct that clears them. It is the right construct for `eq-matrix`'s
  *mechanism* and the wrong one to land on the pixel leg.
* **What would overturn this rule:** a Google render of the clamped `300` / `price-list` / `script`
  `.docx` that still reports 2 pages. That single measurement — three uploads, one `gpage.py` run —
  is the one thing this diagnosis could not do, and it is the first thing the next run should do.

---

## 4. One-line answers

| document | last thing on the surplus page | overflow needed | construct that decides the break | source content or engine-invented |
|---|---|---|---|---|
| 300_prescription_rx | the anchored signature image at 692.14 pt (last flow element: the empty carrier paragraph at 39.54–41.79); the 23 words are the two-line disclaimer | 1166 tw / 58.29 pt | `w:spacing w:before="1371"` | **source** — page 1 draws the disclaimer at 786.95–802.45 |
| 330_cad_drawing_sheet | table row `CHECKED BY  R. IYER` at 83.58–93.68 | 1202 tw / 60.10 pt | table row set (5 rows, `w:trHeight … atLeast`) | **source** — rows at 505.34–571.84 |
| eq-matrix-05 | matrix entry row at 619.02–621.27 | 10621 tw / 531.06 pt | 35 carrier paragraphs, `w:line="1" w:lineRule="exact"` + `wp:anchor wrapNone` | **source** — everything drawn is real; the cost is invented |
| itr-computation-with-slab-table | the trailing empty paragraph mark at 51.35–53.60; last real content `Balance tax payable / (refundable) 13,427.20` | 551 tw / 27.56 pt | table row set (2 rows) | **source** for the rows; the trailing `w:p` is engine-invented and worth 2.25 pt |
| price-list-right-aligned-amounts | the footer line at 47.67–60.54 | 1018 tw / 50.92 pt | `w:spacing w:before="1898"` | **source** — footer at 796.77–803.77 |
| script-devanagari-heavy-08 | one line, `अभ्यास: …`, at 66.49–83.61 | 117 tw / 5.84 pt | `w:spacing w:before="358"` | **source** — line at 630.60–641.60 |

**The rule:** clamp a `w:before` that would cross the page bottom to the room that is left.
**It fixes:** `300_prescription_rx`, `price-list-right-aligned-amounts`, `script-devanagari-heavy-08`.
**It costs:** no ink on `share@5` — measured 4.94/4.28/2.08 unchanged — because only the block below
the gap moves and nothing is drawn below it; with the qualification that on `price-list` and
`script` the moved block is lighter than the ink threshold and is invisible to the metric.
