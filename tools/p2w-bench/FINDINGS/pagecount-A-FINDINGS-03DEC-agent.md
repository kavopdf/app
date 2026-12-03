# The four 2→1 page-count refusals: the mechanism, measured in Google

**Date:** 03 Dec 2026 · **Repo:** `kavopdf/app` @ `b5ee7c2` · engine classes compiled locally
(`tools/p2w-bench/build-engine.sh`), corpus fetched with `corpus-fetch.sh` (244/244).
**Nothing under `app/` was changed. No commit was made.** Every page count below is a real
Drive import (`.docx` → Google Doc, `mimeType=application/vnd.google-apps.document`) exported
back to PDF (`GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE`), counted with PyMuPDF. The
measurement branch (`probe-pagecount-03dec`) and the 57 Google Docs it created were deleted
after the last reading.

---

## 0. Answer to the question that was asked

The question offered four candidates. Measured answer:

| candidate | verdict |
|:--|:--|
| (a) zero bottom margin leaving no slack | **a contributing constant, not the mechanism.** `w:pgMar` top/bottom/left/right = 0 in all four. But the slack is not zero: 60_page_border has 37.7 pt, 05_round 32.8 pt, 350_question_paper 4.9 pt of declared headroom on an 841.89 pt page. Zero margin is why there is no room to absorb the next item, not why the item costs what it costs. |
| (b) an anchored image whose drawn box is taller than its layout box | **REFUTED, by geometry.** Every one of the 159 anchors in the four documents is `wp:positionH/V relativeFrom="page"` + `wp:wrapNone`, and **every drawn box (posOffset + extent) lies inside the page box**: 60_page_border max bottom 823.9 of 842 (0 over), 05_round 794.1 of 842 (0 over), 401_trifold 595.3 of 596 (0 over), 350_question_paper 68.3 of 842 (0 over). No image overflows its page. |
| (c) page-break chunking | **REFUTED, structurally.** All four docx contain `w:br w:type="page"` × 0, `nextPage` × 0, and exactly one `w:sectPr` (the trailing one). There is no page break to be off by one. |
| (d) something else | **THIS ONE.** Google bills the **paragraph that hosts each page-anchored shape** a minimum line box of ~0.78 pt where the engine declares 0.05 pt, and it keeps a ~2 pt bottom inset even at `pgMar=0`. The images are *collateral*: they are page-anchored, so when their host paragraph is pushed to page 2 they keep their page-1 coordinates and reappear on page 2 as "0 words, N images". That is exactly the census shape in `benchmarks/gverify/*.json`. |

Two of the four are one construct (a carrier paragraph per shape), one is the same construct
hosted in a **table cell**, and one is a genuine sub-point near-fit. Detail below.

---

## 1. The construct, in the source

`DocxWriter.anchorShape()` (`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:5643`,
paragraph written at **:5688–5691**) emits, for **each** shape:

```xml
<w:p><w:pPr><w:snapToGrid w:val="0"/>
  <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="0" w:after="0"
             w:line="1" w:lineRule="exact"/>
  <w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr></w:pPr>
  <w:r><w:drawing><wp:anchor … behindDoc="1" …>
     <wp:positionH relativeFrom="page"><wp:posOffset>…</wp:posOffset></wp:positionH>
     <wp:positionV relativeFrom="page"><wp:posOffset>…</wp:posOffset></wp:positionV>
     <wp:extent cx="…" cy="…"/><wp:wrapNone/> … </wp:anchor></w:drawing></w:r>
</w:p>
```

`w:line="1"` = 0.05 pt. The paragraph is *declared* to cost nothing; `relativeFrom="page"` +
`wrapNone` mean it *visually* costs nothing. Google charges it anyway.

The engine already knows this for two other paths — `shape()` → `ctx.shapeCarrier`
(`DocxWriter.java:2986`) and `flushShapes()` (`:2997`) write **one** carrier paragraph per page
for body shapes, with the comment "Google Docs charges for the paragraph anyway". The
`anchorShape()` path was never routed through it. That is the whole defect.

**401_trifold_brochure is the same paragraph written inside a `<w:tc>`.** Its 5 contact-block
text frames go out through the stamp/text-frame pass at `DocxWriter.java:5448–5459`, which calls
`anchorShape(sb, …)` with `sb` = the *cell's* builder, so the carrier paragraph lands in the cell:

```xml
<w:tc> … <w:p><w:pPr>… w:line="1" w:lineRule="exact" …</w:pPr>
        <w:r><w:drawing><wp:anchor … layoutInCell="1"> positionV relativeFrom="page" posOffset=6765868 …
```
(`DocxWriter.java:2271–2276` already documents the opposite rule — "a cell whose only block was
a shape now has none, because the shape went into the page's carrier paragraph instead".)

---

## 2. What Google actually charges, measured

Synthetic documents built with the *engine's own* construct and pushed through the same
Drive route. Each probe = `TOP` (12 pt) + K copies + `BOTTOM` (12 pt); the charge per copy is
`(y_BOTTOM − y_TOP − 12) / K`, K = 20.

| construct written (declared line) | Google charge / paragraph | overhead over declared |
|:--|--:|--:|
| `anchorShape` carrier: `sz=2`, `line=1 exact` (0.05 pt), 1 page-anchored text box | **0.780 pt** | **+0.730** |
| empty paragraph `sz=2`, `line=1 exact`, no anchor | 0.245 pt | +0.195 |
| text `sz=16` (8 pt), `line=11 exact` (0.55 pt) | 0.642 pt | +0.092 |
| text `sz=28` (14 pt), `line=13 exact` (0.65 pt) | 1.056 pt | +0.406 |
| text `sz=16` + `line=11 exact` **+ anchor** | 0.780 pt | +0.230 (the anchor sets the floor) |
| `before="300"` (15 pt) + `sz=16 line=11` | 15.642 pt | **`w:before` is honoured exactly** |
| **20 anchors in ONE paragraph** | **2.49 pt total** (0.125 per anchor) | — |
| 62 separate carrier paragraphs | 42.8 pt total (0.69 each) | — |
| 60 carriers written `line="288" lineRule="auto"` (14.4 pt) | 2 pages | control: 14.4 pt really does cost 14.4 pt |

And the page-bottom constant, with the same page (`w:pgSz 11906×16838`, `pgMar` all 0, so the
page box is 841.89 pt):

| last paragraph's declared top | result |
|:--|:--|
| 838.5 | 1 page |
| 839.5 | 1 page |
| 839.5 **with an anchor** | **2 pages** |
| 840.5 | 2 pages |
| 841.5 | 2 pages |

→ Google's effective flow bottom is **≈ 840.0 pt on an 841.89 pt page** (a ~2 pt inset it keeps
even at `pgMar=0`), and an anchored paragraph needs ~1 pt more than a plain one.

**Negative result worth recording.** Google's own re-export of the Doc rewrites *every*
paragraph to `w:line="14.4" w:lineRule="auto"` (62/62 in 60_page_border, 80/80 in 05_round,
70/70 in 350_question_paper, 25 of 28 in 401_trifold) and rewrites 401's `w:trHeight 4932
hRule="exact"` to `atLeast`. That export is **not** a usable predictor of the charge: 14.4 × 62
would be 893 pt and the measured cost of those paragraphs is 0.78 pt each. The 01 Dec finding's
M2 arithmetic ("63 × 14.4 ≈ 907 pt") is therefore wrong in its magnitude, though right in its
direction. It also cannot be the mechanism, because the same rewriting happens to the text
paragraphs that are laid out correctly.

---

## 3. Each document, proved

Declared flow = Σ(`w:before` + `w:line`) over the top-level paragraphs, straight off the XML.
Model = same, but with the measured charge (`line` replaced by `line + overhead`, `L = 840`).
"Anchors on p2" is what the Google export actually contains.

### 3.1 `60_page_border` — 62 carrier paragraphs, one per letter of the frame

| quantity | value |
|:--|:--|
| paragraphs / anchors | 62 / 62 (every paragraph carries one anchored text box) |
| `w:pgMar` | top 0, bottom 0 |
| declared flow | **804.2 pt** on 841.89 → 37.7 pt spare |
| modelled Google flow | 841.4 pt (62 × ~0.73 overhead) |
| first paragraph past L=840 | #61 (top 840.6) |
| model: anchors on p2 | 17 |
| **Google export** | **2 pages; p1 103 words / 46 images, p2 0 words / 16 images** |
| measured: anchors on p2 | **16** ✓ |

### 3.2 `05_round_company_seal_curved_text` — 63 carriers on a 842 pt page

| quantity | value |
|:--|:--|
| paragraphs / anchors | 80 / 70 |
| declared flow | **809.1 pt** → 32.8 pt spare |
| modelled Google flow | 858.3 pt |
| first paragraph past L=840 | #57 |
| model: anchors on p2 | 31 |
| **Google export** | **2 pages; p1 168 words / 41 images, p2 0 words / 29 images** |
| measured: anchors on p2 | **29** ✓ |

### 3.3 `401_trifold_brochure` — the same paragraph, hosted in a table cell

| quantity | value |
|:--|:--|
| body | one 1-row table (`w:trHeight 4932 exact` = 246.6 pt) + one carrier paragraph with 21 anchors |
| anchors inside the cell | **5** (contact block: `CONTACT US`, `Meridian Industrial Parks Pvt Ltd`, `Survey 142/2, Chakan, Pune 410501`, `leasing@meridian.example`, `+91 20 4123 8890`) |
| their geometry | page-anchored at x 645.6–725.4, y 469.4–532.7 — **inside** the 842×596 page box |
| **Google export** | **2 pages; p1 63 words / 0 images, p2 0 words / 21 images** |

Discriminating variants, each a real Google measurement:

| variant | pages | note |
|:--|--:|:--|
| as written | 2 | p2 carries the 21 body images |
| `trHeight … hRule="atLeast"` (the 01 Dec M3 fix) | **2** | **row height is not the cause** |
| `trHeight` element deleted | **2** | same |
| the 21 anchors split into 21 carrier paragraphs | **2** | merging is not the cause here |
| carrier paragraph moved *before* the table | **2** | images land on p1, but p2 is now an empty page |
| the 5 **cell** anchors deleted | **1** | but the contact block is lost in Word/LibreOffice |
| the 5 cell anchors **moved into the body carrier paragraph, same posOffsets** | **1** | 63 words unchanged; **26** images on p1 instead of 21 |

Mechanism: Google charges the *cell* for a page-anchored shape it finds inside it — the row grows
to cover the shape's page offset (the cell's own text ends at 258.8 pt on an 842×596 page, while
the shapes it hosts sit at y 469.4–545.9), so the table ends up filling the page and the trailing
carrier paragraph — 21 images riding on it — is pushed to page 2. Two measurements say the growth
is driven by the shapes and not by the declared row height: `hRule` exact → `atLeast` and deleting
`w:trHeight` altogether both still give 2 pages, and with the trailing carrier paragraph deleted
the table alone still spills (measured: 2 pages, page 2 empty, 0 words / 0 images) — the table by
itself no longer fits on one page.

**Bonus finding, same variant.** In the as-written Google render the 5 contact-block text frames
are **not drawn at all** — p1 has 0 images and none of those 5 strings appears in the text of
either page. The source PDF has that block at x 675–805, y 469–533. After the move the 5 boxes
render as images at exactly those coordinates (measured bboxes 645.2–822.6 × 469.1–545.9, one per
line). So the fix also **recovers content Google was silently dropping**.

### 3.4 `350_question_paper` — a genuine near-fit, and the only one without a free fix

| quantity | value |
|:--|:--|
| paragraphs / anchors | 70 / 1 (a thin rule at page y 67.2) |
| declared flow | **837.0 pt** → 4.9 pt spare |
| Google's own flow, measured at 7 landmarks (MODULE 1–5, `8a.`, `9a.`) | drift **−7.08 pt at para 5 → +0.29 pt at para 68**, i.e. **+0.12 pt per paragraph** |
| Google's y at the last paragraph | ≈ 836.8 pt |
| Google's flow bottom | ≈ 840.0 pt |
| **Google export** | **2 pages; p1 538 words / 0 images, p2 1 word ("schemas.") / 1 image** |

What moves it and what does not (all measured):

| variant | pages |
|:--|--:|
| as written | 2 |
| anchor run removed from the last paragraph | 2 → **the anchor is not the cause** |
| anchor moved into the previous paragraph | 2 (image now on p1, the text still spills) |
| `w:line` 11 → 1 twips on the last paragraph | 2 → **the declared line box is not the cause** |
| `w:before` 185 → 179 twips (−0.3 pt) | 2 |
| `w:before` 185 → 175 twips (−0.5 pt) | 1 |
| `w:before` 185 → 171 twips (−0.7 pt) | 2 |
| `w:before` 185 → 165 twips (−1.0 pt) | 2 |
| `w:before` 185 → 120 twips (−3.25 pt) | 2 |
| `w:before` 185 → 110 twips (−3.75 pt) | **1** |
| `w:before` 185 → 0 (−9.25 pt) | **1** |

Reading: the deficit is **≈ 3.5 pt of position at the last paragraph** (= Google's +0.12 pt × 70
paragraphs of drift, plus the ~2 pt bottom inset, against the 4.9 pt the engine believed it had).
The sub-point results are not monotone because Google quantises its own pagination at that scale —
a 0.5 pt trim "worked" and a 0.7 pt trim did not, so **a sub-point fix is not a fix**. Every
variant that reliably produces one page moves the last line up by ≥ 3.75 pt.

---

## 4. The minimal fix

**Fix A — carrier merge (60_page_border, 05_round_company_seal_curved_text). Already in the tree,
never measured in Google until now.**
`tools/p2w-bench/merge-anchor-carriers.py` folds consecutive `anchorShape` carrier paragraphs into
one, and `corpus-convert.py:316–324` calls it before the cache key is written. Measured this
session on the current engine's output:

| document | carriers folded | Google before | **Google after** | content |
|:--|--:|--:|--:|:--|
| 60_page_border | 46 | 2 pages (103 w / 46 im + 0 w / 16 im) | **1 page** | 62 images and 103 words, **identical bboxes and identical word positions** |
| 05_round_company_seal_curved_text | 62 | 2 pages (168 w / 41 im + 0 w / 29 im) | **1 page** | 70 images and 168 words, **identical** |
| 401_trifold_brochure | 4 | 2 pages | 2 pages (no change) | — |
| 350_question_paper | 0 | 2 pages | 2 pages (no change) | — |

So the earlier claim that the merge is "refuted on Google" is **overturned**: it was measured on
an unmerged file. On the merged file the page count is 1 and nothing moves, because every anchor
is `relativeFrom="page"` + `wrapNone` — the host paragraph is not part of the geometry.

**Fix B — route cell-hosted shapes into the page carrier (401_trifold_brochure). Not in the tree.
One call site.**
At `DocxWriter.java:5457` the stamp/text-frame pass calls `anchorShape(sb, …)` with the *cell's*
builder, so each shape gets its own paragraph inside a `<w:tc>`. Route that shape to
`ctx.shapeCarrier` instead (exactly what `shape()` at `:2986` and `flushShapes()` at `:2997`
already do for body shapes; `:2271–2276` already states the rule). The measured docx-level
equivalent — the 5 anchor runs moved out of the cells into the body carrier paragraph with their
`posOffset`s untouched — is **2 pages → 1 page**, 63 words unchanged, and the 5 contact-block
frames appear at their correct page coordinates instead of being dropped.
Risk of the engine form: it is a change under `app/`, so it needs the full-corpus
`regress.py --check` before it can land; the docx-level measurement above only proves the
construct, not the patch.

**Fix C — 350_question_paper: no fidelity-preserving fix found.** The only measured 1-page
variants move the last line up 3.75–9.25 pt. If it must be closed, the honest form is a
last-page-only reserve: model Google as `line + 0.73` for anchored paragraphs and `+0.09…+0.4`
otherwise, with a flow bottom of 840 not 841.89, and shave the *final* paragraph's `w:before`
when the model says the last item does not fit. That is the same "fit reserve" idea priced at 0
documents on 01 Dec — but applied per-document at the last paragraph instead of globally. It has
not been measured as an engine change, and its cost is a ~4 pt upward displacement of one line.

---

## 5. Which documents this would fix

* **Fixes now, no code change** (Fix A, already wired): `60_page_border`, `05_round_company_seal_curved_text`.
* **Fixes with one call-site change** (Fix B): `401_trifold_brochure`. Of the eight refused
  documents, 401 is the **only** one that hosts anchors inside table cells (5); the others have 0
  (041122 2653 anchors / 26 tables, Fillable 2653 / 26, Prakashan 505 / 13, itr 2 / 4, 60, 05, 350
  all 0). So Fix B is scoped to one document in this corpus, and to any future document whose
  furniture sits over a table.
* **Not fixed by either**: `350_question_paper` (Fix C, costed above). Out of scope for this
  measurement but worth recording: `041122`, `Account_Opening_Form_Fillable_filled` and
  `Prakashan` are the two-full-page shape (2653 / 2653 / 505 anchors) and need the carrier merge
  plus their own measurement; `itr-computation-with-slab-table` has 2 anchors and 4 tables with 0
  cell-hosted anchors, so neither Fix A nor Fix B addresses it.

---

## 6. Risk

1. **Host-paragraph independence is a precondition, not a guarantee.** Merging or moving carriers
   is safe *only* while every anchor is `wp:positionH/V relativeFrom="page"` + `wp:wrapNone`. That
   is true for all 159 anchors in these four documents and was verified by comparing image bboxes
   and word positions before/after. If the writer ever emits a paragraph-relative or
   `wrapSquare`/`wrapTight` anchor, the merge would move it. The post-processor's prefix match
   (`SHAPE_PARA_PPR`) makes that visible as "nothing matched" rather than a silent half-merge — keep
   that property.
2. **Fix A does not touch `041122`/`Fillable`/`Prakashan`.** They keep 2653/2653/505 anchors; the
   merge reduces their *paragraph* count but the two-full-page overflow is a different shape and
   must be measured separately.
3. **LibreOffice cannot see any of this.** All four documents render **1 page in LibreOffice both
   before and after** every variant above (verified with `soffice --headless --convert-to pdf`).
   The regression gate cannot protect this fix; only the Google loop can.
4. **The stale-cache risk on Fix A.** `corpus-convert.py` writes its cache key after the merge, so
   a document converted *before* the merge landed is cached unmerged. The gverify records for these
   four are stamped `2026-12-03T08:09` with engine `e2e92d44fae74de4`; whether that conversion ran
   through the merged path is not stated in the record, so the refusal in the store may already be
   stale. Re-convert before re-measuring, or the merge will be "refuted" a second time.
5. **Fix B changes what Word/LibreOffice see.** Today those 5 text frames are drawn inside the cell
   by Word and dropped by Google. After the move they are page-anchored body shapes: Word keeps
   them (same page offsets, same text) and Google starts drawing them. That is strictly more
   content, but it is a change in Word's render and needs a Word/LibreOffice pixel comparison before
   it lands.
6. **No engine change was made, so `regress.py --check` was not run.** Nothing in the tree was
   modified; the probe branch and its 57 Drive documents were deleted.

---

## 7. Ruled out / not established

* **Ruled out: (b) drawn box taller than layout box.** Measured on all 159 anchors: 0 of them
  exceed the page box; the largest margin is 401's 595.3 on 596.
* **Ruled out: (c) page-break chunking.** 0 `w:br w:type="page"`, 0 `nextPage`, 1 trailing `sectPr`
  in each document. There is nothing to count wrong.
* **Ruled out: 401's row height** as the cause of its split — `atLeast` and no-`trHeight` both
  still produce 2 pages. The 01 Dec M3 reading is refuted for this document.
* **Ruled out: the anchor as the cause of 350's split** — removing it, or moving it to the previous
  paragraph, leaves 2 pages.
* **Not derived:** Google's exact pagination rule at sub-point scale. The +0.12 pt/paragraph drift
  and the ~840 pt flow bottom are *fitted from measurement* (7 landmarks; 5 synthetic probes), not
  derived from a documented model. That is why 350's sub-point trims are not monotone and why I do
  not claim a sub-point fix.
* **Not measured:** whether Fix B as an *engine* change (rather than as a docx edit) produces the
  same page count — it needs a build and the full-corpus gate.
* **Not stated** anywhere in the tree: why Google drops rotated text frames hosted in table cells
  in the first place (measured as a fact, not explained).

---

## 8. How to reproduce

```bash
git clone --depth 1 https://github.com/kavopdf/app.git && cd app
bash tools/p2w-bench/corpus-fetch.sh                 # 244/244
bash tools/p2w-bench/build-engine.sh                 # javac fetched, ~45 s
cd tools/engine-verify && java -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
    ConvertOne /scratch/work/p2w/corpus/60_page_border.pdf /scratch/work/out
python3 ../../tools/p2w-bench/merge-anchor-carriers.py /scratch/work/out   # Fix A
# then, per file: upload as application/vnd.google-apps.document, export application/pdf, count pages
```
Probe artefacts (synthetic carrier-cost documents, the 401/350 variants, the page-bottom probes)
were generated by `/scratch/work/syn/gen.py`, `gen2.py`, `v401.py`, `v401b.py`, `v350.py` in this
session; they are not part of the repository and the branch that carried them is deleted.
