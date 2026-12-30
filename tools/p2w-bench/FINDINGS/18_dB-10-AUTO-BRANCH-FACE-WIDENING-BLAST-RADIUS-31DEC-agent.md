# 18_displacement — blast radius of widening `DocxWriter.boxExactFace` (AUTO branch)

**Read-only analysis. No Google or LibreOffice render was run; every number below is read from the
committed stores (`benchmarks/gverify/*.json`, `benchmarks/gverify-lo/*.json`) and from the built
`word/document.xml` of the 244 corpus .docx.**

## 0. What the change is, and where it can bite

`DocxWriter.spacing()` writes one of two constructs for a paragraph. In the AUTO branch the box-exact
line box is selected by `boxExactFace(p,size)` (line 460), which today accepts only `DejaVuSerif`
(`BOXEXACT_EM = 1.2002`) and only for `size >= 9.5 pt`. The proposal widens that table to Arial 1.1499,
Times New Roman 1.1499 and Courier New 1.1328 — the three faces `boxExactExactEm` already accepts in
the EXACT branch.

Reachability, read off the source:

* `boxExactFace` is called at lines 6931 and 8020 with the *auto* argument, and its result is passed
  into `spacing(...)` as `boxExactEm`.
* Inside `spacing()`, the auto branch uses that em only under `if (boxExactEm > 0f && !widgetAuto())`
  (line 677) — and there it writes `w:lineRule="exact"` with `w:before = pitch - r_g*size`,
  `w:line = r_g*size`.
* Under `widgetAuto()` (line 713) the em is **ignored**: the widget construct returns
  `w:lineRule="auto"` before the em is ever looked at.

So a paragraph can only change if it is an AUTO-branch paragraph, is **not** `widgetAuto()`, its
tallest run is one of the three faces, its size is >= 9.5 pt, and (for a `boxExactWideOnly` document)
its size is <= `WIDE_MAX_PT` = 18 pt. `boxExactFace` also requires `boxExactArm()` =
`boxExactDocOk && LINE_MODE == 0`, and `boxExactFace` itself returns false for `size > 18` in a
`boxExactWideOnly` document (line 462).

Document scopes, as set in `write()` (lines 2365-2399) from the **first-pass** xml:

| flag | predicate |
|:--|:--|
| `boxExactDocOk` | the xml contains no `wps:wsp` |
| `boxExactWideOnly` | xml contains `wps:wsp` **and** no anchored text (`anchoredText()`) |
| `boxExactWideFaceOk` | no anchored text **and** no `<w:tbl>` |

## 1. Corpus and method

The 244 built corpus .docx were **not** at `/scratch/work/p2w/out/` in this sandbox (that path is
absent). The same 244 files are committed in the repo at `tools/engine-verify/--help/*.docx`; their
`word/document.xml` sha256 matches the `docxml` field of every `benchmarks/gverify/*.json` record and
of every `benchmarks/gverify-lo/*.json` record used below, so these are the measured bytes.

Per document I read `word/document.xml` and counted:

* (1) paragraphs whose `<w:spacing/>` carries `w:lineRule="auto"`;
* (2) the face and `w:sz` (half-points, shown here in pt) of the tallest run of each such paragraph —
  the same `tallestFace()` the engine uses;
* (3) presence of `<w:tbl>` and of `wps:wsp`;
* (4) the gverify record: `passed/total`, `failed[]`, `displacement.med_dy`, `worst_dy`, `n_out`, and
  the per-page `budget`.

Corpus totals: 185 of 244 documents carry at least one `lineRule="auto"` paragraph; 152 carry
`<w:tbl>`; 219 carry `wps:wsp`.

## 2. Scope (a) — every `boxExactDocOk` document: **0 affected**

25 documents are `boxExactDocOk` (no `wps:wsp`). **None of them has a single `lineRule="auto"`
paragraph whose tallest run is Arial, Times New Roman or Courier New at >= 9.5 pt.** The only auto
paragraphs in that set are `DejaVuSerif` (310, 313, 321 — already accepted), `DejaVuSans` (362) and
`NotoSans`/`NotoSansDevanagari` (78); the other 21 documents have no auto paragraphs at all.

Three of them (310_court_judgment, 313_power_of_attorney, 321_auditors_report) carry `DejaVuSerif`
auto paragraphs >= 9.5 pt that are still written `w:lineRule="auto"` — i.e. they are `widgetAuto()`
documents, where the box-exact em is ignored by the widget construct. They would not move under the
widening either way.

**Scope (a) count: 0 documents.**

## 3. Scope (b) — `boxExactWideOnly && boxExactWideFaceOk`: **31 affected**

49 documents satisfy `boxExactWideOnly && boxExactWideFaceOk` (has `wps:wsp`, no anchored text, no
`<w:tbl>`). Of those, **31 carry at least one `lineRule="auto"` paragraph whose tallest run is one of
the three faces at 9.5-18 pt** — i.e. 31 documents whose `word/document.xml` would change.

The 18 scope-(b) documents that would **not** change carry no auto paragraph in those faces at all.

| document | auto paras (all) | auto paras in the 3 faces, 9.5-18 pt | faces / sizes of those paragraphs | fails 18_displacement (Google) | med_dy | sign | worst_dy | n_out | budget |
|:--|--:|--:|:--|:--|--:|:--|--:|--:|:--|
| `12_stamp_across_page_break` | 42 | 33 | Times New Roman 10pt x25; Times New Roman 10.5pt x1; Times New Roman 13pt x1; Times New Roman 16pt x6 | no | 1.5 | positive (render low) | 3.0 | 0 | - |
| `17_three_column_widths_txtpos` | 18 | 2 | Arial 12pt x1; Times New Roman 11pt x1 | no | 1.5 | positive (render low) | 1.7 | 0 | - |
| `18_centred_heading_left_body_txtpos` | 21 | 15 | Times New Roman 10pt x7; Times New Roman 10.5pt x6; Times New Roman 11pt x1; Times New Roman 13pt x1 | no | 0.0 | zero | 1.3 | 0 | - |
| `19_hanging_indent_txtpos` | 22 | 19 | Arial 12pt x1; Times New Roman 10pt x13; Times New Roman 10.5pt x4; Times New Roman 11pt x1 | no | -1.3 | negative (render high) | 2.1 | 0 | - |
| `21_form_labels_x60_values_x300_txtpos` | 28 | 21 | Arial 12pt x1; Times New Roman 9.5pt x19; Times New Roman 11pt x1 | no | -1.3 | negative (render high) | 2.3 | 0 | - |
| `24_address_block_indents_txtpos` | 26 | 21 | Arial 12pt x1; Times New Roman 9.5pt x1; Times New Roman 10.5pt x18; Times New Roman 11pt x1 | no | -1.1 | negative (render high) | 2.1 | 0 | - |
| `26_footnote_marker_bottom_note_txtpos` | 22 | 11 | Times New Roman 9.5pt x8; Times New Roman 10pt x1; Times New Roman 11.5pt x1; Times New Roman 12pt x1 | no | -0.5 | negative (render high) | 1.4 | 0 | - |
| `28_value_overflows_cell_txtpos` | 22 | 3 | Arial 12pt x1; Times New Roman 9.5pt x1; Times New Roman 11pt x1 | YES | 1.7 | positive (render low) | 4.1 | 11 | 3 |
| `31_times_body_arial_headings` | 23 | 20 | Arial 12pt x1; Times New Roman 10pt x3; Times New Roman 10.5pt x15; Times New Roman 11pt x1 | no | -1.1 | negative (render high) | 2.2 | 0 | - |
| `32_serif_nondefault_body` | 18 | 15 | Times New Roman 9.5pt x1; Times New Roman 10.5pt x1; Times New Roman 11pt x12; Times New Roman 15pt x1 | no | -1.9 | negative (render high) | 3.2 | 0 | - |
| `34_monospace_document` | 40 | 1 | Courier New 11pt x1 | YES | -23.3 | negative (render high) | 45.0 | 40 | 3 |
| `37_font_not_embedded_substitution` | 17 | 14 | Arial 11pt x1; Times New Roman 10pt x4; Times New Roman 10.5pt x9 | no | -0.0 | zero | 1.3 | 0 | - |
| `44_coloured_underlined_hyperlinks` | 18 | 15 | Arial 12pt x1; Times New Roman 10pt x7; Times New Roman 10.5pt x6; Times New Roman 11.5pt x1 | no | -1.1 | negative (render high) | 2.1 | 0 | - |
| `45_coloured_callout_box` | 17 | 15 | Arial 9.5pt x1; Arial 11pt x1; Times New Roman 9.5pt x3; Times New Roman 10pt x1; Times New Roman 10.5pt x8; Times New Roman 11.5pt x1 | no | -0.1 | negative (render high) | 1.3 | 0 | - |
| `46_chart_coloured_labels_body_text` | 28 | 7 | Arial 11pt x1; Times New Roman 10pt x5; Times New Roman 11pt x1 | YES | -10.7 | negative (render high) | 18.8 | 28 | 2 |
| `47_grey_body_black_headings` | 20 | 18 | Arial 12pt x1; Times New Roman 10.5pt x16; Times New Roman 12pt x1 | no | -1.2 | negative (render high) | 2.1 | 0 | - |
| `48_form_coloured_border_coloured_values` | 18 | 14 | Arial 12pt x1; Times New Roman 9.5pt x12; Times New Roman 12pt x1 | no | 1.1 | positive (render low) | 1.7 | 0 | - |
| `49_coloured_background_block_paragraph` | 18 | 14 | Arial 12pt x1; Times New Roman 10pt x6; Times New Roman 10.5pt x6; Times New Roman 11.5pt x1 | no | -1.3 | negative (render high) | 2.1 | 0 | - |
| `51_two_cm_margins` | 18 | 15 | Arial 11pt x1; Times New Roman 9.5pt x13; Times New Roman 11.5pt x1 | no | 0.0 | zero | 1.2 | 0 | - |
| `53_single_space_body_15_headings` | 21 | 16 | Arial 12pt x1; Times New Roman 9.5pt x1; Times New Roman 10pt x13; Times New Roman 12pt x1 | YES | -2.1 | negative (render high) | 4.8 | 7 | 2 |
| `57_centred_title_page_left_body_pages` | 28 | 25 | Times New Roman 10pt x8; Times New Roman 10.5pt x11; Times New Roman 11pt x1; Times New Roman 12pt x2; Times New Roman 15pt x1; Times New Roman 18pt x2 | YES | -30.3 | negative (render high) | 58.4 | 15 | 2 |
| `58_header_rule_footer_rule` | 17 | 13 | Times New Roman 10pt x11; Times New Roman 11.5pt x2 | YES | -36.4 | negative (render high) | 37.4 | 11 | 2 |
| `70_magazine_drop_cap_photo_caption` | 22 | 1 | Times New Roman 16pt x1 | no | 0.7 | positive (render low) | 5.1 | 0 | - |
| `admission-form-labels-left-boxes-right` | 31 | 2 | Arial 12pt x1; Times New Roman 14pt x1 | YES | -28.1 | negative (render high) | 74.6 | 34 | 2 |
| `bank-statement-horizontal-rules-only` | 56 | 1 | Arial 12pt x1 | YES | -54.8 | negative (render high) | 502.2 | 192 | 10 |
| `boq-horizontal-rules-only` | 33 | 1 | Arial 11pt x1 | YES | -40.2 | negative (render high) | 218.8 | 148 | 8 |
| `checkbox-mixed-07` | 26 | 24 | Arial 9.5pt x2; Arial 10pt x3; Arial 10.5pt x13; Arial 11pt x5; Arial 15pt x1 | no | -0.4 | negative (render high) | 3.1 | 0 | - |
| `checkbox-ticked-06` | 26 | 20 | Arial 9.5pt x1; Arial 10pt x1; Arial 10.5pt x12; Arial 11pt x5; Arial 15pt x1 | YES | 1.7 | positive (render low) | 8.5 | 13 | 3 |
| `journal-2col-with-footnotes` | 57 | 2 | Times New Roman 10pt x1; Times New Roman 16pt x1 | YES | -27.3 | negative (render high) | 104.0 | 67 | 4 |
| `legal-indian-court-03` | 96 | 44 | Times New Roman 11.5pt x42; Times New Roman 13pt x2 | YES | -53.1 | negative (render high) | 119.7 | 110 | 4,3 |
| `table-of-contents-dot-leaders` | 54 | 23 | Times New Roman 10pt x22; Times New Roman 17pt x1 | YES | 1.2 | positive (render low) | 5.8 | 17 | 4 |

All 31 are `wps:wsp` documents with no anchored text and no `<w:tbl>`; all 31 gverify records and all
31 LibreOffice records carry the `docxml` hash of the current build, so neither store is stale for
these documents.

## 4. The LibreOffice leg

The LO store is `benchmarks/gverify-lo/*.json` (244 records, fields `passed`, `total`, `failed[]`,
`ok`, `checks{...}` — the LO displacement detail sits at `checks.18_displacement.detail`). All 31
affected documents have a current LO record (`docxml` == sha256 of the built `word/document.xml`).

**15 of the 31 currently pass every LO check** and are therefore the regression surface:

| document | auto paras in the 3 faces | LO passed/total | LO med_dy | LO 18_displacement |
|:--|--:|:--|--:|:--|
| `17_three_column_widths_txtpos` | 2 | 42/42 | -1.8 | ok (n_out 0) |
| `18_centred_heading_left_body_txtpos` | 15 | 42/42 | -1.8 | ok (n_out 0) |
| `19_hanging_indent_txtpos` | 19 | 42/42 | -1.6 | ok (n_out 0) |
| `24_address_block_indents_txtpos` | 21 | 42/42 | -1.6 | ok (n_out 0) |
| `26_footnote_marker_bottom_note_txtpos` | 11 | 42/42 | -1.7 | ok (n_out 0) |
| `31_times_body_arial_headings` | 20 | 42/42 | -1.6 | ok (n_out 0) |
| `32_serif_nondefault_body` | 15 | 42/42 | -2.0 | ok (n_out 0) |
| `37_font_not_embedded_substitution` | 14 | 42/42 | -1.6 | ok (n_out 0) |
| `45_coloured_callout_box` | 15 | 42/42 | -1.8 | ok (n_out 0) |
| `47_grey_body_black_headings` | 18 | 42/42 | -1.7 | ok (n_out 0) |
| `48_form_coloured_border_coloured_values` | 14 | 42/42 | -1.9 | ok (n_out 0) |
| `49_coloured_background_block_paragraph` | 14 | 42/42 | -1.8 | ok (n_out 0) |
| `51_two_cm_margins` | 15 | 42/42 | -1.7 | ok (n_out 0) |
| `57_centred_title_page_left_body_pages` | 25 | 42/42 | -1.8 | ok (n_out 0) |
| `58_header_rule_footer_rule` | 13 | 42/42 | -1.8 | ok (n_out 0) |

The other 16 already fail at least one LO check, so they cannot regress in the "clean -> dirty"
sense; they can still lose checks.

## 5. What the change actually does numerically, and who could get worse

For an affected paragraph the construct moves from

    before = pitch - 1.15*size,  w:line = 240,  lineRule = auto
to

    before = pitch - r_g*size,   w:line = r_g*size, lineRule = exact

with `r_g` = 1.1499 (Arial, Times New Roman) or 1.1328 (Courier New). Because `r_g` is within
0.0001 em of `AUTO_LINE_EM` (1.15) for Arial and Times New Roman, the *advance* is essentially
unchanged for both readers (Google: `before + its own box` = pitch before and after; LibreOffice:
the construct is explicitly built to leave its advance where HEAD had it). The residual change is
the **baseline**: in Google the baseline inside the box moves from `0.905*size` (the reader ascent)
to `LINE_BASE*r_g*size` = `0.8*1.1499*size`, i.e. **down by ~0.015*size pt** (~0.15 pt at 10 pt,
~0.18 pt at 12 pt) per affected paragraph; for Courier New the shift is ~0.0012*size pt. LibreOffice
baselines move by the analogous `0.2*(lineTw - r_g*size)` term of the exact construct.

So the widening is close to a rule-mode flip with a sub-0.2 pt downward nudge in Google. The
documents where that nudge is adverse are those whose render is already **low** (positive `med_dy`):

| document | auto paras in the 3 faces | Google med_dy | Google n_out / budget | LO status |
|:--|--:|--:|:--|:--|
| `12_stamp_across_page_break` | 33 | +1.5 | 0 / - | LO already failing |
| `17_three_column_widths_txtpos` | 2 | +1.5 | 0 / - | LO clean |
| `28_value_overflows_cell_txtpos` | 3 | +1.7 | 11 / 3 | LO already failing |
| `48_form_coloured_border_coloured_values` | 14 | +1.1 | 0 / - | LO clean |
| `70_magazine_drop_cap_photo_caption` | 1 | +0.7 | 0 / - | LO already failing |
| `checkbox-ticked-06` | 20 | +1.7 | 13 / 3 | LO already failing |
| `table-of-contents-dot-leaders` | 23 | +1.2 | 17 / 4 | LO already failing |

Of these, the ones with both a positive `med_dy` and a large share of affected paragraphs are the
plausible losers: **12_stamp_across_page_break** (33 of 42 auto paragraphs, med_dy +1.5),
**checkbox-ticked-06** (20 of 26, med_dy +1.7, already fails 18_displacement with n_out 13 against a
budget of 3), **table-of-contents-dot-leaders** (23 of 54, med_dy +1.2, n_out 17 vs budget 4) and
**28_value_overflows_cell_txtpos** (med_dy +1.7, n_out 11 vs budget 3).

On the LibreOffice leg the exposure is different: the 15 LO-clean documents all sit at med_dy about
-1.6 to -2.0 pt (render slightly high) with n_out 0, and any downward baseline term of ~0.2 pt per
affected paragraph, accumulated over the paragraphs on a page, is exactly the direction that turns a
clean 18_displacement into a failure. The largest exposures there are the LO-clean documents with
the most affected paragraphs: **57_centred_title_page_left_body_pages** (25), **24_address_block_indents_txtpos**
(21), **31_times_body_arial_headings** (20), **19_hanging_indent_txtpos** (19), **47_grey_body_black_headings**
(18), **18_centred_heading_left_body_txtpos** (15), **32_serif_nondefault_body** (15),
**44_coloured_underlined_hyperlinks** (15 — LO already failing), **45_coloured_callout_box** (15),
**51_two_cm_margins** (15), **48_form_coloured_border_coloured_values** (14),
**49_coloured_background_block_paragraph** (14), **37_font_not_embedded_substitution** (14),
**58_header_rule_footer_rule** (13), **26_footnote_marker_bottom_note_txtpos** (11),
**17_three_column_widths_txtpos** (2).

Two of the LO-clean documents also currently fail Google 18_displacement — 57_centred_title_page_left_body_pages
(n_out 15, budget 2) and 58_header_rule_footer_rule (n_out 11, budget 2) — so they are the only ones
where the change could plausibly buy a Google gain at an LO cost.

## 6. Caveat that limits the blast radius further

The em returned by `boxExactFace` is read only under `!widgetAuto()`. `widgetAuto()` is
`LINE_MODE == 0 && docWidgets > 0 && docSourcePages == 1`, where `docWidgets` is the count of
`PDAnnotationWidget` in the source PDF (`PdfToWord.Report.widgets`) and `docSourcePages` its page
count. Neither number is recorded in the docx or in either committed store, so `widgetAuto()` cannot
be decided per document from the bytes. If any of the 31 affected documents is a one-sheet source
carrying form widgets, its auto paragraphs are the widget construct and the widening would leave it
byte-identical. The evidence against that for these 31: their auto paragraphs write `w:line="240"`
(the fallback auto construct) rather than the widget construct's solved multiple, and the LibreOffice
`51_field_values` check records 0 field widgets in every one of them. Treat the 31 as the upper bound.

## 7. Appendix — all 244 documents

`auto` = paragraphs with `w:lineRule="auto"`; `faces` = face and size of the tallest run of those
paragraphs; `tbl` / `wsp` = the document contains `<w:tbl>` / `wps:wsp`; `scope` = `a` for
`boxExactDocOk`, `b` for `boxExactWideOnly && boxExactWideFaceOk`, `-` for neither; the record columns
are the Google gverify record.

| document | auto | faces (auto paragraphs) | tbl | wsp | scope | passed/total | failed[] | med_dy | worst_dy | n_out | budget |
|:--|--:|:--|:--|:--|:--|:--|:--|--:|--:|--:|:--|
| `01_stamp_rotated_15deg_upright` | 22 | Arial 16pt x1; Arial 10.5pt x1; Arial 9.5pt x2; Arial 9pt x2; Arial 8.5pt x6; Times New Roman 8.5pt x1; Arial 8pt x7; Arial 7.5pt x2 | yes | yes | - | 38/42 | 04_chars_missing, 13_text_colours, 18_displacement, 59_shape_anchor | 3.6 | 61.1 | 48 | 4 |
| `02_stamp_rotated_15deg_upleft` | 11 | Arial 16pt x1; Arial 10.5pt x1; Arial 9pt x2; Arial 8.5pt x3; Arial 8pt x4 | yes | yes | - | 38/42 | 04_chars_missing, 13_text_colours, 18_displacement, 59_shape_anchor | 21.5 | 177.5 | 70 | 5 |
| `03_stamp_vertical_90deg` | 5 | Arial 13pt x1; Arial 10pt x1; Arial 7.5pt x3 | yes | yes | - | 37/44 | 04_chars_missing, 13_text_colours, 18_displacement, 23_line_pitch, 59_shape_anchor, 62_table_columns, 63_table_rows | 35.4 | 89.2 | 91 | 5 |
| `041122-Account_Opening_Form` | 349 | Effra 1pt x320; Effra-Medium 1pt x29 | yes | yes | - | 26/47 | 04_chars_missing, 05_chars_extra, 10_font_sizes, 14_filled_shapes, 17_matched_runs, 18_displacement, 23_line_pitch, 32_stroke_lines, 34a_span_size_match, 37_super_subscript, 38_list_markers, 42_justification_edges, 43_within_10pt_x, 44_header_footer, 45_char_accuracy, 47_margins, 59_shape_anchor, 60_text_column_right_edge, 62_table_columns, 65_table_span_down, 66_table_cell_width | -110.9 | 621.1 | 837 | 12,5,3,6,4,4,2,7,6 |
| `04_stamp_180deg_upside_down` | 13 | Times New Roman 17pt x1; Arial 10.5pt x1; Arial 9pt x3; Times New Roman 9pt x1; Arial 8.5pt x1; Times New Roman 8.5pt x1; Arial 8pt x5 | yes | yes | - | 37/42 | 04_chars_missing, 13_text_colours, 18_displacement, 59_shape_anchor, 60_text_column_right_edge | 14.1 | 20.8 | 37 | 3 |
| `05_round_company_seal_curved_text` | 16 | Arial 13pt x1; Times New Roman 13pt x1; Times New Roman 11pt x8; Times New Roman 10.5pt x2; Arial 9pt x2; Times New Roman 9pt x2 | no | yes | - | 37/42 | 04_chars_missing, 13_text_colours, 17_matched_runs, 45_char_accuracy, 59_shape_anchor | -2.0 | 2.7 | 0 | - |
| `06_rect_paid_stamp_red_transparent` | 15 | Times New Roman 44pt x1; Arial 9.5pt x2; Arial 8.5pt x5; Arial 8pt x3; Arial 7.5pt x3; Arial 7pt x1 | yes | yes | - | 38/42 | 04_chars_missing, 13_text_colours, 18_displacement, 59_shape_anchor | 7.0 | 7.7 | 90 | 6 |
| `07_stamp_over_table` | 17 | Arial 16pt x1; Arial 10.5pt x1; Arial 9.5pt x1; Arial 9pt x2; Arial 8.5pt x5; Arial 8pt x5; Times New Roman 8pt x2 | yes | yes | - | 36/42 | 04_chars_missing, 13_text_colours, 18_displacement, 43_within_10pt_x, 47_margins, 59_shape_anchor | 3.6 | 267.8 | 50 | 4 |
| `08_two_overlapping_stamps` | 11 | Arial 12pt x1; Arial 10.5pt x1; Arial 9pt x4; Arial 8.5pt x3; Arial 8pt x2 | yes | yes | - | 36/42 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 45_char_accuracy, 59_shape_anchor | 6.6 | 18.4 | 14 | 2 |
| `09_stamp_font_not_embedded` | 17 | Arial 17pt x1; Times New Roman 12pt x1; Times New Roman 11pt x7; Times New Roman 10.5pt x3; Times New Roman 10pt x1; Times New Roman 9pt x1; Arial 8pt x2; Arial 7.5pt x1 | no | yes | - | 39/42 | 04_chars_missing, 13_text_colours, 59_shape_anchor | -1.3 | 2.1 | 0 | - |
| `10_stamp_as_image` | 13 | Arial 16pt x1; Arial 10.5pt x1; Arial 9pt x3; Arial 8.5pt x5; Arial 8pt x3 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | 1.8 | 5.6 | 20 | 3 |
| `11_stamp_with_signature_image` | 18 | Arial 13pt x1; Times New Roman 12pt x1; Times New Roman 10.5pt x9; Times New Roman 10pt x3; Times New Roman 9pt x2; Arial 8pt x1; Times New Roman 8pt x1 | no | yes | - | 38/42 | 04_chars_missing, 13_text_colours, 17_matched_runs, 45_char_accuracy | -1.8 | 2.7 | 0 | - |
| `12_stamp_across_page_break` | 42 | Times New Roman 16pt x6; Times New Roman 13pt x1; Times New Roman 10.5pt x1; Times New Roman 10pt x25; Times New Roman 9pt x5; Times New Roman 8pt x4 | no | yes | b | 40/42 | 05_chars_extra, 27_text_off_page | 1.5 | 3.0 | 0 | - |
| `13_stamp_non_english` | 10 | Arial 13pt x1; Times New Roman 12.5pt x1; Times New Roman 10.5pt x3; Times New Roman 10pt x3; Times New Roman 9pt x1; Arial 8pt x1 | yes | yes | - | 36/42 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 45_char_accuracy, 59_shape_anchor | 22.5 | 25.5 | 15 | 2 |
| `14_stamp_chars_positioned_td` | 11 | Arial 16pt x1; Arial 10.5pt x1; Arial 9pt x3; Arial 8.5pt x3; Arial 8pt x3 | yes | yes | - | 36/42 | 04_chars_missing, 13_text_colours, 18_displacement, 45_char_accuracy, 59_shape_anchor, 60_text_column_right_edge | 4.1 | 7.9 | 35 | 3 |
| `15_stamp_on_scanned_page` | 0 | - | no | yes | - | 34/42 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 31_pages_lost_their_text, 44_header_footer, 45_char_accuracy, 59_shape_anchor | 0.0 | 0 | 0 | - |
| `16_right_aligned_amounts_txtpos` | 7 | Arial 12pt x1; Times New Roman 11pt x1; Arial 8.5pt x1; Times New Roman 8.5pt x3; Arial 8pt x1 | yes | yes | - | 41/42 | 18_displacement | 8.2 | 32.7 | 53 | 4 |
| `17_three_column_widths_txtpos` | 18 | Arial 12pt x1; Times New Roman 11pt x1; Arial 9pt x1; Times New Roman 9pt x8; Times New Roman 8.5pt x5; Arial 8pt x2 | no | yes | b | 42/42 | (none) | 1.5 | 1.7 | 0 | - |
| `18_centred_heading_left_body_txtpos` | 21 | Times New Roman 13pt x1; Times New Roman 11pt x1; Times New Roman 10.5pt x6; Times New Roman 10pt x7; Times New Roman 9pt x3; Times New Roman 8.5pt x3 | no | yes | b | 42/42 | (none) | 0.0 | 1.3 | 0 | - |
| `19_hanging_indent_txtpos` | 22 | Arial 12pt x1; Times New Roman 11pt x1; Times New Roman 10.5pt x4; Times New Roman 10pt x13; Times New Roman 9pt x1; Times New Roman 8.5pt x1; Arial 8pt x1 | no | yes | b | 42/42 | (none) | -1.3 | 2.1 | 0 | - |
| `20_numbered_list_separate_column_txtpos` | 0 | - | yes | yes | - | 36/42 | 04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch, 44_header_footer, 45_char_accuracy | 100.6 | 214.5 | 28 | 2 |
| `21_form_labels_x60_values_x300_txtpos` | 28 | Arial 12pt x1; Times New Roman 11pt x1; Times New Roman 9.5pt x19; Times New Roman 9pt x4; Times New Roman 8.5pt x1; Arial 8pt x1; Times New Roman 8pt x1 | no | yes | b | 40/42 | 43_within_10pt_x, 47_margins | -1.3 | 2.3 | 0 | - |
| `22_invoice_four_columns_txtpos` | 10 | Arial 12pt x1; Times New Roman 11pt x1; Times New Roman 9pt x3; Arial 8.5pt x1; Times New Roman 8.5pt x3; Arial 8pt x1 | yes | yes | - | 41/42 | 18_displacement | 11.8 | 38.9 | 59 | 4 |
| `23_timetable_grid_txtpos` | 7 | Arial 12pt x1; Times New Roman 11.5pt x1; Times New Roman 9pt x1; Times New Roman 8.5pt x3; Arial 8pt x1 | yes | yes | - | 45/47 | 18_displacement, 59_shape_anchor | 21.7 | 61.7 | 60 | 4 |
| `24_address_block_indents_txtpos` | 26 | Arial 12pt x1; Times New Roman 11pt x1; Times New Roman 10.5pt x18; Times New Roman 9.5pt x1; Times New Roman 9pt x4; Arial 8pt x1 | no | yes | b | 42/42 | (none) | -1.1 | 2.1 | 0 | - |
| `25_signature_block_underscores_txtpos` | 17 | Arial 12pt x1; Times New Roman 11pt x1; Times New Roman 10pt x8; Times New Roman 9.5pt x2; Times New Roman 9pt x1; Times New Roman 8.5pt x2; Arial 8pt x1; Times New Roman 8pt x1 | yes | yes | - | 41/42 | 18_displacement | 9.8 | 40.8 | 26 | 2 |
| `26_footnote_marker_bottom_note_txtpos` | 22 | Times New Roman 12pt x1; Times New Roman 11.5pt x1; Times New Roman 10pt x1; Times New Roman 9.5pt x8; Times New Roman 9pt x3; Times New Roman 8.5pt x1; Times New Roman 8pt x3; Times New Roman 7.5pt x3; Times New Roman 6.5pt x1 | no | yes | b | 42/42 | (none) | -0.5 | 1.4 | 0 | - |
| `27_two_column_left_short_txtpos` | 31 | Times New Roman 14pt x1; Times New Roman 11pt x1; Times New Roman 10pt x1; Times New Roman 9.5pt x1; Times New Roman 9pt x4; Times New Roman 8.5pt x20; Times New Roman 8pt x2; Times New Roman 7.5pt x1 | yes | yes | - | 41/42 | 18_displacement | -2.5 | 5.3 | 12 | 2 |
| `28_value_overflows_cell_txtpos` | 22 | Arial 12pt x1; Times New Roman 11pt x1; Times New Roman 9.5pt x1; Times New Roman 9pt x5; Times New Roman 8.5pt x13; Arial 8pt x1 | no | yes | b | 38/42 | 18_displacement, 43_within_10pt_x, 47_margins, 60_text_column_right_edge | 1.7 | 4.1 | 11 | 3 |
| `29_dot_leaders_txtpos` | 18 | Arial 12pt x1; Times New Roman 11pt x1; Times New Roman 10pt x11; Times New Roman 9pt x1; Times New Roman 8.5pt x3; Arial 8pt x1 | yes | yes | - | 41/42 | 18_displacement | -1.2 | 9.3 | 12 | 3 |
| `300_prescription_rx` | 13 | DejaVuSerif 26pt x1; DejaVuSans 13pt x1; DejaVuSans 9pt x1; DejaVuSans 8.5pt x1; DejaVuSans 8pt x4; DejaVuSans 7.5pt x1; DejaVuSans 7pt x1; DejaVuSans 6.5pt x3 | yes | yes | - | 45/47 | 18_displacement, 59_shape_anchor | 65.5 | 102.5 | 49 | 3 |
| `301_lab_report_panel` | 14 | DejaVuSans 13pt x1; DejaVuSans 9.5pt x1; DejaVuSans 9pt x1; DejaVuSans 8.5pt x1; DejaVuSerif 8.5pt x2; DejaVuSans 8pt x2; DejaVuSans 7.5pt x1; DejaVuSans 7pt x2; DejaVuSansMono 7pt x1; DejaVuSans 6.5pt x2 | yes | yes | - | 46/47 | 18_displacement | 17.6 | 68.6 | 86 | 5 |
| `302_radiology_report` | 21 | DejaVuSans 12pt x1; DejaVuSans 11pt x1; DejaVuSans 8.5pt x4; DejaVuSerif 8.5pt x6; DejaVuSans 8pt x1; DejaVuSans 7.5pt x1; DejaVuSans 7pt x5; DejaVuSans 6.5pt x2 | yes | yes | - | 41/42 | 18_displacement | 12.6 | 21.0 | 30 | 2 |
| `303_discharge_summary` | 20 | DejaVuSans 13pt x1; DejaVuSans 9.5pt x1; DejaVuSans 8.5pt x2; DejaVuSerif 8.5pt x5; DejaVuSans 8pt x2; DejaVuSans 7.5pt x1; DejaVuSans 7pt x8 | yes | yes | - | 46/47 | 18_displacement | 15.0 | 15.6 | 37 | 3 |
| `304_package_insert_small_print` | 0 | - | no | no | a | 42/42 | (none) | -1.5 | 2.0 | 0 | - |
| `305_vaccination_certificate` | 9 | DejaVuSans 13pt x1; DejaVuSans 11.5pt x1; DejaVuSans 10pt x1; DejaVuSans 9.5pt x1; DejaVuSans 8pt x1; DejaVuSans 7.5pt x2; DejaVuSans 6.5pt x2 | yes | yes | - | 39/47 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 34b_span_colour_match, 34c_span_weight_match, 43_within_10pt_x, 45_char_accuracy | 14.4 | 47.9 | 33 | 2 |
| `306_clinical_protocol_synopsis` | 0 | - | yes | yes | - | 46/47 | 18_displacement | 20.0 | 101.9 | 67 | 4 |
| `30_mixed_font_sizes_one_baseline_txtpos` | 16 | Arial 26pt x4; Times New Roman 20pt x1; Times New Roman 10pt x1; Times New Roman 9.5pt x6; Arial 9pt x1; Times New Roman 9pt x1; Times New Roman 8.5pt x1; Arial 7.5pt x1 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | 1.3 | 8.7 | 13 | 2 |
| `310_court_judgment` | 28 | DejaVuSerif 11pt x2; DejaVuSerif 10pt x20; DejaVuSerif 9pt x6 | no | no | a | 42/42 | (none) | 0.8 | 3.8 | 0 | - |
| `311_fir_police_form` | 0 | - | yes | yes | - | 43/47 | 04_chars_missing, 18_displacement, 45_char_accuracy, 60_text_column_right_edge | 15.6 | 28.2 | 65 | 4 |
| `312_affidavit_stamp_paper` | 24 | DejaVuSans 20pt x1; DejaVuSerif 13pt x1; DejaVuSerif 9.5pt x14; DejaVuSans 9pt x1; DejaVuSerif 9pt x2; DejaVuSans 7.5pt x1; DejaVuSans 7pt x2; DejaVuSans 6.5pt x2 | no | yes | - | 38/42 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement | 28.8 | 34.8 | 22 | 2 |
| `313_power_of_attorney` | 30 | DejaVuSerif 13pt x1; DejaVuSerif 10pt x29 | no | no | a | 42/42 | (none) | -0.1 | 3.1 | 0 | - |
| `314_tender_rfp_boq` | 12 | DejaVuSans 13pt x1; DejaVuSans 11pt x1; DejaVuSerif 9pt x6; DejaVuSans 8.5pt x3; DejaVuSans 7.5pt x1 | yes | yes | - | 44/47 | 18_displacement, 42_justification_edges, 63_table_rows | 12.6 | 44.6 | 69 | 4 |
| `315_gazette_notification` | 33 | DejaVuSerif 14pt x1; DejaVuSans 8pt x1; DejaVuSans 7.5pt x1; DejaVuSans 7pt x1; DejaVuSerif 7pt x1; DejaVuSans 6.5pt x3; DejaVuSerif 6.5pt x24; DejaVuSans 6pt x1 | yes | yes | - | 42/42 | (none) | 0.6 | 3.3 | 0 | - |
| `316_contract_with_schedules` | 27 | DejaVuSerif 12pt x1; DejaVuSerif 10pt x6; DejaVuSerif 9.5pt x20 | yes | yes | - | 46/47 | 18_displacement | 1.1 | 9.8 | 19 | 3 |
| `317_rti_response` | 0 | - | no | no | a | 42/42 | (none) | -2.3 | 2.6 | 0 | - |
| `318_court_summons_form` | 13 | DejaVuSerif 12pt x1; DejaVuSerif 9pt x2; DejaVuSerif 8.5pt x5; DejaVuSans 7.5pt x2; DejaVuSerif 7.5pt x1; DejaVuSans 7pt x1; DejaVuSerif 7pt x1 | yes | yes | - | 40/47 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 45_char_accuracy, 59_shape_anchor, 60_text_column_right_edge | 13.0 | 16.0 | 22 | 2 |
| `31_times_body_arial_headings` | 23 | Arial 12pt x1; Times New Roman 11pt x1; Times New Roman 10.5pt x15; Times New Roman 10pt x3; Times New Roman 9pt x1; Arial 8pt x2 | no | yes | b | 42/42 | (none) | -1.1 | 2.2 | 0 | - |
| `320_balance_sheet_statutory` | 7 | DejaVuSans 11pt x1; DejaVuSans 9pt x1; DejaVuSans 8pt x1; DejaVuSans 7.5pt x1; DejaVuSerif 7.5pt x1; DejaVuSans 7pt x2 | yes | yes | - | 46/47 | 18_displacement | 18.3 | 143.0 | 72 | 4 |
| `321_auditors_report` | 34 | DejaVuSerif 11pt x1; DejaVuSerif 9.5pt x33 | no | no | a | 42/42 | (none) | 0.4 | 2.9 | 0 | - |
| `322_mutual_fund_factsheet` | 0 | - | yes | yes | - | 40/47 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 44_header_footer, 45_char_accuracy, 60_text_column_right_edge | 35.2 | 154.7 | 70 | 4 |
| `323_credit_card_statement` | 0 | - | yes | yes | - | 42/47 | 04_chars_missing, 17_matched_runs, 18_displacement, 45_char_accuracy, 66_table_cell_width | 26.6 | 38.6 | 70 | 4 |
| `324_loan_amortisation_schedule` | 0 | - | yes | yes | - | 45/47 | 18_displacement, 44_header_footer | 23.4 | 542.4 | 1427 | 13,13,13,13,13,13,2 |
| `325_demat_holdings_statement` | 6 | DejaVuSans 13pt x1; DejaVuSans 9.5pt x1; DejaVuSans 9pt x1; DejaVuSans 8pt x2; DejaVuSans 7.5pt x1 | yes | yes | - | 46/47 | 18_displacement | 12.1 | 48.6 | 82 | 5 |
| `326_itr_computation` | 12 | DejaVuSans 13pt x1; DejaVuSans 9.5pt x1; DejaVuSans 8.5pt x1; DejaVuSerif 8.5pt x2; DejaVuSans 8pt x6; DejaVuSans 7.5pt x1 | yes | yes | - | 45/47 | 18_displacement, 63_table_rows | 12.4 | 73.3 | 65 | 4 |
| `32_serif_nondefault_body` | 18 | Times New Roman 15pt x1; Times New Roman 11pt x12; Times New Roman 10.5pt x1; Times New Roman 9.5pt x1; Arial 8.5pt x3 | no | yes | b | 42/42 | (none) | -1.9 | 3.2 | 0 | - |
| `330_cad_drawing_sheet` | 5 | DejaVuSans 9pt x1; DejaVuSans 7pt x1; DejaVuSans 6.5pt x1; DejaVuSans 6pt x2 | yes | yes | - | 43/47 | 04_chars_missing, 18_displacement, 45_char_accuracy, 59_shape_anchor | -32.5 | 85.8 | 37 | 2 |
| `331_pid_diagram` | 0 | - | no | yes | - | 33/42 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 18_displacement, 44_header_footer, 45_char_accuracy, 47_margins, 59_shape_anchor | 3.6 | 3.6 | 1 | 2 |
| `332_bom_on_drawing` | 9 | DejaVuSans 8pt x1; DejaVuSans 6.5pt x1; DejaVuSans 6pt x7 | yes | yes | - | 44/47 | 18_displacement, 47_margins, 60_text_column_right_edge | 18.8 | 48.8 | 48 | 3 |
| `333_datasheet_spec_tables` | 5 | DejaVuSans 13pt x1; DejaVuSans 8pt x3; DejaVuSans 7.5pt x1 | yes | yes | - | 45/47 | 18_displacement, 66_table_cell_width | 22.5 | 56.8 | 112 | 7 |
| `334_patent_document` | 28 | DejaVuSans 9pt x2; DejaVuSans 8.5pt x1; DejaVuSerif 8.5pt x14; DejaVuSans 8pt x2; DejaVuSans 7.5pt x1; DejaVuSans 7pt x5; DejaVuSans 6pt x3 | no | yes | b | 41/42 | 18_displacement | 1.2 | 25.9 | 2 | 2 |
| `335_msds_safety_data_sheet` | 0 | - | yes | yes | - | 46/47 | 18_displacement | 2.3 | 13.3 | 17 | 3 |
| `33_sans_nondefault_body` | 14 | DejaVu Sans 12pt x1; DejaVu Sans 10pt x1; DejaVu Sans Book 10pt x8; DejaVu Sans 9pt x1; DejaVu Sans Book 9pt x1; DejaVu Sans Book 8.5pt x1; DejaVu Sans Book 8pt x1 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | 9.8 | 11.3 | 26 | 2 |
| `340_bill_of_lading` | 20 | DejaVuSans 11pt x1; DejaVuSans 7pt x10; DejaVuSansMono 6.5pt x1; DejaVuSerif 6.5pt x3; DejaVuSans 6pt x1; DejaVuSans 5.5pt x4 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | 14.8 | 47.0 | 50 | 3 |
| `341_shipping_manifest` | 4 | DejaVuSans 13pt x1; DejaVuSans 7.5pt x1; DejaVuSans 7pt x1; DejaVuSans 6pt x1 | yes | yes | - | 46/47 | 18_displacement | 20.8 | 328.3 | 274 | 16 |
| `342_packing_list` | 16 | DejaVuSans 13pt x1; DejaVuSans 8.5pt x2; DejaVuSans 8pt x1; DejaVuSans 7.5pt x2; DejaVuSans 7pt x3; DejaVuSansMono 7pt x3; DejaVuSerif 7pt x3; DejaVuSans 6.5pt x1 | yes | yes | - | 46/47 | 18_displacement | 17.4 | 18.6 | 50 | 3 |
| `343_air_waybill` | 13 | DejaVuSansMono 12pt x1; DejaVuSans 9pt x1; DejaVuSans 7.5pt x1; DejaVuSans 6.5pt x1; DejaVuSerif 6.5pt x2; DejaVuSans 6pt x1; DejaVuSerif 6pt x2; DejaVuSans 5.5pt x4 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | -1.7 | 15.8 | 29 | 2 |
| `344_customs_declaration` | 9 | DejaVuSans 13pt x1; DejaVuSans 7.5pt x2; DejaVuSans 7pt x2; DejaVuSerif 7pt x2; DejaVuSans 6pt x1; DejaVuSans 5.5pt x1 | yes | yes | - | 43/47 | 04_chars_missing, 13_text_colours, 18_displacement, 60_text_column_right_edge | 19.1 | 70.3 | 62 | 4 |
| `34_monospace_document` | 40 | Courier New 11pt x1; Courier New 9pt x3; Courier New 8.5pt x36 | no | yes | b | 40/42 | 18_displacement, 23_line_pitch | -23.3 | 45.0 | 40 | 3 |
| `350_question_paper` | 70 | DejaVuSans 10pt x1; DejaVuSans 9pt x1; DejaVuSans 8pt x32; DejaVuSerif 8pt x34; DejaVuSans 7.5pt x1; DejaVuSerif 7pt x1 | no | yes | b | 39/42 | 18_displacement, 23_line_pitch, 60_text_column_right_edge | -26.0 | 710.1 | 95 | 5 |
| `351_omr_answer_sheet` | 5 | DejaVuSans 10pt x1; DejaVuSansMono 7pt x1; DejaVuSans 6.5pt x2; DejaVuSans 6pt x1 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | 7.6 | 90.0 | 65 | 4 |
| `352_certificate_ornate_border` | 11 | DejaVuSerif 24pt x1; DejaVuSerif 18pt x1; DejaVuSans 13pt x1; DejaVuSerif 10pt x3; DejaVuSerif 9pt x1; DejaVuSerif 8.5pt x1; DejaVuSans 8pt x2; DejaVuSans 6.5pt x1 | no | yes | - | 37/42 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 45_char_accuracy | 3.3 | 6.5 | 6 | 2 |
| `353_admit_card` | 21 | DejaVuSans 13pt x1; DejaVuSans 9.5pt x2; DejaVuSans 8.5pt x2; DejaVuSans 8pt x3; DejaVuSans 7.5pt x1; DejaVuSans 7pt x7; DejaVuSansMono 7pt x1; DejaVuSans 6.5pt x2; DejaVuSans 6pt x2 | yes | yes | - | 42/47 | 04_chars_missing, 18_displacement, 26_text_overlap, 44_header_footer, 59_shape_anchor | 6.6 | 37.9 | 38 | 3 |
| `35_four_typefaces_one_page` | 14 | Times New Roman 14pt x1; DejaVu Serif 12pt x1; Times New Roman 10pt x2; Times New Roman 9.5pt x1; Arial 9pt x1; DejaVu Sans Mono Book 9pt x2; DejaVu Serif 9pt x1; Noto Sans 9pt x1; Times New Roman 9pt x1; DejaVu Sans 8.5pt x1; Noto Sans 8.5pt x1; Arial 8pt x1 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | 11.2 | 106.9 | 47 | 3 |
| `360_restaurant_menu` | 5 | DejaVuSerif 24pt x1; DejaVuSans 8pt x1; DejaVuSans 7pt x2; DejaVuSans 6.5pt x1 | yes | yes | - | 39/42 | 18_displacement, 43_within_10pt_x, 47_margins | 45.1 | 93.0 | 64 | 4 |
| `361_product_catalogue_grid` | 33 | DejaVuSans 13pt x1; DejaVuSans 9pt x6; DejaVuSans 8.5pt x6; DejaVuSans 7.5pt x1; DejaVuSans 7pt x6; DejaVuSans 6.5pt x13 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | 4.9 | 6.2 | 32 | 2 |
| `362_price_list_dense` | 2 | DejaVuSans 11pt x1; DejaVuSans 6.5pt x1 | yes | no | a | 41/42 | 18_displacement | 7.7 | 11.1 | 255 | 13 |
| `363_warranty_card` | 18 | DejaVuSans 13pt x1; DejaVuSans 8.5pt x1; DejaVuSans 8pt x1; DejaVuSerif 7.5pt x6; DejaVuSans 7pt x4; DejaVuSans 6.5pt x3; DejaVuSans 6pt x2 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | 9.1 | 16.1 | 26 | 2 |
| `364_event_ticket` | 0 | - | yes | yes | - | 38/42 | 04_chars_missing, 18_displacement, 45_char_accuracy, 59_shape_anchor | 13.3 | 14.4 | 18 | 2 |
| `365_recipe_card` | 15 | DejaVuSerif 20pt x1; DejaVuSans 8.5pt x5; DejaVuSerif 8.5pt x5; DejaVuSans 8pt x4 | yes | yes | - | 41/42 | 18_displacement | 1.2 | 17.4 | 17 | 3 |
| `36_embedded_subset_font` | 12 | DejaVu Serif 13pt x1; Times New Roman 12pt x1; Times New Roman 10.5pt x2; Times New Roman 10pt x1; Times New Roman 9.5pt x2; Times New Roman 9pt x4; Times New Roman 8pt x1 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | 9.2 | 11.6 | 22 | 2 |
| `370_offer_letter` | 20 | DejaVuSans 12pt x1; DejaVuSerif 10.5pt x15; DejaVuSerif 10pt x1; DejaVuSerif 9pt x2; DejaVuSans 7.5pt x1 | yes | yes | - | 46/47 | 18_displacement | 9.1 | 10.7 | 24 | 2 |
| `371_experience_certificate` | 16 | DejaVuSerif 13pt x1; DejaVuSans 12pt x1; DejaVuSerif 10pt x9; DejaVuSans 8.5pt x2; DejaVuSans 8pt x1; DejaVuSans 7pt x1; DejaVuSans 6.5pt x1 | no | yes | - | 36/42 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 45_char_accuracy, 59_shape_anchor | 2.9 | 7.7 | 7 | 2 |
| `372_timesheet_grid` | 0 | - | yes | yes | - | 45/47 | 18_displacement, 25_invisible_text | 26.1 | 110.1 | 68 | 4 |
| `373_leave_application_form` | 7 | DejaVuSans 11pt x1; DejaVuSans 10pt x1; DejaVuSerif 7.5pt x2; DejaVuSans 7pt x2; DejaVuSans 6pt x1 | yes | yes | - | 45/47 | 18_displacement, 59_shape_anchor | 22.2 | 28.6 | 29 | 2 |
| `374_org_chart` | 9 | DejaVuSans 11pt x1; DejaVuSans 7.5pt x2; DejaVuSans 7pt x3; DejaVuSans 6.5pt x2; DejaVuSans 5.5pt x1 | yes | yes | - | 41/42 | 18_displacement | 4.5 | 52.2 | 20 | 2 |
| `375_attendance_register` | 4 | DejaVuSans 13pt x1; DejaVuSans 7.5pt x1; DejaVuSans 7pt x1; DejaVuSans 6.5pt x1 | yes | yes | - | 44/47 | 18_displacement, 43_within_10pt_x, 47_margins | 4.3 | 197.3 | 360 | 23 |
| `37_font_not_embedded_substitution` | 17 | Arial 11pt x1; Times New Roman 10.5pt x9; Times New Roman 10pt x4; Arial 9pt x2; Arial 8pt x1 | no | yes | b | 42/42 | (none) | -0.0 | 1.3 | 0 | - |
| `380_runbook_terminal_output` | 0 | - | no | yes | b | 39/42 | 18_displacement, 25_invisible_text, 59_shape_anchor | 17.5 | 17.7 | 20 | 2 |
| `381_incident_report_timeline` | 12 | DejaVuSans 13pt x1; DejaVuSans 8.5pt x1; DejaVuSerif 8.5pt x4; DejaVuSans 7.5pt x1; DejaVuSans 7pt x5 | yes | yes | - | 46/47 | 18_displacement | 13.5 | 58.5 | 60 | 4 |
| `382_architecture_diagram` | 23 | DejaVuSans 8pt x1; DejaVuSans 7pt x7; DejaVuSans 6.5pt x2; DejaVuSans 6pt x7; DejaVuSans 5.5pt x6 | no | yes | b | 40/42 | 18_displacement, 23_line_pitch | -55.8 | 72.3 | 28 | 2 |
| `383_api_docs_page` | 0 | - | yes | yes | - | 43/47 | 18_displacement, 25_invisible_text, 60_text_column_right_edge, 66_table_cell_width | 36.7 | 46.4 | 57 | 3 |
| `38_faux_bold_italic_synthesised` | 11 | Times New Roman 13pt x1; Arial 12pt x1; Times New Roman 11pt x1; Times New Roman 10pt x2; Times New Roman 9.5pt x2; Times New Roman 9pt x3; Arial 8pt x1 | yes | yes | - | 38/42 | 04_chars_missing, 18_displacement, 59_shape_anchor, 60_text_column_right_edge | 19.8 | 73.8 | 33 | 3 |
| `390_wide_data_appendix` | 4 | DejaVuSans 13pt x1; DejaVuSans 7.5pt x1; DejaVuSans 6pt x2 | yes | yes | - | 44/47 | 18_displacement, 47_margins, 66_table_cell_width | 11.1 | 106.1 | 402 | 21 |
| `391_survey_questionnaire_grid` | 13 | DejaVuSans 11pt x1; DejaVuSans 8pt x1; DejaVuSans 7.5pt x10; DejaVuSans 6.5pt x1 | no | yes | b | 39/42 | 18_displacement, 45_char_accuracy, 59_shape_anchor | 4.7 | 11.1 | 17 | 2 |
| `392_statistical_console_output` | 0 | - | no | no | a | 42/42 | (none) | -1.4 | 2.0 | 0 | - |
| `393_spectrum_peak_table` | 0 | - | yes | yes | - | 46/47 | 18_displacement | 12.1 | 15.3 | 23 | 2 |
| `394_map_with_legend` | 15 | DejaVuSans 9pt x1; DejaVuSans 6.5pt x6; DejaVuSans 6pt x6; DejaVuSerif 6pt x1; DejaVuSans 5.5pt x1 | no | yes | b | 40/42 | 18_displacement, 59_shape_anchor | -43.8 | 49.2 | 14 | 2 |
| `39_small_caps_letter_spacing` | 22 | Times New Roman 15pt x1; Times New Roman 11pt x1; Times New Roman 10.5pt x3; Times New Roman 10pt x10; Times New Roman 9pt x5; Times New Roman 8pt x1; Times New Roman 1pt x1 | yes | yes | - | 37/42 | 18_displacement, 25_invisible_text, 26_text_overlap, 43_within_10pt_x, 47_margins | 6.3 | 10.4 | 54 | 4 |
| `400_comic_page_speech_bubbles` | 0 | - | no | yes | - | 36/42 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 45_char_accuracy, 59_shape_anchor | 0.7 | 2.2 | 0 | - |
| `401_trifold_brochure` | 0 | - | yes | yes | - | 37/42 | 04_chars_missing, 17_matched_runs, 18_displacement, 45_char_accuracy, 59_shape_anchor | 14.7 | 15.7 | 19 | 2 |
| `402_calendar_month_grid` | 3 | DejaVuSans 20pt x1; DejaVuSans 8pt x1; DejaVuSans 7pt x1 | yes | yes | - | 46/47 | 18_displacement | 9.1 | 18.6 | 36 | 3 |
| `403_crossword_puzzle` | 12 | DejaVuSans 9pt x1; DejaVuSans 5pt x11 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | 18.1 | 36.9 | 23 | 2 |
| `404_sudoku_grid` | 0 | - | yes | yes | - | 45/47 | 18_displacement, 23_line_pitch | 71.9 | 105.3 | 31 | 2 |
| `405_sheet_music_lyrics` | 13 | DejaVuSerif 24pt x3; DejaVuSerif 14pt x1; DejaVuSerif 7.5pt x3; DejaVuSans 7pt x4; DejaVuSerif 7pt x1; DejaVuSans 6.5pt x1 | no | yes | b | 38/42 | 17_matched_runs, 18_displacement, 45_char_accuracy, 60_text_column_right_edge | 4.2 | 8.8 | 21 | 2 |
| `406_passport_mrz_page` | 8 | DejaVuSans 10pt x1; DejaVuSansMono 9.5pt x2; DejaVuSansMono 8.5pt x1; DejaVuSans 8pt x1; DejaVuSans 6pt x2; DejaVuSans 5.5pt x1 | yes | yes | - | 38/42 | 18_displacement, 26_text_overlap, 59_shape_anchor, 60_text_column_right_edge | 16.2 | 26.1 | 28 | 2 |
| `407_id_card_front_back` | 0 | - | no | yes | b | 40/42 | 18_displacement, 59_shape_anchor | 7.3 | 7.5 | 15 | 2 |
| `40_devanagari_shaping_font` | 13 | NotoSansDevanagari 11pt x11; NotoSansDevanagari 10.5pt x1; Noto Sans Devanagari 8pt x1 | yes | yes | - | 45/47 | 18_displacement, 47_margins | 21.4 | 53.4 | 50 | 3 |
| `410_form_xobject_reused` | 0 | - | no | no | a | 42/42 | (none) | -2.4 | 2.4 | 0 | - |
| `411_nested_xobject_transforms` | 0 | - | no | yes | - | 39/42 | 04_chars_missing, 17_matched_runs, 18_displacement | 20.6 | 26.6 | 2 | 2 |
| `412_page_labels_roman` | 0 | - | no | no | a | 39/42 | 18_displacement, 23_line_pitch, 44_header_footer | -36.2 | 48.8 | 15 | 2,2,2,2,2 |
| `413_tagged_pdf_actualtext` | 0 | - | no | no | a | 42/42 | (none) | -2.2 | 2.2 | 0 | - |
| `414_transparency_softmask` | 0 | - | no | no | a | 42/42 | (none) | -2.2 | 2.2 | 0 | - |
| `415_inline_images` | 0 | - | no | no | a | 42/42 | (none) | -2.2 | 2.2 | 0 | - |
| `416_many_tiny_pages` | 0 | - | no | no | a | 39/42 | 18_displacement, 23_line_pitch, 44_header_footer | -62.9 | 75.0 | 900 | 2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2 |
| `417_rotate180_and_mirrored` | 0 | - | no | no | a | 41/42 | 18_displacement | 2.3 | 51.5 | 8 | 2,2 |
| `41_coloured_headings_white_bg` | 10 | Times New Roman 17pt x1; Arial 13pt x1; Times New Roman 12.5pt x3; Arial 9pt x1; Times New Roman 9pt x3; Arial 8pt x1 | yes | yes | - | 41/42 | 18_displacement | 10.0 | 15.0 | 29 | 2 |
| `42_table_coloured_header_alternating_rows` | 10 | Arial 12pt x1; Times New Roman 12pt x1; Times New Roman 9.5pt x3; Times New Roman 9pt x4; Arial 8pt x1 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | 8.6 | 10.1 | 55 | 4 |
| `43_red_stamp_over_black_text` | 19 | Times New Roman 13pt x1; Times New Roman 12pt x1; Times New Roman 10.5pt x11; Times New Roman 10pt x3; Times New Roman 9pt x2; Arial 8pt x1 | no | yes | - | 39/42 | 04_chars_missing, 13_text_colours, 17_matched_runs | -1.2 | 2.1 | 0 | - |
| `44_coloured_underlined_hyperlinks` | 18 | Arial 12pt x1; Times New Roman 11.5pt x1; Times New Roman 10.5pt x6; Times New Roman 10pt x7; Times New Roman 9pt x2; Arial 8pt x1 | no | yes | b | 42/42 | (none) | -1.1 | 2.1 | 0 | - |
| `45_coloured_callout_box` | 17 | Times New Roman 11.5pt x1; Arial 11pt x1; Times New Roman 10.5pt x8; Times New Roman 10pt x1; Arial 9.5pt x1; Times New Roman 9.5pt x3; Times New Roman 9pt x1; Arial 8pt x1 | no | yes | b | 42/42 | (none) | -0.1 | 1.3 | 0 | - |
| `46_chart_coloured_labels_body_text` | 28 | Arial 11pt x1; Times New Roman 11pt x1; Times New Roman 10pt x5; Times New Roman 8.5pt x1; Arial 8pt x1; Arial 7.5pt x2; Arial 7pt x8; Arial 6.5pt x9 | no | yes | b | 40/42 | 17_matched_runs, 18_displacement | -10.7 | 18.8 | 28 | 2 |
| `47_grey_body_black_headings` | 20 | Arial 12pt x1; Times New Roman 12pt x1; Times New Roman 10.5pt x16; Times New Roman 9pt x1; Arial 8pt x1 | no | yes | b | 42/42 | (none) | -1.2 | 2.1 | 0 | - |
| `48_form_coloured_border_coloured_values` | 18 | Arial 12pt x1; Times New Roman 12pt x1; Times New Roman 9.5pt x12; Times New Roman 9pt x2; Times New Roman 8.5pt x1; Arial 8pt x1 | no | yes | b | 42/42 | (none) | 1.1 | 1.7 | 0 | - |
| `49_coloured_background_block_paragraph` | 18 | Arial 12pt x1; Times New Roman 11.5pt x1; Times New Roman 10.5pt x6; Times New Roman 10pt x6; Times New Roman 9pt x2; Times New Roman 8.5pt x1; Arial 8pt x1 | no | yes | b | 42/42 | (none) | -1.3 | 2.1 | 0 | - |
| `50_invoice_coloured_total_row` | 9 | Arial 13pt x1; Times New Roman 12pt x1; Arial 10pt x1; Times New Roman 9pt x3; Times New Roman 8.5pt x2; Arial 8pt x1 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | 9.1 | 28.2 | 46 | 3 |
| `51_two_cm_margins` | 18 | Times New Roman 11.5pt x1; Arial 11pt x1; Times New Roman 9.5pt x13; Times New Roman 9pt x1; Times New Roman 8.5pt x1; Arial 7.5pt x1 | no | yes | b | 42/42 | (none) | 0.0 | 1.2 | 0 | - |
| `52_one_cm_margin_wide_body` | 18 | Arial 13pt x1; Times New Roman 11.5pt x1; Times New Roman 9.5pt x12; Times New Roman 9pt x2; Arial 8pt x1; Times New Roman 8pt x1 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | 8.0 | 10.3 | 26 | 2 |
| `53_single_space_body_15_headings` | 21 | Arial 12pt x1; Times New Roman 12pt x1; Times New Roman 10pt x13; Times New Roman 9.5pt x1; Times New Roman 9pt x3; Times New Roman 8.5pt x1; Arial 8pt x1 | no | yes | b | 41/42 | 18_displacement | -2.1 | 4.8 | 7 | 2 |
| `54_two_column_body_full_width_header_footer` | 27 | Times New Roman 12pt x1; Arial 11pt x1; Times New Roman 9.5pt x24; Arial 8pt x1 | yes | yes | - | 42/42 | (none) | -2.1 | 2.5 | 0 | - |
| `55_sidebar_box_beside_body` | 37 | Arial 11.5pt x1; Times New Roman 11pt x1; Times New Roman 9.5pt x15; Times New Roman 9pt x1; Arial 8pt x10; Arial 7.5pt x8; Times New Roman 7.5pt x1 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | -7.3 | 10.3 | 36 | 3 |
| `56_table_indented_from_margin` | 11 | Arial 12pt x1; Times New Roman 11.5pt x1; Times New Roman 9.5pt x6; Times New Roman 9pt x1; Times New Roman 8.5pt x1; Arial 8pt x1 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | 13.4 | 121.4 | 38 | 3 |
| `57_centred_title_page_left_body_pages` | 28 | Times New Roman 18pt x2; Times New Roman 15pt x1; Times New Roman 12pt x2; Times New Roman 11pt x1; Times New Roman 10.5pt x11; Times New Roman 10pt x8; Times New Roman 9pt x1; Times New Roman 8pt x2 | no | yes | b | 40/42 | 18_displacement, 44_header_footer | -30.3 | 58.4 | 15 | 2 |
| `58_header_rule_footer_rule` | 17 | Times New Roman 11.5pt x2; Times New Roman 10pt x11; Times New Roman 8pt x4 | no | yes | b | 40/42 | 18_displacement, 44_header_footer | -36.4 | 37.4 | 11 | 2 |
| `59_landscape_mixed_portrait` | 22 | Arial 12pt x1; Times New Roman 11.5pt x1; Times New Roman 11pt x1; Times New Roman 10pt x9; Times New Roman 9.5pt x4; Times New Roman 9pt x3; Arial 8pt x1; Times New Roman 8pt x2 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | 6.1 | 10.0 | 38 | 2 |
| `600_reviewed_invoice_with_annotations` | 0 | - | yes | yes | - | 39/44 | 18_displacement, 23_line_pitch, 47_margins, 60_text_column_right_edge, 62_table_columns | 97.8 | 168.1 | 54 | 3 |
| `601_fillable_admission_form` | 0 | - | no | yes | b | 42/42 | (none) | 1.3 | 3.6 | 0 | - |
| `602_bookmarked_annual_report` | 0 | - | no | no | a | 39/42 | 18_displacement, 23_line_pitch, 52_outline | 1.5 | 57.8 | 23 | 2,2,2 |
| `60_page_border` | 14 | Times New Roman 20pt x1; Times New Roman 16pt x1; Times New Roman 14pt x1; Times New Roman 10.5pt x5; Times New Roman 10pt x1; Times New Roman 9.5pt x2; Times New Roman 9pt x2; Times New Roman 8.5pt x1 | no | yes | - | 39/42 | 04_chars_missing, 17_matched_runs, 45_char_accuracy | -1.2 | 3.3 | 0 | - |
| `61_two_col_abstract_spanning` | 37 | Times New Roman 13pt x2; Times New Roman 12pt x1; Times New Roman 10.5pt x1; Times New Roman 9.5pt x1; Times New Roman 8.5pt x31; Times New Roman 8pt x1 | yes | yes | - | 41/42 | 18_displacement | -4.4 | 8.6 | 26 | 2 |
| `62_two_col_newsletter_pull_quote` | 32 | Times New Roman 20pt x1; Times New Roman 15pt x1; Times New Roman 11pt x3; Times New Roman 9pt x25; Times New Roman 8.5pt x1; Times New Roman 8pt x1 | yes | yes | - | 42/42 | (none) | -2.0 | 4.2 | 0 | - |
| `63_three_column_brochure` | 42 | Times New Roman 20pt x1; Arial 9pt x3; Times New Roman 9pt x18; Arial 8.5pt x3; Times New Roman 8.5pt x16; Times New Roman 8pt x1 | yes | yes | - | 42/42 | (none) | -2.2 | 4.5 | 0 | - |
| `64_newspaper_uneven_columns_ad_boxes` | 3 | Times New Roman 22pt x1; Times New Roman 8pt x1; Times New Roman 7.5pt x1 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | 4.6 | 7.1 | 73 | 4 |
| `65_two_col_full_width_figure_caption` | 0 | - | no | yes | - | 34/42 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 44_header_footer, 45_char_accuracy, 59_shape_anchor, 60_text_column_right_edge | 99.0 | 144.8 | 11 | 2 |
| `66_two_col_footnotes_bottom` | 0 | - | no | yes | - | 35/42 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 44_header_footer, 45_char_accuracy, 60_text_column_right_edge | 26.9 | 210.5 | 4 | 2 |
| `67_two_col_with_sidebar` | 45 | Arial 11.5pt x1; Times New Roman 11pt x1; Times New Roman 9pt x1; Arial 8.5pt x6; Times New Roman 8.5pt x13; Arial 8pt x12; Times New Roman 8pt x1; Arial 7pt x10 | yes | yes | - | 39/42 | 18_displacement, 26_text_overlap, 59_shape_anchor | -4.7 | 24.7 | 30 | 3 |
| `68_journal_wide_table_spanning` | 15 | Times New Roman 12pt x1; Times New Roman 11.5pt x1; Times New Roman 9.5pt x1; Times New Roman 9pt x8; Times New Roman 8.5pt x2; Times New Roman 8pt x2 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | 54.9 | 55.9 | 59 | 4 |
| `69_two_col_legal_numbered_clauses` | 0 | - | no | yes | - | 31/42 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 18_displacement, 38_list_markers, 43_within_10pt_x, 44_header_footer, 45_char_accuracy, 47_margins, 60_text_column_right_edge | 48.4 | 82.7 | 11 | 2 |
| `70_magazine_drop_cap_photo_caption` | 22 | Times New Roman 34pt x1; Times New Roman 24pt x1; Times New Roman 16pt x1; Times New Roman 9pt x14; Times New Roman 8pt x3; Times New Roman 7.5pt x2 | no | yes | b | 42/42 | (none) | 0.7 | 5.1 | 0 | - |
| `71_invoice_space_aligned_no_rules` | 11 | Arial 12pt x1; Times New Roman 11pt x1; Times New Roman 9pt x3; Times New Roman 8.5pt x3; Arial 8pt x1; Times New Roman 8pt x2 | yes | yes | - | 40/42 | 18_displacement, 26_text_overlap | 1.4 | 11.2 | 27 | 4 |
| `72_bank_statement_no_rules_right_amounts` | 7 | Arial 12pt x1; Times New Roman 10.5pt x1; Times New Roman 9pt x2; Times New Roman 8.5pt x1; Arial 8pt x1; Times New Roman 8pt x1 | yes | yes | - | 40/42 | 18_displacement, 23_line_pitch | 21.5 | 50.6 | 73 | 4 |
| `73_marksheet_subject_marks_grade` | 7 | Times New Roman 13pt x1; Times New Roman 10.5pt x1; Times New Roman 9pt x3; Times New Roman 8.5pt x1; Times New Roman 8pt x1 | yes | yes | - | 41/42 | 18_displacement | 7.9 | 11.8 | 58 | 4 |
| `74_balance_sheet_indented_subitems` | 15 | Arial 12pt x1; Times New Roman 10.5pt x1; Times New Roman 9pt x6; Times New Roman 8.5pt x4; Arial 8pt x1; Times New Roman 8pt x2 | yes | yes | - | 40/42 | 18_displacement, 43_within_10pt_x | 11.2 | 15.5 | 44 | 3 |
| `75_merged_header_cell_three_columns` | 6 | Arial 11.5pt x1; Times New Roman 10.5pt x1; Times New Roman 9pt x1; Times New Roman 8.5pt x2; Arial 8pt x1 | yes | yes | - | 44/47 | 18_displacement, 59_shape_anchor, 64_table_span_across | 16.2 | 22.0 | 45 | 3 |
| `76_devanagari_table` | 0 | - | yes | no | a | 45/47 | 18_displacement, 23_line_pitch | 114.7 | 212.6 | 65 | 4 |
| `77_arabic_rtl_document` | 14 | NotoNaskhArabic 11pt x13; NotoSans 11pt x1 | yes | yes | - | 40/47 | 17_matched_runs, 18_displacement, 26_text_overlap, 43_within_10pt_x, 47_margins, 59_shape_anchor, 60_text_column_right_edge | 38.3 | 43.8 | 17 | 2 |
| `78_mixed_english_devanagari_line` | 31 | NotoSans 11pt x9; NotoSansDevanagari 11pt x22 | no | no | a | 36/42 | 05_chars_extra, 17_matched_runs, 18_displacement, 23_line_pitch, 26_text_overlap, 47_margins | 12.1 | 35.9 | 30 | 2 |
| `79_inr_indian_digit_grouping_table` | 11 | Arial 12pt x1; Times New Roman 10.5pt x1; Times New Roman 9pt x3; Times New Roman 8.5pt x5; Arial 8pt x1 | yes | yes | - | 40/42 | 18_displacement, 59_shape_anchor | 9.3 | 11.8 | 41 | 3 |
| `80_gstin_pan_cin_ifsc_table` | 10 | Arial 11pt x1; Times New Roman 10.5pt x1; Times New Roman 9pt x1; Times New Roman 8.5pt x2; Arial 8pt x1; Arial 7.5pt x4 | yes | yes | - | 35/42 | 04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch, 44_header_footer, 45_char_accuracy, 59_shape_anchor | 33.0 | 265.0 | 58 | 3 |
| `Account_Opening_Form_Fillable_filled` | 340 | ZapfDingbats 10pt x4; Arial 7pt x2; Effra 1pt x305; Effra-Medium 1pt x29 | yes | yes | - | 24/47 | 04_chars_missing, 05_chars_extra, 10_font_sizes, 14_filled_shapes, 17_matched_runs, 18_displacement, 23_line_pitch, 32_stroke_lines, 34a_span_size_match, 37_super_subscript, 38_list_markers, 42_justification_edges, 43_within_10pt_x, 44_header_footer, 45_char_accuracy, 47_margins, 51_field_values, 59_shape_anchor, 60_text_column_right_edge, 62_table_columns, 63_table_rows, 65_table_span_down, 66_table_cell_width | -36.4 | 621.1 | 827 | 12,5,3,6,4,4,2,7,6 |
| `Prakashan_Print_Fidelity_Handbook` | 98 | Noto-Serif 18.5pt x5; Noto-Sans-Math 11pt x1; Noto-Serif 10pt x11; Noto-Sans 7.5pt x12; Noto-Serif 7.5pt x10; DejaVu-Sans-Mono 7pt x12; Noto-Sans 7pt x12; Noto-Serif 7pt x25; Noto-Sans 6.5pt x1; Noto-Serif 6.5pt x9 | yes | yes | - | 30/47 | 04_chars_missing, 05_chars_extra, 10_font_sizes, 17_matched_runs, 18_displacement, 25_invisible_text, 26_text_overlap, 32_stroke_lines, 37_super_subscript, 38_list_markers, 43_within_10pt_x, 44_header_footer, 45_char_accuracy, 47_margins, 52_outline, 59_shape_anchor, 60_text_column_right_edge | -19.2 | 413.3 | 611 | 3,2,2,2,8,2,5,7,6,3 |
| `academic-paper-ieee-2col-abstract` | 37 | Times New Roman 9pt x3; Times New Roman 8.5pt x17; Times New Roman 8pt x1; Times New Roman 7.5pt x1; Times New Roman 7pt x15 | yes | yes | - | 39/47 | 04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch, 26_text_overlap, 44_header_footer, 45_char_accuracy, 47_margins | -36.0 | 164.7 | 83 | 2,4 |
| `admission-form-labels-left-boxes-right` | 31 | Times New Roman 14pt x1; Arial 12pt x1; Arial 8.5pt x1; Arial 8pt x23; Arial 7.5pt x1; Arial 7pt x2; Arial 6.5pt x2 | no | yes | b | 39/42 | 18_displacement, 23_line_pitch, 59_shape_anchor | -28.1 | 74.6 | 34 | 2 |
| `admit-card` | 12 | Times New Roman 11.5pt x1; Arial 10pt x1; Arial 6.5pt x10 | yes | yes | - | 42/47 | 04_chars_missing, 13_text_colours, 18_displacement, 45_char_accuracy, 59_shape_anchor | 20.0 | 94.2 | 63 | 4 |
| `annual-review-2col-uneven-columns` | 43 | Times New Roman 22pt x1; Arial 12pt x1; Times New Roman 9.5pt x1; Times New Roman 9pt x36; Arial 8.5pt x1; Arial 7.5pt x1; Arial 7pt x1; Arial 6.5pt x1 | yes | yes | - | 41/42 | 18_displacement | -6.8 | 13.3 | 42 | 3 |
| `balance-sheet-and-profit-loss` | 17 | Times New Roman 12pt x2; Times New Roman 11pt x2; Arial 7pt x1; Arial 6.5pt x8; Times New Roman 6.5pt x2; Arial 6pt x2 | yes | yes | - | 46/47 | 18_displacement | -11.9 | 40.0 | 168 | 5,5 |
| `balance-sheet-two-columns-of-figures` | 8 | Times New Roman 13pt x1; Times New Roman 12pt x1; Arial 7.5pt x1; Arial 7pt x2; Times New Roman 7pt x1; Arial 6.5pt x2 | yes | yes | - | 41/42 | 18_displacement | 13.0 | 13.6 | 90 | 5 |
| `bank-statement-5-pages` | 40 | Arial 13pt x5; Arial 8pt x5; Arial 7.5pt x10; Arial 7pt x5; Arial 6.5pt x5; Arial 6pt x10 | yes | yes | - | 43/47 | 18_displacement, 25_invisible_text, 44_header_footer, 59_shape_anchor | -18.6 | 211.0 | 570 | 6,6,6,6,6 |
| `bank-statement-horizontal-rules-only` | 56 | Arial 12pt x1; Arial 8pt x1; Arial 7pt x4; Arial 6.5pt x49; Arial 6pt x1 | no | yes | b | 39/42 | 18_displacement, 23_line_pitch, 45_char_accuracy | -54.8 | 502.2 | 192 | 10 |
| `boq-horizontal-rules-only` | 33 | Arial 11pt x1; Arial 7pt x32 | no | yes | b | 39/42 | 18_displacement, 23_line_pitch, 45_char_accuracy | -40.2 | 218.8 | 148 | 8 |
| `boq-tender-bill-of-quantities` | 10 | Arial 11pt x1; Times New Roman 8pt x1; Arial 7pt x5; Arial 6.5pt x3 | yes | yes | - | 45/47 | 18_displacement, 60_text_column_right_edge | 16.7 | 265.1 | 144 | 8 |
| `brochure-3col-with-sidebar-box` | 80 | Times New Roman 19pt x1; Arial 16pt x1; Times New Roman 9pt x1; Arial 8.5pt x1; Times New Roman 8.5pt x62; Arial 7pt x11; Arial 6.5pt x2; Arial 6pt x1 | yes | yes | - | 39/42 | 18_displacement, 26_text_overlap, 59_shape_anchor | -7.6 | 15.0 | 83 | 5 |
| `bus-timetable-station-left-times-right` | 7 | Times New Roman 12pt x1; Arial 11pt x1; Arial 7pt x5 | yes | yes | - | 41/42 | 18_displacement | 4.8 | 119.4 | 169 | 9 |
| `checkbox-acroform-08` | 0 | - | no | yes | b | 42/42 | (none) | -0.8 | 2.4 | 0 | - |
| `checkbox-blank-05` | 0 | - | no | yes | b | 42/42 | (none) | -1.7 | 3.1 | 0 | - |
| `checkbox-mixed-07` | 26 | Arial 15pt x1; DejaVuSans 13.5pt x2; Arial 11pt x5; Arial 10.5pt x13; Arial 10pt x3; Arial 9.5pt x2 | no | yes | b | 42/42 | (none) | -0.4 | 3.1 | 0 | - |
| `checkbox-ticked-06` | 26 | Arial 15pt x1; DejaVuSans 13.5pt x3; Arial 11pt x5; Arial 10.5pt x12; Arial 10pt x1; Arial 9.5pt x1; Arial 8.5pt x1; Arial 7.5pt x2 | no | yes | b | 40/42 | 18_displacement, 59_shape_anchor | 1.7 | 8.5 | 13 | 3 |
| `delivery-challan` | 18 | Arial 12pt x1; Arial 9.5pt x1; Arial 8.5pt x1; Arial 7pt x9; Arial 6.5pt x6 | yes | yes | - | 43/47 | 04_chars_missing, 13_text_colours, 18_displacement, 26_text_overlap | -3.8 | 13.5 | 78 | 5 |
| `electricity-bill` | 7 | Arial 10.5pt x1; Arial 7pt x1; Arial 6.5pt x4; Arial 6pt x1 | yes | yes | - | 46/47 | 18_displacement | 11.5 | 65.2 | 118 | 7 |
| `eq-display-02` | 29 | F36 14pt x1; CMR10 11pt x4; CMMI10 10.5pt x7; CMR10 10.5pt x1; F34 10.5pt x13; CMMI8 7.5pt x1; CMR8 7.5pt x2 | yes | yes | - | 37/42 | 17_matched_runs, 18_displacement, 37_super_subscript, 43_within_10pt_x, 47_margins | 3.5 | 129.4 | 69 | 8 |
| `eq-fraction-03` | 56 | F36 14pt x1; CMMI10 11pt x9; CMR10 11pt x3; F34 11pt x1; CMMI10 10.5pt x17; CMR10 10.5pt x9; CMSY10 10.5pt x2; F34 10.5pt x7; CMR8 7.5pt x7 | yes | yes | - | 34/42 | 17_matched_runs, 18_displacement, 23_line_pitch, 36_underline_rules, 37_super_subscript, 43_within_10pt_x, 47_margins, 60_text_column_right_edge | 6.8 | 260.8 | 74 | 7 |
| `eq-inline-01` | 0 | - | no | yes | - | 34/42 | 04_chars_missing, 17_matched_runs, 18_displacement, 36_underline_rules, 37_super_subscript, 43_within_10pt_x, 45_char_accuracy, 47_margins | 52.1 | 241.3 | 90 | 5 |
| `eq-integral-04` | 45 | F36 14pt x1; CMEX10 11pt x2; CMMI10 11pt x1; CMR10 11pt x5; CMEX10 10.5pt x5; CMMI10 10.5pt x5; CMR10 10.5pt x7; F34 10.5pt x8; CMMI8 8pt x2; CMMI8 7.5pt x5; CMR8 7.5pt x2; CMSY8 7.5pt x2 | no | yes | b | 32/42 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 18_displacement, 23_line_pitch, 37_super_subscript, 43_within_10pt_x, 45_char_accuracy, 47_margins, 60_text_column_right_edge | 2.8 | 13.8 | 80 | 9 |
| `eq-matrix-05` | 0 | - | yes | yes | - | 32/42 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 18_displacement, 23_line_pitch, 38_list_markers, 43_within_10pt_x, 45_char_accuracy, 47_margins, 60_text_column_right_edge | 51.5 | 401.3 | 63 | 4 |
| `eq-mixed-06` | 65 | F36 14pt x2; CMEX10 11pt x2; CMMI10 11pt x9; CMR10 11pt x4; F34 11pt x1; CMEX10 10.5pt x6; CMMI10 10.5pt x12; CMR10 10.5pt x3; CMSY10 10.5pt x1; F34 10.5pt x6; CMMI8 8pt x1; CMR8 8pt x2; CMMI8 7.5pt x4; CMR8 7.5pt x12 | no | yes | b | 32/42 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 18_displacement, 26_text_overlap, 37_super_subscript, 43_within_10pt_x, 45_char_accuracy, 47_margins, 60_text_column_right_edge | 9.0 | 43.7 | 109 | 10 |
| `eway-bill` | 7 | Arial 14pt x1; Arial 6.5pt x5; Arial 6pt x1 | yes | yes | - | 46/47 | 18_displacement | 27.1 | 162.1 | 124 | 7 |
| `form16-part-b` | 26 | Times New Roman 12pt x2; Arial 8.5pt x1; Arial 8pt x1; Arial 7pt x15; Arial 6.5pt x7 | yes | yes | - | 44/47 | 18_displacement, 44_header_footer, 59_shape_anchor | -6.8 | 144.5 | 98 | 3,3 |
| `gst-invoice-3line-items` | 16 | Arial 12pt x1; Arial 9.5pt x1; Arial 7pt x9; Arial 6.5pt x5 | yes | yes | - | 46/47 | 18_displacement | 23.7 | 98.3 | 103 | 6 |
| `gst-invoice-horizontal-rules-only` | 0 | - | no | yes | - | 32/42 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 23_line_pitch, 43_within_10pt_x, 44_header_footer, 45_char_accuracy, 47_margins, 60_text_column_right_edge | 109.6 | 229.8 | 63 | 4 |
| `gst-invoice-multipage-item-table` | 41 | Arial 12pt x4; Arial 9.5pt x4; Arial 8.5pt x1; Arial 7pt x18; Arial 6.5pt x14 | yes | yes | - | 44/47 | 18_displacement, 25_invisible_text, 44_header_footer | -21.0 | 119.1 | 367 | 6,6,6,2 |
| `gst-invoice-with-qr-code` | 19 | Arial 12pt x1; Arial 9.5pt x1; Arial 7pt x10; Arial 6.5pt x5; Arial 6pt x2 | yes | yes | - | 43/47 | 18_displacement, 26_text_overlap, 59_shape_anchor, 66_table_cell_width | 2.5 | 16.5 | 84 | 5 |
| `hand-note-mixed-03` | 0 | - | no | no | a | 41/41 | (none) | 0.0 | 0 | 0 | - |
| `hand-note-plain-02` | 0 | - | no | no | a | 41/41 | (none) | 0.0 | 0 | 0 | - |
| `hand-note-ruled-01` | 0 | - | no | no | a | 41/41 | (none) | 0.0 | 0 | 0 | - |
| `hand-note-stamp-04` | 0 | - | no | no | a | 41/41 | (none) | 0.0 | 0 | 0 | - |
| `insurance-policy-schedule` | 9 | Arial 12pt x1; Arial 7pt x2; Arial 6.5pt x6 | yes | yes | - | 46/47 | 18_displacement | 19.0 | 93.8 | 97 | 6 |
| `invoice-line-items-qty-rate-amount` | 14 | Arial 13pt x1; Arial 9pt x1; Arial 8.5pt x1; Arial 7.5pt x4; Arial 7pt x7 | yes | yes | - | 46/47 | 18_displacement | 8.0 | 30.9 | 82 | 5 |
| `itr-computation-with-slab-table` | 5 | Arial 11pt x1; Arial 7pt x4 | yes | yes | - | 44/47 | 18_displacement, 32_stroke_lines, 63_table_rows | -38.7 | 138.2 | 114 | 6 |
| `journal-2col-with-footnotes` | 57 | Times New Roman 16pt x1; Times New Roman 10pt x1; Times New Roman 9pt x11; Times New Roman 8.5pt x38; Times New Roman 8pt x2; Times New Roman 7pt x1; Times New Roman 6.5pt x3 | no | yes | b | 38/42 | 17_matched_runs, 18_displacement, 23_line_pitch, 37_super_subscript | -27.3 | 104.0 | 67 | 4 |
| `landscape-page-inside-portrait-document` | 31 | Times New Roman 13pt x2; Arial 11pt x2; Arial 10pt x1; Times New Roman 9pt x18; Times New Roman 8.5pt x1; Arial 7pt x4; Arial 6.5pt x3 | yes | yes | - | 46/47 | 18_displacement | 9.7 | 76.6 | 92 | 5,2 |
| `legal-indian-court-03` | 96 | Times New Roman 13pt x2; Times New Roman 11.5pt x42; Arial 8.5pt x52 | no | yes | b | 40/42 | 18_displacement, 44_header_footer | -53.1 | 119.7 | 110 | 4,3 |
| `legal-lineno-table-04` | 0 | - | yes | yes | - | 39/47 | 04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch, 43_within_10pt_x, 45_char_accuracy, 47_margins, 60_text_column_right_edge | 128.2 | 157.3 | 32 | 2 |
| `legal-pleading-us-01` | 106 | Times New Roman 12pt x56; Courier New 10pt x50 | yes | yes | - | 41/42 | 18_displacement | -2.4 | 7.7 | 25 | 3 |
| `legal-pleading-us-02` | 69 | Times New Roman 12pt x30; Courier New 10pt x39 | no | yes | - | 39/42 | 04_chars_missing, 18_displacement, 45_char_accuracy | -0.3 | 65.7 | 33 | 2 |
| `magazine-2col-pullquote-spanning` | 0 | - | no | yes | - | 33/42 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 18_displacement, 43_within_10pt_x, 44_header_footer, 45_char_accuracy, 60_text_column_right_edge | 47.6 | 57.5 | 5 | 2 |
| `marksheet-subject-left-marks-right` | 9 | Arial 12pt x1; Arial 8.5pt x1; Arial 7.5pt x3; Arial 7pt x3; Arial 6.5pt x1 | yes | yes | - | 46/47 | 18_displacement | 17.0 | 90.6 | 85 | 6 |
| `marksheet-university-consolidated` | 12 | Times New Roman 13pt x1; Times New Roman 10.5pt x1; Times New Roman 8pt x1; Arial 7.5pt x1; Arial 7pt x2; Times New Roman 7pt x1; Arial 6.5pt x5 | yes | yes | - | 46/47 | 18_displacement | 15.6 | 163.3 | 150 | 9 |
| `mobile-bill` | 8 | Arial 13pt x1; Arial 7pt x1; Arial 6.5pt x6 | yes | yes | - | 46/47 | 18_displacement | 10.4 | 174.9 | 107 | 6 |
| `mutual-fund-statement` | 22 | Arial 10.5pt x2; Arial 7pt x8; Arial 6.5pt x10; Arial 6pt x2 | yes | yes | - | 42/47 | 18_displacement, 25_invisible_text, 44_header_footer, 59_shape_anchor, 66_table_cell_width | 10.1 | 108.6 | 249 | 9,5 |
| `newsletter-3col-header-footer` | 103 | Times New Roman 18pt x1; Times New Roman 17pt x1; Times New Roman 9pt x1; Times New Roman 8.5pt x95; Arial 7.5pt x1; Times New Roman 7.5pt x1; Arial 7pt x2; Arial 6.5pt x1 | yes | yes | - | 39/42 | 18_displacement, 26_text_overlap, 59_shape_anchor | -72.5 | 80.3 | 127 | 7 |
| `newspaper-2col-fullwidth-headline` | 58 | Times New Roman 31pt x1; Times New Roman 23pt x2; Times New Roman 9.5pt x1; Times New Roman 9pt x51; Times New Roman 7.5pt x1; Arial 7pt x2 | yes | yes | - | 39/42 | 04_chars_missing, 18_displacement, 45_char_accuracy | -49.4 | 102.0 | 56 | 4 |
| `one-page-rotated-180-degrees` | 30 | Times New Roman 13pt x2; Arial 11pt x2; Arial 7.5pt x22; Arial 7pt x2; Arial 6.5pt x2 | yes | yes | - | 42/47 | 18_displacement, 43_within_10pt_x, 60_text_column_right_edge, 62_table_columns, 63_table_rows | -6.5 | 191.4 | 119 | 4,4 |
| `payslip-label-left-amount-right` | 7 | Arial 12pt x1; Arial 11pt x1; Arial 7.5pt x1; Arial 7pt x4 | yes | yes | - | 41/42 | 18_displacement | 7.3 | 91.4 | 97 | 6 |
| `policy-2col-spanning-section-heading` | 0 | - | no | yes | - | 33/42 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 18_displacement, 44_header_footer, 45_char_accuracy, 59_shape_anchor, 60_text_column_right_edge | 43.4 | 76.3 | 7 | 2 |
| `price-list-2col-dense-right-aligned` | 5 | Arial 13pt x1; Arial 7.5pt x1; Arial 7pt x3 | yes | yes | - | 40/42 | 18_displacement, 46_text_crossing_rule | 2.1 | 77.6 | 139 | 13 |
| `price-list-right-aligned-amounts` | 6 | Arial 12pt x1; Arial 8.5pt x1; Arial 7pt x3; Arial 6.5pt x1 | yes | yes | - | 41/42 | 18_displacement | 15.8 | 565.9 | 162 | 11 |
| `product-catalogue-code-left-price-right` | 105 | Times New Roman 16pt x1; Arial 14pt x1; Times New Roman 11pt x20; Times New Roman 9pt x20; Courier New 8pt x20; Times New Roman 8pt x1; Times New Roman 7.5pt x20; Arial 6.5pt x2; Arial 6pt x20 | yes | yes | - | 38/42 | 18_displacement, 23_line_pitch, 26_text_overlap, 47_margins | -71.0 | 629.6 | 119 | 7 |
| `property-tax-receipt` | 9 | Arial 12pt x1; Arial 7pt x3; Arial 6.5pt x5 | yes | yes | - | 44/47 | 04_chars_missing, 13_text_colours, 18_displacement | 11.8 | 67.5 | 95 | 6 |
| `purchase-order` | 21 | Arial 12pt x1; Arial 9.5pt x1; Arial 8.5pt x1; Arial 7pt x9; Arial 6.5pt x9 | yes | yes | - | 46/47 | 18_displacement | 9.6 | 105.4 | 99 | 6 |
| `question-paper-marks-right-margin` | 27 | Times New Roman 13pt x1; Times New Roman 10.5pt x1; Arial 10pt x1; Times New Roman 9pt x20; Arial 8.5pt x3; Times New Roman 8pt x1 | yes | yes | - | 40/42 | 18_displacement, 60_text_column_right_edge | 0.6 | 48.9 | 17 | 4 |
| `report-2col-table-spanning-both-columns` | 37 | Times New Roman 20pt x1; Arial 12pt x1; Times New Roman 9pt x32; Arial 7.5pt x1; Arial 7pt x1; Times New Roman 7pt x1 | yes | yes | - | 46/47 | 18_displacement | 1.7 | 5.1 | 19 | 5 |
| `salary-slip-corporate` | 9 | Arial 12pt x1; Arial 11pt x1; Arial 9.5pt x1; Arial 7pt x5; Arial 6.5pt x1 | yes | yes | - | 46/47 | 18_displacement | 10.8 | 49.6 | 150 | 8 |
| `salary-slip-factory-wages` | 11 | Arial 11pt x1; Arial 7pt x6; Arial 6.5pt x4 | yes | yes | - | 45/47 | 18_displacement, 59_shape_anchor | 12.5 | 139.0 | 98 | 6 |
| `scan-form-clean-05` | 0 | - | no | no | a | 41/41 | (none) | 0.0 | 0 | 0 | - |
| `scan-form-shadow-06` | 0 | - | no | no | a | 41/41 | (none) | 0.0 | 0 | 0 | - |
| `scan-receipt-07` | 0 | - | no | no | a | 41/41 | (none) | 0.0 | 0 | 0 | - |
| `scan-tilted-08` | 0 | - | no | no | a | 41/41 | (none) | 0.0 | 0 | 0 | - |
| `script-bengali-02` | 0 | - | no | yes | b | 36/42 | 05_chars_extra, 17_matched_runs, 18_displacement, 23_line_pitch, 43_within_10pt_x, 47_margins | 80.0 | 232.7 | 17 | 2 |
| `script-devanagari-heavy-08` | 0 | - | yes | yes | - | 41/47 | 04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch, 47_margins, 59_shape_anchor | 190.8 | 344.9 | 40 | 2 |
| `script-gujarati-04` | 0 | - | yes | yes | - | 37/47 | 04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch, 25_invisible_text, 43_within_10pt_x, 44_header_footer, 47_margins, 59_shape_anchor, 60_text_column_right_edge | 113.2 | 163.0 | 73 | 4 |
| `script-kannada-05` | 0 | - | no | yes | b | 34/42 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 18_displacement, 43_within_10pt_x, 45_char_accuracy, 47_margins, 59_shape_anchor | 55.9 | 215.5 | 32 | 2 |
| `script-malayalam-06` | 0 | - | no | yes | b | 37/42 | 17_matched_runs, 18_displacement, 43_within_10pt_x, 47_margins, 60_text_column_right_edge | 91.6 | 405.8 | 31 | 2 |
| `script-mixed-indian-07` | 0 | - | no | yes | b | 37/42 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 18_displacement, 23_line_pitch | 93.8 | 231.0 | 17 | 2 |
| `script-tamil-01` | 41 | NotoSerifTamil 11pt x38; NotoSerifTamil 10.5pt x3 | yes | yes | - | 40/47 | 04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch, 38_list_markers, 53_embedded_faces, 60_text_column_right_edge | -35.7 | 95.4 | 23 | 2 |
| `script-telugu-03` | 0 | - | no | yes | b | 36/42 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 18_displacement, 43_within_10pt_x, 47_margins | 24.4 | 199.8 | 19 | 2 |
| `table-across-page-break-repeated-header` | 12 | Times New Roman 13pt x3; Arial 11pt x3; Arial 7pt x1; Arial 6.5pt x5 | yes | yes | - | 44/47 | 18_displacement, 44_header_footer, 59_shape_anchor | -14.0 | 375.9 | 451 | 11,11,2 |
| `table-inside-two-column-page` | 37 | Times New Roman 15pt x1; Times New Roman 9pt x1; Times New Roman 8.5pt x32; Arial 7pt x1; Arial 6.5pt x1; Times New Roman 6.5pt x1 | yes | yes | - | 45/47 | 18_displacement, 23_line_pitch | 0.9 | 16.4 | 44 | 4 |
| `table-of-contents-dot-leaders` | 54 | Times New Roman 17pt x1; Times New Roman 10pt x22; Times New Roman 9pt x19; Arial 7.5pt x12 | no | yes | b | 40/42 | 18_displacement, 47_margins | 1.2 | 5.8 | 17 | 4 |
| `table-with-merged-cells` | 7 | Times New Roman 13pt x1; Arial 11pt x1; Arial 7pt x1; Arial 6.5pt x4 | yes | yes | - | 46/47 | 18_displacement | 15.5 | 20.5 | 82 | 5 |
| `table-with-no-header-row` | 5 | Times New Roman 13pt x1; Arial 11pt x1; Arial 7pt x2; Arial 6.5pt x1 | yes | yes | - | 46/47 | 18_displacement | 11.1 | 371.7 | 196 | 11 |
| `table-with-rotated-header` | 3 | Times New Roman 13pt x1; Arial 11pt x1; Arial 6.5pt x1 | yes | yes | - | 42/47 | 04_chars_missing, 18_displacement, 45_char_accuracy, 47_margins, 59_shape_anchor | 16.7 | 37.9 | 120 | 7 |
| `text-held-twice-shadow-text` | 17 | Times New Roman 14pt x1; Times New Roman 13pt x1; Arial 11pt x1; Times New Roman 9pt x8; Times New Roman 8.5pt x4; Arial 7pt x1; Arial 6.5pt x1 | yes | yes | - | 43/47 | 18_displacement, 25_invisible_text, 47_margins, 60_text_column_right_edge | 45.6 | 46.6 | 43 | 3 |
| `two-tables-stacked-with-no-gap` | 4 | Times New Roman 13pt x1; Arial 11pt x1; Arial 7pt x2 | yes | yes | - | 46/47 | 18_displacement | 14.5 | 50.5 | 67 | 4 |
| `very-long-single-column-table` | 12 | Times New Roman 13pt x3; Arial 11pt x3; Arial 6.5pt x6 | yes | yes | - | 45/47 | 18_displacement, 44_header_footer | -11.7 | 630.4 | 500 | 10,10,8 |

