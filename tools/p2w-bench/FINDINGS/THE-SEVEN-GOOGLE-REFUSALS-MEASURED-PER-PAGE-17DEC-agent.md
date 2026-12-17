# Why seven .docx render at more pages in Google Docs than the source PDF

**Engine measured:** `cc26032089ec6e51` (the engine in the tree, `tools/p2w-bench/txt/ENGINE-STAMP.json`), HEAD `be99a2e`.
**Nothing in the repository was changed.** The clone at `/scratch/work/CS` was read, built and converted in place;
`git status --porcelain` is empty at the end of the run (the one file a build script touched, `TRACE.md`, was restored).

## How the numbers below were produced (not copied from the old census)

1. `bash tools/p2w-bench/corpus-fetch.sh` -> 244 PDFs, 0 missing.
2. `bash tools/p2w-bench/build-engine.sh` -> engine built.
3. `python3 tools/p2w-bench/corpus-convert.py --ensure -j 6` -> 244 converted on `cc26032089ec6e51` in 1.7 min.
   The 7 current-engine `.docx` are content-identical (`gpage.content_sha256`) to the release assets of
   `p2w-relay17dec-full244`, i.e. the bytes Google measured on 17 Dec.
4. Each of the 7 was pushed through Drive (`UPLOAD_FROM_URL` -> `COPY_FILE_ADVANCED` to a Google Doc ->
   `EXPORT_GOOGLE_WORKSPACE_FILE` as PDF), the export kept locally, and the extra pages censused with PyMuPDF
   using `gverify.py`'s own `_page_census` definition (words / non-space chars / `get_drawings` / `get_images`).
   The Drive files were deleted afterwards.
5. LibreOffice (`soffice --headless`) on the same 7 `.docx`: **9 / 1 / 9 / 10 / 1 / 1 / 1** — exactly the source
   counts. The overflow is Google-specific, not a broken document.

The re-derived census reproduces `tools/p2w-bench/PAGE-COUNT-REFUSALS.json` field for field (that census was
right about *what* is on the extra pages; only its engine stamp was old), and the page counts reproduce the
17 Dec re-measurement: 12 / 2 / 12 / 12 / 2 / 2 / 2.

## The table

| # | document | want | got | extra | dominant content on the extra page(s) |
|---|---|---:|---:|---:|---|
| 1 | 041122-Account_Opening_Form | 9 | 12 | +3 | p10: 143 w / 624 c / 5 d / 0 i — the "(2) In case of a transaction…" notes block of source p8. p11: 125 w / 259 c / 142 d / 665 i — the whole "Details of Related Person" page (source p9). p12: 0 w / 0 c / 1 d / 15 i — nothing but the 15 rule/underline text boxes of the trailing carrier paragraph. |
| 2 | 330_cad_drawing_sheet | 1 | 2 | +1 | p2: 0 w / 0 c / 1 d / 1 i — the page frame plus one 352x8 px image: the floating text box "ALL DIMENSIONS IN MILLIMETRES UNLESS NOTED…", drawn at y 575.8–582.6 (its page-relative offset, unchanged). |
| 3 | Account_Opening_Form_Fillable_filled | 9 | 12 | +3 | p10/p11/p12 identical, field for field, to document 1 (143/624/5/0 · 125/259/142/665 · 0/0/1/15). |
| 4 | Prakashan_Print_Fidelity_Handbook | 10 | 12 | +2 | p11: 170 w / 852 c / 27 d / 19 i — all of section 08 "Forms, seals and colophon" (source p10). p12: 0 w / 0 c / 1 d / 22 i — the colophon carrier's shapes only: the seal/logo pictures at y 267–549 and the rules at y 683–827. |
| 5 | eq-matrix-05 | 1 | 2 | +1 | p2: 49 w / 53 c / 1 d / 17 i — the determinant expansion `det M = 1·|…| − 2·|…| + 3·|…| . (5)`, flowed at the top of the page (y 89–194). |
| 6 | itr-computation-with-slab-table | 1 | 2 | +1 | p2: 24 w / 118 c / 7 d / 0 i — the last two rows of table 3 ("Less: advance tax paid", "Balance tax payable / (refundable) 13,427.20") plus the footer line "Computation prepared on 12 August 2026 · AY 2027-28 … Page 1 of 1". |
| 7 | script-devanagari-heavy-08 | 1 | 2 | +1 | p2: 13 w / 61 c / 1 d / 0 i — the single closing paragraph "अभ्यास: उपर्युक्त शब्दों को तीन बार लिखिए और प्रत्येक का एक वाक्य बनाइए।" |

## Per document: the construct that pushes the overflow

**1 & 3 — 041122-Account_Opening_Form and Account_Opening_Form_Fillable_filled (9 -> 12).**
The two `.docx` are the same form: their extracted text is identical except for the values typed into the
fillable variant (first difference at character 9198, `12/D01/2D000` against `DDMMYYYY`), and their extra pages
census to the same four numbers on all three pages. The break is a table: body child 415, the 30-row identity-
document table of source p8, is `tblLayout=fixed` with `tblCellMar` all zero, every row `trHeight atLeast`
320–540 tw and `cantSplit`. The source sets those rows on a 16.0 pt pitch; Google sets them on 16.5–17.0 pt, and
the table's bottom edge moves from y 706.0 to y 733.0 (**+27.0 pt**). The notes block that follows — eight
paragraphs of `w:line="24" w:lineRule="exact"` with the leading carried in `w:before="188"` — needs 115 pt in
Google's render (measured on p10, y 4.8–119.4). 733 + 115 = 848 > 842: the notes go to p10, and every later page
shifts by one, so source p9 lands on p11. The third page is a second, separate construct: body child 428, the
document's last paragraph, is `w:line="1" w:lineRule="exact" w:before="0"` carrying **15 anchored text boxes**
(the rule/underline shapes). It is pushed to a fresh page and Google draws its shapes at their page-relative
offsets there — p12 carries 15 images at y 636.7–794.4 and **zero characters**.

**2 — 330_cad_drawing_sheet (1 -> 2).**
Landscape sheet, `pgSz 11906`, margins all 0 except `top=395`, so the text area is y 19.75–595.3 (575.5 pt tall).
The title block (body child 9, 8 rows, `trHeight atLeast`, 2290 tw declared = 114.5 pt) is rendered by Google
168.8 pt tall (y 422.0–590.8) against 116.5 pt in the source, i.e. **+52 pt**, and its last row "CHECKED BY
R. IYER" sits at y 580.7–590.8 — already past the text-area bottom of 575.5. The document's last body child
(10) is a `w:line="1" exact` carrier holding one anchor at `positionV relativeFrom="page"` y = **576.2 pt**, extent
6.3 pt, bottom edge **582.5 pt — inside the bottom margin, below the text area**. Google keeps the shape's
coordinates exactly (p2: 575.8–582.6) but draws it on page 2, because by the time the carrier is reached the flow
has no room left on page 1. This is the cleanest "one shape, one blank sheet" case: p2 has 0 characters.

**4 — Prakashan_Print_Fidelity_Handbook (10 -> 12).**
Section 08 opens at body child 135 (`w:before="663"`, a 7-anchor carrier). On that page the engine emits two
separate two-column tables where the source had one four-column row: table 9 is 6843 tw (342.1 pt) and table 10
is 7347 tw (367.4 pt) — 709.5 pt of table that cannot sit side by side on a 596 pt sheet, so both LibreOffice and
Google stack them. That stacking costs about **+122 pt** on the page (source: "RECORD OF ISSUE" y 144.0 ->
"DATE OF ISSUE" y 162.0, 18 pt apart; Google: y 117.5 -> y 257.5, 140 pt apart). Google's p10 then ends at
y 663.4 with 179 pt of the sheet unused, section 08 does not fit in what is left, and the whole section moves to
p11 — whose rows run to y 813.7 (the source's last row is at 657.0). The second extra page is the trailing
carrier: body child 151 is `w:line="1" exact` with **22 anchors (17 text boxes + 5 pictures)**, and p12 carries
only those shapes (0 characters), at their page offsets.

**5 — eq-matrix-05 (1 -> 2).**
This document has no flow at all in the ordinary sense: 36 anchored shapes, **35 of them `wps:txbx` text boxes**,
hung on four `w:line="1" exact` carrier paragraphs (children 0, 20, 23, 26), each shape carrying its own
`positionH`/`positionV relativeFrom="page"` offset. LibreOffice honours those offsets and the sheet fits. Google
**imports a text box's text as flowing text** and loses the offset: on p1 the source's compact 2x2 matrix becomes
a vertical stack (`a` y 184, `11 a` 195, `12` 218, `A = (1)` 233, `a` 254, `21 a` 265, `22` 289), and the page is
full at y 801. The last carrier (child 26, **17 anchors**, offsets 446.3–487.7 pt) therefore lands on p2 — and
unlike documents 1–4 it is *not* drawn at its offsets there: its text is flowed from the top of the page
(y 89.4–193.8). The determinant expansion and equation (5) are the whole of p2.

**6 — itr-computation-with-slab-table (1 -> 2).**
A one-page statement built of four tables (5, 7, 20 and 9 rows), every row `trHeight atLeast` (343–363 tw in
table 3) and `cantSplit`. The engine's own model says the sheet is 802.5 pt of content in an 822.5 pt text area —
**20.1 pt of slack**. Google's rows come out taller: the drift is monotonic down the page (‑7.9 pt at the top,
+9.6 pt at "Gross total income", +16.8 pt at "Less: deductions under Chapter VI-A", **+26.2 pt at "Less: tax
deducted at source by employer"**, y 798.0 -> 824.2). That exceeds the 20.1 pt of slack, and because no row may
split, the last two rows and the footer paragraph move to p2 as a block. No single row is mis-set; the overflow is
the accumulated excess of ~45 rows against a 20 pt margin.

**7 — script-devanagari-heavy-08 (1 -> 2).**
Thirteen body paragraphs, every one `w:line="13" w:lineRule="exact"` (0.65 pt) with the real leading carried in
`w:before` (358–1015 tw) and the run at `w:sz` 22–23 (11–11.5 pt). The engine's model therefore believes the
sheet holds 573.0 pt of a 775.4 pt text area — **202.3 pt of slack**. Google does not honour an exact line height
that is smaller than the glyph box: it charges its own line (≈1.18 em ≈ 13 pt) and keeps `w:before`, so each line
grows by ≈12.4 pt. Measured cumulative drift down the sheet: +8.7 pt at the header, +42.4 pt at the second
paragraph, **+199.0 pt at the last table row** — against 202.3 pt of modelled slack. The single closing paragraph
(the only thing on p2) is what is left over.

**Do the two forms share one rule?** Yes. Same form (identical text but for the filled-in field values), identical
extra-page census (143/624/5/0 · 125/259/142/665 · 0/0/1/15), and the same two constructs at the same body
children: the fixed-layout `cantSplit` item table that grows +27 pt, and the 15-anchor `w:line="1"` carrier at
child 428. One rule explains both; there is no second mechanism hiding in the fillable variant.

## Ranked general engine rules

Ranked by how many of the 7 a change to that rule alone would clear, with the evidence for the rank. "Clears"
means the Google page count becomes the source count; "reduces" means one extra page goes away but the document
still refuses.

**1. A paragraph whose declared line box is far smaller than the run it holds — `w:lineRule="exact"` with
`w:line` at 1 twip (carrier) or at 13–24 twips for an 11–12 pt run, with the leading parked in `w:before`.**
Google charges its own line box and keeps `w:before`, so the engine's page-fill model is short by
(font line box − `w:line`) on every such line. Evidence: document 7 consumes its 202.3 pt of slack with 199.0 pt
of measured drift and spills exactly one line; the notes block of documents 1/3 is the same construct at
`line=24`; the trailing carrier of 1/3/4/2 is the extreme case at `line=1`. Present in **7 of 7** documents
(`line="1"` paragraphs: 41 in eq-matrix, 25 in itr, 11 in the cad sheet; in the devanagari sheet the same rule is
written as `line="13"` on all 32 paragraphs, for an 11 pt run). Alone it clears document 7 and is
the largest single contributor to 1, 3 and 4.

**2. The fit model itself: the engine paginates on the heights it *declared* (`w:before + w:line` per paragraph,
`trHeight` per row) and never on what a renderer charges.**
The four one-page documents are 20.1 pt (itr), 202.3 pt (deva), 76.7 pt (cad) and 421.1 pt (eq) inside their own
model, and every one of them still overflows. This is the rule that makes rule 1 fatal rather than cosmetic: with
a per-line excess term in the model, deva and itr would have been paginated by the engine itself. Evidence: the
declared-flow vs available-height numbers above, and the fact that LibreOffice — which honours `lineRule="exact"`
literally — renders all 7 at the source count.

**3. Tables: `tblLayout=fixed`, `tblCellMar` all zero, `trHeight atLeast`, `cantSplit` on every row.**
Google's row box is taller than the declared `atLeast` value and a `cantSplit` row cannot be divided, so the
overflow is always whole rows moving as a block. Evidence: document 6 (+26.2 pt drift against 20.1 pt slack, the
last two rows move together), documents 1/3 (+27 pt on the 30-row table, which is exactly what stops the notes
block fitting: 733 + 115 > 842), document 4 (+122 pt where two tables the source had side by side are stacked).
Alone it clears document 6 and removes the first extra page of 1, 3 and 4; it is half of 1/3 and of 4.

**4. A trailing carrier paragraph — `w:line="1" exact`, `w:before="0"`, holding N page-anchored shapes — that
Google pushes to a fresh page and draws its shapes on at their page-relative offsets, producing an otherwise
blank sheet.**
Evidence: document 2's p2 (0 characters, one 352x8 image at y 575.8–582.6 = the anchor's own offset), documents
1/3's p12 (0 characters, 15 images at y 636.7–794.4), document 4's p12 (0 characters, pictures at y 267–549 and
rules at 683–827). This is the rule that manufactures the "empty extra page" signature: 4 of the 9 extra pages
across the 7 hold no text at all. Alone it clears document 2 (its only extra page) and removes one page from each
of 1, 3 and 4.

**5. Text boxes that carry real glyphs (`wps:txbx` with text) are flattened into flow by Google; only pictures
and border-only shapes keep their offsets.**
Evidence: eq-matrix's 35 text boxes lose their `positionV` (offset 446.3–487.7 pt -> rendered at y 89.4–193.8 on
p2), while the border-only boxes of documents 1/3 (p12, y 636.7–794.4) and the pictures of document 4 (p12,
y 267–549) keep theirs exactly. This is the only rule that clears document 5; it clears 1 of 7 and is invisible
in the other six because their text boxes are rules, not type.

**6. A shape anchored in the bottom margin — `positionV relativeFrom="page"` with
y + extent below the text-area bottom — is moved to the next page instead of being allowed to sit in the margin.**
Evidence: document 2 alone (y 576.2 + 6.3 = 582.5 against a text-area bottom of 575.5). It clears 1 of 7 and is a
special case of 4, not an independent rule; it is listed separately only because the sheet in question is
landscape with a 20 pt top margin, which is what makes the 0.7 pt overshoot possible.

**What the ranking implies.** No single rule clears more than two of the seven on its own. Rules 1+2 together
(the model, not the construct) clear 7 and 6 outright and remove one page each from 1, 3 and 4 — and once the
page-8 shift is gone the trailing carrier of 1/3 has room again, so 1 and 3 come back to 9 as a consequence of
the same change. Rules 1+2+3 therefore clear six of seven, and rule 5 (or 4) is what is left for eq-matrix.
That projection for 1/3 is an inference from the measured room on the page, not a measured result: nothing was
patched in this run.

## Not determined

* Whether Google's per-line excess is exactly 1.18 em for these faces. The 1.18 figure is the repository's own
  constant; what is measured here is the *total* drift per document (199.0 pt over 13 paragraphs and 7 table
  rows in deva), which is consistent with ≈12.4 pt per line at `w:sz` 22–23 but does not isolate the constant.
* Why Google's title block in document 2 grows 52 pt while its row pitch in the source is uniform 16 pt — the
  block is re-distributed (one row moves up 26.8 pt, the lower rows down 15.4 pt), and the per-row cause inside
  that block was not isolated.
* Whether clearing rules 1+2 would leave documents 1/3 at exactly 9 pages rather than 10. The measured room
  suggests yes (the carrier would return to the same sheet), but it was not measured by patching.

---

## Added by the 13:35 relay run: what the ENGINE's own Google model says about each of the seven

The census above is what Google does. This is what the writer believes it will do, measured with
`-Dp2w.debugGaps=1 -Dp2w.debugFlow=1` on `cc26032089ec6e51`, `ConvertOne`, one document at a time.
`over` is `written + googleExtraTw - pageBudgetTw` in twips, i.e. the engine's own prediction of
how far the page runs past the sheet in Google. Negative means the model says the page FITS.

| document | worst `over` on a page | verdict of the model | Google's actual |
|---|---:|---|---|
| itr-computation-with-slab-table | **+1111** | knows it overflows | 2 sheets for 1 |
| 041122-Account_Opening_Form | +17983 (p1), +14732 (p4), +23790 (p5) | knows it overflows | 12 for 9 |
| Account_Opening_Form_Fillable_filled | +16276 (p1), +13795 (p2), +23790 (p5) | knows it overflows | 12 for 9 |
| 330_cad_drawing_sheet | **-765** (38 pt of slack) | says it fits | 2 for 1 |
| eq-matrix-05 | **-3829** (191 pt of slack) | says it fits | 2 for 1 |
| script-devanagari-heavy-08 | **-1328** (66 pt of slack) | says it fits | 2 for 1 |
| Prakashan_Print_Fidelity_Handbook | -5557 (p1) … +7292 (p7), +1000 (p8) | fits on most pages | 12 for 10 |

**This is the finding that decides the next run's approach.** For four of the seven the writer's
Google model says the page has 38 to 191 pt of room and Google still adds a sheet, so no arm that
pays a modelled debt can ever fire on them: there is no modelled debt. Those four are the constructs
in the ranked list above - a page-positioned shape in a trailing carrier paragraph, and text-box
text that Google flattens into the flow. The other three the model already knows are over, and they
are over by more than `EVEN_SHAVE_MAX_TW` (1200 tw) on the pages that matter.

`script-devanagari-heavy-08` is the one clean case of a model that is simply too optimistic: 13
paragraphs written `w:line="13" w:lineRule="exact"` with the whole pitch in `w:before`, at
`w:sz` 22-23, and `GOOGLE_LINE_EM` is a flat 1.18 for every face. The Devanagari substitute face
lays about 1.7 em, the same figure `loFaceEm` already carries for `NotoSansDevanagari` on the
LibreOffice side (1.3036 there, and the Arabic case in the code's own comment reads 1.73 em). **The
Google arm has no face table and the LibreOffice arm does.** That asymmetry is the defect, and it is
the one change in this area that is both general and scoped: a measured-face table with the current
1.18 as the fallback leaves every unmeasured face byte-identical, so its blast radius is the
documents in the faces that are actually measured - not the corpus.

Do not tune `EVEN_SHAVE_STEP_TW` to reach these. Attempt 120 (this run) raised it 128 -> 160 and
removed the `carriesRtlText` scope: 25 pages fired instead of 2, 21 of them on documents that are not
refused, and not one of the seven lost the sheet Google adds. The debt on the pages that matter is
either absent from the model or larger than any per-gap move the cap permits.

---

## The release patch, and the one thing to do differently when testing it

`round.py --release-dead-fixer` landed this run (`7f2562409`). When you test it, drive it against a
**copy** of `ROUND.json` / `RUN.json`, not the live pair. The first attempt here monkeypatched
`round.load()` and left `save()` writing to the real files, so the test released the slot the run
was holding: `RUN.json` was archived as a 15.5-minute killed run, `fixer_started` was re-stamped to
a time after the last beat, and `RUN-HISTORY.json` gained a row describing a run that had not
ended. All three were put back from `TIMELINE.jsonl`, whose `claim` event at 13:35:23 is the
authority. A test that writes is not a test, it is a rehearsal on the live system.
