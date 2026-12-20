# 362_price_list_dense — the residual +7.67 pt: ranked mechanisms, predicted sizes, cheap tests

Analysis only, from files. Repo cloned to /scratch/work/CS2 (`--depth 1`, read-only, nothing written back).
`tools/p2w-bench/OWNERSHIP.md` read first. **The `.docx` at `/scratch/work/p2w/out/362_price_list_dense.docx`
is not in this sandbox and no render was made**, so every construct *value* below that would have to be read
off that file (title/subtitle sizes, the 29 `w:trHeight` values, `w:tblInd`, per-cell slack) is marked
**not stated**. The *constructs* and their laws are quoted from the tree and from the measured record.

## 1. What the two existing arms already pin (this is new, and it constrains everything else)

Spacer as emitted for this document (`DocxWriter.java:9163-9169`, `spendTw` from `SPACER_SPEND_FRAC` at `:160`):

```xml
<w:p><w:pPr><w:snapToGrid w:val="0"/><w:spacing w:before="212" w:after="0" w:line="92"
     w:lineRule="exact"/><w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>
```

Measured: zeroing it moves the table up **18.38**, all-in-`w:before` moves it up **3.18**. Solve both for a
linear model `charge = α·before + β·line`:

* zero arm: `18.38 = 10.6α + 4.6β` ; all-before arm: `3.18 = −4.6α + 4.55β`
* **unique fit: α = 1.00 (before 1:1), β = 1.70** (1.691 from one arm, 1.710 from the other).
* The competing model "before 1.32x, line 0.977x" (the 07DEC law) satisfies arm 1 with α=1.32 and arm 2 with
  α=0.27 — **inconsistent**, so it is excluded *on this construct* by these two arms alone.

So **3.18 pt of the 7.67 is measured and belongs to the spacer's line term**, and **4.49 pt is unaccounted**.

Two numerical coincidences worth naming before ranking anything:
* `7.78` (the line term's charge) vs `7.67` (the residual) — **0.11 pt apart**;
* `7.78 = r · 6.48` at r = 1.20, and `7.78 = 1.215 · 6.40` — i.e. exactly one natural line of a **6.4–6.5 pt**
  run at the r the 13DEC law measured (Latin 1.20, DejaVuSans→Verdana 1.215). The body cells of this
  document are 5.8 pt and the header 7.0 pt (stored `benchmarks/gverify/362_price_list_dense.json`,
  `out_runs`); a 6.5 pt line is the document's own scale. The same law on `59_landscape_mixed_portrait`
  page 2 gives 10.76 = 1.215 · 8.86 — an 8.9 pt line, also the document's own scale.

## 2. Ranked candidates

| # | mechanism | exact OOXML construct, and where the engine emits it | predicted size (pt) | cheap single-render test |
|---|---|---|---|---|
| **R1** | **The spacer's `w:line` is not honoured: Google lays `before + r·size`** (13DEC: 0 of 308 `lineRule="exact"` paragraphs survive import as `exact`). Either read as "1.70x the declared box" or as "the declaration is discarded and one natural line of the resolved size is charged instead". | `w:spacing w:before="212" w:line="92" w:lineRule="exact"` + mark `<w:rPr><w:sz w:val="2"/></w:rPr>` — `DocxWriter.java:9163-9169` | **3.18** (charge − declaration, measured) or **7.78** (the whole line term, if the model's own `line` credit is spurious — this is the reading that lands on 7.67) | Set the spacer to `w:before="0" w:line="92"` (one attribute, hand-edited bytes). 1.70x model predicts the table at **+5.6** rel. the zero arm; discard model predicts **−2.2** (no change from the zero arm). 7.8 pt of separation, one render. |
| **R2** | **Per-line `r·size` baseline term on the flow lines above the table** (title, subtitle). Each such line's box is the hairline in the declaration and one natural line in Google, so its baseline sits `LINE_BASE·(r·size − hairline)` low — and the table inherits the sum. | flow line: `w:line` = hairline `hairlinePt(size)` (`:6124`, `:6650`), pitch in `w:before`; `spacing()` exact branch `:367-370`; the engine already *books* this excess (`googleLineExcessTw`, `:6645-6648`, `GOOGLE_LINE_EM 1.18` `:254`, `HAIRLINE_EM 0.069` `:288`) but only against the page budget, never against the baseline | **0.8·(r·size − 0.069·size) per line above the table** = **5.25** at 5.8 pt, **6.33** at 7.0, **12.6** at 14. Title+subtitle ⇒ **4.5–13** depending on their sizes (**sizes not stated**) | Read the two paragraphs' `w:sz` and `w:before` from the `.docx` (free), compute Σ, then one render with the title+subtitle `w:before` each reduced by that amount: the table must rise by exactly the prediction. |
| **R3** | **The header row's own +3.45** (11.12 − 7.67). Candidate constructs, in order: (a) the cell's `w:before` charged 1:1 while Google lays the cell box at `r·size` and the `googleBoxTw` re-balance does **not** fire (its gate needs `before + googleBox > rowHeight`); (b) `w:trHeight atLeast` laid one 15-twip bucket over, text centred; (c) Google's cell padding shortfall (measured 1.0–1.5 pt horizontally, `:176-201`). | cell: `<w:pStyle w:val="TableText"/><w:snapToGrid w:val="0"/>` + `spacing(cellBeforeTw, cellBoxTw, …)` — `:10507-10510`; fallback `cellBeforeTw = LINE_BASE·(rowLineTw − cellBoxTw)` `:10225-10226`; Google re-balance `:10393-10403`; row `w:trHeight … w:hRule="atLeast"` + `<w:cantSplit/>` `:9936-9939` | (a) **6.33** at 7.0 pt bold, **5.25** at 5.8 → a header-vs-body *difference* of only **1.1**; (b) **0.375** (centre) or **0** (`w:vAlign top`, `:10437`); (c) **1.0–1.5**. Only (a) can reach 3.45, and only if the arm's gate misses row 0 | Zero the header row's cell `w:before` **and** lower row 0's `w:trHeight` by 15 tw in one hand-edit: predict the header run at 7.67 ± 0.4 and rows 1–28 unmoved. One render. |
| **R4** | **`w:trHeight atLeast` quantisation**: Google lays a declared height at `laidTw(d) = (round(d/15)+1)·15` — a staircase one 15-twip step above the declaration. | `<w:trHeight w:val="rowHeightTw" w:hRule="atLeast"/>` `:9936-9939`; law `laidTw` `:109-111`; rung `ROW_RUNG_UNDER_TW = 10` `:71`, `rungRepairs` `:132-136` | **+0.75 per row** on every row's top ⇒ a **gradient 0.75·r** (worst at the foot, 21.0 by row 28), **not** a uniform 7.67; on row 0 alone **0–0.75** | Free first: list the 29 `w:trHeight` values from the `.docx` and check each against the 15-twip ladder. Then one render with every `w:trHeight` −1 tw: predict −0.75 per row, i.e. −0.75 at the header and −21 at the last row. |
| **R5** | **Google's minimum line height / mark-size floor on the `sz=2` spacer** — the brief's main suspect. | same spacer, mark `<w:sz w:val="2"/>` (1 pt); floors available in the record: mark's own natural line **1.18** pt; `docDefaults` 11 pt at r=1.20 ⇒ **13.2**; resolved 6.5 pt ⇒ **7.8** | **REFUTED by the existing zero arm.** A floor `F` on the line term is not proportional to the declaration, so zeroing (`line=1`) would still pay `F` and the zeroing delta would be 10.6, not 18.38. For the same reason the 11 pt docDefaults reading (13.2) and the 0.069 em floor (0.48) are both out | Same arm as R1 (`before=0 w:line=92`); plus one render with the spacer mark raised to `sz=14` (7 pt): a *mark-size* floor moves, a *resolved-size* term does not. |
| **R6** | **`w:tblInd`**: Google treats it as a horizontal indent only. Cannot add Y directly — but if `tblInd + Σw:gridCol` exceeds the page width, Google compresses columns under `w:tblLayout fixed`, a cell re-wraps, a `cantSplit` row grows, and every row below moves. | `<w:tblInd w:w="…" w:type="dxa"/>` written as the page's own x at body level (`:9275-9277`; `pgMar` is all-zero `:4939-4945`, so no double-count of a margin); `<w:tblLayout w:type="fixed"/>` `:9288`; `<w:tblCellMar>` all-zero `:9292-9295` | **0** vertically if the table fits; **≥ one line (≈6.0–8.4)** and a *gradient from the wrapping row down* if it does not — never a uniform 7.67 | Free: compute `tblInd + ΣgridCol` vs `pgSz − 2·pgMar` from the `.docx`. Only if it overflows: one render with `tblInd="0"`. |
| **R7** | **`docDefaults` `w:after="120"`** reaching any paragraph that does not override it (every cell and flow paragraph writes `w:after="0"`, so this is only the table's own tail paragraph and any paragraph the writer did not touch). | `<w:pPrDefault><w:pPr><w:spacing w:after="120"/></w:pPr></w:pPrDefault>` `:11329-11331` | **6.00 per paragraph that takes it** (6, 12, 18 …) — close enough to 7.67 to be worth one arm | One render with `after="0"`: predict the whole page up 6.0·k for integer k. |
| **R8** | **`w:docGrid`**: `linePitch="360"` (18 pt) with no `w:type`, i.e. a grid of type `default` (inert) — but if Google reads it as a lines-grid it snaps every line box. | `<w:docGrid w:linePitch="360"/>` `:4946` | **0** (type defaults to `default`) or a **quantised multiple of 18.0** | One render with `w:linePitch="1"`: 0 or −18·k. |
| **R9** | **The page-top `w:before` asymmetry** (measured 20DEC §5: Word/LO suppress `w:before` at a page top, Google honours it) — the title is the page's first paragraph. | first flow paragraph's `w:before` `:6344`/`:7303` | **= the title's `w:before`** (**not stated**) | Free: read the title's `w:before`. If it is 0 this is dead. Note the asymmetry alone cannot be the cause: if LO suppressed a non-zero before, LO would be the displaced renderer and it is clean (`share5` 0.07). |

## 3. Tests in cost order

**Cost 0 — no render (do these first; they decide which arms are even worth uploading).**
1. Dump `word/document.xml` of the `.docx` and read off: the spacer's `before`/`line`; the title and subtitle
   `w:sz` and `w:before`; the 29 `w:trHeight` values against the 15-twip ladder; `tblInd + ΣgridCol` vs page
   width; `docGrid`; the header row's cell `w:before` and its cells' slack against `GOOGLE_CELL_SLACK_TW = 40`
   (`:202`, `:10522-10523`); whether any run in the header is still within 40 tw of its cell.
2. Compute R2's prediction per paragraph (`0.8·(1.2·size − 0.069·size)`) and R4's gradient. If the sum of the
   two flow lines is ≈4.49, R2 is the residual and nothing else needs uploading.

**Cost 1 — one Drive render each, cheapest information first.**
3. **`before=0 w:line=92`** — separates R1's two readings (3.18 vs 7.78) and refutes/confirms R5. 7.8 pt apart.
4. **`before=304 w:line=1`** re-run *post-cure* — confirms the 3.18 is still 3.18 with the wrap gone, which is
   what makes "residual 4.49" a statement rather than an inference.
5. **spacer mark `sz=2 → sz=14`** — mark-size floor vs resolved-size term.
6. **flow `w:before` reduced by R2's prediction** — if the table rises by it, R2 is the residual.
7. **header row only: cell `w:before=0`, `w:trHeight −15`** — R3(a)+(b) in one arm.
8. **every `w:trHeight` −1 tw** — R4's gradient (also a control on whether the rung is active on this table).
9. **`docDefaults after 120→0`** and **`linePitch 360→1`** — R7 and R8; predictions differ in sign and size
   (−6·k vs 0/−18·k), so they can share one render if the instrument reports the per-run dy list.
10. **A synthetic 3-row probe** (one spacer + one table, hand-written `w:spacing`) — measures R1, R3 and R4
    simultaneously with none of 362's noise. Highest information per render, but needs a builder, hence last.

## 4. What is excluded, and on what

* **A uniform 7.67 cannot be `w:trHeight` quantisation** (R4): the stored verdict has all body rows at exactly
  **16.18** (uniform to 0.01 across the whole table, `out_runs`), so no per-row term is accumulating at HEAD;
  a bucket term would give a gradient worst at the foot, and the worst run is the *header*.
* **A floor / minimum line height on the `sz=2` spacer** (R5) is excluded algebraically by the zero arm.
* **`w:tblInd`** (R6) cannot move Y on this document: `pgMar` is zero on all four sides, so `tblInd` is the
  page's own x and there is no margin to double-count; the only Y path is column compression, which produces a
  gradient.
* **The header wrap is not the residual**: it was 8.51 pt of the 16.18 and it is cured. 16.18 − 8.51 = 7.67.
* **`w:noWrap`** is not a lever here (measured: 260 cells carry it and still wrap, 20DEC §3), and
  **`w:tblCellMar` = 0** is not read as zero by Google (1.0–1.5 pt shortfall), which is why R3(c) is listed at
  1.0–1.5 rather than 0.

## 5. The one-line answer

Of the 7.67, **3.18 pt is measured and is the spacer's `w:line` being charged 1.70x (or discarded for one
natural line of the resolved size) instead of its 4.6 pt declaration**; the remaining **4.49 pt** is best
explained by **R2, the same `r·size` baseline term on the two flow lines above the table**, with **R3** owning
the header row's extra **3.45**. R5 — the minimum-line-height reading of the `sz=2` spacer — is refuted by data
already in hand, and the one arm that separates the surviving readings is `w:before="0" w:line="92"`.

## Open questions:

* **The `.docx` is not in this sandbox** (`/scratch/work/p2w/out/362_price_list_dense.docx` absent, as warned),
  so these values are **not stated** and each carries its own prediction: title/subtitle `w:sz` and `w:before`;
  the 29 `w:trHeight` values; `w:tblInd` and `ΣgridCol` vs page width; the header row's cell `w:before` and
  per-cell slack; whether `w:trHeight` for row 0 is 240 tw as the 20DEC write-up assumes.
* **The per-run `dy` list from the post-cure probe** (title vs table runs) would settle R1-vs-R2 with no render
  at all. Only `out_runs` (40 of 254) survives in the store, and those are all body cells.
* **Whether the 13DEC "Google discards `w:line` on `exact`" law and the 07DEC "0.977x the ask" law are the same
  regime.** They cannot both hold for a 6.5 pt hairline paragraph, and the engine's own model
  (`max((w:line/240)·r·size, 0.069·size)`, `:10072-10077`) is a third. This is the largest unresolved item in
  the record and it decides what a fix looks like (the reverted `SPACER_SPEND_FRAC = 1.00` is the
  discard-law fix; a 1.70x correction is the other).
