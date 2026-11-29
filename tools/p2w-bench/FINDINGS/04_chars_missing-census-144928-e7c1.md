# `04_chars_missing` × `45_char_accuracy` — CENSUS, the characters, and the one site

**29 Nov 2026, 14:49 IST. Read-only census. No engine file touched, no instrument changed, nothing
deleted, one file committed (this one).**

Everything marked **MEASURED** was produced in this run from the committed Google store, from a
`.docx` built by the engine at HEAD, or from the corpus PDFs. Everything marked **INFERRED** is
reasoning from those numbers. The Google side of `04`/`45` is a *verdict* in the store, not a count:
`benchmarks/gverify/*.json` carries `name/status/at/engine/checks/rc/passed/total/failed/displacement`
and **no per-check magnitude**. There is no Google render PDF in the repository and no Drive access
in this run, so **no number below is a measured Google deficit** — the deficits are the characters the
`.docx` holds inside a construct Google's exporter does not read, which is a measurable quantity and a
prediction about the render, and §6 says exactly what would refute it.

Engine measured: **`f4ce54f257d15f1c`** — the docx fingerprint of `corpus-convert.py:engine_sources`
(sha256 over `app/src/main/java/com/kavopdf/app/engine/*.java` minus `TxtWriter.java`). I rebuilt it
from the clone and the fingerprint matches the stamp on 206 of the 214 store rows, so the `.docx`
files I counted are the ones those verdicts describe. Conversion is deterministic: two independent
`ConvertOne` runs on `policy-2col-spanning-section-heading` produce byte-identical `word/document.xml`
(sha256 `d92ffab1836bb3c1…`), identical to the corpus run.

---

## 0. Verdict

| question | answer | basis |
|---|---|---|
| Documents scored in Google | **206**, engine `f4ce54f257d15f1c`, measured 2026-11-29 (8 more are `page_count_refused`) | MEASURED, store |
| Fail `04_chars_missing` | **54** | MEASURED, store |
| Fail `45_char_accuracy` | **33** | MEASURED, store |
| Fail **both** | **29** | MEASURED |
| Fail **04 but not 45** | **25** | MEASURED |
| Fail **45 but not 04** | **4** | MEASURED |
| Fail **04 as their only failure** | **0** (smallest failing set is 2: `411_nested_xobject_transforms`) | MEASURED |
| 04-failures carrying a `<wps:txbx>` text box in the `.docx` | **42 of 54** | MEASURED |
| 04-**passes** carrying one | **0 of 152** | MEASURED |
| Characters of text inside those boxes | **13,545** | MEASURED |
| Characters the source has that the render loses **if Google does not read a text box** | **11,573** over the 54 (all of it in the 42) | MEASURED from the `.docx`, INFERRED for the render |
| Share of the boxed characters that one flag removes (`-Dp2w.zganchor=false`) | **7,949 of 13,545 (58.7 %)** | MEASURED |
| Is the loss at extraction, encoding/font-subset, or layout? | **None of the three.** The `.docx` carries 100 % of the source's characters on 41 of the 42; the characters are whole words in a face that is otherwise present; the boxes sit within ±4 pt of the source span. The loss is at **Google's import of one construct**. | MEASURED |
| The one engine code site | **`DocxWriter.java:4627–4650`** — the zero-gap anchor rule in `flowFromBox()`, which writes a line as a `wps:txbx` text box instead of a paragraph | MEASURED by flag experiment, §4 |
| What `45_char_accuracy` adds | 29 of its 33 failures are the same missing characters (§1.2). The other 4 are **not the engine**: 3 are `45`'s own glyph filter counting `U+200B`, 1 is annotation text the source reader does not carry (§1.3) | MEASURED, arithmetic |

---

## 1. The failing population

### 1.1 The 54 documents

`benchmarks/gverify/*.json` holds 214 files: **206 scored**, every one of them on the HEAD engine
`f4ce54f257d15f1c`, and 8 with `status: page_count_refused` (no `failed` list at all). Those 8 are the
same 8 rows stamped with an older engine (`a05b20eb05fe0fc8` ×7, `a4d8fca469bba636` ×1), so they are
out of scope twice over: no verdict, and no `.docx` this engine emits. Every count below is over the
206.

"predicted deficit" = `|norm_text(source) − norm_text(docx − box text)|`: the characters the source
PDF has that Google's export would lack **if** it reads no text out of a `<wps:txbx>`. It is 0 on the
12 documents that carry no box. `norm_text` is the check's own normaliser (`verify_google.py:351`,
whitespace/C0/U+200B/case dropped), so the number is in the check's own unit.

| # | document | 04 | 45 | other failing checks | `<wps:txbx>` | boxed chars | predicted deficit |
|---|---|---|---|---|---:|---:|---:|
| 1 | `policy-2col-spanning-section-heading` | FAIL | FAIL | `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `44_header_footer`, `59_shape_anchor`, `60_text_column_right_edge` | 62 | 3041 | **2586** |
| 2 | `academic-paper-ieee-2col-abstract` | FAIL | FAIL | `17_matched_runs`, `18_displacement`, `27_text_off_page`, `44_header_footer`, `47_margins`, `60_text_column_right_edge` | 51 | 2942 | **2505** |
| 3 | `magazine-2col-pullquote-spanning` | FAIL | FAIL | `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `43_within_10pt_x`, `44_header_footer`, `47_margins`, `60_text_column_right_edge` | 37 | 2182 | **1811** |
| 4 | `69_two_col_legal_numbered_clauses` | FAIL | FAIL | `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `38_list_markers`, `44_header_footer`, `60_text_column_right_edge` | 36 | 1358 | **1155** |
| 5 | `65_two_col_full_width_figure_caption` | FAIL | FAIL | `13_text_colours`, `17_matched_runs`, `44_header_footer`, `59_shape_anchor`, `60_text_column_right_edge` | 25 | 627 | **535** |
| 6 | `66_two_col_footnotes_bottom` | FAIL | FAIL | `13_text_colours`, `17_matched_runs`, `44_header_footer` | 8 | 448 | **374** |
| 7 | `322_mutual_fund_factsheet` | FAIL | FAIL | `13_text_colours`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `44_header_footer`, `60_text_column_right_edge` | 8 | 362 | **311** |
| 8 | `400_comic_page_speech_bubbles` | FAIL | FAIL | `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `32_stroke_lines`, `59_shape_anchor` | 25 | 275 | **246** |
| 9 | `331_pid_diagram` | FAIL | FAIL | `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `32_stroke_lines`, `44_header_footer`, `47_margins`, `59_shape_anchor` | 25 | 248 | **215** |
| 10 | `20_numbered_list_separate_column_txtpos` | FAIL | FAIL | `17_matched_runs`, `44_header_footer` | 5 | 232 | **195** |
| 11 | `323_credit_card_statement` | FAIL | FAIL | `13_text_colours`, `17_matched_runs`, `18_displacement`, `60_text_column_right_edge`, `66_table_cell_width` | 13 | 222 | **194** |
| 12 | `311_fir_police_form` | FAIL | FAIL | `18_displacement`, `60_text_column_right_edge` | 3 | 206 | **176** |
| 13 | `gst-invoice-horizontal-rules-only` | FAIL | FAIL | `18_displacement`, `26_text_overlap`, `44_header_footer`, `60_text_column_right_edge` | 5 | 151 | **128** |
| 14 | `305_vaccination_certificate` | FAIL | FAIL | `13_text_colours`, `17_matched_runs`, `43_within_10pt_x` | 48 | 122 | **113** |
| 15 | `newspaper-2col-fullwidth-headline` | FAIL | FAIL | `18_displacement`, `26_text_overlap` | 1 | 123 | **106** |
| 16 | `table-with-rotated-header` | FAIL | FAIL | `47_margins`, `59_shape_anchor` | 11 | 96 | **90** |
| 17 | `330_cad_drawing_sheet` | FAIL | FAIL | `18_displacement`, `47_margins` | 2 | 75 | **65** |
| 18 | `80_gstin_pan_cin_ifsc_table` | FAIL | FAIL | `17_matched_runs`, `18_displacement`, `44_header_footer`, `59_shape_anchor` | 3 | 77 | **63** |
| 19 | `admit-card` | FAIL | FAIL | `13_text_colours`, `14_filled_shapes`, `18_displacement` | 5 | 49 | **47** |
| 20 | `364_event_ticket` | FAIL | FAIL | `18_displacement`, `59_shape_anchor` | 1 | 52 | **44** |
| 21 | `03_stamp_vertical_90deg` | FAIL | pass | `13_text_colours`, `18_displacement`, `35_rotation`, `59_shape_anchor`, `62_table_columns`, `63_table_rows` | 1 | 47 | **43** |
| 22 | `13_stamp_non_english` | FAIL | FAIL | `13_text_colours`, `17_matched_runs`, `18_displacement`, `35_rotation`, `59_shape_anchor` | 1 | 47 | **43** |
| 23 | `11_stamp_with_signature_image` | FAIL | FAIL | `13_text_colours`, `17_matched_runs`, `35_rotation` | 1 | 44 | **41** |
| 24 | `08_two_overlapping_stamps` | FAIL | FAIL | `13_text_colours`, `17_matched_runs`, `35_rotation`, `59_shape_anchor` | 3 | 40 | **38** |
| 25 | `318_court_summons_form` | FAIL | FAIL | `13_text_colours`, `17_matched_runs`, `18_displacement`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` | 31 | 38 | **38** |
| 26 | `01_stamp_rotated_15deg_upright` | FAIL | pass | `13_text_colours`, `35_rotation` | 1 | 37 | **35** |
| 27 | `312_affidavit_stamp_paper` | FAIL | pass | `13_text_colours`, `17_matched_runs`, `60_text_column_right_edge` | 28 | 35 | **35** |
| 28 | `352_certificate_ornate_border` | FAIL | FAIL | `13_text_colours`, `17_matched_runs`, `60_text_column_right_edge` | 28 | 36 | **35** |
| 29 | `371_experience_certificate` | FAIL | FAIL | `13_text_colours`, `17_matched_runs`, `59_shape_anchor`, `60_text_column_right_edge` | 28 | 35 | **35** |
| 30 | `delivery-challan` | FAIL | pass | `13_text_colours`, `18_displacement`, `26_text_overlap` | 3 | 36 | **33** |
| 31 | `14_stamp_chars_positioned_td` | FAIL | FAIL | `13_text_colours`, `18_displacement`, `59_shape_anchor`, `60_text_column_right_edge` | 2 | 32 | **30** |
| 32 | `07_stamp_over_table` | FAIL | pass | `13_text_colours`, `18_displacement`, `26_text_overlap`, `35_rotation`, `43_within_10pt_x`, `47_margins`, `59_shape_anchor` | 1 | 31 | **29** |
| 33 | `43_red_stamp_over_black_text` | FAIL | pass | `13_text_colours`, `17_matched_runs`, `35_rotation` | 1 | 32 | **28** |
| 34 | `04_stamp_180deg_upside_down` | FAIL | pass | `13_text_colours`, `18_displacement`, `35_rotation`, `59_shape_anchor`, `60_text_column_right_edge` | 1 | 25 | **24** |
| 35 | `353_admit_card` | FAIL | pass | `18_displacement`, `26_text_overlap`, `44_header_footer`, `59_shape_anchor` | 1 | 26 | **24** |
| 36 | `02_stamp_rotated_15deg_upleft` | FAIL | pass | `13_text_colours`, `18_displacement`, `35_rotation`, `59_shape_anchor` | 1 | 22 | **20** |
| 37 | `38_faux_bold_italic_synthesised` | FAIL | pass | `18_displacement`, `59_shape_anchor`, `60_text_column_right_edge` | 0 | 0 | **19** |
| 38 | `15_stamp_on_scanned_page` | FAIL | FAIL | `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `31_pages_lost_their_text`, `35_rotation`, `44_header_footer`, `59_shape_anchor` | 1 | 20 | **17** |
| 39 | `09_stamp_font_not_embedded` | FAIL | pass | `13_text_colours`, `35_rotation`, `59_shape_anchor` | 1 | 17 | **16** |
| 40 | `property-tax-receipt` | FAIL | pass | `13_text_colours`, `18_displacement` | 3 | 18 | **16** |
| 41 | `344_customs_declaration` | FAIL | pass | `13_text_colours`, `18_displacement`, `60_text_column_right_edge` | 1 | 7 | **7** |
| 42 | `06_rect_paid_stamp_red_transparent` | FAIL | pass | `13_text_colours`, `35_rotation` | 1 | 4 | **4** |
| 43 | `411_nested_xobject_transforms` | FAIL | pass | `17_matched_runs` | 1 | 28 | **2** |
| 44 | `601_fillable_admission_form` | FAIL | pass | `18_displacement`, `51_field_values`, `53_embedded_faces`, `59_shape_anchor` | 0 | 0 | **2** |
| 45 | `25_signature_block_underscores_txtpos` | FAIL | FAIL | `18_displacement`, `60_text_column_right_edge` | 0 | 0 | **0** |
| 46 | `381_incident_report_timeline` | FAIL | pass | `18_displacement`, `59_shape_anchor`, `60_text_column_right_edge` | 0 | 0 | **0** |
| 47 | `383_api_docs_page` | FAIL | pass | `47_margins`, `60_text_column_right_edge`, `66_table_cell_width` | 0 | 0 | **0** |
| 48 | `417_rotate180_and_mirrored` | FAIL | pass | `17_matched_runs`, `18_displacement`, `27_text_off_page` | 0 | 0 | **0** |
| 49 | `58_header_rule_footer_rule` | FAIL | pass | `18_displacement`, `27_text_off_page`, `44_header_footer` | 0 | 0 | **0** |
| 50 | `602_bookmarked_annual_report` | FAIL | pass | `18_displacement`, `27_text_off_page`, `52_outline` | 0 | 0 | **0** |
| 51 | `form16-part-b` | FAIL | pass | `18_displacement`, `27_text_off_page` | 0 | 0 | **0** |
| 52 | `one-page-rotated-180-degrees` | FAIL | pass | `18_displacement`, `27_text_off_page`, `43_within_10pt_x`, `60_text_column_right_edge`, `62_table_columns`, `63_table_rows` | 0 | 0 | **0** |
| 53 | `table-across-page-break-repeated-header` | FAIL | pass | `18_displacement`, `27_text_off_page`, `44_header_footer`, `60_text_column_right_edge` | 0 | 0 | **0** |
| 54 | `very-long-single-column-table` | FAIL | pass | `18_displacement`, `27_text_off_page`, `44_header_footer` | 0 | 0 | **0** |


Sorting by predicted deficit is the whole story of the class: the five body-text carriers
(`policy-2col-spanning-section-heading`, `academic-paper-ieee-2col-abstract`,
`magazine-2col-pullquote-spanning`, `69_two_col_legal_numbered_clauses`,
`65_two_col_full_width_figure_caption`) hold 8,592 of the 11,573 characters (74 %). The last twenty are
stamps carrying 4–50 characters each.

### 1.2 Why 29 of the 33 `45` failures are the same fault

`45_char_accuracy` (`verify_google.py:4143-4186`) is `100 · |multiset(s) ∩ multiset(g)| / max(|s|,|g|)`
with a **97 %** threshold. If the deficit is `d` characters out of `n`, the ratio is `100·(n−d)/n`, so
the two checks are the same measurement at two thresholds: **04 fires on any d > 0, 45 fires when
d > 3 % of the document.**

That model predicts the observed `45` verdict on **50 of the 54** documents. All four misses sit within
0.2 pt of the threshold (`03_stamp_vertical_90deg` 96.9 predicted / passes, `312_affidavit_stamp_paper`
96.9 / fails, `353_admit_card` 97.0 / fails, `25_signature_block_underscores_txtpos` 100.0 / fails),
where rounding and one or two extra glyphs on the render side decide it. The four `45`-only documents
carry **0** boxed characters, which is why they are not in this table at all.

### 1.3 The four `45`-only documents are the check, not the engine

They pass `04` (every source character is in the render) and fail `45`, so the render must carry
**more** glyphs than the source — `|g| > |s|` with nothing missing. Two mechanisms, both measured:

| document | glyphs `|s|` | `<w:tab/>` in the `.docx` | predicted ratio `100·|s|/(|s|+tabs)` | observed 45 |
|---|---:|---:|---:|---|
| `405_sheet_music_lyrics` | 289 | 24 | **92.3** | FAIL |
| `bank-statement-horizontal-rules-only` | 2,572 | 140 | **94.8** | FAIL |
| `boq-horizontal-rules-only` | 1,916 | 118 | **94.2** | FAIL |
| `600_reviewed_invoice_with_annotations` | 639 | 1 | 99.8 → not this | FAIL |

`04`'s normaliser strips `U+200B` and says why (`verify_google.py:355-364`: *"Google's PDF export
writes one U+200B for every `<w:tab/>`"*). `45`'s `_glyphs` (`verify_google.py:4150`) strips
`[\s\u00a0\x00-\x1f\x7f]` and **not** `U+200B`, so every tab in the `.docx` is charged as an extra
glyph against the ratio. Measured over the 152 documents that pass `04`: the model's lowest predicted
ratios are 97.4 (`402_calendar_month_grid`), 97.8, 97.9 — and then the three above at 94.8, 94.2,
92.3. **No overlap**: the three tab-driven failures are exactly the three documents the model puts
below 97.

`600_reviewed_invoice_with_annotations` is the fourth and a different thing: its `.docx` carries
**730** normalised characters against the source's **639**, i.e. 91 characters of annotation text
that `fitz`'s page text does not read and the engine does write. `04` passes (nothing missing), `45`
reads 639/730 = 87.5. That is the instrument asymmetry already recorded in
`FINDINGS/t12-annotation-text-is-not-in-the-source-reader-0206.md`, not a render loss.

**So `45`'s own number needs no engine fix on those four, and 04's does.**

---

## 2. What the missing characters actually are

The characters are read out of `word/document.xml` (`<w:txbxContent>` → `<w:r>` → `<w:t>` with
`<w:rFonts w:ascii>`, `<w:sz>`) together with the drawing's `<wp:positionH>/<wp:positionV>` offset
(EMU→pt). Each string was then matched against the **source PDF's own text layer** at the same y
(±4 pt): **148 of 149 boxes across the three documents below are the source's text at the source's
position**, so these are not invented strings and not duplicated ones.

Across all 42 box-carrying failures the predicted deficit is **10,843 letters, 363 digits, 228
commas/full stops, 118 other punctuation** — ordinary prose, not symbols, not control characters. The
only non-Latin characters in the whole set are 47 Devanagari characters on one document
(`13_stamp_non_english`) plus 10 bullets. By face: Times New Roman 9 pt 4,804 chars, Times New Roman
8.5 pt 4,589, Times New Roman 7 pt 583, DejaVuSans 6.5 pt 580, DejaVuSans 7.5 pt 381, Arial 6 pt 283.

### 2.1 `policy-2col-spanning-section-heading` — 3,041 boxed chars, 2,586 predicted missing, 62 boxes

Two-column A4 policy, page 1. Lines 1–6 flow as paragraphs; **from the seventh line on, every line on
the page is a text box.** Font Times New Roman 9 pt throughout (2,819 of 3,041 chars), body prose in
both columns, x = 51.0 pt (left column) and 307.6 pt (right column), y from 127.8 pt to the foot:

| y (pt) | x (pt) | box w (pt) | text (first 70 chars) |
|---:|---:|---:|---|
| 127.8 | 307.6 | 278.9 | `Sick leave is granted on production of a medical certificate` |
| 140.7 | 307.6 | 278.9 | `where the absence exceeds two consecutive working days.` |
| 153.6 | 51.0 | 278.9 | `consequences of taking leave without prior approval. It applies` |
| 153.6 | 307.6 | 278.9 | `Certificates must be issued by a registered medical practitioner` |
| 179.4 | 51.0 | 278.9 | `4.7. Employees on fixed-term contracts…` |

What is lost is whole sentences of the leave policy — including the numbering prefix `4.7.` — not a
glyph, not a space, not a ligature.

### 2.2 `academic-paper-ieee-2col-abstract` — 2,942 boxed chars, 2,505 predicted missing, 51 boxes

Two-column IEEE paper, Times New Roman 8.5 pt (2,910 of 2,942 chars), x = 45.4 / 306.1 pt, y 240.7 →
352.3 pt: the entire abstract and the first paragraphs of both columns.

| y (pt) | x (pt) | text |
|---:|---:|---|
| 240.7 | 54.4 | `The extraction of reading order from multi-column documents` |
| 252.3 | 45.4 | `remains one of the least reliable steps in the conversion pipeline.` |
| 282.7 | 306.1 | `disagreements resolved by a third. Inter-annotator` |
| 294.3 | 306.1 | `order was 0.97 by Cohen's kappa, which…` |

### 2.3 `magazine-2col-pullquote-spanning` — 2,182 boxed chars, 1,811 predicted missing, 37 boxes

Same body shape (Times New Roman 9 pt, x = 45.4 / 306.1, y 345.5–410.0) **plus the pull quote**, which
is text inside a drawn outline: Times New Roman **15 pt**, x = 162.8 pt, y = 460.8 pt, width 324.5 pt,
`"A station is not a destination. It is…"`. The caption above it is Arial 7 pt at y = 323.0.
`-Dp2w.zganchor=false` leaves this document at 37 boxes / 2,182 chars — the pull quote's box comes
from the closed-outline rule (`DocxWriter.java:3206`, `containerOf(ctx.curShapes, b)`), not from the
zero-gap rule, and a shape's text has no other OOXML carrier.

### 2.4 Three stamps, to show what the small end is

| document | box | font / size | position | text |
|---|---|---|---|---|
| `06_rect_paid_stamp_red_transparent` | 1 box, 4 chars | Times New Roman **44 pt** | y 334.8, x 134.0 | `PAID` |
| `09_stamp_font_not_embedded` | 1 box, 17 chars | Arial 17 pt | y 427.0, x 164.9 | `FY 2024-25AUDITED` |
| `13_stamp_non_english` | 1 box, 47 chars | **NotoSansDevanagari 11 pt** | y 448.9, x 294.2 | `प्रमाणित प्रतिलिपि` / `कन्नड़ अनुवाद विभाग, बेंगलुरु` |

A stamp is *supposed* to be a positioned box — the page drew it as a mark over the paper — so for these
the construct is a trade, not a mistake: `04` cannot pass on them while Google refuses to read a text
box, and there is no other construct that carries a 44 pt `PAID` at a page coordinate. That is the
honest ceiling of the class and it is 20 of the 54.

---

## 3. Where the loss is: extraction, encoding/font-subset, or layout?

**None of the three. All three are ruled out by measurement, and the loss is at Google's import of the
construct.**

* **Not extraction.** For every one of the 42 box-carrying failures, the source's characters are all
  present in the `.docx`: `norm_text(source) − norm_text(whole .docx) = 0` on 41 of 42. The single
  exception is `38_faux_bold_italic_synthesised` (+19 chars), and that document carries **no box** —
  it is one of the twelve in §7.
* **Not encoding or font-subset.** The missing characters are whole words (`Sick leave is granted…`),
  set in a face that is present and readable everywhere else on the same page — the same Times New
  Roman 9 pt body text that the render *does* carry. Nothing is substituted: a substitution would move
  the deficit to `05_chars_extra` (extra glyphs) rather than leave a hole. There is no `U+FFFD`, no
  private-use code point and no ligature in the predicted deficit (§2). The one non-Latin case is
  Devanagari written as Devanagari, in NotoSansDevanagari, in a box.
* **Not layout.** The boxes are at the page's own coordinates: 148 of 149 sampled boxes match the
  source PDF's span at the same y to within ±4 pt. The text is where the page put it. `18_displacement`
  is a different class and 32 of these 54 documents fail it for its own reasons.

What is left is the construct. Google Docs imports `<wps:txbx>` inside `<wp:anchor>` as a **picture**:
it appears in the document, it prints, and it has no text layer, so the export's text stops at the box
boundary. The engine's own docblock already says this (`DocxWriter.java:410-417`: *"Google Docs does not
read the text of a floating drawing… so every character in it is missing from the export, while
LibreOffice keeps all of them"*), and the one causal Google measurement in the record is
`FINDINGS/04_chars_missing-GOOGLE-35-TO-39-AND-26-OVERLAP-IS-THE-PRICE-0315-fixer.md`: on
`69_two_col_legal_numbered_clauses`, boxes 36 / 1,358 chars → 0 / 0 moved the document from 35/42 to
39/42 with **`04_chars_missing` and `45_char_accuracy` both turning to PASS** and no text edited.

---

## 4. The ONE engine code site

> **`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:4627–4650`** — the zero-gap anchor rule in
> `flowFromBox()`. It fires when the flow cannot reach a line's own y (`err >= ZERO_GAP_FLOOR_PT`, 6 pt,
> after the page-fit clamp), and instead of writing the line as a `<w:p>` it calls
> `anchorBox(sb, p, b, ctx)` at **:4644**, which reaches `anchorShape()` and emits
> `<wps:txbx><w:txbxContent>` at **:5727**. `:4650` (`if (PAGE_POSITION_ON_ANCHOR) ctx.positioned =
> true;`) then latches the page, and `:3188` (`if (ctx.positioned && !anyRotated)`) routes **every later
> box on that page** through the same writer.

The mechanism in one sentence: **a line the flow cannot place is written as an anchored text box
instead of a paragraph, and Google Docs imports an anchored text box as a picture — so the characters
survive in the `.docx` and vanish from the render's text layer, which is exactly what `04` measures.**

### 4.1 Measured attribution — four arms, one document set

Same engine, same corpus, only the flag differs. Boxes / characters inside `<w:txbxContent>`:

| document | HEAD | `-Dp2w.zganchor=false` | `-Dp2w.pagepos=0` | both |
|---|---|---|---|---|
| `policy-2col-spanning-section-heading` | 62 / 3,041 | **0 / 0** | 58 / 2,879 | 0 / 0 |
| `academic-paper-ieee-2col-abstract` | 51 / 2,942 | **0 / 0** | 51 / 2,942 | 0 / 0 |
| `69_two_col_legal_numbered_clauses` | 36 / 1,358 | 7 / 242 | 30 / 1,062 | 7 / 242 |
| `323_credit_card_statement` | 13 / 222 | 4 / 26 | 12 / 70 | 4 / 26 |
| `322_mutual_fund_factsheet` | 8 / 362 | 2 / 17 | — | — |
| `311_fir_police_form` | 3 / 206 | **0 / 0** | — | — |
| `magazine-2col-pullquote-spanning` | 37 / 2,182 | 37 / 2,182 | 37 / 2,182 | 37 / 2,182 |
| `65_two_col_full_width_figure_caption` | 25 / 627 | 25 / 627 | 25 / 627 | 25 / 627 |
| `400_comic_page_speech_bubbles` | 25 / 275 | 25 / 275 | 25 / 275 | 25 / 275 |

Run over all 42 box-carrying failures, `-Dp2w.zganchor=false` removes **7,949 of 13,545 boxed
characters (58.7 %)** and takes **five** documents to zero boxes. It moves exactly eight documents:

| document | HEAD boxes / chars | `zganchor=false` |
|---|---|---|
| `policy-2col-spanning-section-heading` | 62 / 3,041 | 0 / 0 |
| `academic-paper-ieee-2col-abstract` | 51 / 2,942 | 0 / 0 |
| `69_two_col_legal_numbered_clauses` | 36 / 1,358 | 7 / 242 |
| `322_mutual_fund_factsheet` | 8 / 362 | 2 / 17 |
| `311_fir_police_form` | 3 / 206 | 0 / 0 |
| `323_credit_card_statement` | 13 / 222 | 4 / 26 |
| `80_gstin_pan_cin_ifsc_table` | 3 / 77 | 0 / 0 |
| `353_admit_card` | 1 / 26 | 0 / 0 |

**The rule, not the latch, is the multiplier at this engine.** `-Dp2w.pagepos=0` alone recovers 167
characters on `policy` and 296 on `69` and nothing anywhere else; turning the rule off removes the
whole page of boxes on `policy` and `academic`. This corrects
`FINDINGS/04_chars_missing-THE-LATCH-NOT-THE-CAP-IS-THE-MULTIPLIER-0225-fixer.md`, which measured the
latch as 24,920 characters — that was engine `b7699196`; at `f4ce54f2` the rule dominates.

**And the site is not the whole class.** The remaining 5,596 boxed characters (37 documents) come from
boxes that the zero-gap rule does not write:

* **text inside a drawn shape** (`DocxWriter.java:3206`, `containerOf(ctx.curShapes, b) != null`):
  the pull quote, the comic speech bubbles, the figure caption, the PID labels, the numbered list in
  its own column, the newspaper headline, the stamp boxes. OOXML has no other carrier for text inside a
  shape, so this is the same *outcome* from a different *decision*.
* **`stampBox`** for the twenty stamp documents (4–50 characters each).

So: one site for 58.7 % of the characters and for the only five documents where a single flag empties
the page; a second construct (shape text) for the rest of the body-text carriers; and stamps as a
trade. A single-site account of all 54 does not survive the measurement, and this is where it breaks.

---

## 5. What was ruled out

1. **Loss at extraction / in the writer's text.** `norm_text(source) − norm_text(.docx) = 0` on 41 of
   the 42 box carriers. The characters are in the file.
2. **Font subsetting / embedding.** The missing text is not a glyph identity problem: it is Latin prose
   in Times New Roman, a face the render carries elsewhere on the same page. The one Devanagari case is
   Devanagari in a Devanagari face. `53_embedded_faces` and `10_font_sizes` are separate classes and 6
   of the 54 fail `10_font_sizes` for their own reasons.
3. **Ligatures, `U+FFFD`, control characters** (`t01_*`, `t12-*` notes). `04`'s unit strips C0 and
   `U+200B` on both sides (`verify_google.py:351`); the predicted deficit contains no `U+FFFD`, no PUA
   code point and no ligature — 10,843 letters, 363 digits, 346 punctuation.
4. **The 120 pt gap cap alone.** `GAP_CAP_TW` (`DocxWriter.java:267`) decides *whether* a gap is a
   position; the anchor rule decides what to do with the line. Measured on 69: boxes 36 → 7 with the
   anchor rule off, and the cap is untouched.
5. **The page-position latch alone.** See §4.1: 167 characters on `policy`, 0 documents.
6. **`45`'s four `45`-only documents as engine defects.** Three are `U+200B` tab markers the check
   counts (§1.3); one is annotation text the source reader does not carry. None of them loses a
   character in the render.
7. **LibreOffice as evidence either way.** Not used. Every number here is from the Google store or from
   the `.docx`. (For the record, the earlier notes measured 63 of 65 of these documents passing `04` in
   a LibreOffice render with a deficit of 0 — which is consistent with "the file is complete" and says
   nothing about Google.)

---

## 6. What would prove this wrong, and the cheapest test

**The claim is: the characters in `<w:txbxContent>` are absent from Google's export text layer, and
nothing else on these pages is.** Three falsifiers, cheapest first:

1. **One export, one grep — 2 minutes, one document.** Export `06_rect_paid_stamp_red_transparent` to
   PDF from Google Docs and search the text layer for `PAID`. The `.docx` holds it once, in one box, at
   44 pt, y = 334.8 / x = 134.0. If `PAID` is in the export's text layer, **the mechanism is dead** and
   `04` is failing for a reason none of this run found. If it is absent while the rest of the page's
   text is present, the mechanism holds on a document with one box and nothing else to confuse it.
2. **The clean arm — 2 minutes, one document, already built.** Convert
   `policy-2col-spanning-section-heading` with `-Dp2w.zganchor=false` (boxes 62/3,041 → 0/0, measured
   above), export it in Google, and score it. Prediction: `04_chars_missing` PASS, `45_char_accuracy`
   PASS, and the six other checks that document fails stay failed. If `04` still fails with zero boxes
   in the file, the site is wrong.
3. **The separator, on a fresh slice.** Re-measure 20 documents in Google on engine `f4ce54f257d15f1c`
   and check the 2×2 again. At HEAD it is 42 box-carrying of 54 failing and **0** of 152 passing. If
   any document passes `04` while its `.docx` carries a box, the construct is not sufficient and the
   census needs the second mechanism named in §7.

**What would not refute it:** a LibreOffice render (it reads the box), a different engine's verdicts
(the 8 older rows), or a document that fails `04` with no box — that is the next section and this note
does not claim it.

---

## 7. The twelve this does not explain

These fail `04` with **no text box at all** in the `.docx`, so the mechanism above cannot be theirs.
`norm_text(source) − norm_text(.docx)` is 0 on eleven of them (`38_faux_bold_italic_synthesised` is
+19, the known faux-bold triple-draw), so the characters are in the file and Google is still not
exporting them:

`25_signature_block_underscores_txtpos`, `381_incident_report_timeline`, `383_api_docs_page`,
`38_faux_bold_italic_synthesised`, `417_rotate180_and_mirrored`, `58_header_rule_footer_rule`,
`601_fillable_admission_form`, `602_bookmarked_annual_report`, `form16-part-b`,
`one-page-rotated-180-degrees`, `table-across-page-break-repeated-header`,
`very-long-single-column-table`.

Nine of these were already listed as *"not determinable — no shape text, passes 04 in LibreOffice, no
committed mechanism"* in `FINDINGS/04_chars_missing-TXBX-CLAIM-REFUTED-54of65-0120-agentB.md`, and this
run does not improve on that. What I can add is a measurement that narrows it: **7 of the 12 carry a
`<w:br w:type="page"/>` and a page-break-free document is 12 of 160 among the passes** — i.e. the
zero-box group is page-break-heavy (58 % vs 7.5 %). That is a lead, not a mechanism: a page break moves
text, it does not delete characters, and nothing in this run separates "Google drops the row after a
break" from "the source's text layer and the export disagree about a character type". The cheapest test
is the same one as §6.1 applied to `very-long-single-column-table` (0 boxes, 4,120 glyphs): export it
and diff the character multisets directly — the deficit is 4,120 characters' worth of room to be
visible in, so one export will say what the missing characters are.

---

## 8. Method — how to reproduce every number

```bash
git clone https://github.com/kavopdf/app CS && cd CS
bash tools/p2w-bench/corpus-fetch.sh          # 214 PDFs, 0 missing
bash tools/p2w-bench/build-engine.sh          # engine 94a1bbbf (all .java) / f4ce54f257d15f1c (docx)
cd tools/engine-verify
java -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
     ConvertAll /scratch/work/p2w/corpus /scratch/work/allout          # 214 .docx, 90 s
java -Dp2w.zganchor=false -cp "…same…" ConvertOne <doc>.pdf out      # the attribution arm
```

* verdicts: `benchmarks/gverify/*.json`, `failed` list, `engine` field — 206 on `f4ce54f257d15f1c`.
* box text: `word/document.xml`, `<w:txbxContent>` → `<w:t>`, unescaped; position from
  `<wp:positionH|V><wp:posOffset>` ÷ 12,700 EMU/pt; face from `<w:rFonts w:ascii>`, size from
  `<w:sz w:val>` ÷ 2.
* source text: `pymupdf` `page.get_text("text")`, normalised with `verify_google.py:351`'s own
  `norm_text` so the number is in the check's unit.
* source confirmation: each box string matched against the source's spans on the same page within
  ±4 pt of the box's y — 148 of 149 boxes on the three documents in §2.
* writer determinism: `ConvertOne` twice → identical `word/document.xml` (sha256 `d92ffab1836bb3c1…`).

**Not measured here, and why:** the Google render PDFs (none committed, no Drive access in this run),
so every "predicted deficit" is a prediction from the `.docx` and §6 is how to settle it in two
minutes per document. `45`'s actual ratios are likewise not in the store; §1.3's ratios are computed
from the check's own formula.
