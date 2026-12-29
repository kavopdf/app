# 18_displacement — the four anchor-free documents the box-exact construct did not move

**29 Dec 2026 · research agent · read-only on `github.com/kavopdf/app` @ `429b6ff`
("attempt: 18_displacement -> kept (3 of 244)") · engine `315bbe2480f682a8`**

Documents: `362_price_list_dense`, `413_tagged_pdf_actualtext`, `414_transparency_softmask`,
`417_rotate180_and_mirrored`. All four fail `18_displacement` **alone** (41/42) and all four carry
no `wp:anchor`, so the construct's document scope admits them.

**Answer in one line.** The construct never runs on them: it lives in the *auto* branch of
`spacing()`, and in three of the four the auto branch is never entered (`auto == false`, the
hairline-exact branch is taken), while in the fourth (`362`) it is entered for two 11 pt / 6.5 pt
DejaVuSans paragraphs only — the 255 failing runs sit in table cells at 5.8 pt, where the call
sites pass `boxExact=false` literally. The face is never DejaVuSerif and the sizes are never
≥ 9.5 pt on any failing run. The lever that the arithmetic does support for 413/414/417 is the
plain **auto line box** (`w:line="240" lineRule="auto"`, `before' = (before+line) − 1.15·size`,
`w:pgMar/@w:top − (1.15·size − line)`), which I built and measured as bytes; for 362 no lever
visible from this construct — its residual is a 7.67 pt *block* offset of a table whose row pitch
is already pinned exact by `w:trHeight`.

---

## 0. What was measured, and how

* Corpus PDFs fetched from the `corpus-v1` release assets into `/scratch/work/p2w/corpus`
  (244 PDFs), engine built by `tools/p2w-bench/build-engine.sh`.
* The four `.docx` were built by `corpus-convert.py:convert_one` (the same path the corpus uses,
  including the five post-passes) into `/scratch/work/p2w/out/`.
* **Provenance check** — sha256 of the built `word/document.xml` equals the `docxml` recorded in
  `benchmarks/gverify/<stem>.json` for all four:

| document | built docxml (sha256, 12) | gverify `docxml` | equal | `wp:anchor` count |
|---|---|---|---|---|
| 362_price_list_dense | `60d2350525d2` | `60d2350525d2` | yes | 0 |
| 413_tagged_pdf_actualtext | `a6bb26c527e5` | `a6bb26c527e5` | yes | 0 |
| 414_transparency_softmask | `4293d5b0277a` | `4293d5b0277a` | yes | 0 |
| 417_rotate180_and_mirrored | `7e38dd93fc07` | `7e38dd93fc07` | yes | 0 |

  Note: the *committed* `tools/engine-verify/--help/417_rotate180_and_mirrored.docx` is stale
  (`df0a40d03762…`) — the numbers below come from the rebuilt bytes, which match the store's
  `docxml`.
* The `benchmarks/gverify/<stem>.json` records for these four are stamped `engine
  dc5072e4a11656a6`, `at 2026-12-27` — they were not re-measured after attempt 55. Since their
  `docxml` is byte-identical to the HEAD build, the numbers still describe the current bytes.
* Ancillary measurements, all on this pod, none through Drive/gcheck: `fitz` on the source PDFs,
  `lxml` on the built `word/document.xml`, the engine run with `-Dp2w.debugFlow=1` to record
  whether `AUTOPAGE` fires, and one build of the same four documents with
  `P2W_PROPS=-Dp2w.lineRule=auto` (`/scratch/work/p2w/out-auto`) and `=autoflow`.

## 1. The construct, as the tree holds it

`DocxWriter.java`:

* `boxExactArm() = boxExactOn() && boxExactDocOk && LINE_MODE == 0` (line 401) — `LINE_MODE` is
  0 for the default `p2w.lineRule=exact`. `boxExactDocOk` is set in `write()` (line 2145) when the
  first pass's own bytes contain no `wp:anchor`: **true for all four**.
* `boxExactFace(p,size)` (line 405): `size >= 9.5f` **and** the tallest run's `faceName(f)` is
  `"DejaVuSerif"`.
* `spacing(...)` (line 421): the box-exact block sits at line 447, **inside the `auto` branch**
  (`if (boxExact && !widgetAuto())`). `auto` is `autoFlowLines() || ctx.autoPage`, and at
  `LINE_MODE == 0`, `autoFlowLines() == widgetAuto()` = `docWidgets > 0 && docSourcePages == 1`.
  `docWidgets` counts `PDAnnotationWidget` annotations; all four PDFs have **0 annotations**
  (`fitz`), so `widgetAuto()` is false and the only way into the auto branch is `ctx.autoPage`,
  which is set only when a page is rewritten because Google's flow exceeds the sheet.
* The two **cell** call sites pass the box-exact flag as a literal `false`
  (`spacing(cellBeforeTw, cellBoxTw, cellSz, autoCellBoxes(), false, false)`, lines 11408 and
  11778), and `autoCellBoxes() = LINE_MODE == 2` → false at HEAD.

**Corpus-wide check of the predicate.** Of the 16 anchor-free documents, the construct actually
fires on **86 paragraphs in 3 documents** — 310_court_judgment (22), 313_power_of_attorney (30),
321_auditors_report (34) — every one of them DejaVuSerif at 10 / 11 / 13 / 9.5 pt (identified by
`w:line ≈ 24.286·size`, the attempt-55 formula `(1.2002 + (1.1641−1.15))·size·20`). The other 13
anchor-free documents, the four here included, have **0** box-exact paragraphs. That is exactly
the "3 of 244 moved" the ledger records.

---

## 2. `362_price_list_dense`

### (a) Paragraph faces and sizes in the built .docx

263 paragraphs: **261 `lineRule="exact"` + 2 `lineRule="auto"`**. Structure: 3 flow paragraphs
(`<w:body>` children) and one 29-row `<w:tbl>`.

| where | count | docx face (`w:rFonts`) | docx `w:sz` (pt) | source face / size (PDF) | spacing |
|---|---:|---|---|---|---|
| table cell, data rows | 168 | DejaVuSans | 5.5 (`w:sz 11`) | DejaVuSans 5.8 | `before=31 line=137 exact` |
| table cell, data rows | 84 | DejaVuSansMono | 5.5 | DejaVuSansMono 5.8 | `before=31 line=137 exact` |
| table cell, header row | 3 | DejaVuSans | 7.0 (`w:sz 14`) | DejaVuSans-Bold 7.0 | `before=75 line=165 exact` |
| table cell, empty spacers | 6 | — | 1.0 (paragraph mark) | — | `before=0 line=1 exact` |
| flow, paragraph 0 | 1 | DejaVuSans | 11.0 | DejaVuSans-Bold 11.0 | `before=0 line=240 auto` |
| flow, paragraph 1 | 1 | DejaVuSans | 6.5 | DejaVuSans 6.5 | `before=90 line=240 auto` |
| flow, spacer above the table | 1 | — (empty) | 1.0 | — | `before=212 line=92 exact` |

Row heights are pinned: `w:trHeight` 240 tw = 12.0 pt (row 0, `atLeast`) and 168 tw = 8.4 pt
(rows 1–28, `atLeast`) — equal to the source pitch (74.0 → 86.0 → 94.4 …).

### (b) The predicate is false — on three independent counts

1. **Face.** The tallest run of every paragraph is DejaVuSans / DejaVuSansMono (source:
   DejaVuSans, DejaVuSansMono, DejaVuSans-Bold). `boxExactFace` requires `DejaVuSerif` → false.
2. **Size.** The failing runs are 5.8 pt and 7.0 pt; the threshold is 9.5 pt. The only two
   paragraphs that are in the auto branch are 11.0 pt (face false) and 6.5 pt (size false).
3. **Branch.** All 255 failing runs are **table-cell** paragraphs. The cell call sites pass
   `boxExact=false` literally and `autoCellBoxes()` is false at `LINE_MODE 0`, so the box-exact
   block is unreachable for them even if the face and size matched.
   (The document *is* in the auto branch for its two flow paragraphs — `-Dp2w.debugFlow=1` prints
   `AUTOPAGE exact=15920 google=16444 extra=524 budget=16836 auto=12332` — but those two are
   11.0 pt DejaVuSans and 6.5 pt DejaVuSans, neither of which passes the predicate.)

### (c) Measured store (`benchmarks/gverify/362_price_list_dense.json`)

`passed 41 / total 42`, `failed ["18_displacement"]`, `pages 1`, `runs_matched 258`
· **n_out = 255**, budget 13, `every_run_out false`
· **worst_pt = 11.12**, `worst_over_tolerance 4.54`
· `med_dy 7.7`, `worst_dy 11.1`, `med_dx −0.2`
· `out_runs` (top 40): 37 runs at **dy +7.67** (5.8 pt) and 3 runs at **dy +11.12** (7.0 pt:
  PACKAGING / HANDLING / SAFETY). `med_dy 7.7` equals the listed 7.67, so the population is a
  **uniform block offset, not a ramp** — consistent with `w:trHeight` pinning the row pitch to
  the source's 8.4 pt exactly.
· LibreOffice leg (`benchmarks/gverify-lo`, engine `315bbe2480f682a8`): **42/42, n_out 0**,
  `med_dy 0.6`, `worst_dy 3.9`, `23_line_pitch 8.4 → 8.4`.

### (d) Next construct, and the arithmetic

**The construct does not reach this document, and no arithmetic lever for it is visible from the
line box.** The residual is a constant +7.67 pt on the whole 29-row table (+11.12 on the 7.0 pt
header row, i.e. 3.45 pt more). Arithmetic that shows the line box is not the lever:

* The row pitch is already exact in Google: `trHeight` 168 tw = 8.4 pt = the source pitch
  (86.0 → 94.4), which is why every listed 5.8 pt run reads 7.67 and not a ramp.
* The model's within-row baseline is `before + 0.8·line` = 1.55 + 0.8×6.85 = 7.03 pt below the
  row top; Google's is `before + ascent·size` = 1.55 + 0.94×5.8 = 7.00 pt. They agree to 0.03 pt,
  so no per-paragraph term is available.
* The offset sits **above** the table, in the 1 pt empty spacer paragraph
  (`w:before=212`, `w:line=92`, `lineRule=exact`): model height 10.6 + 4.6 = 15.2 pt; the observed
  offset implies Google charges ≈ 22.7 pt (15.2 + 7.5 ≈ the measured 7.67). This is the same
  class already recorded in `ATTEMPTS.json` (22 Dec, 73_marksheet_subject_marks_grade: "Google
  charges the spacer paragraph a FIXED ~4.1 pt plus ~0.088 pt/twip" — the fit 4.1 + 0.088×212 =
  22.76 pt reproduces the 362 offset to 0.1 pt, and reproduced one of that note's three measured
  arms). It is a spacer-charge lever, not a line-box lever, and that attempt closed no document.
* The 3.45 pt gap between the header row (11.12) and the data rows (7.67) is **not** explained by
  the line-box arithmetic (header within-row: model 3.75 + 0.8×8.25 = 10.35 vs Google 3.75 + 0.94×7
  = 10.33) and is **not measured** here — it needs a Google render of the row heights.

---

## 3. `413_tagged_pdf_actualtext`

### (a) Paragraph faces and sizes

Two paragraphs, both `w:rFonts w:ascii="Arial"`, `w:sz 22` → **11.0 pt**; source face Helvetica
11.0 pt (baselines 102.00 and 142.00, pitch **40.00 pt**).

| para | text | face | size | `w:before` | `w:line` | rule |
|---:|---|---|---:|---:|---:|---|
| 0 | "Replacement text supplied by the ActualText key." | Arial | 11.0 | 0 | 13 | exact |
| 1 | "This second line has no ActualText and appears as written." | Arial | 11.0 | 787 | 13 | exact |

`w:pgMar/@w:top = 2030` tw = 101.50 pt (model baseline = 101.50 + 0.8×0.65 = 102.02 ✓ source 102.00).

### (b) The predicate is false

* `docWidgets = 0` (no annotations) and `-Dp2w.debugFlow=1` prints **no `AUTOPAGE` line** for this
  document → `ctx.autoPage` never true → `auto == false` → `spacing()` returns the hairline-exact
  branch at line 438 before the box-exact block is ever considered.
* Even if the auto branch were entered, `boxExactFace` is false: the tallest run is **Arial**, not
  DejaVuSerif (size 11.0 ≥ 9.5 would pass).

### (c) Measured store

`passed 41 / 42`, `failed ["18_displacement"]`, `pages 1`, `runs_matched 2`
· **n_out = 2**, budget 2, `every_run_out true` → the block-move clause fails the page
· **worst_pt = 21.82**, `worst_over_tolerance 5.67`
· `med_dy 15.8`, `med_dx −0.2`; `out_runs`: 21.82 (para 1) and 9.82 (para 0), both 11.0 pt
· LibreOffice leg: **42/42, n_out 0, worst_dy 0.1** — the exact construct is exact for LibreOffice.

### (d) Next construct, and the arithmetic

The whole fault is Google's line box, and the engine's own **auto line box** fixes it. Measured
byte deltas (built with `-Dp2w.lineRule=auto`):

| | HEAD (exact) | auto construct |
|---|---:|---:|
| `w:pgMar/@w:top` | 2030 tw (101.50 pt) | **1790 tw (89.50 pt)** |
| para 0 | `before 0 line 13 exact` | `before 0 line 240 auto` |
| para 1 | `before 787 line 13 exact` | **`before 547 line 240 auto`** |

Arithmetic (all terms measured, none fitted): Google ignores `w:line` under `exact` and charges
its own box on top of `before`. The measured dy pair 9.82 → 21.82 gives a Google advance of
**52.00 pt** against a source pitch of 40.00, i.e. a box of 52.00 − 39.35 = **12.65 pt = 1.150 em
at 11 pt**. Under the auto construct `before' = (787+13) − round(1.15×11×20) = 800 − 253 = 547 tw`
and the advance becomes 27.35 + 12.65 = **40.00 = the source pitch exactly**; the top margin
drops by 240 tw = 12.00 pt, so the first line's offset goes 9.82 → **−2.18 pt**.

Predicted Google result: dy −2.18 on both runs, tolerance `clamp(0.35×11, 1.5, 4.5) = 3.85` →
**n_out 0, 42/42**. LibreOffice under the same bytes: baseline at 0.8×12.65 = 10.12 below the top
→ dy −2.38 (in tolerance), pitch 27.35 + 12.65 = 40.00 → also clean.

---

## 4. `414_transparency_softmask`

### (a) Paragraph faces and sizes

Two paragraphs, **Arial 11.0 pt** (`w:sz 22`), source Helvetica 11.0 pt, baselines 282.00 and
302.00, pitch **20.00 pt**.

| para | text | face | size | `w:before` | `w:line` | rule |
|---:|---|---|---:|---:|---:|---|
| 0 | "The blue bar above is drawn with a luminosity soft mask." | Arial | 11.0 | 0 | 13 | exact |
| 1 | "The text beside it is ordinary opaque text." | Arial | 11.0 | 387 | 13 | exact |

`w:pgMar/@w:top = 5630` tw = 281.50 pt (model baseline 281.50 + 0.52 = 282.02 ✓ 282.00).

### (b) The predicate is false

Same two reasons as 413: `auto == false` (no annotations, no `AUTOPAGE` line), and the face is
**Arial**, not DejaVuSerif.

### (c) Measured store

`passed 41 / 42`, `failed ["18_displacement"]`, `pages 1`, `runs_matched 2`
· **n_out = 2**, budget 2, `every_run_out true`
· **worst_pt = 21.82**, `worst_over_tolerance 5.67`
· `med_dy 15.8`, `med_dx −0.2`; `out_runs`: 21.82 (para 1), 9.82 (para 0)
· LibreOffice: **42/42, n_out 0, worst_dy 0.1**.

### (d) Next construct, and the arithmetic

Identical to 413 — the same 12.65 pt Google box on the same 11 pt Arial. Byte deltas under the
auto construct: `w:pgMar/@w:top 5630 → 5390` (−240 tw = −12.00 pt), `para 1 before 387 → 147`
(= 400 − 253), `line 13 → 240 auto`.

Predicted: dy 9.82 → **−2.18** on both runs (tolerance 3.85) → **n_out 0, 42/42**; LibreOffice
stays inside tolerance for the same reason as 413 (baseline at 0.8×12.65, pitch 7.35 + 12.65 =
20.00 = source).

---

## 5. `417_rotate180_and_mirrored`

### (a) Paragraph faces and sizes

Eight paragraphs, **Arial** only; source Helvetica-Bold 16.0 pt (headings) and Helvetica 11.0 pt.
Two pages (`/Rotate 180` on page 1; page 2 mirrored, `dir (−1,0)`). Source baselines: page 1
61.89 / 101.89 / 119.89 / 137.89 (pitches 40.00, 18.00, 18.00); page 2 the same.

| para | text | face | size | `w:before` | `w:line` | rule |
|---:|---|---|---:|---:|---:|---|
| 0 | Page 1 - rotated 180 degrees | Arial | 16.0 | 1227 | 13 | exact |
| 1 | This page is stored upright … | Arial | 11.0 | 787 | 13 | exact |
| 2 | A reader shows it upside down … | Arial | 11.0 | 347 | 13 | exact |
| 3 | A converter that ignores /Rotate … | Arial | 11.0 | 347 | 14 | exact |
| 4 | (empty page break) | — | — | 0 | 1 | exact |
| 5 | Page 2 - mirrored text | Arial | 16.0 | 1227 | 13 | exact |
| 6 | This page is mirrored … | Arial | 11.0 | 787 | 13 | exact |
| 7 | It reads correctly only in a mirror. | Arial | 11.0 | 347 | 13 | exact |
| 8 | The characters are stored in normal order. | Arial | 11.0 | 347 | 13 | exact |

`w:pgMar/@w:top = 0`.

### (b) The predicate is false

`docWidgets = 0`, no `AUTOPAGE` line under `-Dp2w.debugFlow=1` → `auto == false` → hairline-exact
branch; and the tallest run of every paragraph is **Arial**, not DejaVuSerif (sizes 16.0 and 11.0
would both pass the 9.5 pt test). Document is 2 pages, so the one-sheet `widgetAuto` scope would
exclude it as well.

### (c) Measured store

`passed 41 / 42`, `failed ["18_displacement"]`, `pages 2`, `runs_matched 8`
· **n_out = 8** (page 1: 4 of 4, budget 2; page 2: 4 of 4, budget 2; `every_run_out true` on both)
· **worst_pt = 51.47** (page 1), 46.93 (page 2); `worst_over_tolerance 13.37` / `10.43`
· `med_dy 2.3`, `worst_dy 51.5`, `med_dx 1.2`
· `out_runs` page 1: +14.42 (16 pt), +27.48, +39.48, +51.47 (11 pt) — steps 13.06, 12.00, 11.99
· `out_runs` page 2 (sign reversed by the mirror): −9.88, −21.87, −33.87, −46.93 — steps 11.99,
  12.00, 13.06
· LibreOffice: **42/42, n_out 0, worst_dy 0.0**.

### (d) Next construct, and the arithmetic

Same auto line box. Measured byte deltas under `-Dp2w.lineRule=auto`: `before` 1227 → **872**,
787 → **547**, 347 → **107**, 347 → **107**; `w:line 240 auto`; `w:pgMar/@w:top` stays 0 (it is
already 0, so the 12 pt margin relief that 413/414 get is unavailable here and must come out of
the first paragraph's `before`).

Arithmetic, using the two constants the measured dy already gives (Google box 1.150 em, ascent
0.94 em):

* page 1, first line: 14.42 − (1.15×16 − 0.65) = 14.42 − 17.75 = **−3.33 pt** (tolerance
  `clamp(0.35×16,1.5,4.5) = 4.5` → in).
* 16 → 11 transition: advance = (18.40 − 15.04) + 27.35 + 10.34 = **41.05** vs source 40.00 →
  +1.05 → dy **−2.28**; then 11 → 11 advances are (12.65 − 10.34) + 5.35 + 10.34 = **18.00** exact
  → dy −2.28, −2.28 (tolerance 3.85 → in).
* page 2 (mirrored, reading space bottom-up): the anchor line is the bottom 11 pt line at 9.88,
  whose `before` drops 347 → 107 = −12.00 → **−2.12**; the three 12.0/13.06 pt steps vanish.

Predicted: **n_out 0 on both pages → 42/42**, and LibreOffice stays clean (its box is
0.8×1.15·size = 0.92 em against Google's 0.94 em, a 0.22 pt difference at 11 pt). *This is the
least certain of the four predictions* — the mirrored page's reading-frame sign convention was
not reproduced here and the page-2 figures are arithmetic from the measured step sizes, not a
render.

---

## 6. Summary

| document | failing runs' face / size in the built .docx | why the predicate is false | n_out / worst_pt (store) | construct that clears it |
|---|---|---|---|---|
| 362_price_list_dense | DejaVuSans 5.5 pt (168) and 7.0 pt (3), DejaVuSansMono 5.5 pt (84) — all in table cells | face ≠ DejaVuSerif; size 5.8/7.0 < 9.5; cell call sites pass `boxExact=false`; the 2 auto paragraphs are 11.0/6.5 pt DejaVuSans | 255 / 11.12 (budget 13, 258 matched) | **none visible** — residual is a 7.67 pt table-top block offset from the 1 pt spacer paragraph; the line box is not the lever |
| 413_tagged_pdf_actualtext | Arial 11.0 pt (2) | `auto == false` (0 widgets, no AUTOPAGE); face ≠ DejaVuSerif | 2 / 21.82 (budget 2, 2 matched, all out) | auto line box: `before 787→547`, `pgMar top 2030→1790` → predicted dy −2.18, n_out 0 |
| 414_transparency_softmask | Arial 11.0 pt (2) | same | 2 / 21.82 (budget 2, all out) | auto line box: `before 387→147`, `pgMar top 5630→5390` → predicted dy −2.18, n_out 0 |
| 417_rotate180_and_mirrored | Arial 16.0 pt (2), 11.0 pt (6) | same (and 2 pages) | 8 / 51.47 and 46.93 (budget 2 per page, all out) | auto line box: `before 1227→872, 787→547, 347→107` → predicted dy −3.33 … −2.28, n_out 0 |

**Caveat, stated plainly.** The Google numbers under the proposed construct are arithmetic from
measured byte deltas and the measured HEAD dy, not a render: gcheck/Drive was out of scope for
this task. The LibreOffice numbers (42/42, n_out 0 on all four) are read from
`benchmarks/gverify-lo`, engine `315bbe2480f682a8`.

**What the store does not resolve:** 362's header-row excess (11.12 vs 7.67, i.e. 3.45 pt) and
the exact Google charge of the 1 pt spacer paragraph — both need a Google render; the
`out_runs` list is truncated at 40 of 255 runs, so per-row drift below 7.67 pt cannot be read
from the store either (though `med_dy 7.7` argues there is none).

## Open questions

* None blocking. Two numbers are recorded as **not measured**: the 3.45 pt header-row excess on
  362 and the Google charge of its 1 pt spacer paragraph (both require a Google/Drive render,
  which this task excluded).
