# ATT113 — A: predicate decomposition of the 46 `18_displacement` failures

Arm under test: the **auto branch pitch-exact face box** in `DocxWriter.java` (ATTEMPT 113, 1 Jan).

```
autoBoxFaceDocOk = tallestWrittenPt(documentXml) <= 18f && autoDominant(documentXml)
faceBoxOn = autoBoxFaceDocOk && pitchExact && ctx.prevPitchExact && faceBoxShiftTw(p,size) >= 4
pitchExact    = pitch > 0 && |beforeTw + lineTw - round(pitch*20)| <= 2
faceBoxShiftTw= round(1.15*size*20) - round(em*halfPointsDown(size)/2*20)
autoBoxFaceEm : Arial 1.1499 | Times New Roman 1.1499 | DejaVuSans 1.215 | DejaVuSansMono 1.215 | 0 for every other face
constants read from the source: WIDE_MAX_PT = 18f, FACEBOX_MIN_SHIFT_TW = 4, AUTO_LINE_EM = 1.15, TWIPS_PER_PT = 20
```

## 1. Headline

| finding | number |
|---|---|
| documents in the set | 46 |
| documents that pass the document scope (`tallest <= 18 && auto > exact`) | 3 (302, 334, table-inside-two-column) |
| documents excluded by `autoDominant` alone | 40 |
| documents excluded by the 18 pt cap | 4 (365, 402, annual-review-2col, report-2col); 3 of them also fail autoDominant |
| documents with at least one paragraph that actually gets `faceBoxOn` today | 1 (table-inside-two-column-page, 12 of 61 paragraphs) |
| documents with zero admitted paragraphs | 45 |

So the binding constraint is **not** the face, the pitch or the shift: it is the document-scope
conjunct `autoDominant` (lineRule="auto" paragraphs must outnumber exact ones). 40 of the 46
documents are written almost entirely with `lineRule="exact"` and are therefore switched off
before any per-paragraph predicate is ever evaluated.

## 2. Method, and what is and is not determinable from these files

Read: each `NAME.docx` (`word/document.xml`), each `NAME.pdf` (PyMuPDF span origins/sizes), each
`NAME.google.json`. The 46 `.docx` files are byte-identical to the bytes Google rendered —
`sha256(word/document.xml)` equals `docxml` in all 46 `google.json` records.

* **Document scope** — read straight off `word/document.xml`: `tallestWrittenPt` = largest `w:sz`
  value / 2; dominance = count of `w:lineRule="auto"` vs `w:lineRule="exact"`. Exact for the 43
  documents the arm never touches (the first pass is byte-for-byte the output). For the 3 in-scope
  documents the engine reads the *first-pass* bytes, which I do not have; the 12 admitted
  paragraphs of `table-inside-two-column-page` are all `lineRule="auto"`, so on that document the
  counts cannot have been changed by the arm, and 302 / 334 admit nothing. The counts below are
  therefore the ones the predicate saw.
* **face** — the face of the paragraph's tallest run, taken from the tallest run's `w:rFonts` in the
  docx (that is what the engine wrote for `tallestFace`). `em = 0` means the face is not in the table.
* **shift** — `round(1.15*size*20) - round(em*(w:sz/2)*20)`; `w:sz` is in the docx, `size` is the
  PDF span size of the matched text (the engine's paragraph size, which `halfPointsDown` floors to
  the written half-point size). Recomputing with `size := w:sz/2` instead moves 1 737 of 4 045
  paragraph verdicts across the `>= 4` line, so the size has to come from the PDF, as it does here.
* **pitchExact** — `beforeTw`/`lineTw` are in the docx. For an exact paragraph `before+line` is the
  engine's pitch unchanged (the exact writer preserves the sum). For an auto paragraph the writer
  emits `w:before = before+line-boxTw, w:line=240`, so the engine's pitch is recovered as
  `w:before + round(1.15*size*20)`. `pitch` itself is `first.y - ctx.lastBaseline` in the engine;
  I reconstruct it as the gap between the paragraph's first PDF baseline and the previous PDF
  baseline, and treat a paragraph that starts a PDF page as `pitch = -1` (the engine's `newPage`).
* **prevPitchExact** — the previous non-empty paragraph in body order. The engine additionally
  resets the flag at some page/column/table transitions (DocxWriter.java lines 6557, 6573, 6938,
  8027, 8062, 8182), which I cannot see, so `prevPitchExact` is the least reliable of the four.
* **Not determinable from these files:** the engine's internal `pitch`, `ctx.lastBaseline`,
  `ctx.newPage`/`inColumn`, the first-pass bytes, and which paragraphs the engine treated as
  tab-rows (the row path at line 8139 has the same predicate but a different `pitch` source).
  Paragraph-level verdicts below are a reconstruction from the docx + the PDF, not a trace.

## 3. Per-document table

`excl.` columns count the document's non-empty paragraphs by the **first** predicate that excludes
them, in the code's evaluation order: `face` (em = 0) -> `shift<0` (face admitted, but the measured
box is bigger than 1.15 em so the shift is negative) -> `0<=shift<4` (face admitted, the half-point
floor does not bite hard enough) -> `pitchExact` -> `prevPitchExact` -> `admitted`.

| # | document | tallest pt | auto | exact | doc scope | faces (paragraphs) | paras | face | shift<0 | 0<=shift<4 | pitchExact | prevPitch | admitted | binding predicate | n_out/matched | budget | med dy | worst dy | displacement shape |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 16_right_aligned_amounts_txtpos | 12.0 | 7 | 66 | FAIL | Times New Roman 54, Arial 3 | 57 | 0 | 0 | 57 | 0 | 0 | 0 | document scope FAILS (auto 7 <= exact 66) | 53/64 | 4 | 8.2 | 32.7 | graded (drift-like) (spread 26.39 pt) |
| 2 | 22_invoice_four_columns_txtpos | 12.0 | 10 | 59 | FAIL | Times New Roman 63, Arial 3 | 66 | 0 | 0 | 66 | 0 | 0 | 0 | document scope FAILS (auto 10 <= exact 59) | 59/71 | 4 | 11.8 | 38.9 | graded (drift-like) (spread 27.67 pt) |
| 3 | 25_signature_block_underscores_txtpos | 12.0 | 17 | 22 | FAIL | Times New Roman 35, Arial 2 | 37 | 0 | 0 | 37 | 0 | 0 | 0 | document scope FAILS (auto 17 <= exact 22) | 26/39 | 2 | 9.8 | 47.4 | graded (drift-like) (spread 41.38 pt) |
| 4 | 301_lab_report_panel | 13.0 | 14 | 71 | FAIL | DejaVuSans 73, DejaVuSerif 2, DejaVuSansMono 1 | 76 | 2 | 74 | 0 | 0 | 0 | 0 | document scope FAILS (auto 14 <= exact 71) | 86/88 | 5 | 17.6 | 68.6 | graded (drift-like) (spread 49.5 pt) |
| 5 | 302_radiology_report | 12.0 | 21 | 17 | pass | DejaVuSans 27, DejaVuSerif 6 | 33 | 6 | 27 | 0 | 0 | 0 | 0 | document scope PASSES; every paragraph excluded per-paragraph (shift_neg 27, face 6) | 30/33 | 2 | 12.6 | 21.0 | graded (drift-like) (spread 11.9 pt) |
| 6 | 303_discharge_summary | 13.0 | 20 | 22 | FAIL | DejaVuSans 35, DejaVuSerif 5 | 40 | 5 | 35 | 0 | 0 | 0 | 0 | document scope FAILS (auto 20 <= exact 22) | 37/45 | 3 | 15.0 | 15.6 | offset + tail (spread 12.9 pt) |
| 7 | 306_clinical_protocol_synopsis | 13.0 | 0 | 100 | FAIL | DejaVuSans 75 | 75 | 0 | 75 | 0 | 0 | 0 | 0 | document scope FAILS (auto 0 <= exact 100) | 67/75 | 4 | 20.0 | 101.9 | graded (drift-like) (spread 82.87 pt) |
| 8 | 316_contract_with_schedules | 12.0 | 1 | 42 | FAIL | DejaVuSerif 27, DejaVuSans 15 | 42 | 27 | 15 | 0 | 0 | 0 | 0 | document scope FAILS (auto 1 <= exact 42) | 19/42 | 3 | 1.1 | 9.8 | graded (drift-like) (spread 2.7 pt) |
| 9 | 320_balance_sheet_statutory | 11.0 | 7 | 81 | FAIL | DejaVuSans 70, DejaVuSerif 1 | 71 | 1 | 70 | 0 | 0 | 0 | 0 | document scope FAILS (auto 7 <= exact 81) | 72/73 | 4 | 18.3 | 143.0 | graded (drift-like) (spread 123.74 pt) |
| 10 | 325_demat_holdings_statement | 13.0 | 6 | 74 | FAIL | DejaVuSans 78 | 78 | 0 | 78 | 0 | 0 | 0 | 0 | document scope FAILS (auto 6 <= exact 74) | 82/84 | 5 | 12.1 | 48.6 | offset + tail (spread 36.45 pt) |
| 11 | 334_patent_document | 9.0 | 28 | 0 | pass | DejaVuSans 14, DejaVuSerif 14 | 28 | 14 | 14 | 0 | 0 | 0 | 0 | document scope PASSES; every paragraph excluded per-paragraph (shift_neg 14, face 14) | 2/32 | 2 | 1.2 | 25.9 | offset + tail (spread 23.3 pt) |
| 12 | 335_msds_safety_data_sheet | 13.0 | 0 | 45 | FAIL | DejaVuSans 28, DejaVuSerif 16 | 44 | 16 | 28 | 0 | 0 | 0 | 0 | document scope FAILS (auto 0 <= exact 45) | 17/47 | 3 | 2.3 | 13.3 | graded (drift-like) (spread 2.35 pt) |
| 13 | 341_shipping_manifest | 13.0 | 4 | 301 | FAIL | DejaVuSans 304 | 304 | 0 | 304 | 0 | 0 | 0 | 0 | document scope FAILS (auto 4 <= exact 301) | 274/304 | 16 | 20.8 | 328.3 | graded (drift-like) (spread 300.0 pt) |
| 14 | 342_packing_list | 13.0 | 16 | 36 | FAIL | DejaVuSans 45, DejaVuSerif 3, DejaVuSansMono 3 | 51 | 3 | 48 | 0 | 0 | 0 | 0 | document scope FAILS (auto 16 <= exact 36) | 50/51 | 3 | 17.4 | 18.6 | graded (drift-like) (spread 7.32 pt) |
| 15 | 362_price_list_dense | 11.0 | 2 | 261 | FAIL | DejaVuSans 173, DejaVuSansMono 84 | 257 | 0 | 257 | 0 | 0 | 0 | 0 | document scope FAILS (auto 2 <= exact 261) | 255/258 | 13 | 4.4 | 7.9 | offset + tail (spread 3.45 pt) |
| 16 | 365_recipe_card | 20.0 | 15 | 27 | FAIL | DejaVuSans 33, DejaVuSerif 6 | 39 | 6 | 33 | 0 | 0 | 0 | 0 | document scope FAILS (tallest 20.0 > 18; auto 15 <= exact 27) | 17/45 | 3 | 1.2 | 17.4 | graded (drift-like) (spread 14.33 pt) |
| 17 | 370_offer_letter | 12.0 | 5 | 33 | FAIL | DejaVuSans 19, DejaVuSerif 18 | 37 | 18 | 19 | 0 | 0 | 0 | 0 | document scope FAILS (auto 5 <= exact 33) | 24/36 | 2 | 9.1 | 10.7 | graded (drift-like) (spread 3.62 pt) |
| 18 | 374_org_chart | 11.0 | 9 | 11 | FAIL | DejaVuSans 18 | 18 | 0 | 18 | 0 | 0 | 0 | 0 | document scope FAILS (auto 9 <= exact 11) | 20/21 | 2 | 4.5 | 52.2 | graded (drift-like) (spread 49.5 pt) |
| 19 | 381_incident_report_timeline | 13.0 | 12 | 50 | FAIL | DejaVuSans 56, DejaVuSerif 4 | 60 | 4 | 56 | 0 | 0 | 0 | 0 | document scope FAILS (auto 12 <= exact 50) | 60/65 | 4 | 13.5 | 58.5 | offset + tail (spread 45.0 pt) |
| 20 | 393_spectrum_peak_table | 10.0 | 0 | 26 | FAIL | DejaVuSans 24 | 24 | 0 | 24 | 0 | 0 | 0 | 0 | document scope FAILS (auto 0 <= exact 26) | 23/24 | 2 | 12.1 | 15.3 | graded (drift-like) (spread 11.76 pt) |
| 21 | 402_calendar_month_grid | 20.0 | 3 | 48 | FAIL | DejaVuSans 39 | 39 | 0 | 39 | 0 | 0 | 0 | 0 | document scope FAILS (tallest 20.0 > 18; auto 3 <= exact 48) | 36/46 | 3 | 9.1 | 18.6 | graded (drift-like) (spread 11.7 pt) |
| 22 | 417_rotate180_and_mirrored | 16.0 | 0 | 8 | FAIL | Arial 8 | 8 | 0 | 0 | 8 | 0 | 0 | 0 | document scope FAILS (auto 0 <= exact 8) | 8/8 | 2,2 | 2.3 | 51.5 | graded (drift-like) (spread 41.59 pt) |
| 23 | 41_coloured_headings_white_bg | 17.0 | 10 | 27 | FAIL | Times New Roman 31, Arial 3 | 34 | 0 | 0 | 34 | 0 | 0 | 0 | document scope FAILS (auto 10 <= exact 27) | 29/36 | 2 | 10.0 | 15.0 | graded (drift-like) (spread 10.55 pt) |
| 24 | 73_marksheet_subject_marks_grade | 13.0 | 7 | 55 | FAIL | Times New Roman 61 | 61 | 0 | 0 | 61 | 0 | 0 | 0 | document scope FAILS (auto 7 <= exact 55) | 54/64 | 4 | 4.1 | 8.0 | graded (drift-like) (spread 4.2 pt) |
| 25 | annual-review-2col-uneven-columns | 22.0 | 43 | 3 | FAIL | Times New Roman 38, Arial 5 | 43 | 0 | 1 | 5 | 37 | 0 | 0 | document scope FAILS (tallest 22.0 > 18) | 42/44 | 3 | -4.2 | 6.9 | offset + tail (spread 3.84 pt) |
| 26 | balance-sheet-and-profit-loss | 12.0 | 17 | 191 | FAIL | Arial 163, Times New Roman 6 | 169 | 0 | 0 | 12 | 152 | 5 | 0 | document scope FAILS (auto 17 <= exact 191) | 168/172 | 5,5 | -11.9 | 40.0 | graded (drift-like) (spread 16.0 pt) |
| 27 | balance-sheet-two-columns-of-figures | 13.0 | 8 | 98 | FAIL | Arial 88, Times New Roman 3 | 91 | 0 | 0 | 6 | 68 | 4 | 13 | document scope FAILS (auto 8 <= exact 98) | 90/94 | 5 | 13.0 | 13.6 | one-time offset (spread 0.6 pt) |
| 28 | bus-timetable-station-left-times-right | 12.0 | 7 | 166 | FAIL | Times New Roman 100, Arial 72 | 172 | 0 | 0 | 104 | 67 | 1 | 0 | document scope FAILS (auto 7 <= exact 166) | 169/177 | 9 | 4.8 | 119.4 | graded (drift-like) (spread 113.61 pt) |
| 29 | electricity-bill | 10.5 | 7 | 123 | FAIL | Arial 121 | 121 | 0 | 0 | 3 | 117 | 1 | 0 | document scope FAILS (auto 7 <= exact 123) | 118/125 | 7 | 11.5 | 65.2 | graded (drift-like) (spread 43.3 pt) |
| 30 | eway-bill | 14.0 | 7 | 122 | FAIL | Arial 126 | 126 | 0 | 0 | 67 | 51 | 1 | 7 | document scope FAILS (auto 7 <= exact 122) | 124/129 | 7 | 27.1 | 162.1 | graded (drift-like) (spread 133.94 pt) |
| 31 | gst-invoice-3line-items | 12.0 | 16 | 91 | FAIL | Arial 99 | 99 | 0 | 1 | 72 | 9 | 5 | 12 | document scope FAILS (auto 16 <= exact 91) | 103/106 | 6 | 23.7 | 98.3 | graded (drift-like) (spread 74.6 pt) |
| 32 | insurance-policy-schedule | 12.0 | 8 | 101 | FAIL | Arial 103 | 103 | 0 | 0 | 67 | 34 | 0 | 2 | document scope FAILS (auto 8 <= exact 101) | 97/107 | 6 | 19.0 | 93.8 | graded (drift-like) (spread 73.22 pt) |
| 33 | invoice-line-items-qty-rate-amount | 13.0 | 14 | 73 | FAIL | Arial 74 | 74 | 0 | 0 | 68 | 3 | 1 | 2 | document scope FAILS (auto 14 <= exact 73) | 82/87 | 5 | 8.0 | 30.9 | graded (drift-like) (spread 22.15 pt) |
| 34 | landscape-page-inside-portrait-document | 13.0 | 31 | 91 | FAIL | Arial 98, Times New Roman 21 | 119 | 0 | 2 | 26 | 89 | 0 | 2 | document scope FAILS (auto 31 <= exact 91) | 92/124 | 5,2 | 6.3 | 80.0 | graded (drift-like) (spread 71.68 pt) |
| 35 | marksheet-subject-left-marks-right | 12.0 | 9 | 85 | FAIL | Arial 89 | 89 | 0 | 0 | 21 | 67 | 0 | 1 | document scope FAILS (auto 9 <= exact 85) | 85/109 | 6 | 17.0 | 90.6 | graded (drift-like) (spread 63.2 pt) |
| 36 | marksheet-university-consolidated | 13.0 | 12 | 154 | FAIL | Arial 159, Times New Roman 4 | 163 | 0 | 1 | 8 | 152 | 0 | 2 | document scope FAILS (auto 12 <= exact 154) | 150/164 | 9 | 15.6 | 163.3 | graded (drift-like) (spread 143.15 pt) |
| 37 | mobile-bill | 13.0 | 8 | 104 | FAIL | Arial 109 | 109 | 0 | 0 | 4 | 104 | 1 | 0 | document scope FAILS (auto 8 <= exact 104) | 107/112 | 6 | 10.4 | 174.9 | graded (drift-like) (spread 160.36 pt) |
| 38 | payslip-label-left-amount-right | 12.0 | 7 | 88 | FAIL | Arial 87, Courier New 1 | 88 | 1 | 1 | 35 | 33 | 2 | 16 | document scope FAILS (auto 7 <= exact 88) | 97/117 | 6 | 7.3 | 91.4 | graded (drift-like) (spread 82.06 pt) |
| 39 | price-list-right-aligned-amounts | 12.0 | 6 | 153 | FAIL | Times New Roman 114, Courier New 38, Arial 6 | 158 | 38 | 1 | 3 | 71 | 6 | 39 | document scope FAILS (auto 6 <= exact 153) | 162/201 | 11 | 15.8 | 565.9 | graded (drift-like) (spread 539.82 pt) |
| 40 | purchase-order | 12.0 | 20 | 105 | FAIL | Arial 98 | 98 | 0 | 2 | 83 | 4 | 3 | 6 | document scope FAILS (auto 20 <= exact 105) | 99/106 | 6 | 9.6 | 105.4 | graded (drift-like) (spread 94.5 pt) |
| 41 | report-2col-table-spanning-both-columns | 20.0 | 37 | 50 | FAIL | Arial 51, Times New Roman 34 | 85 | 0 | 0 | 36 | 49 | 0 | 0 | document scope FAILS (tallest 20.0 > 18; auto 37 <= exact 50) | 19/90 | 5 | 1.7 | 5.1 | graded (drift-like) (spread 2.36 pt) |
| 42 | salary-slip-corporate | 12.0 | 9 | 126 | FAIL | Arial 132 | 132 | 0 | 0 | 87 | 35 | 1 | 9 | document scope FAILS (auto 9 <= exact 126) | 150/155 | 8 | 10.8 | 49.6 | graded (drift-like) (spread 32.55 pt) |
| 43 | table-inside-two-column-page | 15.0 | 37 | 26 | pass | Times New Roman 35, Arial 26 | 61 | 0 | 1 | 3 | 38 | 7 | 12 | document scope PASSES; 12 of 61 paragraphs admitted | 40/64 | 4 | 2.5 | 10.7 | graded (drift-like) (spread 8.01 pt) |
| 44 | table-with-merged-cells | 13.0 | 7 | 92 | FAIL | Arial 83, Times New Roman 1 | 84 | 0 | 1 | 3 | 76 | 1 | 3 | document scope FAILS (auto 7 <= exact 92) | 82/87 | 5 | 15.5 | 20.5 | graded (drift-like) (spread 5.0 pt) |
| 45 | table-with-no-header-row | 13.0 | 5 | 209 | FAIL | Arial 212, Times New Roman 1 | 213 | 0 | 0 | 4 | 208 | 1 | 0 | document scope FAILS (auto 5 <= exact 209) | 196/215 | 11 | 11.1 | 371.7 | graded (drift-like) (spread 351.35 pt) |
| 46 | two-tables-stacked-with-no-gap | 13.0 | 4 | 66 | FAIL | Arial 68, Times New Roman 1 | 69 | 0 | 0 | 4 | 65 | 0 | 0 | document scope FAILS (auto 4 <= exact 66) | 67/72 | 4 | 14.5 | 50.5 | graded (drift-like) (spread 36.1 pt) |

Notes on the table:

* `n_out/matched` is `displacement.n_out` over `displacement.runs_matched` from the google.json;
  `budget` is the per-page allowance `max(2, ceil(0.05*n))` the record reports. Every document
  except 316 (19/42), 334 (2/32), 335 (17/47), 365 (17/45), report-2col (19/90) and
  table-inside-two-column (40/64) has **67-100 % of its matched runs out of tolerance**.
* `displacement shape` is read from the recorded `out_runs` (a top-40 list sorted by |dy|, with no
  page positions): `spread` = max|dy| - min|dy| among the recorded runs. **one-time offset** =
  spread <= 2 pt (every recorded run displaced by the same amount — a per-line correction cannot
  close it); **offset + tail** = one modal |dy| holding >= 40 % of the recorded runs with a few
  outliers; **graded (drift-like)** = spread > 2 pt with no dominant level, the shape a per-line
  advance error makes.

### 3.1 The three in-scope documents, paragraph by paragraph

**302_radiology_report** — 33 paragraphs, 0 admitted. 27 paragraphs fail `shift >= 4` with a
**negative** shift (DejaVuSans, em 1.215 > AUTO_LINE_EM 1.15: at 8.5 pt written the shift is
-12 twips), 6 fail `face` (DejaVuSerif: `autoBoxFaceEm` returns 0 — deliberately, see the
ATTEMPT 113 comment about 315_gazette_notification). 21 of 33 paragraphs are `pitchExact` and 20
have `prevPitchExact`, so pitch is not what stops this document: the face box is.

**334_patent_document** — 28 paragraphs, 0 admitted. 14 DejaVuSans (negative shift), 14 DejaVuSerif
(face). 0 of 28 are `pitchExact`, so this document would also fail on pitch even if the face were
admitted. It is the least displaced document in the set (2 of 32 runs out).

**table-inside-two-column-page** — 61 paragraphs, **12 admitted** (pi 46-48, 51-55, 58-61: Times New
Roman, written 8.5 pt from a PDF size of 8.90, shift +10 twips, `lineRule="auto"`, `pitchExact` and
`prevPitchExact` both true). The remaining 49: 3 `0<=shift<4`, 1 `shift<0`, 38 `pitchExact`,
7 `prevPitchExact`. The arm is already firing on this document and it still fails 18_displacement
with 40 of 64 matched runs out against a budget of 4.

### 3.2 The two structural blocks

**Block A — `shift >= 4` can never pass for Arial/Times New Roman at an exact half-point size.**
For these faces `em = 1.1499` against `AUTO_LINE_EM = 1.15`, so `shift` is 0 or 1 twip unless the
half-point floor (`halfPointsDown`) drops the written size below the PDF size. 1 512 of 2 088 Arial
paragraphs and 183 of 602 Times New Roman paragraphs do clear 4 twips; **six documents have zero**
such paragraphs (16_right_aligned_amounts_txtpos, 22_invoice_four_columns_txtpos,
25_signature_block_underscores_txtpos, 417_rotate180_and_mirrored, 41_coloured_headings_white_bg,
73_marksheet_subject_marks_grade) — every paragraph in them lands in `0<=shift<4`.

**Block B — for DejaVuSans / DejaVuSansMono the admitted `em` (1.215) is larger than
`AUTO_LINE_EM` (1.15), so `faceBoxShiftTw` is negative (min -83, max -1 twips) and the one-sided
`>= 4` test can never fire.** 1 126 DejaVuSans + 88 DejaVuSansMono paragraphs across 18 documents
are in this state (shift min -83, max -1 twips). This is the single largest per-paragraph block after `autoDominant`, and it is
a *sign* problem, not a threshold problem.

## 4. The ranked answer

Counts of documents that would have at least one paragraph with `faceBoxOn` true, one change at a
time, everything else left as written. `new` = documents not admitted today.

| rank | single predicate change | docs admitted | new | paragraphs admitted | of those docs, displacement is a one-time offset (arm cannot fix) | would still fail 18_displacement afterwards |
|---|---|---|---|---|---|---|
| 1 | Drop autoDominant from the document scope (keep the 18 pt cap) | 14 | 13 | 126 | 1 | 14 |
| 2 | Drop the whole document scope (both conjuncts) | 14 | 13 | 126 | 1 | 14 |
| 3 | Relax shift >= 4 to \|shift\| >= 4 (let a face whose box is bigger than 1.15 em fire) | 2 | 1 | 24 | 0 | 2 |
| 4 | Drop prevPitchExact | 1 | 0 | 19 | 0 | 1 |
| 5 | Drop the \|before+line - round(pitch*20)\| <= 2 twip tolerance (pitchExact := pitch > 0) | 1 | 0 | 18 | 0 | 1 |
| 6 | Admit another measured face (DejaVuSerif 1.2002 and/or Courier New 1.1328) | 1 | 0 | 12 | 0 | 1 |
| 7 | Admit DejaVuSerif (1.2002) only | 1 | 0 | 12 | 0 | 1 |
| 8 | Admit Courier New (1.1328) only | 1 | 0 | 12 | 0 | 1 |
| 9 | Relax the 18 pt cap (WIDE_MAX_PT), keep autoDominant | 1 | 0 | 12 | 0 | 1 |

**Answer to the ranking question: drop `autoDominant` from the document scope.** It admits **14 of
the 46** documents (13 of them newly; 126 paragraphs in total), against at most 2 for any other
single change. Dropping the whole document scope admits the same 14 — the 18 pt cap on its own is
worth nothing here: raising it puts only `annual-review-2col-uneven-columns` (auto 43 > exact 3)
back inside the scope, and that document still admits 0 paragraphs because 37 of its 43 fail
`pitchExact`. Admitting another face admits 0 new documents; dropping the `<= 2` twip tolerance
admits 0 new; dropping `prevPitchExact` admits 0 new; relaxing `shift >= 4` to `|shift| >= 4`
admits exactly 1 new document (302_radiology_report, 12 paragraphs).

The 14 documents admitted by dropping `autoDominant`:

| document | paragraphs admitted / total | n_out/matched | budget | displacement shape | verdict |
|---|---|---|---|---|---|
| balance-sheet-two-columns-of-figures | 13/91 | 90/94 | 5 | one-time offset (spread 0.6 pt) | still fails |
| eway-bill | 7/126 | 124/129 | 7 | graded (drift-like) (spread 133.94 pt) | still fails |
| gst-invoice-3line-items | 12/99 | 103/106 | 6 | graded (drift-like) (spread 74.6 pt) | still fails |
| insurance-policy-schedule | 2/103 | 97/107 | 6 | graded (drift-like) (spread 73.22 pt) | still fails |
| invoice-line-items-qty-rate-amount | 2/74 | 82/87 | 5 | graded (drift-like) (spread 22.15 pt) | still fails |
| landscape-page-inside-portrait-document | 2/119 | 92/124 | 5,2 | graded (drift-like) (spread 71.68 pt) | still fails |
| marksheet-subject-left-marks-right | 1/89 | 85/109 | 6 | graded (drift-like) (spread 63.2 pt) | still fails |
| marksheet-university-consolidated | 2/163 | 150/164 | 9 | graded (drift-like) (spread 143.15 pt) | still fails |
| payslip-label-left-amount-right | 16/88 | 97/117 | 6 | graded (drift-like) (spread 82.06 pt) | still fails |
| price-list-right-aligned-amounts | 39/158 | 162/201 | 11 | graded (drift-like) (spread 539.82 pt) | still fails |
| purchase-order | 6/98 | 99/106 | 6 | graded (drift-like) (spread 94.5 pt) | still fails |
| salary-slip-corporate | 9/132 | 150/155 | 8 | graded (drift-like) (spread 32.55 pt) | still fails |
| table-inside-two-column-page | 12/61 | 40/64 | 4 | graded (drift-like) (spread 8.01 pt) | still fails |
| table-with-merged-cells | 3/84 | 82/87 | 5 | graded (drift-like) (spread 5.0 pt) | still fails |

### 4.1 How many would still fail 18_displacement afterwards

On the evidence in the google.json records, **all 14 of the 14**. Two distinct reasons:

1. **`balance-sheet-two-columns-of-figures` — one-time offset, not fixable by this arm.** 40 recorded
   out runs, |dy| between 13.04 and 13.64 pt (spread 0.60 pt), 90 of 94 matched runs out against a
   budget of 5. A per-line advance correction cannot remove a constant 13.4 pt shift of the whole
   page. (Same shape, out of scope: 362_price_list_dense 37 of 40 runs at 4.44 pt; 303_discharge_summary
   21 of 37 at 15.0 pt; annual-review-2col 35 of 40 at 4.2 pt.)
2. **The other 13 — drift-like, but the arm would fire on too few paragraphs.** The relaxation
   admits 1 to 39 paragraphs of documents that have 61 to 163. `price-list-right-aligned-amounts`
   is the best case (39 of 158 paragraphs) and it still has 162 of 201 matched runs out against a
   budget of 11; `marksheet-subject-left-marks-right` admits 1 of 89 paragraphs with 85 of 109 runs
   out. The one document where the arm already fires, `table-inside-two-column-page` (12 of 61
   paragraphs), is the direct counter-example: it still fails 18_displacement with 40 of 64 runs out
   against a budget of 4.

So the honest reading: dropping `autoDominant` is the answer to *which single predicate admits the
most documents* (14 of 46), and the expected yield in *cleared* documents is 0 to 1 — the relaxation
opens the door but the paragraphs behind it are excluded by `pitchExact` (38-208 paragraphs in the
big Arial documents) and by `shift >= 4` (the DejaVuSans sign problem), neither of which the same
change touches.

### 4.2 What each relaxation does to the two structural blocks

* `autoDominant` (drop): 40 documents fail it outright and 43 fail the document scope in all, but
  the per-paragraph blocks below still hold inside those documents.
* `shift >= 4` -> `|shift| >= 4`: the only change that touches Block B (1 214 DejaVuSans/Mono
  paragraphs, 18 documents) — but 17 of those 18 are out of scope on `autoDominant` (302 is the
  only one in scope), so on its own it admits just 302_radiology_report.
* Admitting DejaVuSerif (1.2002) / Courier New (1.1328): DejaVuSerif's box (1.2002) is also bigger
  than 1.15 em, so its shift is negative too — admitting the face alone admits 0 paragraphs.
  Courier New (1.1328) does give a positive shift, but only `price-list-right-aligned-amounts`
  (38 Courier New paragraphs) and `payslip-label-left-amount-right` (1) contain that face, and
  both are out of scope and `pitchExact`-blocked.
* Relaxing the 18 pt cap: 4 documents exceed it (365 recipe_card 20.0, 402 calendar 20.0,
  annual-review-2col 22.0, report-2col 20.0); 3 of the 4 also fail `autoDominant`, and none of the
  4 has a single paragraph that passes the per-paragraph predicates.

## 5. Open items / not determinable

* The engine's own `pitch`, `ctx.lastBaseline`, `ctx.newPage`, `ctx.inColumn` and the tab-row path
  split are not in the files; `pitchExact` and `prevPitchExact` here are reconstructions.
* The first-pass `word/document.xml` the document scope is actually evaluated on is not in the
  files (only the final output is). For the 43 out-of-scope documents the two are identical by
  construction; for the 3 in-scope documents the arm only fired on `lineRule="auto"` paragraphs,
  so the dominance counts cannot have moved.
* `displacement.out_runs` is capped at 40 entries sorted by |dy| and carries no page position, so
  the drift/offset split is inferred from the shape of the |dy| distribution, not from a re-render.
* Whether the 13 drift-like documents would actually clear 18_displacement needs a Google render;
  this report can only say that the arm would fire on a small minority of their paragraphs.

