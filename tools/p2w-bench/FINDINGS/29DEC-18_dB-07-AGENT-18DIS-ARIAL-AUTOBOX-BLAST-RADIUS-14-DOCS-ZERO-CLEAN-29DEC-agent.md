# 18_displacement — blast radius of extending the auto line box to Arial-family flow paragraphs

**Date:** 29 Dec 2026 · **Scope:** the 244-document corpus · **Engine:** 315bbe2480f682a8 (HEAD 6ca9c6056)
**No Google render was run.** All verdicts below are read from `benchmarks/gverify/*.json` (Google) and
`benchmarks/gverify-lo/*.json` (LibreOffice) as they stand in the repo.

## 0. What was built and read

* `git clone https://github.com/kavopdf/app /scratch/work/CS` (read-only, nothing modified, nothing committed).
* `tools/p2w-bench/jdk-fetch.sh` → JDK 17 on the pod; `tools/p2w-bench/corpus-fetch.sh` → 244 PDFs, 244 of 244.
* `tools/p2w-bench/build-engine.sh` → engine built (8 s).
* `tools/p2w-bench/corpus-convert.py --ensure -j 8` → **244 converted in 1.9 min, cached for engine 315bbe2480f682a8**;
  the built `.docx` are in `/scratch/work/p2w/out` (244 files).
* Per-document verdicts: `benchmarks/gverify/*.json` (244 files: 203 fail `18_displacement`, 33 are clean today).

### Definitions used (stated because they decide the numbers)

* **Flow paragraph** = a `w:p` that is a direct child of `w:body`. Table-cell paragraphs (`w:tbl`) and the
  paragraphs inside a text box (`w:txbxContent`) are excluded — neither is written by the flow call site of
  `DocxWriter.spacing()` (call sites at `DocxWriter.java:6679` and `:7746`; cells use `autoCellBoxes()`, `:11408`/`:11778`).
* **Tallest run** = the `w:r` with the greatest `w:sz` in the paragraph (no `w:sz` ⇒ 22 half-points = 11 pt, the
  `docDefaults` value). Runs inside a `w:txbxContent` nested in the paragraph are **not** counted: an anchored
  text box is not the flow paragraph's own line box.
* **Arial-family** = `w:rFonts/@w:ascii` ∈ {Arial, Helvetica, Liberation Sans, Arial Narrow}. Where two runs tie
  at the tallest size the paragraph counts if any of the tied faces is Arial-family (this affects 1 paragraph,
  which also ties a Times New Roman run).
* **Size ≥ 9.5 pt** = `w:sz ≥ 19`.
* **"Would change"** = the bytes `DocxWriter.spacing()` would write with `auto = true`, `boxExact = false`, the
  shipped defaults (`p2w.autoEm = 1.15`, `p2w.autoBox` unset): `w:lineRule="auto"`, `w:line="240"`,
  `w:before = before + line − round(1.15·size·20)`; and when that `w:before` would go negative the floor
  branch fires (`w:before = 0`, `w:line = max(1, before + line)`). A paragraph "changes" if those three
  attributes differ from the `w:spacing` currently in the built `.docx`.

---

## 1. How many of the 244 documents carry such a paragraph

| | count |
|---|---|
| documents with ≥ 1 Arial-family flow paragraph at ≥ 9.5 pt | **108 of 244** |
| such flow paragraphs in total | **852** |

Of those 852 paragraphs:

* **661** are in the **hairline-exact branch** (`w:lineRule="exact"`, `w:line` 1–14 twips) — these are the ones
  the change would rewrite.
* **191** are **already in the auto branch** (`w:lineRule="auto"` — the one-sheet form scope `widgetAuto()`, or a
  page already rewritten by `ctx.autoPage`) and would not move.

Face: all 852 are **Arial** (1 paragraph also ties a Times New Roman run at the same size).
Size distribution (all 852): 10 pt 315 · 16 pt 310 · 11 pt 65 · 12 pt 54 · 10.5 pt 49 · 9.5 pt 20 · 13 pt 18 ·
14 pt 7 · 15 pt 7 · 11.5 pt 3 · 26 pt 4. In the exact branch: 16 pt 304, 10 pt 303, 11 pt 27, 10.5 pt 9,
12 pt 8, 14 pt 5, 13 pt 2, 15 pt 2, 9.5 pt 1.

---

## 2. Of those 108 documents, how they stand today in Google

| verdict today | documents | share of the 108 |
|---|---|---|
| fail **18_displacement** | **88** | 81 % |
| **CLEAN today (42/42)** | **15** | 14 % |
| fail other checks, but **not** 18_displacement | 5 | 5 % |

The 5 "other" documents (they carry the paragraph, but 18_displacement already passes):
`05_round_company_seal_curved_text`, `09_stamp_font_not_embedded`, `11_stamp_with_signature_image`,
`21_form_labels_x60_values_x300_txtpos`, `43_red_stamp_over_black_text`. Each has its one qualifying paragraph
already in the auto branch, so none of them moves.

Split by branch:

| | documents | paragraphs | fail 18_displacement | CLEAN today |
|---|---|---|---|---|
| qualifying paragraphs in the **exact** branch (would change) | **14** | **661** | **14** | **0** |
| qualifying paragraphs **already auto** (no change) | 94 | 191 | 74 | 15 |

(the remaining 5 of the 94 are the five "other" documents named above: they fail other checks only. 14 + 74 =
the 88 that fail 18_displacement; 15 clean; 5 other; 108 in all.)

---

## 3. The documents that would move (docxml would change)

**14 documents, 661 paragraphs.** All 14 fail `18_displacement` today; none is clean.

| document | paragraphs changed | passed/total today | failed checks today | carries `wp:anchor` |
|---|---:|---:|---|---|
| `416_many_tiny_pages` | 601 | 39/42 | 18_displacement, 23_line_pitch, 44_header_footer | no |
| `412_page_labels_roman` | 15 | 39/42 | 18_displacement, 23_line_pitch, 44_header_footer | no |
| `checkbox-blank-05` | 14 | 39/42 | 17_matched_runs, 18_displacement, 23_line_pitch | yes |
| `417_rotate180_and_mirrored` | 8 | 41/42 | 18_displacement | no |
| `410_form_xobject_reused` | 7 | 40/42 | 18_displacement, 23_line_pitch | no |
| `602_bookmarked_annual_report` | 3 | 39/42 | 18_displacement, 23_line_pitch, 52_outline | no |
| `411_nested_xobject_transforms` | 2 | 39/42 | 04_chars_missing, 17_matched_runs, 18_displacement | yes |
| `413_tagged_pdf_actualtext` | 2 | 41/42 | 18_displacement | no |
| `414_transparency_softmask` | 2 | 41/42 | 18_displacement | no |
| `415_inline_images` | 2 | 41/42 | 18_displacement | yes |
| `600_reviewed_invoice_with_annotations` | 2 | 39/44 | 18_displacement, 23_line_pitch, 47_margins, 60_text_column_right_edge, 62_table_columns | yes |
| `20_numbered_list_separate_column_txtpos` | 1 | 36/42 | 04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch, 44_header_footer, 45_char_accuracy | yes |
| `66_two_col_footnotes_bottom` | 1 | 35/42 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 44_header_footer, 45_char_accuracy, 60_text_column_right_edge | yes |
| `gst-invoice-horizontal-rules-only` | 1 | 32/42 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 23_line_pitch, 43_within_10pt_x, 44_header_footer, 45_char_accuracy, 47_margins, 60_text_column_right_edge | yes |

Notes on the table:

* The three documents the companion agent named — `413_tagged_pdf_actualtext`, `414_transparency_softmask`,
  `417_rotate180_and_mirrored` — are all in this set (2, 2 and 8 paragraphs).
* **7 of the 14 carry `wp:anchor`** (`20_numbered_list…`, `411_nested_xobject_transforms`, `415_inline_images`,
  `600_reviewed_invoice…`, `66_two_col_footnotes_bottom`, `checkbox-blank-05`,
  `gst-invoice-horizontal-rules-only`). None of them fails `59_shape_anchor` today, but attempt 55's one cost
  (`312_affidavit_stamp_paper`) was exactly a paragraph-top shift breaking an anchored shape, so those 7 are the
  documents that would need the no-anchor scope (or a separate check) — the 7 no-anchor ones are 410, 412, 413,
  414, 416, 417, 602.
* `23_line_pitch` already fails in 8 of the 14 and passes in 6 (`411`, `413`, `414`, `415`, `417`, `66`);
  `44_header_footer` already fails in 5 and passes in 9. Those are the checks the change could newly cost.
* 10 of the 661 paragraphs hit the floor branch (`w:before + w:line < round(1.15·size·20)`), so for them
  `w:line` stays at the hairline value and only `w:lineRule` flips `exact → auto`; e.g. the first paragraph of
  `413_tagged_pdf_actualtext` is `before=0, line=13, exact` → `before=0, line=13, auto`, and its second is
  `before=787, line=13, exact` → `before=547, line=240, auto`.
* Roughly half of the 661 are a page's first paragraph (a page-break proxy gives ≈320), where the engine's
  `pageFirst` correction `+(1−0.8)·(boxTw − lineTw)` also lands in `w:before`. That changes the value of
  `w:before` on those paragraphs, not whether the docxml changes.

---

## 4. Regression risk: does the same paragraph set appear in documents that are clean today?

**No — the set that would change is absent from every clean document.**

| | documents | paragraphs |
|---|---:|---:|
| changing paragraphs (exact branch) in **clean** documents | **0** | **0** |
| changing paragraphs (exact branch) in documents that fail 18_displacement | 14 | 661 |
| qualifying Arial paragraphs **already in the auto branch**, in clean documents | 15 | 53 |
| qualifying Arial paragraphs already in the auto branch, in all documents | 94 | 191 |

The 15 clean documents that carry qualifying Arial paragraphs are:
`17_three_column_widths_txtpos`, `19_hanging_indent_txtpos`, `24_address_block_indents_txtpos`,
`31_times_body_arial_headings`, `37_font_not_embedded_substitution`, `44_coloured_underlined_hyperlinks`,
`45_coloured_callout_box`, `47_grey_body_black_headings`, `48_form_coloured_border_coloured_values`,
`49_coloured_background_block_paragraph`, `51_two_cm_margins`, `54_two_column_body_full_width_header_footer`,
`601_fillable_admission_form` (3), `checkbox-acroform-08` (13), `checkbox-mixed-07` (24).
Every one of their qualifying paragraphs is already `w:lineRule="auto"` — the one-sheet form's auto box or a
`ctx.autoPage` page — so a predicate added to the **exact** branch never touches them.

**The one way the risk becomes real:** if the extension is written inside the auto branch (i.e. it also replaces
the widget ascent-box construct `WIDGET_BOX_EM` at `DocxWriter.java:483–514` rather than adding Arial to the
exact→auto predicate), then 87 paragraphs in **27** documents change bytes, of which **34 paragraphs in 4 clean
documents** (`45_coloured_callout_box`, `601_fillable_admission_form`, `checkbox-acroform-08`,
`checkbox-mixed-07`). That variant is not a small arm.

---

## 5. Verdict: small, testable next arm — not a corpus-wide risk

* **108 of 244 documents** carry an Arial-family flow paragraph at ≥ 9.5 pt (852 paragraphs), but only **14
  documents / 661 paragraphs** are in the branch the construct would rewrite. The other 94 documents (191
  paragraphs) already get an auto box and do not move.
* **All 14 documents already fail 18_displacement; none is clean today.** The changing paragraph set has **zero**
  presence in the 33 clean documents, so there is no clean-document regression surface at all — the risk is
  confined to checks the 14 already partly fail (`23_line_pitch`, `44_header_footer`) and to `59_shape_anchor`
  on the 7 that carry an anchor.
* The 14 are small and testable: 13 of them hold 1–15 paragraphs each (60 paragraphs in total) and one
  (`416_many_tiny_pages`) holds the other 601. A byte arm can be tried on the 13 first; `416` is the only
  corpus-scale piece and it is a single document.
* The construct is the one the companion agent already computed (w:line="240", lineRule="auto",
  before' = before + line − 1.15·size·20, floor when negative), scoped to Arial-family paragraphs ≥ 9.5 pt in
  the flow branch. Whether it actually clears those 14 in Google is unmeasured here — **no render was run**.

---

## Method / reproducibility

```
bash tools/p2w-bench/jdk-fetch.sh
bash tools/p2w-bench/corpus-fetch.sh
bash tools/p2w-bench/build-engine.sh
python3 tools/p2w-bench/corpus-convert.py --ensure -j 8      # 244/244, engine 315bbe2480f682a8
python3 /scratch/work/scan2.py                              # writes /scratch/work/scan2.json
```

`scan2.py` walks each `word/document.xml`, takes the body-level `w:p` list, computes the tallest run outside
any `w:txbxContent`, and compares the paragraph's current `w:spacing` with the auto construct above.
Verdicts come from `benchmarks/gverify/<doc>.json` field `failed`.

## Caveats

* "Tallest run" is read off the **built .docx** (`w:sz`), not off the engine's `PdfToWord.Para` model; a run
  whose size the writer rounded differently from the source `sizePt` could in principle shift a boundary case.
  The 9.5 pt threshold and the 16 pt / 10 pt modes are far from a rounding boundary in this corpus.
* Runs inside `w:txbxContent` are excluded. This drops exactly one document that a naive scan would include:
  `14_stamp_chars_positioned_td`, whose only "large Arial" text is a 20 pt stamp text box anchored inside a
  paragraph that is otherwise an empty drawing container (`before=0, line=1, exact`). It is not a flow
  paragraph's own run, so it is not in the 108.
* The `pageFirst` term of the auto construct is not simulated (it cannot be read from the docx); it changes the
  `w:before` value on a page's first paragraph but not whether the docxml changes.
* No Google render was run, so "would clear 18_displacement" is not asserted anywhere in this note — only what
  bytes change and what the current verdicts are.

## Open questions:

* Which construct the extension is scoped to — a predicate on the exact branch only, or a replacement of the
  widget ascent-box construct as well. The first is the small arm (14 docs / 661 paragraphs, 0 clean docs);
  the second touches 4 clean documents (34 paragraphs) and is not small. Only the repo owner can say which is
  intended.
* Whether the 7 moving documents that carry `wp:anchor` should be included, or whether the arm reuses attempt
  55's no-anchor document scope (which would cut the arm to 7 documents / 620 paragraphs, 601 of them in
  `416_many_tiny_pages`).
