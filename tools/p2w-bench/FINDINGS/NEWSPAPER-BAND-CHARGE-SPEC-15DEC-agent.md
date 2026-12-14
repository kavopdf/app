# BUILD-READY SPEC — stop charging a placed picture's band twice inside a column-table cell

**Document under test:** `newspaper-2col-fullwidth-headline` (source 1 page; refused 2 pages by
**both** renderers).
**File to change:** `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` (10,276 lines).
**Clone used:** `git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS` — every
`file:line` below was opened in that clone at HEAD. Nothing in the clone was modified, built,
converted or pushed to write this spec.
**Class:** `[page-count]`. Ranked arm #1 in
`FINDINGS/NEXT-ARMS-ON-THE-15-RANKED-AND-THE-WALL-IS-NOW-THE-PIXEL-LEG-15DEC-fixer.md`.

Every number quoted as *given context* is the caller's; every number quoted as *measured in the
repository* names the finding or store it comes from; every number marked **derived** is arithmetic
done on those two, and the arithmetic is shown.

---

## 0. The defect in one paragraph

`columnPage()` writes the page's columns as one layout-table row. The row's height is
`flowTwOf(cell)` — literally the sum of every `w:before` and `w:line` in the cell
(`DocxWriter.java:4019-4062`). The cell's **first** paragraph gets its `w:before` from
`flowFromBox()`'s table-edge branch, measured as the gap between the row's own top edge
(`ctx.afterTablePt = rowEndPt`, set at `:3895`) and the first line's box top (`:6255-6272`). On this
document that gap spans the whole band of the page's photo, which the writer draws **absolutely**
(`relativeFrom="page"`, `wrapNone`, `:4328-4361`) and which therefore occupies **no flow height at
all**. So the same 164.41 pt of paper is paid for twice: once by the picture being drawn there, and
once by the cell spending that distance as paragraph spacing. The row comes out 11667 tw
(583.35 pt) tall for a band the page drew at 353.60 pt, and the renderer, which starts the row where
page 1's ink actually ends, cannot fit it on the sheet.

---

## 1. Where the cell's first paragraph `w:before` is computed

### 1.1 The row's top edge

`DocxWriter.java:3795-3804` — the band's extent, from the cell blocks' own boxes:

```java
3795        float bandTop = Float.MAX_VALUE, bandBottom = -Float.MAX_VALUE;
3796        for (int c = 0; c < n; c++) {
3797            for (Object b : cells[c]) {
3798                float t = blockTop(b), bt = blockBottom(b);
3799                if (t < 0f || bt <= 0f) continue;
3800                bandTop = Math.min(bandTop, t);
3801                bandBottom = Math.max(bandBottom, bt);
3802            }
3803        }
```

`DocxWriter.java:3814-3815` — the row's top is **the flow's own position**, not the band's:

```java
3814        float flowTopPt = ctx.flowTw / (float) TWIPS_PER_PT;
3815        float rowTopPt = flowTopPt <= bandTop + 0.5f ? flowTopPt : bandTop;
```

`DocxWriter.java:3881` — `float rowEndPt = rowTopPt;` — and the cell is told that edge at `:3895`:

```java
3895                ctx.afterTablePt = rowEndPt;
```

Variables: **`flowTopPt`** = `ctx.flowTw / 20` (`TWIPS_PER_PT = 20.0`, `:52`);
**`bandTop`**; **`rowTopPt`**; **`rowEndPt`** (advanced per band at `:3971`,
`rowEndPt = rowEndPt + rowTw / (float) TWIPS_PER_PT`); **`ctx.afterTablePt`**.

### 1.2 The gap, and the `w:before` that carries it

`DocxWriter.java:6250-6272` (inside `flowFromBox()`, declared `:6178`) — the branch that fires for
the first line of every cell:

```java
6250        if (ctx.afterTablePt >= 0f) {
...
6255            float topPt = b.y - LINE_BASE * linePt;
6256            float edgeGap = topPt - ctx.afterTablePt;
6257            placeTopPt = ctx.afterTablePt;
6258            ctx.afterTablePt = -1f;
...
6264            if (!ctx.inColumn && edgeGap * TWIPS_PER_PT > gapCapTw(ctx) && !inFootBand(ctx, b.y)) {
...
6272            beforeTw = (int) Math.max(0L, Math.round(edgeGap * TWIPS_PER_PT));
```

Variables: **`topPt`** = the line's box top = `b.y - LINE_BASE * linePt`
(`LINE_BASE = 0.8f`, `:364`; `linePt = hairlinePt(b.size)`, `:6238`, defined `:5829-5840`);
**`edgeGap`**; **`beforeTw`**. `beforeTw` then passes through `fitPage()` at `:6366`
(`beforeTw = fit[0]`, `:6369`) and is written by `spacing()` at `:6449`.

### 1.3 Where the number becomes `w:before`

`DocxWriter.java:268-290`, the default (exact) branch of `spacing()`:

```java
288            return "<w:spacing w:beforeAutospacing=\"0\" w:afterAutospacing=\"0\" w:before=\""
289                    + beforeTw + "\" w:after=\"0\" w:line=\"" + lineTw
290                    + "\" w:lineRule=\"exact\"/>";
```

and `:292-318`, the auto branch (`-Dp2w.lineRule=auto`, `:252-258`), which writes
`b = beforeTw + lineTw - boxTw` with `w:line="240" w:lineRule="auto"` (`:311`, `:317-318`).

> **Discrepancy to be aware of before building.** The context supplied with this task describes the
> first paragraph as `w:before="3821" w:line="240" w:lineRule="auto"`. That construct is only
> produced in **auto** mode (`:317-318`). At HEAD's default the same paragraph is written by
> `:288-290` as `w:before="3821" w:line="12" w:lineRule="exact"` — `hairlinePt(9) = min(0.069 * 9, 0.6485) = 0.621 pt`
> (`HAIRLINE_EM = 0.069f`, `:226`; `:5840`) → 12 tw. The `w:before` **value** 3821 is `beforeTw` itself in exact mode and `beforeTw + lineTw -
> boxTw` in auto mode (`:293`). Both modes charge the same band; the diff below is written against
> exact mode, and the auto branch needs no separate change because it derives `b` from the same
> `beforeTw`.

### 1.4 The arithmetic, to the twip

| quantity | value | source |
|---|---|---|
| `bandTop` / `bandBottom` (the text band) | 363.89 → 717.49 pt = 353.60 pt | given context; `ROWBAND subTop=363.89 subBottom=717.49 bandPt=353.60` in `FINDINGS/PAGE-COUNT-THE-BAND-ROW-HYPOTHESIS-MEASURED-AND-MOSTLY-REFUTED-12DEC-relay.md` §2 |
| `rowTopPt` = `rowEndPt` | 169.80 pt | same `ROWHEIGHT … rowTop=169.80` line |
| `rowTw` written into `w:trHeight` | 11667 tw = 583.35 pt | same line; `hRule="exact"` at `:3952-3954` |
| cell 1 first paragraph `w:before` | 3821 tw = 191.05 pt | given context; `FINDINGS/…13DEC-COLUMN-BAND-CLAMP…relay.md:35` |
| placed photo's band | `topPt` 175.70, `hPt` 164.41 → bottom 340.11 pt | `FINDINGS/…SURPLUS-SHEET-CENSUS-THE-NEWSPAPER-ROW-IS-11667-TWIPS-AND-CANNOT-SPLIT-15DEC-subagent.md:896` ("1 is the 164.41 pt photo"); band top from the 13DEC finding |
| first line's box top (`topPt`) | **derived**: 169.80 + 191.05 = **360.85 pt** | `edgeGap = topPt - ctx.afterTablePt` (`:6256`) |
| **the double-charged twips** | **derived**: 340.11 − 175.70 = **164.41 pt = 3288 tw** | overlap of the photo's band with `[rowEndPt, topPt]` |

The 191.05 pt decomposes exactly, and this matters for the fix:

```
   5.90 pt   rowTop 169.80  ->  band top 175.70        (real gap above the picture)
 164.41 pt   the picture's own band 175.70 -> 340.11   <-- paid twice
  20.74 pt   band bottom 340.11 -> first line box top 360.85   (real gap below the picture)
 -------
 191.05 pt   = beforeTw = 3821 tw
```

> **Correction to the 13DEC finding.** It says the `w:before` "matches the anchored picture's band
> (source bbox 175.7 -> 340.1, 164.4 pt tall) **to within 0.05 pt**"
> (`FINDINGS/13DEC-COLUMN-BAND-CLAMP-FIXES-ONE-SPREADS-ONE-REFUSED-relay.md:35-37`). 191.05 is not
> within 0.05 pt of 164.41 — it is 26.64 pt larger. The `w:before` **spans** the band plus 5.90 pt
> above it and 20.74 pt below it. A build that removes the whole 3821 tw puts the first line at
> 169.80 pt, i.e. **inside** the photo. The amount to remove is the band overlap, 3288 tw.

---

## 2. The change

### 2.1 The general condition, in one sentence

> **In a column-table cell, when a placed picture's whole band lies between the row's top edge
> (`rowEndPt`, the value `ctx.afterTablePt` is set to at `:3895`) and the top of the cell's own band
> (`subTop`), the part of the first gap that the band covers is a position the page already fills —
> the picture is drawn there absolutely — so the gap is measured from the band's bottom, not from
> the row's top edge.**

Three properties that make this the right lever, and that the refuted row clamp did not have:

* **It edits no `w:trHeight`.** `:3937-3954` is untouched. The row's height still *falls out* of
  `flowTwOf(cellXml) + ctx.wrapDebtTotalTw` (`:3935`), which is the invariant the code documents at
  `:3949-3951` ("the height of the cell's content IS this sum"). After the change the row and its
  content are still equal to the twip — the clamp broke that invariant, and that is why its row was
  shorter than the text it held.
* **It adds no construct Google ignores.** Nothing new is emitted: the same `w:spacing` element is
  written by the same `spacing()` call at `:6449`, with a smaller integer in `w:before`. No
  `w:framePr`, no anchor, no new attribute.
* **It is gated on an object, not on geometry.** It can only fire on a document that actually
  contains a placed `Picture` in that position. The clamp was gated on `rowTw > 1.5 * bandTw`, which
  is why it also fired on `Prakashan_Print_Fidelity_Handbook` row 53 and spread a
  `w:before-after-pagebreak` construct (8 → 9).

### 2.2 The diff, against the current file

Three hunks. Hunk 1 adds two fields to `Ctx`; hunk 2 publishes the picture's band for the cell being
written; hunk 3 measures the gap from the band's bottom.

```diff
--- a/app/src/main/java/com/kavopdf/app/engine/DocxWriter.java
+++ b/app/src/main/java/com/kavopdf/app/engine/DocxWriter.java
@@ -1803,6 +1803,25 @@
         int wrapDebtTw;
         /** The same debt, summed over the cell, so the row can be as tall as what it writes. */
         int wrapDebtTotalTw;
+        /**
+         * The band of a PLACED PICTURE that lies inside this column cell's own top gap, in
+         * points from the page top, or -1 when the cell has none.
+         *
+         * <p>An anchored picture is drawn {@code relativeFrom="page"} with {@code wrapNone}
+         * (see {@link #anchoredPicture}), so it occupies NO flow height: the flow walks past
+         * the place on the page that the picture covers. A cell whose first line sits below
+         * such a picture therefore measures a gap that CONTAINS the picture's whole band and
+         * spends it as {@code w:before} - charging the page for space the picture already
+         * fills. On newspaper-2col-fullwidth-headline that is 164.41 pt of a 191.05 pt gap,
+         * 3288 of the row's 11667 twips.
+         *
+         * <p>Set by {@link #columnPage} for each cell, read by {@link #flowFromBox}. Only a
+         * band that lies WHOLLY above the cell's own band top is recorded: a picture the
+         * cell's text has to clear is not a band the cell may stop paying for.
+         */
+        float cellPicTopPt = -1f;
+        float cellPicBottomPt = -1f;
         /**
          * True while writing the inside of a layout-table cell.
          *
@@ -3909,7 +3928,31 @@
                 // A new cell is a new rectangle: its first line is measured from the row's own
                 // top edge, so no debt from the previous cell may follow it in.
                 ctx.wrapDebtTw = 0;
                 ctx.wrapDebtTotalTw = 0;
+                // THE PLACED PICTURE THIS CELL'S FIRST GAP HAS TO WALK PAST, if there is one.
+                //
+                // A Picture is never flow content: blockTop() answers -1 for it (:3253-3264),
+                // the cell loop below skips it on that answer (:3915-3916), and the block pass
+                // puts every positioned block in `after` (:3701-3705) so it is emitted after
+                // this table as a page-anchored drawing (:4328). It therefore has no height in
+                // this cell - but its band sits on the page between the row's top edge and the
+                // cell's first line, and the gap the cell spends to reach that line runs
+                // straight through it.
+                ctx.cellPicTopPt = -1f;
+                ctx.cellPicBottomPt = -1f;
+                for (Object b : page.blocks) {
+                    if (!(b instanceof Picture)) continue;
+                    Picture pic = (Picture) b;
+                    if (!pic.placed || pic.hPt <= 0f) continue;
+                    if (pic.topPt < rowEndPt || pic.topPt >= subTop) continue;
+                    // The cell's text has to clear a band that reaches into its own band: keep
+                    // paying for that one.
+                    if (pic.topPt + pic.hPt > subTop) continue;
+                    if (ctx.cellPicTopPt >= 0f
+                            && pic.topPt + pic.hPt <= ctx.cellPicBottomPt) continue;
+                    ctx.cellPicTopPt = pic.topPt;
+                    ctx.cellPicBottomPt = pic.topPt + pic.hPt;
+                }
                 boolean any = false;
                 for (Object b : cells[c]) {
                     float t = blockTop(b);
@@ -6255,7 +6298,22 @@
             float topPt = b.y - LINE_BASE * linePt;
             float edgeGap = topPt - ctx.afterTablePt;
             placeTopPt = ctx.afterTablePt;
             ctx.afterTablePt = -1f;
+            // A PLACED PICTURE'S BAND IS NOT SPACE THIS CELL HAS TO BUY.
+            //
+            // edgeGap is measured from the row's own top edge, and that edge is the FLOW's
+            // position (:3814-3815), which is above the picture because the picture occupies no
+            // flow height. The part of the gap the picture's band covers is paper the page has
+            // already filled, so measuring through it charges the band twice: once by drawing
+            // the picture there, once by spending it as w:before - and w:before is exactly what
+            // flowTwOf sums into the row's w:trHeight (:3935, :4019-4062). Start the gap at the
+            // band's bottom instead. The row is then as tall as the text it holds and no
+            // w:trHeight is edited anywhere.
+            if (ctx.inColumn && ctx.cellPicTopPt >= 0f) {
+                float bandFrom = Math.max(placeTopPt, ctx.cellPicTopPt);
+                float bandTo = Math.min(topPt, ctx.cellPicBottomPt);
+                if (bandTo > bandFrom) edgeGap = Math.max(0f, edgeGap - (bandTo - bandFrom));
+            }
             // Inside a cell a wide gap is SPACE, not a position: the cell is a fixed rectangle
             // whose height is measured from exactly what it writes, so spending the gap keeps the
             // line where the page put it and keeps it as text. Anchoring it instead made a text
```

### 2.3 Predicted numbers for `newspaper-2col-fullwidth-headline`

| quantity | HEAD | after | arithmetic |
|---|---|---|---|
| `beforeTw` of the first cell paragraph | 3821 tw (191.05 pt) | **533 tw (26.65 pt)** | 191.05 − 164.41 = 26.64 pt × 20 = 532.8 → 533 |
| `rowTw` / `w:trHeight` | 11667 tw (583.35 pt) | **8379 tw (418.95 pt)** | 11667 − 3288 |
| row bottom, writer's model | 753.15 pt | **588.75 pt** | 169.80 + 418.95 |
| row bottom, LibreOffice (row starts where page-1 ink ends, 350.50 pt) | 933.85 pt (off the sheet) | **769.45 pt** | 350.50 + 418.95 < 841.89 |
| row bottom, Google (row starts at 288.0 pt) | 871.35 pt (off the sheet) | **706.95 pt** | 288.00 + 418.95 < 841.89 |
| first line's top, LibreOffice | 541.55 pt | **377.14 pt** (page drew 363.89, +13.25) | 350.50 + 26.64 |
| first line's top, Google | 479.05 pt | **314.64 pt** (page drew 363.89, −49.25) | 288.00 + 26.64 |

Sources for the two renderer row-tops: LibreOffice 350.50 pt — "Page 1's flowing content ends at
**y = 350.50 pt** (the photo caption)" (`FINDINGS/…SURPLUS-SHEET-CENSUS…15DEC-subagent.md:901`);
Google 288.0 pt — "Google's masthead + headline ink ends at 288.0 pt"
(`FINDINGS/PAGE-COUNT-THE-BAND-ROW-HYPOTHESIS…12DEC-relay.md:67`).

**The one number to watch is the last row of that table.** The Google line moves 49.25 pt *up* the
page and the photo's band bottom is at 340.11 pt, so on Google the body's first line would start
25.5 pt inside the photo. That is not this defect: it is the 118 pt by which the writer's `rowTopPt`
(169.80) is optimistic against where Google really starts the row (288.0), recorded in
`FINDINGS/PAGE-COUNT-THE-BAND-ROW-HYPOTHESIS…12DEC-relay.md:72-74` ("**The writer's model is 118 pt
optimistic about the height of everything above the columns.**"). If §4's Google leg refuses on
displacement rather than on page count, that finding is the next one to take — not this one.

### 2.4 What the diff does not touch

* `w:trHeight` — `:3937-3954` unchanged.
* `flowTwOf()` — `:4019-4062` unchanged (it still counts `w:before`; the `w:before` is simply
  correct now).
* `w:cantSplit` — unchanged. Stripping it was already refuted by intervention: "stripping every
  `w:cantSplit` from all four documents leaves every page count unchanged (10, 10, 2, 2)"
  (`FINDINGS/13DEC-COLUMN-BAND-CLAMP…relay.md`).
* `anchoredPicture()` — `:4328-4361` unchanged; the picture stays page-anchored, `wrapNone`,
  `behindDoc="1"`.
* The `after` blocks and `ctx.afterTablePt = rowEndPt` at `:3977` — unchanged; the flow after the
  table still continues from the row's real bottom, which is now 164.41 pt higher.
* Nothing is written into the document that was not written before: the only byte that changes
  anywhere in the corpus is a smaller integer inside an existing `w:before`.

---

## 3. What else in the corpus this condition can touch

### 3.1 It can only fire on a document that has a placed `Picture`

This is a code fact, not an estimate: `blockTop()` returns `-1` for anything that is not a
`Para` or a `Table` (`DocxWriter.java:3253-3264`), the cell loop skips any block whose top is below
`subTop - 0.5` (`:3915-3916`), and the block pass puts every positioned block into `after`
(`:3701-3705`), which is emitted **after** the table (`:4006`). `Picture` is a class of its own
(`:4254-4293`) with no `Para` inheritance. So a picture is never cell content; the condition fires
only on a picture the page drew **above** the columns, inside the row's top gap.

### 3.2 Every document the repository measures as having a column-band row

| document | has a band row (`columnPage`) | source pictures | finding that names it |
|---|---|---|---|
| `newspaper-2col-fullwidth-headline` | yes — 1 table, 2 cells, `src_images` 1, `docx_images` 1 (`benchmarks/CENSUS.csv`) | **1** | `FINDINGS/13DEC-COLUMN-BAND-CLAMP-FIXES-ONE-SPREADS-ONE-REFUSED-relay.md`; `FINDINGS/…SURPLUS-SHEET-CENSUS-THE-NEWSPAPER-ROW-IS-11667-TWIPS-AND-CANNOT-SPLIT-15DEC-subagent.md`; `FINDINGS/PAGE-COUNT-THE-BAND-ROW-HYPOTHESIS-MEASURED-AND-MOSTLY-REFUTED-12DEC-relay.md` |
| `newsletter-3col-header-footer` | yes — band 205.63 → 684.51 (478.88 pt), row 11339 tw (566.95 pt) | **0** (`CENSUS.csv`) | `FINDINGS/13DEC-COLUMN-BAND-CLAMP…relay.md`; `FINDINGS/PAGE-COUNT-THE-BAND-ROW-HYPOTHESIS…12DEC-relay.md` §4 |
| `Prakashan_Print_Fidelity_Handbook` | yes — row 53 `w:trHeight` 9006 → 6776 under the clamp; its band row overflows its sheet by 5.8 pt | **300** source images, 33 in the `.docx`, 13 tables, 316 cells (`CENSUS.csv`) | `FINDINGS/13DEC-COLUMN-BAND-CLAMP…relay.md`; `FINDINGS/PAGE-COUNT-THE-BAND-ROW-HYPOTHESIS…12DEC-relay.md` §3 |
| `363_warranty_card` | yes — 2 rows, `hRule="exact"` 8076 and 1574 tw | **0** (`CENSUS.csv`) | `FINDINGS/…SURPLUS-SHEET-CENSUS…15DEC-subagent.md` §3; `FINDINGS/PAGE-COUNT-THE-BAND-ROW-HYPOTHESIS…12DEC-relay.md` §3 |
| `401_trifold_brochure` | yes | **NOT ESTABLISHED** — absent from `benchmarks/CENSUS.csv`, which covers 158 of the 244 documents | `FINDINGS/PAGE-COUNT-THE-BAND-ROW-HYPOTHESIS…12DEC-relay.md` §3 |
| `62_two_col_newsletter_pull_quote` | yes | **0** (`CENSUS.csv`) | `DocxWriter.java:3501-3505` and `:3722-3725` comments; `FINDINGS/TXT-COLUMN-FIX-FULL-CORPUS-MEASURED-05DEC-agent.md` |
| `63_three_column_brochure` | yes | **0** (`CENSUS.csv`) | `FINDINGS/TXT-COLUMN-FIX-FULL-CORPUS-MEASURED-05DEC-agent.md` |
| `brochure-3col-with-sidebar-box` | yes | **0** (`CENSUS.csv`) | `DocxWriter.java:6261-6263` comment; `FINDINGS/TXT-COLUMN-FIX-FULL-CORPUS-MEASURED-05DEC-agent.md` |
| `annual-review-2col-uneven-columns` | yes | **0** (`CENSUS.csv`) | `DocxWriter.java:3944-3948` comment; `FINDINGS/TXT-COLUMN-FIX-FULL-CORPUS-MEASURED-05DEC-agent.md` |
| `table-inside-two-column-page` | yes | **0** (`CENSUS.csv`) | `DocxWriter.java:3644-3652` comment |
| `27_two_column_left_short_txtpos` | yes — 1 table, 8 cells | **0** (`CENSUS.csv`) | `DocxWriter.java:6245-6247` comment; `FINDINGS/13DEC-COLUMN-BAND-CLAMP…relay.md` (3 → 10 anchored drawings under the naive clamp) |

### 3.3 The two conclusions this supports

1. **The document whose 3 → 10 anchored-drawing blow-up sank the naive clamp cannot be touched.**
   `27_two_column_left_short_txtpos` has `src_images = 0` and `docx_images = 0`
   (`benchmarks/CENSUS.csv`). Its 3 → 10 came from **shapes** being re-flushed when the row shrank
   (`FINDINGS/13DEC-COLUMN-BAND-CLAMP…relay.md:84,94`), not from a picture. The condition here
   requires a `Picture` and never fires on it.
2. **`Prakashan_Print_Fidelity_Handbook` is the one document where the condition could also fire,
   and it is the document the previous attempt was refused on.** It has 300 source images and a band
   row, and its band row already overflows its sheet by 5.8 pt. **Whether a placed picture's band
   lies in the top gap of one of its band rows is NOT ESTABLISHED** — no finding in the repository
   measures that, and `CENSUS.csv` records only totals (300 images / 13 tables / 316 cells), not
   which cell holds which picture. §4's first two commands answer it in one run, before any upload.

Also **NOT ESTABLISHED**: whether any of the 86 documents absent from `benchmarks/CENSUS.csv`
(244 in the corpus, 158 in the census) carries both a band row and a placed picture above it.
`rowband.py` over the whole corpus (§4) settles that statically, with no upload.

---

## 4. The one measurement that settles whether it works

Run in order. Steps 1–3 cost no upload; step 4 is the only one that spends a Google render.

```bash
cd /scratch/work/CS

# 1. Build the engine (~7 s per the 13DEC finding) and convert the corpus (~1.6 min, 244 docs).
bash tools/p2w-bench/build-engine.sh
python3 tools/p2w-bench/corpus-convert.py --force -j 6

# 2. The static row numbers, from the engine's own -Dp2w.debugRow trace.
#    EXPECT: one band row, rowTop=169.80, rowTw=8379 (was 11667), bottom 588.8 (was 753.2).
python3 tools/p2w-bench/rowband.py newspaper-2col-fullwidth-headline

#    EXPECT: every other band row in the corpus unchanged, and Prakashan's row 53 unchanged.
#    (This is the command that answers the NOT ESTABLISHED in §3.3 in one run.)
python3 tools/p2w-bench/rowband.py

# 3. LibreOffice page count — the local renderer, forced (a plain `gverify.py --lo <doc>`
#    returns "already have it" when a store entry exists, see gverify.py:691).
soffice --headless --norestore \
  --convert-to pdf --outdir /scratch/work/lo \
  /scratch/work/p2w/out/newspaper-2col-fullwidth-headline.docx
pdfinfo /scratch/work/lo/newspaper-2col-fullwidth-headline.pdf | grep -E '^Pages'
#    EXPECT: Pages: 1        (HEAD: 2)
#    Also read the body's first line: it must be at ~377 pt, not ~541 pt.
#    For the full 42-check pair on the LO leg: python3 tools/p2w-bench/gverify.py --lo-stale 1

# 4. Google page count. gpage.py never reuses a name, so the tag must be the build you mean and
#    the suffix unique to this arm (gpage.py:1-26). The release asset must exist first.
gh release upload <tag> /scratch/work/p2w/out/newspaper-2col-fullwidth-headline.docx --clobber
python3 tools/p2w-bench/gpage.py --tag <tag> --suffix band1 \
  --stems newspaper-2col-fullwidth-headline
#    EXPECT: 1 page        (HEAD: 2)
#    CAVEAT: the clamp arm's Google half was never rendered — "the clamp's Google half was never
#    rendered. One cheap Google leg settles it" (FINDINGS/NEXT-ARMS-ON-THE-15-RANKED-AND-THE-WALL-IS-NOW-THE-PIXEL-LEG-15DEC-fixer.md:36).
#    This is that leg, and it is the first time this family has been measured on Google.

# 5. The two gates. Neither may regress.
python3 tools/p2w-bench/google_safe.py --corpus --check   # exit 1 if any construct count rises
python3 tools/p2w-bench/regress.py --check                # exit 1 on any regression
python3 tools/p2w-bench/pagecount.py                      # both renderers' refusals
```

**Decision rule.**

* LO 1 page **and** Google 1 page **and** both gates clean → the change is correct and landable.
* LO 1 page, Google 2 → `gpage.py` prints the count only; export the same Google Doc to PDF and
  read page 2 the way `FINDINGS/…SURPLUS-SHEET-CENSUS…15DEC-subagent.md` does (lowest text ink,
  blank depth). If the body's first line sits ~49 pt high, the binding defect is the `rowTopPt`
  optimism (§2.3), not this charge.
* `google_safe.py --corpus --check` refuses on `Prakashan_Print_Fidelity_Handbook` again → the
  condition is firing there, §3.3's NOT ESTABLISHED is answered "yes", and the fix must be scoped
  narrower (e.g. `subs.size() == 1` on the row, or the picture's horizontal extent against the
  cell's `edge[c] … edge[c+1]`) before it can land.

---

## 5. What this spec does not establish

* Whether a placed picture's band sits in a band row's top gap on `Prakashan_Print_Fidelity_Handbook`
  — the one document where this change could repeat the previous attempt's failure. **NOT
  ESTABLISHED** in the repository; settled by §4 step 2.
* `401_trifold_brochure`'s picture count — absent from `benchmarks/CENSUS.csv`. **NOT ESTABLISHED.**
* The 86 corpus documents outside `benchmarks/CENSUS.csv`. **NOT ESTABLISHED.**
* The photo's **horizontal** extent on the newspaper (only its vertical band, 175.70 → 340.11, is in
  the repository), so the condition deliberately does not test x. If the measurement in §4 shows the
  two columns' first lines landing at different heights, that is the missing test.
* Whether Google honours `w:trHeight … hRule="exact"` by clipping overflowing cell content. The
  clamp's Google half was never rendered, so nothing in the repository answers this, and it decides
  how Google responds to a row shorter than its content — which this change avoids by keeping the
  row and its content equal.
* The `w:line="240" w:lineRule="auto"` in the supplied context versus `w:line="12"
  w:lineRule="exact"` at HEAD's default (§1.3). Which arm that measurement was taken on is not
  stated in the repository.
