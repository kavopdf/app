# Google drops the page-top gap on every page after a break, and the section top margin restores it

**03 Dec 2026 · fixer · engine e2e92d44fae74de4 · 5 documents measured through the real Google Drive loop**

## The defect, measured 1:1

`DocxWriter` places the first line of every page with a `w:before` gap on that line's paragraph.
`google_safe.py` has known since 24 Nov that Google drops `w:before` at a page top after a hard
break (`w:before-after-pagebreak`, "55.15 pt asked, 0.33 rendered"). This run measured what that
costs a document, on two documents, and the two numbers agree to half a point:

| document | gap asked, `w:before` | Google, measured | lost |
|:--|--:|--:|--:|
| `416_many_tiny_pages` (299 breaks, all `before="1790"`) | 1790 tw = **89.50 pt** | `med_dy` **−87.25 pt** on pages 1–299, page 0 at **+2.25** | 89.50 |
| `412_page_labels_roman` (4 breaks, all `before="1227"`) | 1227 tw = **61.35 pt** | `med_dy` **−61.0 pt** on pages 1–4, page 0 clean | 61.35 |

`89.50 − 87.25 = 2.25`, which is exactly page 0's own residual: **Google drops the entire gap**,
not part of it. Page 0 is unaffected because the gap there is on the first body paragraph, which
has no preceding break.

Both documents then fail `18_displacement` (a whole-page shift) and `27_text_off_page` (content
pushed above the sheet edge) — two checks, one cause. `416` had 299 of 300 pages bad.

## Three candidate repairs, two refuted, one works

Measured by hand-editing the shipped `.docx` and pushing it through
create → export → `verify_google.py --docx`, plus a `soffice` render of the same bytes so the
LibreOffice leg is judged on the same document.

**(A) Move the break inside the next paragraph.** Emit the first text paragraph with
`<w:br w:type="page"/>` as its first run and keep its `w:before`. Result: `med_dy` −87.25 →
**−87.29**. Google still drops the before. **Refuted.**

**(B) A flow spacer line at the page top.** Zero the before-gap and emit an empty paragraph with
`w:line="240" w:lineRule="auto"` and `w:sz` chosen so its line box is the gap. Google:
−87.25 → **+7.97** at `sz=156`, then **+2.25 with `n_out=0`** at `sz=146`, i.e.
**42/42 PASS**. It works in Google — and it is **not usable**, because LibreOffice collapses the
spacer: the same bytes render `med_dy` **−71.69** on pages 1–299. A fix that takes Google to 42/42
and LibreOffice to −71.7 is refused by non-negotiable 3, correctly. The Google/LibreOffice ratio
for an auto line is 1.2236 vs 1.15, so no single `w:sz` serves both.

**(C) The section top margin — KEPT AS THE RECIPE, NOT LANDED.** Set
`<w:pgMar w:top="<gap tw>">` on the section and zero the `w:before` on every page's first line.
Measured on `416_many_tiny_pages`:

| renderer | every page, `med_dy` | `n_out` | verdict |
|:--|--:|--:|:--|
| Google Docs | **+2.25** | **0** | **42/42 PASS** (was 40/42) |
| LibreOffice | **+2.81** | **0** | unchanged from the shipped page-0 residual |

Both renderers honour `w:pgMar` and both are uniform across all 300 pages. This is the construct
that satisfies both legs.

## The engine patch was built and measured, then reverted to a patch file

The three edits below were made, the engine built in 36 s, and the two documents converted by
`ConvertOne` and put through the real Drive loop. Both came out **42/42 PASS**, from 40/42:

| document | HEAD | patched engine, Google | every page |
|:--|:--|:--|:--|
| `416_many_tiny_pages` | 40/42 | **42/42 PASS** | `med_dy +2.25`, `n_out 0` on all 300 |
| `412_page_labels_roman` | 40/42 | **42/42 PASS** | `med_dy +2.32`, `n_out 0` on all 5 |

The patch is `PATCHES/PAGE-TOP-MARGIN-03DEC.patch` (169 lines, `git apply` it). It was reverted
because `regress.py --check` refuses it for the right reason: the engine fingerprint moved, so the
LibreOffice table and the `.txt` table both have to be re-measured and re-stamped, and the pod-prep
sequence for that is `score-slice.py` to DONE (~43 min) plus `restamp_txt.py --run --apply`. This
slot had ~35 min left when the patch was finished, so landing it would have meant committing an
unmeasured engine. Non-negotiable 2 says that is not a pass, and the gate agreed.

**A next run lands this in ~50 min**: apply the patch, `corpus-convert.py --force`, `score-slice.py`
to DONE, `rank.py`, `regress.py --stamp --only docx`, `restamp_txt.py --run --apply`, then
`regress.py --check`. Then collect the two Google results above into `benchmarks/gverify/` on the
new engine.

## The three edits, as applied

`ctx.budgetTw` is `pageHeight − PAGE_ROUNDING_TW` (DocxWriter.java:1178) and knows nothing about
`w:pgMar`. Adding a top margin without subtracting it from the budget leaves the flow 89.5 pt
taller than the sheet in every renderer that honours the margin — a page-count regression on
documents that are already fragile. The landing is three edits, in this order:

1. compute `G` = the top gap of page 0 (`first.y − LINE_BASE·linePt`, the same expression the
   `ctx.newPage` branch at DocxWriter.java:3638 already computes);
2. `ctx.budgetTw = ph·20 − G − PAGE_ROUNDING_TW`, and `w:pgMar w:top="G"` in `sectPrXml`;
3. zero the `beforeTw` the `newPage` branch sets, in BOTH writers — DocxWriter.java:3638 (flow)
   and DocxWriter.java:4521 (`flowFromBox`).

A page whose own top gap differs from `G` will then be off by the difference. That is still a
strict improvement on being off by the whole gap, and the per-page residual is what
`resync`/`fitPage` already handle. Sections that close mid-document (DocxWriter.java:1134) get
their own `sectPr` and can carry their own `G`.

## What would refute this

1. A document whose top gap is NOT uniform across pages. Then one `G` cannot serve all pages and
   the repair needs a section per page — which is a much larger change. Check the corpus for
   per-page variance in the first-line gap before landing.
2. `412_page_labels_roman` was predicted from its `w:before` value but **not** put through the
   margin probe. It is the second witness; run it before believing the generalisation.
3. Any document whose page is already exactly full: 89.5 pt of margin removed from the budget
   could push its last line to a new page. `regress.py --check`'s page-count leg is the test.

## Side finding, unrelated and unfixed

`w:before` is dropped at a page top but honoured on the first body paragraph. So the engine's
current placement is right on page 0 and wrong on every page after it — the defect is
page-number-dependent, which is why it hides on one-page documents and why the classes it lands in
(`18_displacement`, `27_text_off_page`) looked like two unrelated failures.
