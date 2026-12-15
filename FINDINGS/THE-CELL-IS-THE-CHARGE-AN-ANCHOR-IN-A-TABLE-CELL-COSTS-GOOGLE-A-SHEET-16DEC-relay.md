# The cell is the charge: an anchored drawing inside a table cell costs Google a whole sheet

**16 Dec 2026 · fixer slot (relay) · Stage A · engine `1f222952ba07cfbe` · Google refused 15 → 14**

Live numbers at the start, read from the tools, not from memory:

```
gverify.py --report   244 verified | 13 pass every check | 216 fail at least one | 15 refused
                      on the engine in the tree (d7195d02345f1a1a): google 244 of 244, libreoffice 244 of 244
                      refused (page count), both gates: google 15 of 244, libreoffice 6 of 244
gverify.py --matrix   LibreOffice 68 of 229 pass every check | Google Docs 13 of 229
pending.py            PENDING (232), 10 blocked on a Google measurement
classpick.py          PENDING FIRST - 53 items closeable, nothing new starts
```

---

## 1. What was measured, and in what order

The 15 refusals have 52 arms recorded against them and a hard tail. This run did not start from
another arm on that list. It started from a **construct** question that no arm in the list had
asked: *what does Google do with a page-relative anchored drawing that sits inside a table cell?*

`401_trifold_brochure` is the cheapest document to ask it on. Source 1 page; Google 2; LibreOffice 1;
26 anchored drawings; its body is one table plus one shape-carrier paragraph. Every probe below was
built from the **HEAD .docx itself** (release `p2w-head-full-14dec-relay`, engine
`ee5a5b45773ee07f`, proven byte-identical to the tree by `grestamp.py`), published to release
`p2w-401-ablate-1797292875`, and rendered by `gpage.py` under a unique name — **one Drive round trip
per variant, eleven in total**.

| # | variant | Google pages |
|--:|:--|--:|
| v0 | HEAD bytes (control) | **2** |
| v1 | all 26 anchored drawings stripped, containers kept | **1** |
| v2 | the 21-anchor carrier paragraph removed entirely | 2 |
| v3 | only the carrier paragraph's 21 stripped (table's 5 kept) | 2 |
| v4 | the table's 5 anchors → `relativeFrom="paragraph"` | 2 |
| v5 | the table's 5 anchors → `wp:inline` | **1** |
| v6 | the table's 5 anchors → `relativeFrom="column"` | 2 |
| v7 | the table's 5 anchors → `layoutInCell="0"` | 2 |
| v8 | only ONE of the table's 5 anchors kept, other 4 removed | 2 |
| v9 | the table's 5 anchors → `behindDoc="0"` | 2 |
| v10 | the table's 5 **runs** moved to the body-level carrier paragraph, page offsets untouched | **1** |

Read the table as an elimination, not a list:

* **It is not the shape count.** v1 (0 anchors) is 1 page and v8 (1 anchor) is 2. One anchor in a
  cell costs the whole sheet.
* **It is not the anchor paragraph's line box.** v2 removes the carrier paragraph and the document
  is still 2 pages; the carrier paragraph is not the charge.
* **It is not the position base.** `paragraph` and `column` are both 2 — a page offset large enough
  to leave the row is what the row then has to contain.
* **It is not `layoutInCell` or `behindDoc`.** Both single-attribute fixes are 2.
* **It is the cell.** v10 changes no coordinate at all — the same five runs, the same
  `wp:positionH/V relativeFrom="page"` offsets — and only moves them out of the cell. 1 page.

The mechanism this measures: Google honours `wp:positionH/V relativeFrom="page"` with `wp:wrapNone`
as an absolute position **when the anchor is body-level**, and charges it no flow. Inside a table
cell it bills the row for the box's whole page offset instead, so the row grows to the page and the
document gains a sheet. v5 (`wp:inline`) also reads 1, but inlining puts the box into the flow and
changes the layout — v10 is the one that keeps every coordinate.

## 2. The engine change

`DocxWriter.anchorShape` wrote every text box as its own `<w:p>` into whatever builder it was
handed, and inside a column-page cell that builder is the cell. The file already knows better for
every *other* shape — `shape()`/`shapeRun()` route into `Ctx.shapeCarrier` with the javadoc *"the
paragraph a shape is written in buys nothing"* — so this is the one path that had not been given the
same rule.

The change, in one sentence: **while `ctx.inColumn` is true (a column-page cell is being written),
the box's run goes to `ctx.shapeCarrier` instead of into the cell, and the cell keeps the empty
one-twip paragraph it always had.**

Two details that are not optional, both measured:

1. **The cell keeps its paragraph.** Dropping it shrinks the row, because the row's height is
   measured from what the cell writes (`cellTw` in `columnPage`). Measured: without it this
   document's LibreOffice `share@5` went **0.03 → 0.12**.
2. **The box carries the cell's left edge into its offset.** The cell writes its paragraphs with
   `w:ind left = cellLeftPt`, and LibreOffice places a page-anchored box from the paragraph's TEXT
   area, so inside a cell it landed at `posOffset + cellLeftPt`. At body level that indent is zero
   and the box falls left by the cell's edge. Measured on the first version of this patch: **17
   words of the contact block moved exactly 20.0 pt left**, read out of the two LibreOffice PDFs with
   `page.get_text('words')`; `share@5` 0.03 → 0.12. With `offXpt += ctx.cellLeftPt` it is 0.03
   again — the same number HEAD has.

## 3. The measurement of the landed change, both legs

```
docx bytes       1 of 244 changed: 401_trifold_brochure
                 243 of 244 proven byte-identical to HEAD's, every zip entry
                 (grestamp.py --prove out_head out_arm; tools/p2w-bench/RESTAMP-PROOF.json)
Google           401_trifold_brochure  2 -> 1 page (source 1)      CLEARED
                 Google refused 15 -> 14 of 244
                 42 checks 32/42 -> 35/42 on this document
LibreOffice      401_trifold_brochure  1 -> 1 page (source 1)      unchanged
                 share@5 0.06 -> 0.03                              better
                 LO refused 6 of 244                                unchanged
full corpus      score-slice.py 243/243 scored on the arm engine, rank.py published
                 regress.py --check  PASS - nothing got worse in the .docx only
gverify.py --report  244 verified | 13 pass every check | 217 fail at least one | 14 refused
                     on the engine in the tree (1f222952ba07cfbe): google 244 of 244, libreoffice 244 of 244
                     refused (page count), both gates: google 14 of 244, libreoffice 6 of 244
```

`gmeasure.py --analyze` on the arm's Google export: page count matches, and **no line table is
printed** — on the HEAD export the same tool prints `18 source lines, 14 Google lines on page 1 — -4
more lines is content moved off this page`. Nothing moved off the page any more. The arm's Google
export carries 63 words against the source's 79 and so does HEAD's — the contact block is absent from
Google's import in both, which is a pre-existing defect on this document and not something this
change caused.

## 4. What this changes for the rest of the class

The construct is general, and it is a **population**, not one document: 6,238 of the corpus's
drawings are `wp:anchor` with `relativeFrom="page"` and none is inline (sub-agent census of the 15
refusals, `refused15-body-census.csv`). Only the ones that sit inside a cell can be reached by this
rule, and on the 15 that is `401_trifold_brochure` and the five text boxes of
`041122-Account_Opening_Form` / `Account_Opening_Form_Fillable_filled` — those two carry 2,653 and
2,656 anchors, almost all of them in the body carrier already, so this rule moves nothing on them.
The arm proves the rule on the one document where the cell is the whole defect.

Two things this run refuted on the way, both recorded as attempts:

* **U8, `BREAK_WHEN_UNFITTABLE`** (from the 16 Dec arms triage). Flipped true, engine rebuilt, all
  244 converted: **0 of 244 `document.xml` changed**, and a probe inside the branch printed
  `UNFIT-HIT` zero times on 244 documents with `broke=0` on all of them. The repair is unreachable
  in fact, not only behind the flag. Dead on the byte diff; no render spent. The constant's javadoc
  ("pages over the paper go from 4 to 3") is not reproducible at HEAD.
* **The anchor-as-inline arithmetic.** The census showed the anchors cannot pay any of the 15
  surplus sheets even at one line each — the best case, `price-list-right-aligned-amounts`, reaches
  41 % of one sheet, the rest 0.1–10 %. So no arm of the "anchors cost flow" family can be the
  answer for those documents, whatever their cell membership.

## 5. What the next run should do

1. **Do not re-derive the cell charge.** Eleven Drive renders in §1 are the proof.
2. **The remaining 14 refusals are not this construct.** Six of them declare more than one page in
   their own emitted bytes (the height class); the other nine fit and spill for a reason the anchor
   arithmetic cannot reach.
3. **`59_landscape_mixed_portrait` writes 16,313 twips onto an 11,904-twip sheet** — its HEAD bytes
   are over their own paper. That is a modelling error independent of every arm tried on it, and the
   16 Dec engine commit (`ef2f080fe`) that made the AUTOPAGE line print the post-fold height is the
   instrument that would show it.
