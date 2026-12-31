# Can the spacer fold be scoped by a .docx-byte property? (306 vs 29 vs 07)

**Short answer: No.** There is no structural property of the shapes, their anchoring, their
distance to the moved tables, or the text they hold that separates
`306_clinical_protocol_synopsis` from `29_dot_leaders_txtpos` + `07_stamp_over_table`.
The only byte-level quantity that happens to separate these three is the **number of
foldable spacers in the document** (306: 2, 29: 1, 07: 1) — i.e. the *size of the cumulative
shift*, not a structural property — and that is an artefact of these three files, not a
principled scope (see §5).

The real discriminator is the **sign and size of a per-table vertical residual** (rendered
table text offset inside the drawn rectangle vs. the source PDF's offset), which is a
continuous, renderer-dependent measurement (~1–1.7 pt), not a flag readable off the docx.

All numbers below were produced in the sandbox: docx via `zipfile` + ElementTree, source PDFs
and LibreOffice renders via PyMuPDF, `soffice --headless --convert-to pdf` for both the HEAD
docx and a folded copy. EMU→pt at 12700 EMU/pt; twips→pt at 20 twips/pt.

---

## 1. Shape inventory (from the .docx bytes) and what text sits inside each shape

Note first: **`29_dot_leaders_txtpos` has no shape that can carry text at all.** Its three
`wps:wsp` shapes are hairlines — 483.3×1.0 pt at y=79.50 (fill 0F1F52), 483.3×0.6 pt at
y=393.70 (fill 595959), 483.3×0.5 pt at y=793.64 (fill 595959). The source PDF has 3 drawings
and 0 filled rects larger than 15×5 pt, and no text span lies inside any of them. **59_shape_anchor
has no subject in 29**, so the fold can neither break nor fix 59 on it; its "fully clean" result
came from the other checks (the fold moves its table).

### 306_clinical_protocol_synopsis — 95 shapes, 0 text boxes (`w:txbxContent` count = 0)

| # shapes | geometry (pt) | fill | text inside (source PDF) | position vs. folded spacers |
|---|---|---|---|---|
| 1 | 841.9×34.0 at (0,0) — page-relative, page-anchored header band | 12355B | 2 flow lines ("CLINICAL STUDY PROTOCOL – SYNOPSIS", "Protocol MER-2024-011 …"), top gap 6.12 pt | **upstream** of both folded spacers — cannot move |
| 22 (11 row outlines 785.9×17.0 + 11 vertical ticks 0.4×14.0), y 45.8→233.2 | table 1 rows | none (0.75 pt black rule) | 11 rows of table-1 text, top gap 5.55 pt | **downstream of folded spacer #1** |
| 72 (9 row outlines 430.0×14.0, one of them filled, + 63 ticks), y 257.0→383.0 | table 2 rows | header row fill EEF2F8 | 9 rows of table-2 text, top gap 4.05 pt | **downstream of folded spacers #1 and #2** |

Every `wp:positionV` is `relativeFrom="page"`; every anchor is `behindDoc="1"`, `wrapNone`.
Text-bearing shapes: **21** (1 band + 11 + 9 row outlines). Downstream of a folded spacer: **20**.

### 07_stamp_over_table — 18 shapes, 1 text box

| # | geometry (pt) | type | text inside | position |
|---|---|---|---|---|
| 1 | 152.1×52.4 at (240.0, 277.6), `rot="20880008"` (348.0°) | `wps:wsp` + `w:txbxContent`, 2 paragraphs "QUALITY APPROVED" / "KAVERI TEXTILES", green border, no fill | its own textbox text | downstream in flow terms, but the text **travels with the shape** → immune |
| 1 | 483.3×20.0 at (56,122) | custGeom, filled | "TAX INVOICE — JOB WORK", top gap 4.50 pt | **upstream** of the folded spacer |
| 1 | 502.0×18.0 at (56,194) | custGeom, filled (table-1 header band) | 6 header spans "Sl … Amount", top gap 4.48 pt | **downstream** |
| 1 | 502.7×162.7 at (55.65,193.65) | custGeom, stroked (whole table-1 outline) | 56 spans of table-1 text | **downstream** |
| 1 | 183.3×16.0 at (356,410) | custGeom, filled ("Grand Total" band) | "Grand Total" + "3,14,854.40", top gap 2.40 pt | **downstream** |
| 13 | hairlines ≤1.0 pt (107.5, 193.6, 211.75 … 355.75, 477.7, 793.64) | prstGeom rect | none | — |

Text-bearing shapes: **5**. Downstream of the folded spacer with flow text: **3**.

**Comparison:** both 306 and 07 have *page-anchored, page-relative rectangles whose text is
downstream flow text that the fold moves*. Both have their shapes anchored in a body
paragraph (306: block 0, i.e. the first paragraph; 07: block 11, the last paragraph) — **neither
anchors any shape inside a table element**. 29 has none of this. So the 306/07 pair is
structurally identical in the only respect that matters, and 29 differs from both.

---

## 2. How much the fold actually moved each document's spacers

Foldable spacers in HEAD = the empty-paragraph spacers with `w:before > 0` and `w:line > 1`
(the two 306 values the parent quoted, 377/1 and 157/1, reproduce exactly under this rule; the
trailing `w:before="0" w:line="80"` spacers were *not* folded).

| doc | spacer (HEAD) `before`/`line` (twips) | folded to | Δ taken out of `w:line` | Δ in pt | cumulative Google shift |
|---|---|---|---|---|---|
| 306 | 264 / 114 | 377 / 1 | 113 tw | **5.65 pt** | |
| 306 | 110 / 48 | 157 / 1 | 47 tw | **2.35 pt** | |
| 306 | 0 / 80 | not folded | 0 | 0 | **2 spacers → 3.40 pt** (table 1 up 1.70, table 2 up 3.40) |
| 29 | 221 / 96 | 316 / 1 | 95 tw | **4.75 pt** | 1 spacer → **1.70 pt** |
| 07 | 217 / 94 | 310 / 1 | 93 tw | **4.65 pt** | 1 spacer → **1.70 pt** |
| 07 | 0 / 80 (+ 4 spacer-form paragraphs inside a table, already `before=0 line=1`) | not folded | 0 | 0 | |

**Measured, LibreOffice (I rendered HEAD and folded copies of all three):** every text span in
all three documents has **Δy = 0.0000 pt, Δx = 0.0000 pt** — the renders are byte-for-byte
identical in span geometry (306: 75 spans, 29: 52, 07: 77; none moved). LibreOffice honours
`before + line` as a fixed total, so the fold is a no-op there, consistent with the "0.05 pt"
reported by the parent.

**A caveat on the "1.70 pt per spacer" figure.** It cannot be derived from the twips: the
per-spacer `w:line` reductions here are 5.65 / 2.35 / 4.75 / 4.65 pt, not 1.70. A renderer can
only move the block under the spacer if it clamps the `line="1"` exact line height to a minimum
(≈1.75 pt for a 1 pt paragraph mark), in which case the folded spacer would be ~1.70 pt *taller*
and the block below would move **down**, not up. The reported direction (up) therefore does not
follow from the XML alone — it is an empirical Google measurement, and the observed 59 outcomes
(306 loses, 07 gains) are consistent with an **upward** move (see §4), so I take the direction
as measured and the magnitude as stated.

---

## 3. Which shape on 306 could have lost 59_shape_anchor

59 compares the offset of text *inside* a drawn shape against the source PDF. In 306 the only
shapes with text inside are the 21 row outlines and the header band, and their text is flow
text (no text boxes exist). Since all these shapes are page-anchored, they stay put while the
table text under the spacer moves. So the candidates are:

* **table-2 header row outline / fill EEF2F8, rect (28.0, 257.0, 458.0, 271.0)** — the one
  filled table shape, containing "Visit, V1…V6, EOT". Source top gap 4.05 pt, bottom gap 2.45 pt.
  It is directly under the **second** folded spacer, so in Google it takes the **cumulative**
  shift (2 × 1.70 = 3.40 pt up if both spacers count).
* the **table-1 row outlines** (11 shapes, y 45.8–233.2, source top gap 5.55 pt) under the first
  folded spacer (1.70 pt).
* the header band (0,0,841.9,34) is *above* both spacers → cannot have moved.

The best single candidate is the filled table-2 header row: it is the only shape in the
document whose text is a filled rectangle's content and it is the one that gets the double
shift. Measured residuals (LibreOffice render, used as a proxy for Google's layout):

| shape | source top gap | LO render top gap | residual (render − source) |
|---|---|---|---|
| 306 header band (upstream, unmoved) | 6.12 | 2.60 | −3.52 |
| 306 table-1 row outlines | 5.55 | 3.90 | **−1.65** (text already 1.65 pt too high) |
| 306 table-2 row outlines (incl. the filled header row) | 4.05 | 2.70 | **−1.35** (text already 1.35 pt too high) |
| 07 TAX INVOICE band (upstream, unmoved) | 4.50 | 3.70 | −0.80 |
| 07 table-1 header band (502×18 at y=194) | 4.48 | 5.40 | **+0.92** (text 0.92 pt too **low**) |
| 07 stamp text box | 7.97 | 1.55 | −6.42 (unaffected by the fold — its text is inside the shape) |

Apply the reported 1.70 pt upward shift to the flow text:

* 306 table 1: 3.90 → 2.20 → error **1.65 → 3.35 pt** (worse) → 59 fails.
* 306 table 2: 2.70 → 1.00 → error **1.35 → 3.05 pt** (worse; 5.05 pt if the cumulative 3.40 pt
  applies) → 59 fails.
* 07 table 1: 5.40 → 3.70 → error **0.92 → 0.78 pt** (better, and the sign flips) → 59 passes.

That reproduces the reported outcome in both documents with one mechanism: the fold is a fixed
upward nudge, and 306's table text was already above the source offset while 07's was below it.
(The LO numbers are a proxy: Google's font metrics differ, which is why 306 passed 59 at HEAD
with a 1.35–1.65 pt LO residual. The *signs* are what matter and they are unambiguous.)

---

## 4. Is 59_shape_anchor sensitive to a 1–2 pt text move?

**Yes — demonstrably.** 306 passed 59 at HEAD and lost it on a 1.70 pt upward move of its table
text, while 07 gained 59 on the same 1.70 pt move. The measured residuals sit at 0.9–1.7 pt, so
a 1.70 pt shift is the same order as the check's tolerance and flips it in either direction
depending on the residual's sign. Any document where 59 currently passes with a residual in that
band can be broken by the fold — 306 is the proof. There is no margin here.

---

## 5. Do the candidate structural scopes separate 306 from 29 and 07?

| candidate scope rule (readable from the .docx bytes) | 306 | 29 | 07 | separates? |
|---|---|---|---|---|
| "fold only if the doc has a `wps:wsp` holding its own text (`w:txbxContent`)" | false | false | **true** | separates 07 from 306, but in the wrong direction: it would keep 306 and drop 07, the opposite of what is wanted |
| "fold only if the doc has no shape containing text at all" | false | true | false | excludes 306 **and** 07 (both have page-anchored rects with flow text) — does not separate them; also costs 07 its gain |
| "no shape whose text lies within N pt of a moved table" | table-2 header rect is **0 pt** from its table; table-1 rects are the table rows themselves | n/a | table-1 header band is **0 pt** from its table | no — both have a text-bearing shape at distance 0 from a moved table |
| "no shape anchored inside the table" | none (all anchors live in body paragraph 0) | none | none (all anchors live in body paragraph 11) | no — true for all three |
| "the document's shapes are all page-relative rectangles holding text" | true (95/95) | vacuously true (3 hairlines, no text) | false (13 of 18 are hairlines) | no — 306 and 29 share the value |
| "shapes are all rects, all page-relative, `behindDoc=1`, `wrapNone`" | true | true | true | no — identical |
| **"number of foldable spacers"** (empty body spacer with `before>0` and `line>1`) | **2** (cumulative 3.40 pt in Google) | **1** (1.70 pt) | **1** (1.70 pt) | **yes** — the only byte-level property found that does |

The last row is the only separator, and it is not a structural scope: it is a proxy for the
*size of the shift*. Its causal reading is "a document whose cumulative fold shift exceeds the
59 tolerance must not be folded", and the tolerance is ~1 pt (07 flipped at 0.78 pt error, 306
broke at 3.05 pt). But since even a single spacer contributes 1.70 pt, the rule collapses to
"never fold", and it is untested on the other 128 moved documents. I would not ship it.

**Conclusion.** 306 and 07 are structurally indistinguishable on every shape property that
could plausibly gate the fold: both hold text in page-anchored, page-relative rectangles
downstream of a folded spacer, with no shape anchored inside a table, no shape inside the
table element, and no difference in `positionV` relativity (all `page`). 29 differs from both
only in having no text-bearing shape at all — which tells you 59 is inert on 29 but says
nothing about 306 vs 07. What actually decides the outcome is whether the rendered table text
sits above or below the source offset inside its rectangle, a per-table signed residual of
0.9–1.7 pt that depends on the renderer's font metrics. **The spacer fold cannot be scoped
safely by a .docx-byte structural property**; at best it could be gated by a predicted
residual, which means modelling the target renderer's text placement — a different project.
