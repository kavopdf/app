# 21DEC — THE `07_stamp_over_table` REGRESSION IS TWO COMMITS, AND NEITHER IS THE ONE THE ROW NAMES

**Row:** `regression:07_stamp_over_table` (pending row 1). **Attempt 3.** Engine in tree
`52aee07e3fb0f26f`. Nothing in the engine was changed by this run.

## The number the row quotes, re-taken on this pod

```
python3 tools/p2w-bench/measure1.py 07_stamp_over_table
07_stamp_over_table  share5 4.05  share10 2.33  median 1.92  max 66.24
                     displacement/content-missing-partly-replaced  recall 97.08
```

Three consecutive runs printed the identical line, so the scorer is deterministic on this
document and the regression is real, not noise. The row's "1.82 -> 4.05" is confirmed:
the 15 Nov engine `ead0d0ef4` measures **1.82 / recall 100.00**, HEAD measures **4.05 /
recall 97.08**. The character loss is the new part — 100.00 -> 97.08 — and it is not in the
`.txt` (identical between the two builds) but in the render.

## Bisected: two commits, fourteen builds

Each step is `git checkout <sha> -- app/src/main/java/com/kavopdf/app/engine/`,
`build-engine.sh` (8 s), `measure1.py`, then the tree restored to HEAD.

| engine commit | date | share5 | recall |
|---|---|---|---|
| `ead0d0ef4` | 15 Nov | 1.82 | 100.00 |
| `11e0e4fcc` (index 50) | | 1.82 | 100.00 |
| `8fb4f5035` (index 54) | | 1.82 | 100.00 |
| **`338630864`** (index 56) | **27 Nov** | **2.75** | 100.00 |
| `f493cc9dd` (index 100) | | 2.70 | 100.00 |
| `fe6d8f0bc` (index 111) | | 2.70 | 100.00 |
| **`e3d0ac784`** (index 112) | **09 Dec** | **4.05** | **97.08** |
| HEAD | 21 Dec | 4.05 | 97.08 |

* **`338630864` — "a single-line cell is written at its row's height, because Google lays the
  cell".** It fixed `362_price_list_dense` and `16_right_aligned_amounts_txtpos` (41/42 ->
  42/42) and it cost this document 1.82 -> 2.75. Not a clean revert: those two documents are
  the reason the rule exists.
* **`e3d0ac784` — "re-land the auto line box, scoped to the page".** 2.70 -> 4.05 **and it is
  the one that loses characters**, recall 100.00 -> 97.08. It is also the commit that cleared
  31 refused documents and 5 of them clean, so it cannot be reverted either.

The bisect is not monotonic above index 112 (`f9e85d153` reads 3.52, HEAD reads 4.05), so the
two commits interact and a third, smaller term moves this document afterwards.

## What the construct actually did to the page

Both builds rendered, `word/document.xml` diffed paragraph by paragraph. 79 paragraphs, 30
rewritten, all by the auto construct: `w:line="240" w:lineRule="auto"` becomes
`w:line="11..13" w:lineRule="exact"` and `w:before` grows — the header block, the 12
single-line table cells (`Sl`, `Lot No.`, `Qty (m)`, …) and the footer band. The table cells
went from `before=127 w:line=201` to `before=278 w:line=12`: the row's declared pitch is
**328 tw -> 290 tw, a 38 tw (1.9 pt) shrink**, while `w:trHeight` stays at 328. The cell's
text therefore sits 7.55 pt lower inside a row that did not get shorter.

Rendered in LibreOffice, the characters lost are exactly:

```
BEFORE missing words: []
AFTER  missing words: ['Grand', '3,14,854.40']
```

`Grand Total` and its amount — the last row of the invoice table.

## The negative result, so nobody re-runs it

The 15 Dec cell arm (`DocxWriter.java:10417`, the four-bound `ctx.autoPage && rowParts <= 1`
block) looked like the cause. It is not. A `p2w.cellauto=0` guard was added, the engine
rebuilt, and the document measured with the arm **on** and **off**:

```
cellauto=0        share5 4.05  recall 97.08
cellauto default  share5 4.05  recall 97.08
```

Identical. The arm does not fire on this document; the rewrite comes through the flow
paragraph path (`spacing()`, the `autoFlowLines() || ctx.autoPage` sites at `:6337` and
`:7301`). The guard was reverted — an engine change that measures as a no-op is not a change.

## Where the next attempt should go — Google's own record says it

`benchmarks/gverify/07_stamp_over_table.json` (measured 20 Dec, Google, 35/42) carries the
out-runs, and they are a straight line:

```
+12.19  +11.44  +10.69  +9.94   <- one table row apart, exactly 0.75 pt per row
+78.45  'Grand Total'
+90.11  '3,14,854.40'
-240.31 'Page 1'                <- the folio, moved UP 240 pt
```

**0.75 pt is Google's row-height bucket** — the same quantity `FINDINGS/ROW-HEIGHT-EXACT-16DEC`
measured from the other side ("Google lays a declared `w:trHeight` at
`(round(pt/0.75)+1)*0.75`, always the bucket above the declaration"). Every row of this table
is declared off the grid, Google lays each one 0.75 pt taller than declared, the ramp
accumulates down the table and the grand-total row leaves the page.

So the next arm on this row is **not** the auto construct and **not** the cell arm: it is to
declare the row height on the 0.75 pt grid, so the bucket Google rounds up to is the
declaration itself. That is one construct, it is measurable on this document in one
`measure1.py` and on the corpus in one `regress.py --check`, and the 16 Dec finding's
"`exact` clips" result does not apply to it — this changes the declared height, not the
`hRule`.

## What this run did to the instrument

The pod was cold: no JDK, no corpus, no `.docx`. `build-engine.sh` fetched a JDK and the
PDFBox libraries, `corpus-fetch.sh` put **244 PDFs, 0 missing**, and
`corpus-convert.py --ensure` built **244 of 244 `.docx` on the tree engine**. Before that,
`gverify.py --report` said `NOT BUILT HERE: 244 of 244` and scored 26 documents; after it,
`--report` answers over **235 verified, 0 refused** and `--matrix` over all 244 pairs, with
218 records re-validated as current by their bytes.

**One thing this run did not fix and the next one must:** the nine records still stale are
`hand-note-*` (4), `scan-*` (4) and `very-long-single-column-table`. The eight image-only
scans all built to the **same** `word/document.xml` (`2578c1fe`) — the OCR sidecar did not run
in this build, so those documents are empty rather than converted. That is a build defect, not
a document defect, and it is why they cannot be scored.

## Two agents answered this row's next step, and both scoped it down

**`FINDINGS/21DEC-THE-075PT-RAMP-IS-9-DOCUMENTS-NOT-THE-CORPUS-21DEC-agentA.md`** — the 0.75 pt
step is real but it is **not corpus-wide**: 9 of 244 documents show it (3.7 %), 31 show some
sub-point row drift (12.7 %), and the rest do not. So the grid-snapped `w:trHeight` arm this
finding recommends can help **at most nine documents**. `07_stamp_over_table` is the only one of
the nine whose page is badly off (median 9.9 pt, worst 240.3 pt); the other eight ramps are
2.25–6.84 pt deep and lose one to three checks each. The agent also warns that `out_runs` is
truncated to the top 40 by `|dy|` in 114 of 244 records, so nine is a lower bound.

**`FINDINGS/21DEC-THE-SCANS-BUILD-EMPTY-BECAUSE-TESSEROCR-IS-NOT-PROVISIONED-21DEC-agentB.md`**
— the nine records with no verdict are a **build** defect with a one-line fix. `ocr-sidecar.py`
IS called on the `--ensure` path (`corpus-convert.py:971`), and it fails because `tesserocr` is
not installed: the import at `ocr-sidecar.py:52` sits outside its own `try`, `ensure_sidecar()`
swallows the `ModuleNotFoundError` at `:409`, and `quiet=True` at `:971` suppresses the message
that would have named the cause. With `tesserocr` + `eng.traineddata` + `TESSDATA_PREFIX`
provisioned, the agent measured all eight scans writing 533/510/437/225/710/471/362/740
characters in 19.9 s. `very-long-single-column-table` is a different cause — a table reflow
move, not a sidecar gap.
