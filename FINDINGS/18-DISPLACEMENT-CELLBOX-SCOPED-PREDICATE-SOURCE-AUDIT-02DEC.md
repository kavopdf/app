# Scoped cell-box rewrite: what the predicate actually admits

Read-only analysis of `kavopdf/app` @ `dc17b08`; the patch is **not applied** in HEAD
(`FINDINGS/18-DISPLACEMENT-CELLBOX-SCOPED-TO-NARROW-TABLES-GOOGLE-CLEAN-ON-BOTH-SIDES-02DEC-relay.md:3`),
so pre-patch lines are live; post-patch lines cite the patch.
`DW` = `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`.

## (a) What the patch changes

It inserts five lines **inside** an existing guard in the per-cell body of `table()`.

- Before (`DW:7010-7014`): `deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;` and, if the cell is
  unmerged, non-empty, has a row pitch, a non-zero box, and `0 < deficitTw*4 <= rowHeightTw`, then
  `cellBeforeTw = rowHeightTw - cellBoxTw` — the shortfall goes into `w:before`; `w:line` stays a hairline.
- After (patch `:35-39`): a nested `if (rowParts <= 1 && rowTwHere > 1 && cellBoxTw*2 < rowTwHere &&
  cols <= 10 && totalTw <= 12000)` sets `cellBoxTw = max(1, min(round(rowTwHere/2.0), rowHeightTw-1))`
  **before** that assignment runs, so half the row moves from `before` into `line`. With
  `LINE_BASE = 0.8` (`DW:220`) the baseline goes from `H - 0.2*hairline` (≈0.99 H) to
  `0.5H + 0.8*0.5H = 0.9 H`.

## (b) The predicate and `totalTw`

Full gate = outer guard (`DW:7011-7012`) **AND** the five new terms (patch `:35-36`). `totalTw` is `int totalTw = 0; for (c<cols) totalTw += colTw[c];` (`DW:6051-6052`): the **written table
width in twips**, from `colTw[]` at `DW:6019-6032` (`(colX[c+1]-colX[c])*20` when the page's edges are
known, else an even split of `t.right - t.left`), with the last column widened at `DW:6039-6049`.
`TWIPS_PER_PT = 20.0` (`DW:52`), so `12000` tw = **600 pt** (patch `:33-34`). `cols` is
`max(row.size())` (`DW:6014-6015`) — model columns, not the page's grid.

## (c) Every path that runs the changed values; gate order

The gate is evaluated **before** every consumer.

1. Single-paragraph cell → `spacing(cellBeforeTw, cellBoxTw, cellSz, autoCellBoxes(), false)`
   (`DW:7070`), written exact (`DW:156-159`).
2. Multi-paragraph cell (`cps.size() >= 2`) → `before0 = cellBeforeTw` (`DW:7030`), then overridden by the
   measured baseline (`DW:7031-7038`); `box0` comes from `paraBoxTw`, not `cellBoxTw` (`DW:7029`). Only
   the first paragraph's `before` moves.
3. Auto line mode (`LINE_MODE == 2`, `DW:152`): `b = beforeTw + lineTw - boxTw` (`DW:161-162`). Both
   branches keep `before + line = rowHeightTw`, so the bytes are **identical** — inert in auto mode.
   Default is `exact` (`DW:141-144`).
4. Empty cell: `DW:7015-7017` overwrites both; unreachable, since the guard requires `!cell.isEmpty()`
   (`DW:7011`).
5. Vertical merge (`vspan > 1`) and continuation cells: excluded at `DW:7011` / `cell = ""`
   (`DW:6709`); merge-absorbed slots skip the cell (`DW:6695`).
6. Tables inside layout-table cells use the same `table()` (`DW:2264` → `DW:2409`), each with its own
   `cols`/`totalTw`.

## (d) Effect on a table failing the predicate

**Proven no-op.** The new `if` is nested inside the pre-existing guard and assigns only `cellBoxTw`
(patch `:37-38`); `DW:7013` still computes `cellBeforeTw = rowHeightTw - cellBoxTw`. They are read only at `DW:7030` and `DW:7070`, both downstream. With the predicate false, nothing differs and
the XML is byte-identical. No leak out of the gate; the gate itself is weaker than it looks (see e).

## (e) Predicate true, rewrite still wrong

1. **Horizontal merges untested.** Only `vspan` is guarded (`DW:7011`); `span`/`gridSpan`
   (`DW:6781-6783`) is not, so a multi-column cell in a `cols <= 10` table gets a box keyed to
   `rowTwHere`, not its own width.
2. **`rowParts == 1` does not mean one line.** The fallback pass joins cell lines with `" "`
   (`PdfToWord.java:9060-9061`) while still attaching paragraphs when >= 2 lines exist
   (`PdfToWord.java:9162`), so `cps.size() >= 2` with `rowParts == 1` is reachable and `before0` at
   `DW:7030` shifts by ~0.4 row. The ruled pass keeps `'\n'` (`PdfToWord.java:8339-8340`) and is safe.
3. **`wrapsAt` is an estimate:** `maxChars = colTw[q] / (0.5*sz*20)` (`DW:5945-5947`), one column's
   width only; returns 1 when `sz <= 0` (`DW:5944`).
4. **The page's own baseline is discarded.** A cell already placed by the measured-baseline branch
   (`DW:6885-6921`; page fractions span 0.0–0.9 per `DW:6855`) is overwritten at `DW:7013` whenever the
   deficit is under a quarter of the row, forcing 0.9 H.
5. **`rowTwHere` is an average** unless `exactRows` (`DW:6458-6463`), so uneven rows are half-filled from
   the mean pitch.
6. **The cap bites:** when `rowHeightTw` was reduced by the rung (`DW:6601`), `min(H/2, rowHeightTw-1)`
   can collapse the box to `rowHeightTw - 1`, returning the baseline to the foot.
7. **Nested tables** gate on their own width (`DW:2264` → `DW:2409`), so a narrow table passes inside a
   wide layout table.
8. **Zero `totalTw` cannot occur:** `colTw[c] >= 1` (`DW:6025`, `DW:6031`), so `totalTw >= cols >= 1`.

## Corpus list

**None.** No CSV carries per-document column count or table width:
`benchmarks/DISP-TABLE.csv:1` has `google_fail_18` (103 of 213 docs true) but no `cols`/width;
`benchmarks/CENSUS.csv:1` has `docx_tables`/`docx_cells` only, no width. The "20 documents <= 10 columns" claim is
prose only (`...-02DEC-relay.md:15-16`) and names no list; the only per-document evidence committed is
the six narrow tables at lines 51-53 (prose; about LibreOffice cost, not the predicate). Which corpus
documents satisfy `cols <= 10 && totalTw <= 12000` is **not determinable from source**.
