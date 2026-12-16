# Reader-side fragment merge — every site that emits an empty `<w:p>`

Anchors are `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` at HEAD of `kavopdf/app`, called **DW**. Read, not built.

## (a) Every site that emits a `<w:p>` with a pPr and no runs

| # | method | lines | quoted line |
|:--|:--|:--|:--|
| 1 | `table()` — **the gap spacer** | 8753–8758 | `.append("\" w:lineRule=\"exact\"/><w:rPr><w:sz w:val=\"2\"/></w:rPr></w:pPr></w:p>");` — `w:before`=`spendTw` (8755), `w:line`=`max(spacerHairTw, spacerTw - spendTw)` (8757) |
| 2 | `table()` — spacer, unspent branch | 8761–8764 | same tail; `w:before="0"`, `w:line=spacerTw` |
| 3 | `table()` — post-table carrier | 10233–10236 | `.append(carrierTw).append("\" w:lineRule=\"exact\"/>")` … `<w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>` |
| 4 | `columnPage()` — cell filler | 4333–4336 | `.append(" w:before=\"0\" w:after=\"0\" w:line=\"1\" w:lineRule=\"exact\"/>")` … `</w:pPr></w:p>` |
| 5 | `documentXml()` — section-close carrier | 2226–2230 | `.append("</w:pPr></w:p>");` — `<w:sectPr>` in the pPr, no runs |
| 6 | table cell paragraphs, run-less when the cell is empty | 10098–10103, `cellParaXml` 10403–10408 | `if (!cell.isEmpty()) {` (10103) / `if (!cp.text.isEmpty()) {` (10408) — the `<w:p>` and its `spacing(...)` are written either way |

**Site 1/2 is the one measured on `300_prescription_rx`.** `GOOGLE-EXPORT-GROWTH-300-AND-SCRIPTDEV.md:196` records `w:before="249" w:line="108" exact`; 249 + 108 = 357 tw = 17.85 pt, and 357 × `SPACER_SPEND_FRAC` (0.70, DW:160) = 249.9 → 249 — exactly the split at 8755/8757. So the empty paragraph between `Rx` and the medicine table is `table()`'s spacer, not a paragraph path.

Zero-text-but-has-a-run carriers, same charge: 1701–1706, 2246–2249, 4745–4747, 8236–8238, 5064–5068 (used 3507, 5093), 5928–5954.

## (b) The adjacency hazard

The writer can emit two adjacent `<w:tbl>` (two tables from `page.blocks`; DW:8855 is the body-level table open). The empty paragraph is the **only** thing preventing the merge:

- DW:10228 `boolean carrier = !ctx.nextIsPara;` — skipped only when the next block is a `Para`.
- DW:10231 `int carrierTw = ctx.nextIsTable ? POST_TABLE_TW_STACKED : POST_TABLE_TW;` — 1 twip vs 80 (DW:10444, 10453).
- Flags set at DW:3461–3464 from `page.blocks.get(bi + 1)`.

Ctx says it: "the carrier paragraph below is the only thing separating two tables, and Word needs it or it merges them" (DW:2158).

Unguarded case: inside `columnPage()` cells those flags are **stale** (assigned only at 3461–3464, read at 10228), and the cell filler test at 4332 (`!any || cellXml[c].indexOf("<w:p") < 0`) is satisfied by a table's own cell paragraphs — so a cell whose last block is a table can close `</w:tbl></w:tc>`.

## (c) Smallest change that carries the gap as `w:before`

Add `int pendingBeforeTw;` to `Ctx`. In `table()`, replace 8753–8764 with `ctx.pendingBeforeTw += spacerTw;`, keeping `ctx.flowTw += spacerTw` (8768) and the re-sync at 8770–8773. Consume it in the next block that writes a line box:

- `flowFromBox()`: after DW:6789 (`beforeTw = absBeforeTw;`) and **before** `fitPage` at 6795, `beforeTw += ctx.pendingBeforeTw; ctx.pendingBeforeTw = 0;` — so the clamp still sees it and it lands in `spacing(beforeTw, lineTw, …)` at 6893.
- `flowRow()`: same addition before its `spacing(...)` at 5934.

Next block a **TABLE**: OOXML has no table before-spacing (DW:8624–8626), so keep sites 1/2 as the fallback, or push the gap into row 0 — the deficit path at 8797–8810 exists, but `hRule="exact"` (DW:4360) clips unless row 0 grows with it.

Next block **another empty paragraph**: leave the value in `ctx.pendingBeforeTw` so it coalesces into the next line box; never zero it. Reset on `breakPage()` (DW:1701) and on `ctx.newPage`.

## (d) Risks, named

1. **Merge** — deleting sites 1/2 between two tables merges them; only site 3 stops it.
2. **Stale flags in cells** — any change keyed on `nextIsPara`/`nextIsTable` inside `columnPage()` inherits the wrong answer.
3. **Table-top placement** — `spacerTw` is what puts a table at its measured `t.rowTopPt` (DW:8634–8662); a dropped pending gap lifts the table by the whole gap.
4. **Fit accounting** — adding after `fitPage` hides the gap from the page budget; adding before changes `zeroGap`/`fit`.
5. **Run-less cell paragraphs** (site 6) must not become a cell's missing last paragraph.
6. **Heading spacing** — the gap now precedes a table, not `w:pStyle w:val="Heading1"`; style spacing must not double-count.

## What I could not determine without a build

Whether both renderers lay `w:before` on the next paragraph identically to a spacer paragraph (the repo measures `w:before` 1:1 in Google for a *table* gap only); whether `fitPage` eats the pending gap on `300`; whether any corpus document has a table as the first block after a spacer whose gap exceeds `firstGapCapTw`.
