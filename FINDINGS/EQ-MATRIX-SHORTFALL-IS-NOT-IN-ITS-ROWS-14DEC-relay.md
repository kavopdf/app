# eq-matrix-05 — what GOOGLE lays per table row vs what the row model charges

Read-only: repo cloned at HEAD, nothing built, nothing pushed, no uploads. Sources:
`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` (10221 lines),
`benchmarks/gv-auto/eq-matrix-05.docx`, `benchmarks/gverify/eq-matrix-05.json`, and the two prior
write-ups — which are **not** in `tools/p2w-bench/FINDINGS/` but in the top-level `FINDINGS/`:
`RESERVE-ON-EVERY-REWRITTEN-PAGE-CLEARS-ZERO-IN-GOOGLE-14DEC-relay.md`,
`GOOGLE-IGNORES-W-LINE-IN-A-CELL-BUT-HONOURS-TRHEIGHT-12DEC-fixer.md` (both read in full).

## 1. The document the rows come from

`benchmarks/gv-auto/eq-matrix-05.docx` **is committed** (8259 bytes, sha256 `0e70e2cf…`), engine
`a8562a56bb5e7cb3` per the gverify store. `gverify.py`'s `OUT` is `/scratch/work/p2w/out` (line 58) —
a pod path, not a repo path — and the store's `export` is `null`, so this is the only .docx in the
clone. Caveat from the repo itself: `tools/p2w-bench/FINDINGS/THE-THREE-BIG-FORMS-…-14DEC-agent.md:29`
records `gv-auto/` holding "a third artefact" for another document, so byte-identity with the docx
Google rendered is **not proven**; the reconstruction below lands within 4 % of the recorded numbers.

`word/document.xml`: 1 section (`pgSz` h=16838, `pgMar top=1332`, no page breaks) → one source page;
25 top-level paragraphs; **2 tables, 11 rows, 92 cells, 172 `w:p`**; every row `w:trHeight
… w:hRule="atLeast"`; no `w:br` in any cell (multi-line cells are separate `w:p`).

## 2. Per-row table (measured from the bytes)

`lines` = paragraphs in the tallest cell; `sz` = the cell's `w:sz` (unset inherits `TableText`, 10 pt);
`charge` = what §3's formula assigns to the row. Google's per-row height is **not in the repo** (§4).

| row | `w:trHeight` | `hRule` | cells | lines | sz (pt) | `w:line`/rule, `w:before` (tallest cell) | charge tw | charge pt |
|:--|--:|:--|--:|--:|--:|:--|--:|--:|
| T1 r0 | 131 | atLeast | 9 | 1 | 10.5 | 131 auto, b=0 | 235 | 11.75 |
| T1 r1 | 131 | atLeast | 8 | 2 | 10.5 | 163 auto b=0; 240 auto b=11 | 470 | 23.50 |
| T1 r2 | 131 | atLeast | 9 | 1 | 10.5 | 131 auto, b=0 | 235 | 11.75 |
| T1 r3 | 131 | atLeast | 9 | 2 | 10.5 | 110 auto b=0; 240 auto b=11 | 470 | 23.50 |
| T1 r4 | 131 | atLeast | 9 | 1 | 10.5 | 131 auto, b=0 | 235 | 11.75 |
| T1 r5 | 63 | atLeast | 9 | 1 | 10.5 | 63 auto, b=0 | 235 | 11.75 |
| T1 r6 | 63 | atLeast | 7 | 1 | 10.5 | 63 auto, b=0 | 235 | 11.75 |
| T2 r0 | 131 | atLeast | 8 | 1 | 10.5 | 131 auto, b=0 | 235 | 11.75 |
| T2 r1 | 131 | atLeast | 8 | 2 | 10.5 | 168 auto b=0; 240 auto b=11 | 470 | 23.50 |
| T2 r2 | 131 | atLeast | 8 | 2 | 10.5 | 120 auto b=0; 240 auto b=11 | 470 | 23.50 |
| T2 r3 | 131 | atLeast | 8 | 2 | 10.5 | 177 auto b=0; 240 auto b=11 | 470 | 23.50 |
| **total** | 1305 (65.25 pt) | | 92 | **17 charged lines** | | | **3760** | **188.0** |

Rows whose tallest cell is empty carry no `w:sz` → `cellSz = 0f`, and `googleLineExcessTw(0) = 79`
(the `max(4f, …)` floor). Those cells never set a row maximum here, so the floor is inert.

## 3. The formula, with line numbers

    googleLineExcessTw(size) = round((max(4, size*GOOGLE_LINE_EM) - hairlinePt(size)) * TWIPS_PER_PT)
        :5769-5772   GOOGLE_LINE_EM = 1.18f (:192),  TWIPS_PER_PT = 20.0 (:52)
    hairlinePt(size) = min(HAIRLINE_EM * max(1, size), 0.6485f)        :5774-5786, HAIRLINE_EM = 0.069f (:226)

Single-paragraph cell (`cellLines` = `w:br`-split line count of the welded string):

    cellLines    = Math.max(1, cell.split("\n", -1).length);           :9514
    cellExcessTw = cellLines * googleLineExcessTw(cellSz);             :9515
    rowGrowTw        = Math.max(rowGrowTw, cellExcessTw);              :9516   (max across the row)
    rowPinnedExcessTw = Math.max(rowPinnedExcessTw, cellExcessTw);     :9518
    ctx.cellGrowTw       += rowGrowTw;                                 :9528
    ctx.cellGrowPinnedTw += max(0, max(rowHeightTw, rowContentTw+rowPinnedExcessTw)
                                   - max(rowHeightTw, rowContentTw));   :9532-9534

Multi-paragraph cell — the branch this document uses, one `w:p` per page line:

    cellGrowTw += googleLineExcessTw(cp.size > 0f ? cp.size : cellSz); :9404
    rowGrowTw   = Math.max(rowGrowTw, cellGrowTw);                     :9406

`cellSz = t.sizes.get(r).get(c)`, else `0f` (`:9147-9148`). Both branches agree here (2 paragraphs at
10.5 pt = 2 × 235 = 470 = 2 lines × 235). Worked: `googleLineExcessTw(10.5) = round((10.5*1.18 −
0.6485)*20) = 235`; 10 pt → 223; 7.5 pt → 167; 0 → 79.

Where the charge is read: `cellPinnedTw = ctx.cellGrowPinnedTw` `:2166`,
`cellUnpaidTw = max(0, cellPinnedTw - cellPaidTw)` `:2213`, rewrite gate
`writtenTw + googleExtraTwSeen + cellUnpaidTw > pageBudgetTw` `:2218`. `GOOGLE_UNDERCOUNT_TW = 1531`
(`:1319`) is used only by the body-gap arm, `judgedSlackTw = pageBudgetTw - (writtenTw +
googleExtraTwSeen)`, `wantTw = 1531 - judgedSlackTw` (`:2441-2443`) — it never sees cell growth.

## 4. Google's per-row height is NOT in the repo

`refusal-map.py` writes nothing and reports **page-level** ink only: `Gtot 1035.8 / LOtot 496.6 /
ratio 2.09 / surplus 193.8` pt (`REFUSALS-SEPARATE-INTO-TWO-MECHANISMS-…-13DEC-relay.md:42`).
`1035.8 = 841.9 (paper, filled to the edge) + 193.8 (ink on sheet 2)`: a lowest-ink extent across two
sheets, not a sum of row heights, and not decomposable per row. The Google export is not committed
(`export: null`); the only PDF in the clone is the **source**, `benchmarks/corpus-extra/eq-matrix-05.pdf`
(1 page, content ends at y≈486 pt, its matrix rows drawn at a **13.55 pt pitch** — y=316.60/330.15/
343.70 — i.e. r = 13.55/10.5 = **1.29 em**).

The arithmetic that would produce it: upload the committed .docx with `gpage.py` (unique suffix),
download the export, then take (a) deltas between consecutive distinct text-bottom values inside the
table's x-range, or (b) `page.get_drawings()` and the y of each horizontal rule, ×20 for twips.
Prediction from the 12 Dec probe law (Google ignores `w:line` in a cell; row pitch = its own box,
12.50 pt at 10 pt = 1.25 em): 1-line row ≈ **262 tw**, 2-line ≈ **524 tw**, 11 rows ≈ **4454 tw (223 pt)**.

## 5. Where the charge is short, and by how many twips per row

At 10.5 pt the charge is a **constant 235 tw = 11.75 pt per line**, while the declared row is 131 tw =
6.55 pt (`w:line=131 w:lineRule="auto"` = a 0.546 multiple). Google ignores that multiple (12 Dec
probe: `w:line` 0→300 tw moved the row by 0 pt) and lays its own box at ratio r:

    charge equals Google's line only at r = 11.75 / 10.5 = 1.119 em;  short/line = (10.5r − 11.75)*20 tw

| r (em) | where r is measured | Google line | short per line | × 17 charged lines |
|--:|:--|--:|--:|--:|
| 1.25 | 12 Dec probe, 10 pt | 13.13 pt | 27 tw | 468 tw (23.4 pt) |
| 1.29 | this document's own source pitch | 13.55 pt | 36 tw | 612 tw (30.6 pt) |
| 1.55 | 14 Dec, Indic face | 16.28 pt | 91 tw | 1539 tw (77.0 pt) |

But the declared row height is **also** in `written`, so the model pays 131 + 235 = **366 tw
(18.3 pt)** for a 1-line row against a Google row of 262-271 tw (13.1-13.6 pt): per *row* the model
**over**-charges by ~95-104 tw. Short per line, long per row — because the charge is a flat per-line
number that knows nothing about the `w:line` already paid.

## 6. The total, reconciled against 620 pt / 12392 tw

- Model: `written 8447 tw (422.4 pt)`, `extra 4560 tw (228.0 pt)`, budget `16836 tw (841.8 pt)`
  (`FLOW-PARAGRAPH-…-12DEC-fixer.md:70`, `-Dp2w.debugBudget=1`); post-rewrite the 14 Dec relay reads 416.2 pt.
- Sum of charged row growth: **3760 tw (188.0 pt)** from the committed bytes. Recorded for the same
  document: `CELLGAP grow=3904 paid=3904` (`11DEC-THE-REWRITTEN-PAGE-…-relay.md:91`; the 14 Dec relay
  quotes 3904 as the charge) — 3.8 % above the reconstruction, consistent. The same file also prints
  "paid 3904 of **8425**" (`:89`); **8425 is not reproducible** from the emitted XML under §3 (it
  needs ~36 charged lines, not 17). Read 3904 as the growth the page test sees, 8425 as unresolved.
- Measured shortfall **619.6 pt = 12392 tw** (14 Dec relay), consistent with `1035.8 − 416.2 = 619.6`.
  Reconciled, not assumed: `1035.8` is paper+overflow ink (§4), legitimately compared to a model height.
- **Can the rows carry it?** The tables are only **1305 tw (65.25 pt) of the 8447-tw page model**
  (15 %). The 11 rows explain 12392 tw only if Google lays them at ≥ 1305 + 12392 = **13697 tw =
  685 pt = 62 pt per row** (~6 lines of 10.5 pt in every row). The 12 Dec law predicts 4454 tw
  (223 pt, 20 pt/row), so the model's row total (1305 + 3760 = 5065 tw, 253 pt) already **exceeds**
  the predicted Google table by ~611 tw. On this arithmetic the rows explain **none** of the 620 pt;
  ~13000 tw (650 pt) has to be in the 25 prose/equation paragraphs, whose declared boxes are 5655 tw
  (282.75 pt) — Google must lay those at ~3.4× the declared box. This **contradicts** the 14 Dec
  relay's lead ("`cellGrowTw` charges 3904 twips of growth where Google lays ~12 400"): 3904 tw is the
  row charge, 12392 tw is the whole page's shortfall — not two measurements of one quantity.

**Model change that would close it (one sentence):** charge each table row the height Google actually
lays it at — `max(cells' lines) × the face's measured Google line ratio r`, instead of
`cellLines × (1.18 em − hairline)` — and write that same number as `w:trHeight w:hRule="exact"` on the
row, so the declared height and the charge are one number (the 12 Dec probe shows Google honours exact
`trHeight` and ignores `w:line` in a cell).

**What would falsify that:** a build whose rows carry `trHeight hRule="exact"` at the measured r still
spilling `eq-matrix-05`'s second sheet — which §6 predicts, since the 620 pt sits in the 25 prose
paragraphs, not the 11 rows; conversely a Google render returning ≥62 pt per row puts the shortfall
back in the rows and refutes §6.

## Open questions

- Google's per-row pitch for this document: not in the repo (§4); needs one `gpage.py` render.
- `8425` vs `3904` for `cellGrowTw` here (`11DEC-…-relay.md:89` vs `:91`): one file disagrees with
  itself; the emitted bytes support 3760.
- Whether the committed .docx is byte-identical to the docx Google rendered: no export, no docx hash
  in the store, and `gv-auto/` is on record as holding a third artefact for another document.
