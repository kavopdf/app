# Spec: decide `w:trHeight` from `rowContentTw`, not from the drawn pitch

Line numbers are the extract's, not `DocxWriter.java`'s. The literal `<w:trHeight>` emission is **not in the extract** — only its value is.

## 1. Where the height is decided, and in what order

- **Row loop, before any cell.** `pitchTwHere`, `rowTwHere`, `rowLineTw`, `ruleTwHere` are already fixed. Patch 100: *"the flow above was charged that pitch before a single cell was written"*; patch 106 rebuilds it: `int rowChargedTw = Math.max(pitchTwHere, Math.max(rowTwHere, rowLineTw) + ruleTwHere);`
- **Last visible mutation of the height** (extract 59–62): `if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW && keepRows <= ROW_RUNG_MAX_ROWS && (!rungGridRows || rungRepairs(rowHeightTw, pitchTwHere))) rowHeightTw -= ROW_RUNG_UNDER_TW;`
- **`rowContentTw` becomes final inside the cell loop** (patch 89–90): `rowContentTw = Math.max(rowContentTw, cellBeforeTw + cellLines * cellChargeTw);` — last write wins; the loop closes at patch 92 `c += span;`; it is consumed at patch 96–97 and 107 and never written again.

Order: `rowHeightTw` is decided and written **before** the cell loop opens; `rowContentTw` is final only **after** its last cell. They are never both live at a decision point. That is the defect.

Extract 1–32 re-derives the row loop's own arithmetic (*"exactly as the row loop reads it"*, line 31): `int rowH0 = Math.max(rowTw0, line0); boolean binds0 = line0 <= rowTw0;` — a measure-cells-first pass already exists in this file.

**Why the late charge could not stop the overflow.** `hRule="atLeast"` means the renderer already lays `max(pitch, content)` — extract 152–160 measured it: *"content 25.6 in a 20 pt row (the row grows to its content) -> +0.00"*. So raising `trHeight` to `rowContentTw` is layout-identical; charging `writtenRowsTw` afterwards changes only the writer's page-fill arithmetic, never the XML laid. It cannot remove an overflow, and where it disagrees with Google's 1.18 em box it over-estimates and squeezes a page Google fits — `script-devanagari-heavy-08` 1.69 → 93.31.

## 2. Two-pass feasibility

Structurally yes: the cell loop reads `t.rows`, `colTw`, `hasSpans`/`mspan`/`cellAt`, `t.sizes`, `t.fonts`, and writes only `inner` plus `ctx.cellGrowPinnedTw`. It must run measure-only, into a throwaway buffer, so `ctx` is not accumulated twice.

Computed earlier: `rowContentTw`, `rowPinnedExcessTw`, `rowGrowTw`, `lastRowContentTw`; per cell `cellChargeTw` ← `cellBoxTw`, `cellSz`, `cellBeforeTw`, `cellLines` ← the string after `cellTicks`, `span`/`spanTw` ← `hasSpans`, `mspan`, `cellAt`; and `writtenRowsTw`'s charge, whose basis is `pitchTwHere` (patch 106), not the height.

Side effects of moving the decision — everything that reads `rowHeightTw`:
1. The rung block (59–62): `pitchBinds`, `footRoom`, `rungRepairs(rowHeightTw, pitchTwHere)`, `-= ROW_RUNG_UNDER_TW` (0.75 pt, extract 37). Raising the height first makes `binds0 = line0 <= rowTw0` false on exactly the rows the rung was written for, voiding the uniform-grid withholding (311/404/372).
2. `ctx.cellGrowPinnedTw` (patch 95–97) reads both; its `max(0, ...)` difference collapses if they are equalised.
3. The `lastRowHeightTw` / `lastRowContentTw` slack (extract 167–171): `Math.max(0, lastRowHeightTw - lastRowContentTw)` feeds `rowBottomPt` → `ctx.lastBaseline`; that term goes to zero.
4. The `w:trHeight` write itself and any other `<w:trPr>` child — *needs measurement*.

## 3. Smallest alternative

Buffer one row. The cell loop already appends into `inner`; redirect it to a `StringBuilder rowBuf`, then after the loop emit `<w:tr>`, `<w:trHeight w:val="max(rowHeightTw,rowContentTw)" w:hRule="atLeast"/>`, then `inner.append(rowBuf)`. One buffer, one moved write site, no second pass.

What breaks: items 1–3, the `.txt` writer (`Table` is shared, extract 91), and any downstream consumer of `trHeight` (*needs measurement*). Per §1 the change is layout-neutral, so this alone clears **zero** refusals; only the cell-box scope (`if (autoBoxTw > cellBoxTw) cellAutoHere = false;`, patch 43–56) moves layout — measured 1 of 8.

## 4. Measurements, in order

1. Real file line numbers: the `trHeight` emission, anything mutating `rowHeightTw` after it, the full `<w:trPr>`, every `ctx` write in the cell loop.
2. Whether the multi-paragraph path (`cellParasTw`, extract 255–264, cut off) takes `rowLineTw` — if so, row height is an input to cell content and the loop is circular.
3. Re-confirm layout-neutrality at `AUTO_LINE_EM` 1.18 em (extract 152–160 measured it at the drawn box).
4. Per document, count cells where `AUTO_LINE_EM * cellSz > cellBoxTw` — the only set that moves layout.
5. HEAD vs arm, both renderers: page count, share@5, n_out. "No document got worse" must cover the 20 Google refusals plus the non-refused controls (1,1,3,2); the three multi-sheet sources (041122, Fillable, Prakashan); uniform grids 311/404/372; 600_reviewed_invoice_with_annotations; 300_prescription_rx (LO 1→2); 18_displacement; table-inside-two-column-page; the `.txt` output; `regress.py --check`.
