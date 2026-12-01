# M2: one paragraph per page for the furniture anchors — built, and the page count moves 2 → 1 under Google's rewrite

**01 Dec 2026, second sub-agent of the 18:59 fixer run. Engine `4dbea3f440876ec7` (tree `2d7332b40254490c`
plus `PATCHES/FURNITURE-ONE-PARAGRAPH-01DEC.patch`, built in a throwaway copy and NOT applied to the repo).
Google was not reachable from the sub-agent's session, so the Google column below is a simulated rewrite,
not a Drive measurement. That is stated everywhere it matters.**

## 1. The change

Every furniture text box on a page is emitted by one method, the six-argument `anchorShape(...)` in
`DocxWriter.java` (lines 5643–5746 at `4b31023`). `anchorAt`, the per-glyph ring path, the quarter-turn
path, the rotated-label path and `stampBox` all funnel through it, and it is the only one of the four
construct emitters that still wraps its run in a `<w:p>` of its own — the drawn-geometry path
(`shape()` → `ctx.shapeCarrier` → `flushShapes()`) was already coalesced.

The edit is three hunks: `sb = ctx.shapeCarrier;` at the top of the method, drop the
`<w:p><w:pPr>…</w:pPr>` preamble, drop the trailing `</w:p>`. It reuses the carrier and
`SHAPE_PARA_PPR` that already exist. 21 lines added, 7 removed.

## 2. Measured in the bytes

| document | top-level `<w:p>` before | after | furniture paragraphs before | after |
|:--|--:|--:|--:|--:|
| 05_round_company_seal_curved_text | 80 | **18** | 63 | **one 63-anchor carrier** |
| 60_page_border | 62 | **16** | 47 | **one 47-anchor carrier** |

All 70 and 62 anchors are still present and the drawing XML multiset is **byte-identical** to the
unpatched output.

## 3. The page count, with Google's rewrite applied

LibreOffice is 1 page before and 1 page after on both — which is exactly why LibreOffice cannot see this
defect. Rewriting every `w:line="1" w:lineRule="exact"` to `w:line="14.4" w:lineRule="auto"` (the
transformation `FINDINGS/00_pA-01-PAGECOUNT-8-FOUR-MECHANISMS-01DEC.md` records from Google's own re-export)
and rendering in LibreOffice:

| document | unpatched | patched |
|:--|--:|--:|
| 05_round_company_seal_curved_text | **2 pages** | **1 page** |
| 60_page_border | **2 pages** | **1 page** |

**This is a proxy of a proxy**: it tests the arithmetic (63 × 14.4 pt ≈ 907 pt on an 842 pt sheet) under
the rewrite Google applies. It is not a Google measurement and the two documents are not yet shown to
become scorable.

## 4. Blast radius

48 of 214 corpus documents carry `wps:txbx` (1,359 text boxes). Unpatched against patched, for all 48:
**1,288 paragraphs removed**, drawing multiset identical in **48/48**, text multiset identical in
**48/48**, body-text order identical in **48/48**. Heaviest: Prakashan 512 → 172, 041122 581 → 397,
Fillable 590 → 406.

`regress.py --check` on the patched engine (corpus converted, stamp `4dbea3f440876ec7`):
*docx: no document got worse, and no new one joined the debt* · *txt: no document worse than baseline* ·
*google-safe: no construct Google ignores has spread* — and then **REFUSED**, `ENGINE CHANGED: table
measured on 2d7332b40254490c, the tree is 4dbea3f440876ec7`, google leg **BLIND**. The refusal is the
honest state of an unmeasured change, not a fault in the patch.

## 5. One design note for whoever lands it

The anchors leave the paragraph they sat in and are written at the page's carrier, so within a document
the drawing **order** changes for 10 of the 48 (shapes cluster at the page end rather than at their
line). Geometry, ids and text are unchanged — `relativeHeight`, `docPr id` and offsets are byte-identical
— but anything that keys off the document order of `wp:anchor` rather than its `posOffset` would notice.

## 6. What is not established

* **No real Google page count.** The sub-agent had no `upload` tool and `GOOGLEDRIVE_UPLOAD_FILE` refused
  a local path as `s3key`. The 2 → 1 is measured under a simulated rewrite and predicted for Google.
* No full-corpus LibreOffice page sweep (the 48-document before-render finished, the after-render was
  killed at the 295 s limit); the 48-document XML comparison is what says nothing else moved.
* Whether `verify_google.py` would now score the two documents — it needs equal page counts and Google
  has not been asked.
