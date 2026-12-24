# 24DEC — WHERE `w:pgMar w:top="5230"` COMES FROM ON 415_inline_images, AND WHETHER THE 11.32 pt IS GENERAL

**Read-only measurement.** No engine file was edited, nothing was committed. Repo:
`/scratch/work/CS` (clone of `kavopdf/app`), `DocxWriter.java` at 3390 lines… 12000+ lines,
`benchmarks/gverify/*.json` (244 documents), `tools/engine-verify/--help/*.docx` (the emitted
`.docx` per corpus document), `benchmarks/gverify-lo/*.json` (the LibreOffice verdicts).

---

## 1. Answer in one paragraph

`w:pgMar w:top` is **never computed as a margin**. The section is written with `w:top="0"`
(`DocxWriter.java:4994`) and the number is put there afterwards by `foldTopGapIntoMargin`
(`DocxWriter.java:3821`, called at `3550`, only when the document is one page — `3549`), which adds
the **first paragraph's own `w:before`** into `w:top` and then zeroes that `w:before`
(`DocxWriter.java:3840` and `3847`). The `5230` is therefore not a margin at all: it is the gap the
first line was given by the **first-line-of-a-page branch**,

```
DocxWriter.java:7215   float topGap = b.y - LINE_BASE * linePt;
DocxWriter.java:7217   beforeTw = (int) Math.min((long) firstGapCapTw(ctx), Math.round(topGap * TWIPS_PER_PT));
```

with `LINE_BASE = 0.8f` (`:463`) and `linePt = hairlinePt(11) = min(0.069*11, 0.6485) = 0.6485`
(`:6741`). `b.y` is the **baseline** the PDF drew, in points from the top of the sheet. That is the
whole formula. The 11.32 pt is **not** an ascent or leading term *added* to the margin — it is the
ascent term that is **missing**: the margin is placed at the top of a 0.65 pt hairline box sitting
under the baseline, and the ink that lives above that baseline (11.82 pt on this line) is left to
overflow above the box. Word and LibreOffice do overflow it there, so the page is right in them;
Google lays its own line box, whose top is the margin, so the whole line lands low by the ascent
less the 0.52 pt of box. **It is general, not specific to 415**: it is a size-scaled term
(measured 0.89–1.00 × size across 26 documents, 9.49–15.03 pt), it fires on every document whose
first paragraph is a hairline `exact` line (44 of 244 in this corpus, all 44 failing
`18_displacement`), and it is also present, in `w:before` instead of the margin, on multi-page
documents where the fold is skipped.

---

## 2. The exact location, three parts

### 2.1 The margin is written as 0 and patched afterwards

| what | file:line |
|---|---|
| section emitted, `w:top="0"` hard-coded | `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:4993-4995` |
| fold applied — only when the document is one page | `DocxWriter.java:3549-3550` (`if (result.pages.size() != 1) return xml;`) |
| the fold function | `DocxWriter.java:3821` `private static String foldTopGapIntoMargin(String xml)` |
| it reads the FIRST paragraph's `w:before` | `DocxWriter.java:3833-3835` |
| it reads `w:top` | `DocxWriter.java:3836-3839` |
| it writes `w:top = top + before` | `DocxWriter.java:3840` |
| it zeroes that `w:before` | `DocxWriter.java:3847` |

These are the only two writers of `w:pgMar` in the tree (`grep -n "pgMar" app/src/main/java/` →
lines 3390 comment, 3837, 4994). So **`w:top > 0` ⟺ the fold fired**, and the fold fires only on a
single-page document whose first body block is a paragraph with a non-zero `w:before`
(`3825-3834`: it bails if a `<w:tbl` precedes the first paragraph, and the regex is
`w:before="([1-9]\d*)"`, so a zero gap folds nothing).

### 2.2 The number that gets folded is the first-line gap

Five sites compute a first-line gap with the identical expression; the one 415 takes is the plain
flow-paragraph branch:

| file:line | branch |
|---|---|
| `DocxWriter.java:7215` (+ `7217` emit) | **flow paragraph, first line on a page — the one 415 takes** |
| `DocxWriter.java:7292` | same branch, after `breakPage()` |
| `DocxWriter.java:6195`, `6246` | tabbed "flow row" paragraph, first line / after break |
| `DocxWriter.java:6803` | `place()`, the older placement entry point |

`beforeTw` reaches the XML through `spacing(beforeTw, lineTw, size, auto, pageFirst)`
(`DocxWriter.java:347`, called at `:6395` and `:7383`) as `w:before`.

Constants: `LINE_BASE = 0.8f` (`:463`, "the space from the box top to the baseline is
`LINE_BASE * box`"), `hairlinePt(size) = min(HAIRLINE_EM*size, 0.6485f)` (`:6741`),
`HAIRLINE_EM = 0.069f` (`:288`), cap `firstGapCapTw = max(2000, pageHeight*20)` (`:6635`).
`b.y` is `PdfToWord.Box.y`, the PDF baseline (`PdfToWord.java:234`); `Box` carries `y`, `bottom`,
`size` and **no ink-top / ascent field** (`PdfToWord.java:233-267`).

### 2.3 The formula, evaluated for 415

Source page 1 (`FINDINGS/21DEC-THE-LINE-BOX-FLOOR-…-fixer.md` §2, committed; text baselines
**262.00** and 282.00 pt; the 23DEC finding gives the first text line's bbox top **250.18**):

```
topGap   = b.y - LINE_BASE * hairlinePt(11)
         = 262.00 - 0.8 * min(0.069*11, 0.6485)
         = 262.00 - 0.8 * 0.6485
         = 262.00 - 0.5188
         = 261.4812 pt
beforeTw = round(261.4812 * 20) = round(5229.62) = 5230 tw = 261.50 pt        <- the emitted value
```

then `foldTopGapIntoMargin` writes `w:top = 0 + 5230 = 5230` and the paragraph's `w:before = "0"`.
The emitted XML is exactly that (I unpacked the committed `.docx`):

```
<w:pgMar w:top="5230" w:right="0" w:bottom="0" w:left="0" w:header="0" w:footer="0" w:gutter="0"/>
para 1: <w:spacing w:before="0"   w:after="0" w:line="13" w:lineRule="exact"/>  sz=22 (11 pt) Arial
para 2: <w:spacing w:before="387" w:after="0" w:line="13" w:lineRule="exact"/>
```

`tools/engine-verify/--help/415_inline_images.docx` and
`tools/p2w-bench/probes/22DEC-linebox/415_base_control.docx` are byte-identical in
`word/document.xml` (sha256 `e553e502…`, 2785 bytes) and that hash is the `docxml` recorded in
`benchmarks/gverify/415_inline_images.json` — so the XML I measured is the document the Google
verdict was taken on.

### 2.4 Where the 11.32 pt is

```
margin              261.50 pt   (w:top)
source text top     250.18 pt   (bbox top of "The checkerboard above is an inline image …")
                    --------
difference           11.32 pt   = (262.00 - 250.18) - 0.5188 = 11.82 - 0.52
```

`11.82 pt = 1.0745 em at 11 pt` is the **ink ascent above the baseline** of that line as the PDF
draws it. The engine subtracts only `LINE_BASE * hairline = 0.52 pt` of box, so the margin lands
11.32 pt below the ink's top. Nothing in the code adds an ascent/leading term to the margin; the
term is absent.

---

## 3. What Google actually renders — and the one number that separates the two

From `benchmarks/gverify/415_inline_images.json` (engine `f909929be1cbc03c`, `at`
2026-12-23T20:49:05): `out_runs` = line 1 **dy +9.82**, line 2 **dy +21.82**, size 11.0,
`runs_matched 2`, `n_out 2`, `budget 2`, `every_run_out true`, `worst_over_tolerance 5.67`.
Tolerance at 11 pt is `min(max(0.35*11,1.5),4.5) = 3.85` pt
(`tools/p2w-bench/verify_google.py:6417` `_tol`), and `21.82/3.85 = 5.67` ✓.

From `benchmarks/gverify-lo/415_inline_images.json` (same engine): **42/42, `18_displacement`
passes, `med_dy 0.1`, `worst_dy 0.1`, `n_out 0`, 2 runs matched.**

So the *same* XML, with the *same* `w:top="5230"` and `w:before="0"`, puts line 1 within 0.1 pt of
the source in LibreOffice and 9.82 pt low in Google. That is the proof that the margin is not a
mis-measurement of the page: it is the right number for a 0.65 pt box and the wrong number for the
box Google lays. The geometric gap is 11.32 pt; the rendered dy is 9.82 pt, i.e. Google's glyph
top sits 1.50 pt above its own box top at `w:line="13"`. That 1.50 pt is not in the engine and was
not derived here — it is read off the two numbers.

Cross-check with the committed probe: `tools/p2w-bench/probes/22DEC-linebox/415_probe_linebox.docx`
sets `w:top = 5032` (251.60 pt) with `w:line="260" w:lineRule="exact"`. The probe described in the
question sets `w:top = 5004` (250.20 pt = `round(250.18*20)`, the source's ink top) with an auto
box. The two margins differ by 28 tw = **1.4 pt**, which is that same within-box leading. Both are
"margin = source ink top (+ the box's own leading)".

---

## 4. Is it general? — measured over the corpus

Instrument: a script (`/scratch/work/measure_topmargin.py`) that, for all 244 documents, reads
`w:pgMar/@w:top`, the first body block, and the first paragraph's `w:spacing` / first run `w:sz`
from `tools/engine-verify/--help/<name>.docx`, and pairs them with
`benchmarks/gverify/<name>.json` (Google) and `benchmarks/gverify-lo/<name>.json` (LibreOffice).
The first line's own run is identified in `out_runs` by prefix-matching the first paragraph's text
(`out_runs` holds at most 40 runs, the 40 largest |dy| — `verify_google.py:6501`).

### 4.1 Corpus counts (measured this run)

| quantity | count |
|---|---:|
| documents with a Google verdict | 244 |
| failing `18_displacement` | **207** |
| failing `18_displacement` and nothing else | 44 |
| `w:pgMar w:top > 0` (fold fired) | **202** — all 202 are single-source-page, all 202 start with a paragraph, all 202 have `w:before="0"` on it |
| `w:top = 0` (fold skipped) | 42 (17 of them single-page with a first paragraph whose `w:before > 0` but that is not folded — see 4.4) |
| folded, first paragraph `w:lineRule="exact"` (hairline 10–13 tw) | **44** |
| folded, first paragraph `w:lineRule="auto" w:line="240"` (page rewritten by the page-fit ladder, `ctx.autoPage`) | 158 |
| of the 44 exact-fold documents: failing `18_displacement` | **44 of 44** |
| of the 44: failing `18_displacement` and nothing else | 3 — `413`, `414`, `415` |
| documents failing `18_displacement` in Google whose LibreOffice verdict passes it | 64 |

The coincidence is worth naming: **44 exact-hairline folded documents, 44 documents failing only
`18_displacement`** — the two sets are not identical (3 exact-fold are solo-18, and 40 solo-18 are
auto-fold), so it is a coincidence of count, not of membership.

### 4.2 The first line's dy, where the verdict names it

29 of the 44 exact-fold documents have their first line inside `out_runs`. 26 of those are the
first line (the other 3 match a later line: `410_form_xobject_reused` 63.35,
`76_devanagari_table` 210.02, `script-bengali-02` 232.68 — dropped). For those 26:

| document | `w:top` tw | `w:line` tw | first run pt | `w:top`/20 pt | Google dy pt | dy/size | LO med_dy pt |
|---|---:|---:|---:|---:|---:|---:|---:|
| `400_comic_page_speech_bubbles` | 592 | 10 | 7.0 | 29.60 | 10.22 | 1.460 | 0.0 |
| `policy-2col-spanning-section-heading` | 1092 | 10 | 7.0 | 54.60 | 10.20 | 1.457 | -0.0 |
| `331_pid_diagram` | 551 | 11 | 8.0 | 27.55 | 12.78 | 1.597 | 0.0 |
| `407_id_card_front_back` | 1830 | 12 | 9.0 | 91.50 | 14.97 | 1.663 | 0.0 |
| `304_package_insert_small_print` | 470 | 13 | 10.0 | 23.50 | 9.49 | 0.949 | -0.0 |
| `364_event_ticket` | 1550 | 13 | 10.0 | 77.50 | 13.03 | 1.303 | 1.9 |
| `392_statistical_console_output` | 790 | 13 | 10.0 | 39.50 | 9.49 | 0.949 | 0.0 |
| `393_spectrum_peak_table` | 790 | 13 | 10.0 | 39.50 | 13.03 | 1.303 | 0.3 |
| `317_rti_response` | 1230 | 13 | 11.0 | 61.50 | 9.98 | 0.907 | -0.0 |
| `413_tagged_pdf_actualtext` | 2030 | 13 | 11.0 | 101.50 | 9.82 | 0.893 | 0.1 |
| `414_transparency_softmask` | 5630 | 13 | 11.0 | 281.50 | 9.82 | 0.893 | 0.1 |
| **`415_inline_images`** | **5230** | **13** | **11.0** | **261.50** | **9.82** | **0.893** | **0.1** |
| `65_two_col_full_width_figure_caption` | 1190 | 13 | 11.0 | 59.50 | 11.10 | 1.009 | 0.0 |
| `66_two_col_footnotes_bottom` | 1190 | 13 | 11.0 | 59.50 | 11.10 | 1.009 | 0.0 |
| `script-devanagari-heavy-08` | 1330 | 13 | 11.0 | 66.50 | 10.12 | 0.920 | 0.8 |
| `script-malayalam-06` | 1428 | 13 | 11.0 | 71.40 | 10.12 | 0.920 | 0.0 |
| `script-telugu-03` | 1316 | 13 | 11.0 | 65.80 | 10.12 | 0.920 | 0.0 |
| `20_numbered_list_separate_column_txtpos` | 1190 | 13 | 12.0 | 59.50 | 10.71 | 0.893 | 0.0 |
| `69_two_col_legal_numbered_clauses` | 1110 | 13 | 12.0 | 55.50 | 13.04 | 1.087 | 0.0 |
| `380_runbook_terminal_output` | 270 | 13 | 13.0 | 13.50 | 14.97 | 1.152 | 0.1 |
| `404_sudoku_grid` | 1190 | 13 | 14.0 | 59.50 | 14.97 | 1.069 | 2.0 |
| `eq-inline-01` | 1649 | 13 | 14.0 | 82.45 | 13.03 | 0.931 | 0.0 |
| `601_fillable_admission_form` | 1230 | 13 | 15.0 | 61.50 | 15.03 | 1.002 | 0.1 |
| `checkbox-acroform-08` | 827 | 13 | 15.0 | 41.35 | 13.48 | 0.899 | 0.0 |
| `checkbox-blank-05` | 827 | 13 | 15.0 | 41.35 | 13.48 | 0.899 | 0.0 |
| `411_nested_xobject_transforms` | 2830 | 13 | 16.0 | 141.50 | 14.51 | 0.907 | 0.1 |

* **Google dy: 9.49 – 15.03 pt, median 11.10 pt.** Every one of the 26 is out of tolerance
  (`_tol(size) = 0.35*size` here, 2.5–5.6 pt) and all 26 documents fail `18_displacement`.
* **LibreOffice `med_dy` on the same 26: −0.0 to 2.0 pt** (median 0.0). The baseline placement is
  right; only the renderer that lays a real line box shows the offset.
* **dy/size: 0.893 – 1.663, median 0.949.** It scales with the type, so it is the ink ascent term
  and not a constant. At 11 pt the nine documents span 9.82–11.10 pt for the *same* size and the
  *same* 13-twip box, i.e. the residue is per-face (the ascent of the substituted face) — that is
  what makes it a missing font metric rather than a wrong constant.
* By size (median dy): 7 pt → 10.21, 8 → 12.78, 9 → 14.97, 10 → 11.26, 11 → 10.12, 12 → 11.88,
  13 → 14.97, 14 → 14.00, 15 → 13.48, 16 → 14.51.

### 4.3 It is not the fold that causes it

* The 44 documents whose first paragraph is a hairline `exact` line **all 44 fail
  `18_displacement`**, folded or not.
* The fold is skipped on multi-page documents (`:3549`), and the term is still there:
  `417_rotate180_and_mirrored` has `w:top = 0`, `w:before = 1227` (61.35 pt) on paragraph 1,
  16 pt type — and Google dy **+14.42** with LO `med_dy 0.0`. Same expression, same offset, carried
  by `w:before` instead of the margin.
* The 42 non-folded documents include 12 single-page documents whose first paragraph has
  `w:before = 0` (scanned/image pages: `hand-note-*`, `scan-*`, `15_stamp_on_scanned_page`): no gap
  to fold, `w:top = 0`, and no first-line offset reported.

So the defect is the placement formula, and the fold only decides **which attribute** carries the
wrong number. `w:pgMar w:top` is the visible carrier because the fold moves the first line's gap
there on every single-page document.

### 4.4 What I could not measure

* **The corpus source PDFs are not in the repo.** `/scratch/work/p2w/corpus/` does not exist in this
  sandbox, and no `415_inline_images.pdf` is committed. I therefore could **not** read the source's
  first-line ink top or baseline for any document. For 415 the baseline (262.00) and the ink top
  (250.18) are taken from the committed findings
  (`FINDINGS/21DEC-THE-LINE-BOX-FLOOR-…-fixer.md` §2, and the 23DEC finding), not from a PDF I
  opened. The corpus measurement in §4 is therefore **one-sided**: it measures the emitted `.docx`
  and the two renderers' verdicts, and takes "the source's ink top" as unmeasured for the other 243
  documents. The `w:top`/20 column in the table is *not* the source's text top; it is the margin
  the engine wrote, and it differs from the source top by the very term under study.
* **I did not build or run the engine** (Android/Gradle project; no build attempted) and **spent no
  Google Drive round trip**. The probe result quoted in the question (`w:top=5004` + auto line box →
  42/42, dy 0.38 pt) is taken as given and was **not** re-measured. The committed probe `.docx`
  (`w:top=5032`, `w:line=260 exact`) exists in the tree but its render verdict is not recorded next
  to it, so I could not verify its dy either.
* **First-line dy is known for only 26 of the 44 exact-fold documents** — `out_runs` keeps the 40
  largest |dy| (`verify_google.py:6501`), so on documents with many displaced runs the first line
  is not listed. The 15 unmatched exact-fold documents (`306_clinical_protocol_synopsis`,
  `311_fir_police_form`, `322_mutual_fund_factsheet`, `323_credit_card_statement`,
  `335_msds_safety_data_sheet`, `372_timesheet_grid`, `383_api_docs_page`,
  `600_reviewed_invoice_with_annotations`, `eq-matrix-05`,
  `gst-invoice-horizontal-rules-only`, `legal-lineno-table-04`,
  `magazine-2col-pullquote-spanning`, `script-gujarati-04`, `script-kannada-05`,
  `script-mixed-indian-07`) have no first-line number in the store.
* **The 158 auto-fold documents were not isolated.** Only 7 of them have their first line in
  `out_runs` and those dy values (−2.99 to −5.50, and +30.32, +33.73) are other faults, not the
  first line. The auto branch adds `(1 - LINE_BASE)*(boxTw - lineTw)` to the first line's gap
  (`DocxWriter.java:400-401`, the `pageFirst` correction), which by the same arithmetic should
  leave `11.82 - 0.52 - 0.2*(240-13)/20 = 9.03 pt` at 11 pt — **a prediction, not a measurement.**
* **The 1.50 pt within-box leading** (Google's glyph top sitting above its box top at
  `w:line="13"`) is read off one document (415) and inferred from the 28-tw difference between the
  two probes. It is not measured across sizes or faces.

---

## 5. The smallest engine change that generalises it

The term that is missing is `ink ascent above the baseline`, and the engine already carries a
constant for it: `ASCENT = 0.92f` (`DocxWriter.java:236`, `-Dp2w.ascent`), used today only for
anchored text boxes (`:5433`, `:5901`). The smallest change is one subtraction at the five
first-line sites — `:6195`, `:6246`, `:6803`, `:7215`, `:7292` — from

```java
float topGap = b.y - LINE_BASE * linePt;
```

to

```java
float topGap = b.y - LINE_BASE * linePt - ASCENT * b.size;
```

That is size-scaled, so it generalises over every document in §4 and does not touch any line that
is not a page's first line (`w:before` of every later line is a pitch, not a position, and is
untouched). Nothing else needs to move: the fold already copies whatever the first line's gap is
into `w:top`, so the margin follows automatically, and `w:before="0"` / the hairline `w:line`
stay as they are.

Evaluated on 415:

```
topGap = 262.00 - 0.5188 - 0.92*11 = 251.3612 pt -> 5027 tw
```

against **5230** emitted and **5004** for the probe that measured 42/42 / dy 0.38. Predicted first
line dy ≈ 1.6 pt (the probe's 0.38 plus the 1.2 pt by which `0.92 em` understates this line's real
1.0745 em ascent) — inside the 3.85 pt tolerance at 11 pt, so the check would clear, but it does
not reproduce the probe exactly.

If the intent is to reproduce the probe (dy 0.38) rather than to be merely inside tolerance, the
ascent has to be the line's **own** ink ascent (11.82 pt = 1.0745 em here), which the engine does
not have: `PdfToWord.Box` carries `y` (baseline), `bottom`, `size` and no ink top
(`PdfToWord.java:233-267`), and there is no per-line ascent read from the font anywhere in
`DocxWriter` (`grep -n "ascent" ` → the constant at `:236` and two comments). The next smallest
version is therefore to carry the ink top (or the ascender) on `Box` from `PdfToWord` — the PDFBox
font descriptor is already reached at `PdfToWord.java:2313` — and subtract that instead of
`ASCENT * size`. With that, the margin becomes `round(250.18*20) = 5004 tw`, the probe's own
number, and the fold would write it into `w:pgMar w:top` with no other change.

Two notes for whoever lands it:

* Both halves of the probe matter together. With the hairline `w:line="13"` kept, Google's glyph
  top sits 1.50 pt above the margin, so the margin that clears 415 is 5032 (the committed 22DEC
  probe), not 5004. `5004` is the right number only with the auto line box the probe also wrote.
  A change that subtracts the ascent and leaves `w:line` alone lands 1.4–1.5 pt above the ink top,
  which is what the arithmetic above predicts.
* The 26-document spread (dy/size 0.893–1.663) says `0.92 em` is an average, not a face metric;
  a per-line ascent is what the numbers in §4.2 actually call for.
