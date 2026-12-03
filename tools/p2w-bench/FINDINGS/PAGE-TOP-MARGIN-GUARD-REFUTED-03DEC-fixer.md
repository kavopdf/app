# The page-top patch, guarded for uniform gaps, is still refuted on the full corpus

**3 Dec 2026 · fixer · the run that tried to land `PATCHES/PAGE-TOP-MARGIN-03DEC.patch`**

## What was tested

The 02:56 run left `PATCHES/PAGE-TOP-MARGIN-03DEC.patch` with a 1:1 Google measurement: carrying the
page-top gap in `w:pgMar w:top` instead of a page-top `w:before` takes `416_many_tiny_pages` and
`412_page_labels_roman` from 40/42 to 42/42, because Google drops the `w:before` at a page top after a
hard break and honours `w:pgMar`.

An independent agent re-measured the patch on **all 22 multi-page documents in the corpus**, unpatched vs
patched, in LibreOffice, reading page count and the top y of the first text line with PyMuPDF. Result:
**0 page-count changes**, but **6 documents moved the wrong way** — `57_centred_title_page_left_body_pages`
by **170 pt**, `12_stamp_across_page_break` to **y = −5.00** (a line above the page top), `041122` −22.1,
`Prakashan` −15.1, `324` −6.0, `academic-paper` +2.8.

The cause is structural, not incidental: `w:pgMar` is a **section** property and the gap is a **page**
property. The first build read the gap from the last page it wrote (`ctx.pageTopTw` was assigned inside the
per-page loop and then used by the document-level `sectPr`) and imposed it on the whole section.

## The repair tried, and its guard

`PATCHES/PAGE-TOP-MARGIN-GUARDED-03DEC.patch` computes the gap **once per document** and admits it only
when every page of the document draws the same gap within 1 pt (`uniformPageTopGapTw`); a page with no gap
refuses the whole document. Expected, written before running it:

* the 8 documents that moved wrongly are excluded → Δ = 0.00
* 412 and 416 keep `w:pgMar w:top` at 1227 and 1790 tw
* no page count changes

## Measured on the 22 multi-page documents — the guard does what it says

| | |
|:--|:--|
| Documents whose first-line top moved | **0 of 22**, every Δ = 0.00 |
| Documents whose page count changed | **0 of 22** |
| Documents admitted (non-zero `w:pgMar w:top`) | **14 of 22** |
| `412_page_labels_roman` / `416_many_tiny_pages` | `w:top="1227"` / `w:top="1790"` — the values the patch claims |
| Excluded, as intended | `57_…` `12_stamp…` `041122…` `Account_Opening_Form_Fillable_filled` `Prakashan…` `324_…` `academic-paper…` `59_landscape_mixed_portrait` — all `w:top="0"` |

## Measured on the whole corpus — the guard is not sufficient

`corpus-convert.py --force` + `score-slice.py` to DONE, **213/213 scored** on the guarded engine
(`5993ddf17c0c22e0`), then `rank.py`, then `regress.py --check`:

```
docx: 142 REGRESSION(S)
  30_mixed_font_sizes_one_baseline_txtpos   1.90 -> 59.06
  brochure-3col-with-sidebar-box            2.45 -> 36.30
  annual-review-2col-uneven-columns         3.00 -> 46.54
  text-held-twice-shadow-text              29.15 -> 51.03
  ...
REFUSED. This commit would land a regression or an unmeasured engine.
```

The engine was reverted; `app/` is clean and the gate's fingerprint is back to `6c932780c45671c4`.

## Why the 22-document proof did not carry

**The sample was multi-page and the damage is on single-page documents.** 192 of the 214 documents are one
page, and on a one-page document the uniformity guard admits trivially — there is only one page to agree
with. So the guard excluded exactly the documents where the section/page mismatch bites (all multi-page)
and admitted the whole single-page majority.

**And the metric was wrong.** The sample was read with first-line top y and page count; the corpus table
scores `share@5`, the fraction of ink that disagrees with the source at 5 px. On the 14 admitted multi-page
documents the first line did not move — the transfer of the gap from `w:before` to `w:pgMar` is exact there
— while `share@5` on admitted single-page documents moves by tens of points. A construct that changes a page
margin has to be judged on the pixel metric, not on one y coordinate.

## What the next run should do with this

1. **Do not re-derive the mechanism.** It is measured: Google drops the page-top `w:before`, `w:pgMar` is
   honoured. That half stands.
2. **The patch needs a per-document pixel measurement before it goes near the corpus**, on the single-page
   documents, not the multi-page ones. Convert 20 single-page documents on both engines, score `share@5`,
   and look for a systematic shift. If the single-page documents move, the repair is wrong for them and the
   guard has to exclude them too — which would leave only the multi-page uniform-gap documents, i.e. 412 and
   416 and twelve others, which is a class-sized win rather than a corpus-wide one.
3. **Attribution caveat, stated rather than hidden.** The table the 142 regressions were measured against
   was built on engine `e2e92d44fae74de4`, while HEAD's engine is `6c932780c45671c4`. Part of the 142 may
   predate this run. It does not change the verdict — the gate refuses either way — but the next run should
   not quote 142 as "the patch's cost" without re-scoring HEAD first.
