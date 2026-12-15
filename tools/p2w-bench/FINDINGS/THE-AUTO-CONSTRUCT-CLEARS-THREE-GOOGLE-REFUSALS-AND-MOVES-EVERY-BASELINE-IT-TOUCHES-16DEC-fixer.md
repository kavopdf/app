# 16 DEC (fixer) — THE AUTO CONSTRUCT CLEARS 3 OF THE 9 GOOGLE REFUSALS AND MOVES THE LIBREOFFICE BASELINE ON 24 OF 24 DOCUMENTS IT TOUCHES

**Engine in the tree:** `7cef7b3b4a2da27c`. **Stage:** A (Google refused 9, LibreOffice refused 0 at
the start of this run and at its end). Every number below was printed by the tool named beside it.

This file closes the arm that `THE-AUTO-CONSTRUCT-WITH-THE-READERS-OWN-ADVANCE-CLEARS-SIX-GOOGLE-REFUSALS-15DEC-fixer.md`
handed to "the next run", and it closes it on the leg that run did not measure: **the pixels.** The
Google half of that finding reproduces. The LibreOffice half does not — the construct is not the
identity the 15 Dec file said it was.

---

## 1. The Google half reproduces: 9 refused -> 6

`-Dp2w.lineRule=auto -Dp2w.autoBox=advance -Dp2w.autoFirst=0 -Dp2w.autoScope=single`, the corpus
converted through `tools/p2w-bench/variant-convert.py`, page counts from
`tools/p2w-bench/gpage-local.py` (one upload per document, a fresh export each) and from
`soffice --headless --convert-to pdf` + pymupdf.

| document | src | HEAD Google | arm Google | LibreOffice (arm) | verdict |
|---|---:|---:|---:|---:|---|
| 300_prescription_rx | 1 | 2 | **1** | 1 | CLEARED |
| price-list-right-aligned-amounts | 1 | 2 | **1** | 1 | CLEARED |
| script-devanagari-heavy-08 | 1 | 2 | **1** | 1 | CLEARED |
| 330_cad_drawing_sheet | 1 | 2 | 2 | 1 | unchanged |
| eq-matrix-05 | 1 | 2 | 2 | 1 | unchanged |
| itr-computation-with-slab-table | 1 | 2 | 2 | 1 | unchanged |
| 041122-Account_Opening_Form | 9 | 12 | 12 | 9 | byte-identical |
| Account_Opening_Form_Fillable_filled | 9 | 12 | 12 | 9 | byte-identical |
| Prakashan_Print_Fidelity_Handbook | 10 | 12 | 12 | 10 | byte-identical |

**Google refusals 9 -> 6. LibreOffice refusals stay 0.** The scope holds: after the pipeline's
carrier merge the three multi-sheet documents are byte-identical between HEAD and the arm (§4), so
the arm cannot move them — the "12 -> 14 / 12 -> 14 / 12 -> 19" in the 15 Dec file and in my own
first pass was an artefact of comparing a raw `ConvertAll` output with the pipeline's product (§5).

## 2. The half that was not measured, and it fails: every baseline moves

The construct replaces `w:before=<b> w:line=<l> lineRule="exact"` with
`w:before=<b+l-240> w:line="240" lineRule="auto"`, on the argument that a reader honouring
`lineRule` advances by `w:before + w:line/20` and so lays the identical page. **That argument is
false for `lineRule="auto"`:** in OOXML `w:line` under `auto` is in 240ths of a LINE, not twips, so
`w:line="240" auto` means "single spacing" — the face's own natural height — and not 12 pt. A reader
therefore advances by `before + natural(face)`, which equals `before + line` only where the drawn
pitch happened to be the natural height.

Measured, 24 documents drawn from the 210 the arm changes, LibreOffice render of both builds, text
lines matched by string and their top compared (`pymupdf`):

| | value |
|---|---|
| documents with max baseline shift < 0.6 pt | **0 of 24** |
| median per-document shift | 0.7 to 23.8 pt |
| worst single-line shift | **64.20 pt** (`25_signature_block_underscores_txtpos`) |

Worst six by maximum shift: 25_signature_block_underscores_txtpos 64.20, 77_arabic_rtl_document
53.00, 342_packing_list 37.80, 26_footnote_marker_bottom_note_txtpos 35.00, 394_map_with_legend
33.40, admit-card 31.60. All 24 keep their page count; none keeps its placement.

**Verdict: REFUTED on the pixel leg.** `regress.py`'s share5 measures exactly this — ink more than
5 px from where the page drew it — so a construct that moves 0 of 24 documents by less than 0.6 pt
cannot pass it. This is the same wall the register in
`DO-NOT-REBUILD-REGISTER-16DEC-agent.md` §4 names: *every arm that MOVES a page pays on the
LibreOffice leg.* The auto construct does not move a page count and pays anyway, because `auto` and
`exact` are not two spellings of one advance.

## 3. `-Dp2w.pitchinline=1` measured on the same instrument, for comparison

Same method, same 24 documents, `P2W_PROPS="-Dp2w.pitchinline=1"` (168 of 244 documents change).

| | value |
|---|---|
| documents with max shift < 0.6 pt | **12 of 24** |
| documents within 1.7 pt | 21 of 24 |
| documents that move badly | 3 of 24 — 414_transparency_softmask 56.30, 415_inline_images 52.30, 20_numbered_list_separate_column_txtpos 11.90 |

This is the quantitative form of the register's "`rank.py` REGRESSION: 19 document(s) worse than
baseline" for that arm, and it locates the shape of a landing: pitch-in-line is neutral on half the
corpus and only fails where a document has very few lines (a whole-document shift) or a column whose
box is sized from a hairline `w:line`. **It is the closer arm of the two** and it is the one worth
scoping next — but it is not landable blanket on this measurement, and this run did not land it.

## 4. Proved, not assumed

`sha256(word/document.xml)` after the pipeline's `_merge_carriers` pass, HEAD build vs arm build, the
nine refusals: `041122`, `Fillable`, `Prakashan` are **IDENTICAL** (the scope holds, and the arm
cannot move them); the other six are CHANGED. Counts of carriers folded by the pipeline, identical
on both legs: 179, 181, 368 — which is why the raw and merged builds disagree by exactly two pages
on `041122` (raw 14, product 12).

## 5. A defect this run found in its own instrument, and fixed

The first comparison this run made was raw `ConvertAll` output against the corpus cache, and it
"found" 44 of 244 cached documents stale. **They were not stale.** `corpus-convert.py` runs
`_merge_carriers()` on every document before it keys it, and `variant-convert.py` did not — so an
arm built by that tool is a document the pipeline never ships, differing from the product on 44 of
244 documents and by two Google pages on `041122` (14 vs 12). Both tools now run the same pass
(§6), so an arm and the gate finally measure the same artefact.

**This is why every page count in this file was re-taken on the product.**

## 6. What landed

* `tools/p2w-bench/variant-convert.py` — carries `P2W_PROPS` (it could not pass a `-D` flag at all,
  so every flag-only arm was unbuildable through it) and applies `_merge_carriers`, so an arm is the
  pipeline's product.
* `tools/p2w-bench/corpus-convert.py` — the stamp now records a `word/document.xml` hash per
  document, and the warm path compares all 244 against it plus a 12-document stride sample
  reconverted through the real pipeline. Before this, `--ensure` trusted a fingerprint over the
  `.java` and a readable zip, and could not tell a cache built by a different binary from one this
  engine wrote. **Proven to fire:** one document was tampered with in place and `--ensure` named it
  (`rebuilding: 1 of 244 documents in the cache are not the bytes this cache recorded it wrote
  (300_prescription_rx)`) and rebuilt.

## What would overturn this

A scoped form of the auto construct on which 24 of 24 sampled documents are within 0.6 pt in
LibreOffice. The construct is not dead as a shape — it is dead as written, at this scope, on this
engine.
