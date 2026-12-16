# Page-count constructs that could clear a Google refusal without raising share@5px

Read-only analysis of `kavopdf/app` at HEAD (`ab0380b`, 16 Dec 2026), cloned `--depth 1` to
`/scratch/work/CS`. `tools/p2w-bench/OWNERSHIP.md` read first (§4 order, §5 prohibitions).
Engine in the tree per the findings: `7cef7b3b4a2da27c`, 244 of 244 measured
(`FINDINGS/16DEC-THE-GATE-EXCUSED-235-DOCUMENTS-ON-A-STALE-LIST-...-fixer.md:3-11`).

The question answered: which construct can clear at least one of the nine Google refusals while
changing only Google's charge or only the number of line boxes, never where ink lands in LibreOffice.

---

## 0. Headline

**No construct in this repository has been shown to clear any of the nine at zero pixel cost.**
Exactly one construct satisfies the shape the brief describes — it changes only the number of
drawing objects Google must place, and nothing in LibreOffice's geometry — and its measured ceiling
is **one sheet**, which is enough for a 2 -> 1 document and not enough for the three multi-sheet
forms. The construct the brief proposes (the carrier-paragraph fold) is already spent: it is in the
bytes Google measured, and the residual fold is 0 to 33 line boxes worth 0 to 27 pt against deficits
of 1460 to 2302 pt.

---

## 1. Ranked shortlist

### Rank 1 — Coalesce a page's stroke-only anchored shapes into one multi-subpath `custGeom`

**Mechanism (why it satisfies the brief's condition).** Google exports an anchored shape as a
*raster image* and reads it back as an image, not as vectors — measured on four exports at
`tools/p2w-bench/verify_google.py:3413-3416` and re-stated at
`FINDINGS/16DEC-THE-IMAGES-ONLY-SHEET-SPEC-agent.md:84-94`. The charge is therefore per *drawing
object*, not per line box and not per unit of ink: a page with 680 anchors becomes a page with 665
raster images plus a 16-image sheet that has no text on it at all
(`FINDINGS/00_page_count-REFUSALS-ARE-GOOGLE-RASTERISATION-1640-relay.md` §3-§4, quoted at
`16DEC-THE-IMAGES-ONLY-SHEET-SPEC-agent.md:90-94`: "62 anchors -> 46 images on page 1 + 16 on page 2,
page 2 with 0 characters and 1 drawing; the same bytes with 0 shapes -> **1 page**").
Merging N members into one `<a:path>` of N sub-paths, each translated into the union frame, leaves
every sub-path at the *same page coordinate* — `geom()` at `DocxWriter.java:5009-5036` already writes
many sub-paths in one path, `anchorShape()` already takes an arbitrary `geomXml`
(`DocxWriter.java:8148-8161`), and `stampBox()` already draws a stamp's two rules as one object
(`DocxWriter.java:8135`, comment at `:7742-7745`). LibreOffice lays the same vectors at the same
coordinates, so no ink moves; only the object count Google bills changes. It is **not** a construct
Google ignores, so `OWNERSHIP.md` §5 ("do not use a construct Google does not honour") is satisfied.

**Sizing, measured.** 041122: 2 653 `wp:anchor`, all `positionV relativeFrom="page"`, 2 651 of them
in 18 paragraphs, the largest holding 646 drawings in ascending y bands; 618+4+8+13+8+14 = **665**
and the last paragraph holds exactly **15** — the store's two numbers
(`16DEC-THE-IMAGES-ONLY-SHEET-SPEC-agent.md:75-81`).

**The ceiling, and it is measured twice.**
`FINDINGS/MULTI-SHEET-PAGECOUNT-ARM-SPEC-15DEC-agent.md:157`: "one shape per drawn path | coalesce
the 2 653 fragments of one path | untried, but its **ceiling is measured: -1 sheet** on `041122`. A
prerequisite, not a closer". The same file at `:155` records the stronger control: "all drawings
stripped -> **12 -> 11 only**" (source `THE-THREE-BIG-FORMS-ARE-PLUS-THREE-NOT-PLUS-FIVE-...-14DEC-agent.md`
§3(c)). So the *entire* drawing population of 041122 is worth one sheet: it removes the images-only
sheet 12 (`benchmarks/gverify/041122-Account_Opening_Form.json` -> `extra_pages[2]`: page 12,
`words 0, chars 0, drawings 1, images 15`) and nothing more. 12 -> 11 is not 12 -> 9.

**Where it can clear.** Only a 2 -> 1 refusal needs one sheet. Six of the nine are 2 -> 1. Of those,
the surplus-sheet census shows a raster population on the surplus sheet only for
`eq-matrix-05` (`extra_pages[0]`: page 2, `words 49, chars 53, drawings 1, images 17`) and
`330_cad_drawing_sheet` (page 2, `drawings 11, images 1`); `itr`, `price-list`, `script-devanagari`
carry `images 0` and `300` carries `images 1` but is already refuted (below). So the arm's only
plausible clearance is `eq-matrix-05`, and even there the 15 Dec per-element audit attributes its
growth to maths cell line boxes (17 x `CMEX10` `w:line="13" exact` = +13.65 pt each,
`GOOGLE-ONLY-GROWTH-AUDIT-16DEC-agent.md:54`), not to the 17 images. **This is a candidate, not a
proven clearer.**

**Status in the tree.** Named as *the* surviving construct by the last run:
`LAST-MESSAGE.md:254-256` ("the surviving construct is a coalesce of a page's stroke-only shapes into
one multi-subpath `custGeom`, on the `geom()` `:5009-5036` precedent"), with a full spec, property
name (`-Dp2w.mergeRules=1`, default off) and refutation list at
`16DEC-THE-IMAGES-ONLY-SHEET-SPEC-agent.md:115-177`. Not built. Not refuted.

### Rank 2 — Remove the surplus sheet that carries no text and no flow (the "EMPTY: a counter, not a sheet" class)

**Mechanism.** A sheet whose Google export has `words 0, chars 0` is not a page of the document; it is
a construct being given a sheet. Deleting that construct removes a sheet and moves no text ink.
`FINDINGS/15DEC-W-BEFORE-SHAVE-...-fixer.md:140-149`: "An empty surplus sheet is a different defect
from a page over its budget... Finding and removing that construct closes at least one refusal
**without moving any ink**... That is the arm with no pixel cost, and it has not been tried"
(quoted in `DO-NOT-REBUILD-REGISTER-16DEC-agent.md:79-82`).

**Why it ranks second, not first.** At HEAD the empty sheet exists on exactly three documents —
041122 page 12, Fillable page 12, Prakashan page 12 (0 words, 0 chars, 1 drawing, 15/15/22 images)
— and on all three it *is* the rasterised-shape sheet of Rank 1, worth one sheet each against
deficits of 3, 3 and 2 sheets. For `300_prescription_rx` the empty sheet exists only at the 60 pt
dose, and that dose's pixel leg is measured worse: share@5px 4.76 -> **6.74**
(`15DEC-W-BEFORE-SHAVE-...-fixer.md` §3b, row `300_prescription_rx | 120 pt | 4.76 -> 6.74`). So the
"no pixel cost" empty sheet and the "no pixel cost" dose are not available on the same document.
This arm is a *name* for Rank 1's symptom, not an independent second payer.

### Rank 3 — CLOSED: the carrier-paragraph fold (the brief's candidate)

Not an available arm. See §2 for the full accounting. In short: the fold is already applied in the
bytes Google measured, it was measured as costing nothing and closing nothing on 08 Dec, and the
residual fold on the nine is worth 0 to 27 pt against deficits of 1460 to 2302 pt.

### Not eligible under the brief's own condition (do not re-propose)

| construct | why it fails the "never where ink lands in LO" test |
|:--|:--|
| Same-baseline fragment merge (`LAST-MESSAGE.md:212-223`; `16DEC-SAME-BASELINE-FRAGMENT-MERGE-SPEC-agent.md`) | It removes a line box in **both** renderers, so it changes LibreOffice's flow by construction. Its own pricing: 133 of 244 documents carry a floored fragment, 2 111 paragraphs, 1 202 merge candidates; `eq-matrix-05` carries 23 top-level floored fragments (`LAST-MESSAGE.md:226-233`). Named as a next question, not as a no-cost arm. |
| Charging Google a full natural line for an `exact` cell box (`DO-NOT-REBUILD-REGISTER-16DEC-agent.md:83-85`) | A charge-only change to the model: it changes no byte of any `.docx`, so it cannot move LibreOffice ink — and equally cannot clear a refusal by itself. It is the instrument a scoped arm would need, not a payer. |
| `w:before` shave at the measured dose | Clears 6 of 9 but share@5px worse on 5 of 6; `script-devanagari-heavy-08` 1.69 -> 47.36 (`DO-NOT-REBUILD-REGISTER-16DEC-agent.md:61`). Refuted. |
| `atLeast`, auto box, pitch-in-line, floored-exact, `hRule="exact"`, row-charge arms | All measured and refused on the LibreOffice or pixel leg; see the two tables in `DO-NOT-REBUILD-REGISTER-16DEC-agent.md:21-61` and `MULTI-SHEET-PAGECOUNT-ARM-SPEC-15DEC-agent.md:140-175`. |
| Stripping / inlining all anchors as a landing | `wp:anchor -> wp:inline` on 2 653 drawings gives **36 sheets**; all stripped gives 12 -> 11 (`MULTI-SHEET-PAGECOUNT-ARM-SPEC-15DEC-agent.md:155`). Diagnostic only. |

---

## 2. The carrier fold, per document — what the measured bytes actually contain

### 2.1 Where the fold lives

* **Writer, for `shape()` and the stamp path only.** `DocxWriter.java:5064-5069` defines
  `SHAPE_PARA_PPR` (`w:before="0" w:after="0" w:line="1" w:lineRule="exact"`, `sz=2`); `shape()`
  `:5076-5083` appends to `ctx.shapeCarrier` instead of writing a paragraph; `flushShapes()`
  `:5091-5097` writes one paragraph per page; the stamp path at `:7968-7979` extracts the run and
  does the same.
* **Writer, NOT for `anchorShape()`.** `anchorShape()` still writes a complete
  `<w:p><w:pPr>...<w:r><w:drawing>...</w:p>` per anchored text box (`:8163`-`:8236-8239`). Its call
  sites are `anchorAt()` `:8135` -> `anchorShape(sb, ...)` `:8148/:8163`.
* **Benchmark, for `anchorShape()`.** `corpus-convert.py:457` calls `_merge_carriers(_docx)`
  (`:467-505`) inside `convert_shard()` — the path the corpus actually runs — and the merge itself is
  `tools/p2w-bench/merge-anchor-carriers.py`, whose docstring states the charge: "Google Docs bills
  the line box of its own `sz=2` run, about **0.83 pt**, even though `w:line="1" w:lineRule="exact"`
  asks for nothing" (`merge-anchor-carriers.py:11-20`), and "CONSECUTIVE ONLY" (`:38-41`).
  `variant-convert.py:56` folds too. So the fold is a property of the *measurement pipeline*, not of
  the engine's output — and the measurement pipeline is what uploads to Google.

### 2.2 The fold is already in the bytes Google measured

Two independent witnesses:

* `FINDINGS/CARRIER-FOLD-LANDED-SAFE-BUT-PAGE-STILL-BREAKS-08DEC-agent.md:7-10`: the fold landed
  (commit `483a68b45`, pushed `a41da5c8f`), 407 carrier paragraphs folded on the 34 documents that
  ship in the repo — **Prakashan 383 -> 47, eq-matrix-05 35 -> 3**.
* `FINDINGS/00_page_count-ANCHORSHAPE-CARRIERS-1615-agent.md:110-136`: over 213 documents, 1 319
  drawing-only paragraphs before the patch, 399 after; `anchorShape` 1 037 -> 117; **041122
  189 -> 12**, Fillable **189 -> 12**.

My own census of the nine (below) shows the same: the two forms carry 11 anchor-only carrier
paragraphs, not 189.

### 2.3 Per-document counts for the nine

Source: `tools/p2w-bench/FINDINGS/16DEC-GROWTH-AUDIT/paras.json`, the committed per-paragraph
spacing census of the nine refused documents produced by the 16 Dec growth audit on this tree's
engine. I counted top-level and in-cell paragraphs with `w:line="1"`, `w:lineRule="exact"`,
`w:sz=2` and empty text (the anchor-carrier signature), then counted consecutive runs of them.

| document | carrier paragraphs in the measured bytes | consecutive runs | line boxes a further fold would remove | x 0.83 pt | sheets still owed |
|:--|--:|--:|--:|--:|--:|
| 041122-Account_Opening_Form | 11 | 9 (longest run 2) | **2** | 1.7 pt | 3 |
| Account_Opening_Form_Fillable_filled | 11 | 9 (longest run 2) | **2** | 1.7 pt | 3 |
| Prakashan_Print_Fidelity_Handbook | 45 | 12 (longest run 12) | **33** | 27 pt | 2 |
| eq-matrix-05 | 0 | — | **0** | 0 | 1 |
| itr-computation-with-slab-table | 0 | — | **0** | 0 | 1 |
| price-list-right-aligned-amounts | 0 | — | **0** | 0 | 1 |
| script-devanagari-heavy-08 | 0 | — | **0** | 0 | 1 |
| 300_prescription_rx | 1 | 1 | **0** | 0 | 1 |
| 330_cad_drawing_sheet | 1 | 1 | **0** | 0 | 1 |

**How many of the nine carry consecutive anchor-only carrier paragraphs: three** — 041122,
Fillable and Prakashan. The other six carry at most one, or none.

**The deficits those numbers are measured against.** `MULTI-SHEET-PAGECOUNT-ARM-SPEC-15DEC-agent.md:16`
gives Google's own per-sheet extent on 041122 as 15 349 tw and on Prakashan as 14 605 tw (it divides
the audit's gap by a then-current 14- and 19-sheet render; the renders now on record are 12 and 12).
At the current counts, derived: 041122 owes 3 sheets x 15 349 tw = 46 047 tw = **2 302 pt**; Prakashan
owes 2 sheets x 14 605 tw = 29 210 tw = **1 460 pt**. 27 pt cannot pay 1 460 pt; 1.7 pt cannot pay
2 302 pt.

**What the fold's absence used to be worth, for scale.** 177 folded paragraphs on 041122 at 0.83 pt
= 147 pt — 6 % of the 2 302 pt deficit. That whole benefit is already banked and the document is
still 12 sheets.

### 2.4 What the fold was measured to do to the page count

`FINDINGS/CARRIER-FOLD-LANDED-SAFE-BUT-PAGE-STILL-BREAKS-08DEC-agent.md:14-43`: 239 of 243 documents
scored on the patched engine — 219 compared, **1 better, 1 worse, 217 unchanged**, debt 63 -> 63,
LibreOffice page counts **219 of 219 held**; and on the real Drive round trip
`05_round_company_seal_curved_text` still rendered **2 pages** with 83 characters on page 2. The
finding's own conclusion (`:40-43`): "the carrier paragraphs were never the whole overflow".

The mechanism explains why: `spacingTw()` charges a carrier paragraph 1 twip
(`00_page_count-ANCHORSHAPE-CARRIERS-1615-agent.md:189-192`), and the whole fold across 213 documents
removed 914 tw = 45.7 pt of model flow.

### 2.5 Provenance caveat on my counts

The corpus PDFs are not in the repository, so I could not read the nine source documents. What I read
instead is the repository's own `.docx` and census artefacts. `benchmarks/gv-auto/*.docx` ships all
nine, but it is **not** the build the store measured: `sha256(word/document.xml)` for 041122 is
`6e1e4e72...` against the store's `docxml: eb49bacc...` (the same mismatch is recorded at
`16DEC-THE-IMAGES-ONLY-SHEET-SPEC-agent.md:70-74`); eq-matrix, price-list and script-devanagari
differ too (`0b38b894`/`70c326e9`/`97894ece` against `a8490b6b`/`fdf2a9e2`/`9534e277`). My counts
above come from `paras.json`, which is a local HEAD build of the nine through the folding path, not
from `gv-auto`. As a cross-check, the same count on the `gv-auto` bytes gives 12 / 13 / 15 / 3 / 0 /
1 / 2 / 0 / 0 carrier paragraphs with **zero** consecutive runs in every one of the nine — the same
verdict (nothing left to fold) from a different build.

---

## 3. The single cheapest measurement that would refute Rank 1

**A byte-level `noanch` strip on `eq-matrix-05`, one Drive round trip, read the page count.**

Strip every `<wp:anchor>` drawing from the HEAD `.docx` of `eq-matrix-05` (no engine build, no
rebuild of the corpus — a pure edit of `word/document.xml`, exactly the shape the 16 Dec run used as
`noanch` on `300_prescription_rx`, `16DEC-THE-DOSE-IS-THE-DRIFT-...-fixer.md:16-22`), upload it once
through `gpage-local.py` with a unique stem, and read the exported PDF's page count.

* If it still renders **2 pages**, the drawing population is not `eq-matrix-05`'s payer and Rank 1
  dies on the only document it could have cleared — the same way `noanch` already killed it for
  `300_prescription_rx` (43 anchors stripped -> 2 pages, `16DEC-THE-DOSE-IS-THE-DRIFT-...-fixer.md:20`).
* If it renders **1 page**, the payer is confirmed and the coalesce is its landable form; the run
  then owes the LibreOffice page count (must stay 1) and `32_stroke_lines` / `59_shape_anchor`
  (`16DEC-THE-IMAGES-ONLY-SHEET-SPEC-agent.md:154-161`).

Cost: one render, no build, no corpus conversion — cheaper than building `-Dp2w.mergeRules=1`, which
`16DEC-THE-IMAGES-ONLY-SHEET-SPEC-agent.md:184-195` prices at two runs.

**Even cheaper, if the export is still on disk.** `gverify.py:636` writes each Google export to
`<GD>/<name>.refused.pdf` (`:61`). One PyMuPDF read comparing
`page.get_images(full=True)` xref sets of `eq-matrix-05`'s page 2 against page 1 refutes Rank 1 with
no upload at all: if page 2's 17 images are the *same xrefs* as 17 of page 1's, the surplus sheet is
a re-placement artefact and no coalescing removes it
(`16DEC-THE-IMAGES-ONLY-SHEET-SPEC-agent.md:163-171`, refuter 2). The exports are not in the
repository, so this is free only if the run's `/scratch/work/p2w/gverify/gd` survived.

---

## 4. What I found that contradicts the brief

1. **Three of the files the brief names do not exist in the tree.** There is no
   `FINDINGS/16DEC-THE-LINE-BOX-ARM-IS-REFUTED-AT-CORPUS-SCALE-32-DOCUMENTS-MOVE-16DEC-relay.md`, no
   `FINDINGS/UNTRIED-ARMS-VS-THE-NINE-REFUSALS-16DEC-agent.md`, and no
   `FINDINGS/16DEC-THE-CORPUS-IS-NOT-THE-ENGINES-OUTPUT-1381-CARRIERS-FOLDED-ONLY-IN-THE-BENCHMARK-16DEC-relay.md`.
   The nearest real files are `DO-NOT-REBUILD-REGISTER-16DEC-agent.md` (the closed-arms table, and
   its own §"Provenance note" `:116-123` says two of the ten files it was asked to read were missing
   from the tree when it compiled), `16DEC-THE-IMAGES-ONLY-SHEET-SPEC-agent.md`,
   `16DEC-THE-DOSE-IS-THE-DRIFT-AND-THE-HEIGHT-ARM-IS-BLIND-TO-ALL-NINE-fixer.md`, and
   `LAST-MESSAGE.md` §"What remains". The `1381` figure does appear nowhere; the fold's own census is
   1 319 drawing-only paragraphs before and 399 after (`00_page_count-ANCHORSHAPE-CARRIERS-1615-agent.md:112-115`).
2. **Attempt 84 is not the line-box arm in this repository's record.** `HANDOFF.md:93` reads
   "`20:05` attempt 84 on 00_page_count -> reverted (0/244 moved)", and `HANDOFF.json:612` carries the
   same sentence. Nothing in the tree records attempt 84 as a corpus-scale line-box
   re-parameterisation that cleared 2 and moved 32. The brief's premise may be true of a session whose
   record never reached this tree — it is not verifiable here, and I have not relied on it.
3. **The fold "cannot move ink" is right, and it is also not available.** The brief's physics is
   correct: `wp:positionH/V relativeFrom="page"` with `wrapNone` and `behindDoc="1"`
   (`DocxWriter.java:8250-8258`) means the paragraph an anchor sits in is only a line box. But the
   fold is already in the measured bytes (§2.2) and was measured to cost nothing and close nothing
   (§2.4). Proposing it again is proposing a landed change.
4. **"The empty surplus sheet is the arm with no pixel cost and has not been tried"
   (`DO-NOT-REBUILD-REGISTER-16DEC-agent.md:79-82`) is contradicted by its own source.** The empty
   sheet at HEAD exists only on the three multi-sheet forms, where the measured ceiling of removing
   *all* drawings is one sheet (12 -> 11); on `300_prescription_rx` it exists only at the 60 pt dose,
   whose pixel leg is 4.76 -> 6.74. The register also notes elsewhere that "empty paragraphs / empty
   rows deleted" on the three forms leaves LibreOffice at 10/10/10 and moves **not one sheet**
   (`MULTI-SHEET-PAGECOUNT-ARM-SPEC-15DEC-agent.md:163`) — so the "empty construct" on the forms is
   not an empty paragraph at all; it is the raster sheet.
5. **`330_cad_drawing_sheet` is not a construct problem at all.** Its last ink sits at y = 563.9 of a
   595.28 pt page with 31.4 pt of slack and `w:pgMar w:bottom="0"`; the counterfactual moves it
   -38.30 pt; the audit states "there is no line-rule defect here at all"
   (`GOOGLE-ONLY-GROWTH-AUDIT-16DEC-agent.md:32,62,68-71`). No construct in this shortlist should be
   expected to reach it.
6. **The two cheapest of the nine are named and are not in this shortlist.**
   `itr-computation-with-slab-table` (3.70 pt) and `price-list-right-aligned-amounts` (30.90 pt) are
   "within a few points of their page foot, so a small construct clears them - and they are the two
   cheapest of the nine" (`GOOGLE-ONLY-GROWTH-AUDIT-16DEC-agent.md:75-77`). Neither carries a single
   anchor carrier or a single image on its surplus sheet, so neither is reachable by a
   Google-charge-only arm; whatever clears them moves LibreOffice ink.
