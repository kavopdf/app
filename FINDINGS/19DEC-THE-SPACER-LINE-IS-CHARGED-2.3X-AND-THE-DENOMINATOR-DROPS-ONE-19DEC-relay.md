# 19 DEC (relay) — GOOGLE CHARGES A TABLE SPACER'S `w:line` AT 2.3× THE DECLARATION, NOT AT THE 21.6 % THE WRITER BELIEVES. AND THE GOOGLE DENOMINATOR DROPS ONE ROW ON A CLEAN REBUILD OF THE SAME ENGINE.

Row worked: `pending.py` row 1, `regression:59_landscape_mixed_portrait` (attempt 2 of 5).
Nothing here is an engine change. Every number below came out of a tool, and the tool is named.

---

## 1. The measurement

`DocxWriter.java:9105` moves 70 % of a table spacer's gap into `w:before` (which Google honours
1:1) and leaves the rest in `w:line`, on the documented basis that

> Google lays an exact line box at 2.5873 * max(L/240, 0.06) pt for a declaration of L/20 pt —
> 21.6 % of what is asked

At L=118 that predicts **1.27 pt**. Google charges **10.76 pt**.

Method: hand-edited copies of the built `.docx` (no engine rebuild, no engine change), each one
measured in Google by `bash tools/p2w-bench/probe-docx.sh <name> --docx <variant>` — one Drive
upload, one export, one 42-check score per variant. The document is
`59_landscape_mixed_portrait`; the construct is the spacer paragraph that holds the page-2 table:

    <w:p><w:pPr><w:snapToGrid w:val="0"/><w:spacing ... w:before="272" w:after="0"
      w:line="118" w:lineRule="exact"/><w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>

The witness is the first table cell's baseline on page 2 (source: **90.05 pt**), read out of the
exported PDF with PyMuPDF:

| variant (`w:before`, `w:line`) | first cell baseline | moved vs `line=1` |
|---|---:|---:|
| `272, 118` (HEAD) | **100.39** | 24.36 |
| `0, 118` | 86.79 | 10.76 |
| `0, 1` | 76.03 | 0.00 |
| `0, 200` | 96.17 | 20.14 |
| `0, 400` | 119.06 | 43.03 |

`w:before` is 1:1 to the twip (272 tw = 13.6 pt: 100.39 − 86.79 = 13.60 exactly). `w:line` is not:
over 118/200/400 tw the charge is linear at **0.1148 pt per twip** with intercept **−2.77 pt**, i.e.

    charge_pt  =  2.296 * (L_tw / 20)  -  2.77        (L >= ~25 tw; below that it clamps to 0)

## 2. The control, on a portrait document

`300_prescription_rx` (A4 portrait) carries two spacers, `(219,95)` and `(249,108)`. Set both to
`line=1` with `before` untouched, and its table moves **8.12 pt** (109.80 → 101.68). The same law
predicts 2.296*4.75 − 2.77 = **8.14 pt**.

So the law is not an artefact of the landscape section: portrait and landscape agree to 0.02 pt.

## 3. Why it is not landed this run

* **The spacer is not the whole of the page-2 displacement.** The engine models this spacer's gap
  as 272+118 = 19.5 pt; Google charges 13.6 + 10.76 = 24.36 pt; and the table needs **14.02 pt**
  (76.03 + 14.02 = 90.05). So the spacer's mischarge is 4.86 pt of the 10.34 pt the table sits low;
  the other 5.48 pt is the flow model's own gap for this page (the engine thinks the heading ends
  lower than Google lays it). A spacer-only change moves the table 4.86 pt of the 10.34 and would
  still fail `18_displacement`.
* **67 of the 244 built documents carry this construct** (a paragraph with `w:before>200`,
  `w:line` 60–400, `lineRule=exact`, no text). A change to it is a corpus-wide change and needs the
  full-corpus `regress.py --check`, which needs a full re-measurement — not a one-document probe.
* **The fix has two halves and they must land together**: the charge law above, and the flow model
  that decides the gap. Landing the law alone changes every spacer in the corpus in the direction
  that makes the *model* right and the *page* wrong.

**What would overturn this.** A spacer paragraph that carries a text run at a real size, where
Google may read the run's size instead of the mark's `w:sz`. Every variant above is an empty
paragraph with an `sz=2` mark, which is what the writer emits — but the law is only proven for that
shape.

## 4. The Google denominator is 243, not 244, and the row that left it is not the one re-measured

`gverify.py --report` printed `244 verified` at 16:47 and `243 verified` at 17:45 on the same
engine. The row that left is **`very-long-single-column-table`**:

    store row      engine 76ea28c21e01ef34   docxml 1ac641e811d361b0   measured 2026-12-19T15:57
    today's build  engine 76ea28c21e01ef34   docxml 2dde22b394182597

Two clean builds of the engine in the tree (`ConvertOne`, each into a fresh directory) both give
`2dde22b394182597`, byte-identical `word/document.xml`, 257157 bytes. The store's hash is neither.
So this document's output changed while the engine fingerprint did not, and `_record_current()`
correctly retires its verdict — which silently takes the Google denominator from 244 to 243 and
`pending.py` from 196 to **194**.

**That drop is a denominator effect, not work.** No document became clean this run. This is the
third document known to do this (the brief already names `330` and `itr`), and it means the
engine fingerprint does not cover everything the output depends on.

## 5. A store verdict that a fresh render of identical bytes contradicts

`59_landscape_mixed_portrait`, engine `76ea28c21e01ef34`, `word/document.xml` `65354eb88c16f28b`
in all three of: the store row of 18 Dec, the build on this pod, and the probe upload.

    store (2026-12-18T09:02)   40/42  fail: 18_displacement, 44_header_footer, 59_shape_anchor
    probe render 1             40/42  fail: 18_displacement, 59_shape_anchor
    probe render 2             40/42  fail: 18_displacement, 59_shape_anchor
    probe render 3             40/42  fail: 18_displacement, 59_shape_anchor

Same bytes, same engine, same 42 checks, three renders: `44_header_footer` passes every time and
failed in the store. The render is deterministic (138410 bytes each time, and the two variant runs
that share the base spacer also reproduce). So either the store row was written by a different
render path, or check 44 is not stable across Google exports of the same Doc.

**Consequence for the row**: its failing set is 2 checks, not 3. `59_shape_anchor` is structural
(the source anchors 30 shapes, the render has 0 — the rules are emitted as inline images), so this
row cannot close on a cell-placement change however it is tuned.

The row was re-measured into the store through `gverify.py --collect` on the HEAD build, so the
store now records 40/42 failing `18_displacement, 59_shape_anchor` at 2026-12-19T17:07 — the same
engine, the same bytes, and the honest failing set.

**Defect left open in that write path**: `collect()` writes `checks` as a full dict while the other
243 store rows carry the compact string form (`410325-1797582387`). `--report` reads both, but any
tool that parses the compact form will read this one row as having no checks. That should be
reconciled before a run re-measures a batch.

---

## What a next run should do with this

1. Build the charge law into the spacer emitter **and** correct the flow model's gap for the same
   page, then measure all 244 (this is a corpus-wide construct).
2. Treat `44_header_footer` as unproven until a store row and a fresh render of the same bytes agree
   twice in a row.
3. Make the engine fingerprint cover whatever makes `very-long-single-column-table` (and `330`,
   `itr`) non-reproducible across builds, or the denominator will keep sliding one row at a time.
