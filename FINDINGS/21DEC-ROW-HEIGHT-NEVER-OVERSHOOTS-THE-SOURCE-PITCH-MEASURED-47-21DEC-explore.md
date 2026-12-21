# Row height vs source row pitch — the 47 one-check documents, measured

**21 Dec 2026 · read-only measurement. No engine change, no build committed, no store touched.**

The open question this file answers: `FINDINGS/21DEC-18DISPLACEMENT-IS-47-DOCUMENTS-AND-74-PERCENT-ARE-A-ROW-HEIGHT-21DEC-fixer.md` establishes that 47 documents fail **only** `18_displacement`, that 35 of them carry a `<w:tbl>` with a declared `<w:trHeight>`, and that the quantity nobody had measured per document is the **page pitch** (`pitchTwHere`). This file measures it: the source PDF's own baseline-to-baseline row spacing, per document, against the height the converted `.docx` declares.

| | |
|---|---|
| documents | the 47 whose `failed` list in `benchmarks/gverify/*.json` is exactly `['18_displacement']` |
| source PDFs | `p2w` corpus, fetched with `tools/p2w-bench/corpus-fetch.sh` (244 PDFs, 0 missing) |
| `.docx` measured | rebuilt from the tree at commit `f75cf193a1d2` with `tools/p2w-bench/build-engine.sh` |
| engine classes | `tools/engine-verify/out`, JDK 17 from Adoptium, PDFBox-Android 2.0.27.0 |
| verdicts | `benchmarks/gverify/<name>.json` (Google) and `benchmarks/gverify-lo/<name>.json` (LibreOffice) |
| corpus PDFs missing | **0 of 47** |

## 0. Do the `.docx` this measures match the ones the stores measured?

The corpus `.docx` are build output and are not in the repository, so they were rebuilt from the tree and checked against the store's own fingerprint: `benchmarks/gverify/<name>.json` carries a `docxml` field, the SHA-256 of `word/document.xml` in the `.docx` that was measured.

**45 of 47 reproduce exactly** — `sha256(word/document.xml)` of the rebuild equals the store's `docxml`. The two that do not are `303_discharge_summary` and `417_rotate180_and_mirrored`. `417_rotate180_and_mirrored` has no table at all, so no row height is read from it either way. `303_discharge_summary` is the one document whose `<w:trHeight>` comes from the rebuild rather than from the file the store measured; the writer's own note in `DocxWriter.java` records its table at a 15.00 pt pitch over five baselines, which is exactly what the source PDF and the rebuild both give, so the reading is consistent — but it is a rebuild's, and is flagged here rather than assumed.

## 1. Method, and what its uncertainty is

### 1.1 Reading the declaration out of the `.docx`

`word/document.xml` is parsed with `xml.etree`; for every `w:tbl` the script walks `w:tr`, reads `w:trPr/w:trHeight/@w:val` (twips) and `@w:hRule`, and concatenates the row's `w:t` text. That gives, per table, every declared height and how many rows carry it. Nothing is inferred from the Java.

### 1.2 Measuring the source row pitch

PyMuPDF, per page: every span's **baseline** (`span['origin'][1]`) is collected with its text; baselines closer than **1.0 pt** are clustered into one text row; a cluster's baseline is its first member's, rounded to 0.01 pt. Then, for each `w:tbl` in the `.docx`:

1. each table row's longest alphanumeric token (≥3 chars, from the cell text the engine wrote) is searched for in the clusters' joined text on each page; the page with the most hits is that table's page;
2. a row is *matched* to the first cluster on that page whose joined text contains its token;
3. the **pitch** is the mode of the differences between consecutive matched rows' baselines on that page (deltas binned at 0.1 pt); **regularity** is the share of those deltas within ±0.25 pt of the mode.

**Cross-check, independent of the matching.** A second pass ignores the `.docx` entirely: it finds the longest run of consecutive clusters on a page that each hold ≥2 spans (a table-like band) and takes the median delta. Over the 26 documents that have a grid table, the two methods agree within 0.15 pt on **24**; the two that differ are `402_calendar_month_grid` (62.0 anchored vs 31.0 band — the band pass picked a five-row run and the calendar's rows are twice the height of its cell text) and `marksheet-subject-left-marks-right` (14.0 vs 18.4 — the band pass's longest run is a different table).

### 1.3 Uncertainty, stated

* **Coordinate precision.** PyMuPDF reports baselines to 2 decimals; the pitch is a mode of deltas, so its resolution is 0.01 pt = 0.2 twips. The numbers below are quoted to 0.01 pt / 1 twip.
* **A row is not a baseline.** `w:trHeight` is a row *box* height (top edge to bottom edge); the measured quantity is *baseline to baseline*. They are equal only if the text sits at the same offset in every row. On this corpus it largely does — the writer says so in `DocxWriter.java` ("a cell's text is drawn at the foot of its own row on most of this corpus") — but a constant leading offset between the two is **not excluded** by this measurement, and would shift every comparison by the same amount.
* **Multi-line rows.** A row whose cell wraps to two lines produces two clusters; its delta to the next row is then a full pitch plus a line, and it shows up as an outlier in `min/max` and lowers *regularity*. Only the mode is reported as the pitch.
* **Matching failures.** A token that appears on more than one row ("1", "Total") can match the wrong cluster. This is why `matched` is reported per table and why tables with `regularity < 0.6` are called *irregular* rather than given a pitch.
* **`laidTw` is a model, not a measurement.** Where the column `laid` appears it is `(round(D/15)+1)*15` — the writer's own law from `DocxWriter.java::laidTw()`, quoted here to compare with the measurement, not measured in a renderer.

## 2. The 47 documents: displacement, table, declaration

`med_dy` / `worst_dy` are the store's, in pt; positive means the page was laid **too low**. `tbl` is whether the rebuilt `.docx` contains a `<w:tbl>`, `trH` whether it contains a `<w:trHeight>`, and `declared` lists every distinct `w:trHeight` value in twips with the number of rows carrying it, summed over that document's tables. `LO` is the same document's verdict in `benchmarks/gverify-lo/<name>.json` (`clean`, or the checks it failed there).

| # | document | med_dy | worst_dy | tbl | trH | declared trHeight, twips (rows) | hRule | LO |
|---:|---|---:|---:|:--:|:--:|---|---|---|
| 1 | `eway-bill` | +33.1 | +151.5 | yes | yes | 360 (7 rows), 184 (5 rows), 350 (4 rows) | atLeast | 18_displacement |
| 2 | `purchase-order` | +32.0 | +164.2 | yes | yes | 360 (7 rows) | atLeast | 18_displacement |
| 3 | `gst-invoice-3line-items` | +31.3 | +106.0 | yes | yes | 184 (5 rows), 350 (5 rows) | atLeast | 18_displacement |
| 4 | `invoice-line-items-qty-rate-amount` | +27.8 | +65.3 | yes | yes | 360 (8 rows) | atLeast | 18_displacement |
| 5 | `insurance-policy-schedule` | +24.9 | +143.8 | yes | yes | 350 (7 rows), 360 (7 rows) | atLeast | 18_displacement |
| 6 | `303_discharge_summary` | +20.5 | +24.9 | yes | yes | 290 (5 rows) | atLeast | clean |
| 7 | `marksheet-subject-left-marks-right` | +20.2 | +131.1 | yes | yes | 350 (6 rows), 280 (6 rows), 230 (4 rows) | atLeast | 18_displacement |
| 8 | `electricity-bill` | +18.1 | +71.7 | yes | yes | 360 (8 rows), 350 (6 rows) | atLeast | 18_displacement,59_shape_anchor |
| 9 | `325_demat_holdings_statement` | +17.7 | +56.7 | yes | yes | 290 (8 rows), 280 (4 rows) | atLeast | 18_displacement |
| 10 | `341_shipping_manifest` | +16.4 | +323.9 | yes | yes | 260 (25 rows) | atLeast | 18_displacement |
| 11 | `mobile-bill` | +16.4 | +164.3 | yes | yes | 350 (8 rows), 360 (7 rows) | atLeast | 18_displacement,59_shape_anchor |
| 12 | `413_tagged_pdf_actualtext` | +15.8 | +21.8 | **no** | **no** | none | — | clean |
| 13 | `414_transparency_softmask` | +15.8 | +21.8 | **no** | **no** | none | — | clean |
| 14 | `415_inline_images` | +15.8 | +21.8 | **no** | **no** | none | — | clean |
| 15 | `table-with-merged-cells` | +15.5 | +20.5 | yes | yes | 360 (8 rows) | atLeast | clean |
| 16 | `22_invoice_four_columns_txtpos` | +15.4 | +42.5 | yes | yes | 380 (12 rows), 350 (4 rows) | atLeast | 18_displacement |
| 17 | `320_balance_sheet_statutory` | +14.5 | +146.7 | yes | yes | 280 (16 rows), 260 (5 rows) | atLeast | 18_displacement |
| 18 | `two-tables-stacked-with-no-gap` | +14.5 | +50.5 | yes | yes | 360 (7 rows) | atLeast | clean |
| 19 | `402_calendar_month_grid` | +14.0 | +23.6 | yes | yes | 1240 (6 rows) | atLeast | clean |
| 20 | `370_offer_letter` | +12.3 | +15.3 | yes | yes | 350 (5 rows) | atLeast | clean |
| 21 | `16_right_aligned_amounts_txtpos` | +12.1 | +36.3 | yes | yes | 380 (13 rows) | atLeast | 18_displacement |
| 22 | `table-with-no-header-row` | +11.1 | +371.7 | yes | yes | 360 (16 rows) | atLeast | 18_displacement |
| 23 | `marksheet-university-consolidated` | +11.0 | +158.7 | yes | yes | 350 (13 rows) | atLeast | 18_displacement |
| 24 | `bus-timetable-station-left-times-right` | +10.1 | +536.8 | yes | yes | 328 (33 rows) | atLeast | 18_displacement |
| 25 | `41_coloured_headings_white_bg` | +10.0 | +15.0 | yes | yes | 350 (12 rows) | atLeast | 18_displacement |
| 26 | `25_signature_block_underscores_txtpos` | +9.8 | +43.3 | yes | yes | 290 (5 rows), 280 (4 rows) | atLeast | 18_displacement |
| 27 | `landscape-page-inside-portrait-document` | +9.7 | +76.6 | yes | yes | 360 (6 rows) | atLeast | 18_displacement |
| 28 | `report-2col-table-spanning-both-columns` | +7.8 | +8.3 | yes | yes | 345 (5 rows) | atLeast | 18_displacement |
| 29 | `362_price_list_dense` | +7.7 | +11.1 | yes | yes | 168 (28 rows) | atLeast | clean |
| 30 | `316_contract_with_schedules` | +7.4 | +34.0 | yes | yes | 352 (5 rows) | atLeast | 18_displacement |
| 31 | `315_gazette_notification` | +6.0 | +11.8 | yes | yes | 4090 (1 row) | exact | 18_displacement |
| 32 | `321_auditors_report` | +5.9 | +13.3 | **no** | **no** | none | — | clean |
| 33 | `73_marksheet_subject_marks_grade` | +5.8 | +9.7 | yes | yes | 380 (8 rows) | atLeast | clean |
| 34 | `313_power_of_attorney` | +5.6 | +12.8 | **no** | **no** | none | — | clean |
| 35 | `310_court_judgment` | +4.7 | +11.6 | **no** | **no** | none | — | clean |
| 36 | `71_invoice_space_aligned_no_rules` | +4.2 | +26.9 | yes | yes | 350 (9 rows), 320 (4 rows) | atLeast | 18_displacement |
| 37 | `checkbox-mixed-07` | +2.5 | +6.5 | **no** | **no** | none | — | 18_displacement,43_within_10pt_x,47_margins,59_shape_anchor |
| 38 | `417_rotate180_and_mirrored` | +2.3 | +51.5 | **no** | **no** | none | — | clean |
| 39 | `63_three_column_brochure` | +1.4 | +4.9 | yes | yes | 2990 (1 row) | exact | clean |
| 40 | `334_patent_document` | +0.6 | +17.4 | **no** | **no** | none | — | 18_displacement,59_shape_anchor |
| 41 | `31_times_body_arial_headings` | +0.2 | +4.0 | **no** | **no** | none | — | clean |
| 42 | `legal-pleading-us-01` | -2.4 | +7.7 | yes | yes | 6370 (1 row), 14763 (1 row) | exact | 18_displacement |
| 43 | `27_two_column_left_short_txtpos` | -2.5 | +5.3 | yes | yes | 2827 (1 row) | exact | 18_displacement |
| 44 | `53_single_space_body_15_headings` | -3.0 | +5.7 | **no** | **no** | none | — | 18_displacement |
| 45 | `61_two_col_abstract_spanning` | -4.4 | +8.6 | yes | yes | 4722 (1 row) | exact | 18_displacement |
| 46 | `annual-review-2col-uneven-columns` | -6.6 | +13.1 | yes | yes | 8122 (1 row) | exact | 18_displacement |
| 47 | `46_chart_coloured_labels_body_text` | -11.1 | +14.4 | **no** | **no** | none | — | 18_displacement |

Counts over the 47: **35 carry `<w:tbl>`**, **35 carry `<w:trHeight>`** — the same 35; no document has a table without a declared row height, and **12 carry no table at all**.

## 3. The source pitch, measured, for the 35 that declare a row height

One line per **table** (a document may hold several). `rows` is the table's row count, `matched` how many of those rows were found in the source PDF, `P` the measured pitch in pt and twips, `reg` the regularity defined in 1.2, `min/max` the full spread of the deltas. The **class** is assigned by the same rule for every table: **grid** when `reg ≥ 0.6`, the pitch is more than a third of the declared height and `|D − 20·P| ≤ 40` twips — i.e. when "row pitch" is a single number the declaration can be compared to; **box** when the declared height is three times the pitch or more (or a table of ≤2 rows declaring ≥3× its pitch) — a page box, not a row; **irregular** when `reg < 0.6`; **no-row-pitch** when fewer than two rows were matched.

| document | tbl | rows | matched | P (pt) | P (twips) | reg | min/max (pt) | class |
|---|---:|---:|---:|---:|---:|---:|---|---|
| `16_right_aligned_amounts_txtpos` | 0 | 13 | 13 | 19.00 | 380 | 1.00 | 19.00/19.00 | grid |
| `22_invoice_four_columns_txtpos` | 0 | 12 | 12 | 19.00 | 380 | 1.00 | 19.00/19.00 | grid |
| `22_invoice_four_columns_txtpos` | 1 | 4 | 4 | 18.00 | 360 | 0.50 | 18.00/36.00 | irregular |
| `25_signature_block_underscores_txtpos` | 0 | 5 | 5 | 15.00 | 300 | 0.67 | 15.00/30.00 | grid |
| `25_signature_block_underscores_txtpos` | 1 | 5 | 4 | 18.00 | 360 | 0.50 | 14.00/18.00 | irregular |
| `27_two_column_left_short_txtpos` | 0 | 4 | 4 | 115.20 | 2304 | 0.33 | 50.00/115.15 | irregular |
| `303_discharge_summary` | 0 | 5 | 5 | 15.00 | 300 | 1.00 | 14.99/15.00 | grid |
| `315_gazette_notification` | 0 | 1 | 1 | — | — | — | —/— | no-row-pitch |
| `316_contract_with_schedules` | 0 | 5 | 5 | 336.50 | 6730 | 0.33 | 35.20/336.50 | irregular |
| `320_balance_sheet_statutory` | 0 | 16 | 16 | 14.00 | 280 | 0.93 | 14.00/28.00 | grid |
| `320_balance_sheet_statutory` | 1 | 5 | 5 | 13.00 | 260 | 0.67 | 13.00/246.50 | grid |
| `325_demat_holdings_statement` | 0 | 8 | 8 | 15.00 | 300 | 1.00 | 15.00/15.00 | grid |
| `325_demat_holdings_statement` | 1 | 4 | 4 | 90.00 | 1800 | 1.00 | 90.00/90.00 | box |
| `341_shipping_manifest` | 0 | 25 | 25 | 13.00 | 260 | 1.00 | 13.00/13.00 | grid |
| `362_price_list_dense` | 0 | 29 | 29 | 8.40 | 168 | 0.96 | 8.40/12.00 | grid |
| `370_offer_letter` | 0 | 8 | 8 | 18.30 | 366 | 0.83 | 18.32/54.98 | grid |
| `402_calendar_month_grid` | 0 | 6 | 3 | 62.00 | 1240 | 1.00 | 62.00/62.00 | grid |
| `41_coloured_headings_white_bg` | 0 | 4 | 4 | 18.00 | 360 | 1.00 | 18.00/18.00 | grid |
| `41_coloured_headings_white_bg` | 1 | 5 | 5 | 36.00 | 720 | 0.50 | 18.00/36.00 | irregular |
| `41_coloured_headings_white_bg` | 2 | 3 | 3 | 18.00 | 360 | 1.00 | 18.00/18.00 | grid |
| `61_two_col_abstract_spanning` | 0 | 1 | 1 | — | — | — | —/— | no-row-pitch |
| `63_three_column_brochure` | 0 | 2 | 2 | 223.80 | 4476 | 1.00 | 223.83/223.83 | box |
| `71_invoice_space_aligned_no_rules` | 0 | 10 | 10 | 18.00 | 360 | 1.00 | 18.00/18.00 | grid |
| `71_invoice_space_aligned_no_rules` | 1 | 4 | 4 | 16.00 | 320 | 0.50 | 16.00/32.00 | irregular |
| `73_marksheet_subject_marks_grade` | 0 | 9 | 9 | 19.00 | 380 | 0.67 | 19.00/76.00 | grid |
| `annual-review-2col-uneven-columns` | 0 | 3 | 3 | 586.20 | 11724 | 1.00 | 586.24/586.24 | box |
| `bus-timetable-station-left-times-right` | 0 | 33 | 33 | 74.80 | 1496 | 0.56 | 49.20/124.00 | irregular |
| `electricity-bill` | 0 | 5 | 5 | 18.40 | 368 | 0.67 | 18.40/36.80 | grid |
| `electricity-bill` | 1 | 5 | 5 | 18.40 | 368 | 0.50 | 18.40/36.80 | irregular |
| `electricity-bill` | 2 | 13 | 13 | 18.40 | 368 | 0.89 | 18.40/73.60 | grid |
| `eway-bill` | 0 | 6 | 6 | 9.20 | 184 | 0.50 | 9.20/18.40 | irregular |
| `eway-bill` | 1 | 11 | 11 | 18.40 | 368 | 0.89 | 18.40/36.80 | grid |
| `eway-bill` | 2 | 7 | 7 | 18.40 | 368 | 1.00 | 18.40/18.40 | grid |
| `gst-invoice-3line-items` | 0 | 6 | 6 | 62.40 | 1248 | 1.00 | 62.40/62.40 | box |
| `gst-invoice-3line-items` | 1 | 7 | 7 | 18.40 | 368 | 1.00 | 18.40/18.40 | grid |
| `insurance-policy-schedule` | 0 | 5 | 5 | 18.40 | 368 | 0.75 | 18.40/43.00 | grid |
| `insurance-policy-schedule` | 1 | 11 | 11 | 18.40 | 368 | 0.25 | 18.40/92.00 | irregular |
| `insurance-policy-schedule` | 2 | 6 | 6 | 18.40 | 368 | 1.00 | 18.40/18.40 | grid |
| `invoice-line-items-qty-rate-amount` | 0 | 12 | 12 | 18.40 | 368 | 0.90 | 18.40/36.80 | grid |
| `landscape-page-inside-portrait-document` | 0 | 11 | 11 | 18.40 | 368 | 0.89 | 18.40/73.60 | grid |
| `legal-pleading-us-01` | 0 | 1 | 1 | — | — | — | —/— | no-row-pitch |
| `legal-pleading-us-01` | 1 | 1 | 1 | — | — | — | —/— | no-row-pitch |
| `marksheet-subject-left-marks-right` | 0 | 4 | 4 | 12.00 | 240 | 1.00 | 12.00/12.00 | grid |
| `marksheet-subject-left-marks-right` | 1 | 10 | 10 | 18.40 | 368 | 0.50 | 18.40/155.40 | irregular |
| `marksheet-subject-left-marks-right` | 2 | 6 | 6 | 14.00 | 280 | 0.75 | 14.00/349.00 | grid |
| `marksheet-university-consolidated` | 0 | 2 | 2 | 18.40 | 368 | 1.00 | 18.40/18.40 | grid |
| `marksheet-university-consolidated` | 1 | 10 | 10 | 18.40 | 368 | 1.00 | 18.40/18.40 | grid |
| `marksheet-university-consolidated` | 2 | 9 | 9 | 18.40 | 368 | 0.60 | 18.40/92.00 | grid |
| `mobile-bill` | 0 | 5 | 5 | 18.40 | 368 | 1.00 | 18.40/18.40 | grid |
| `mobile-bill` | 1 | 8 | 8 | 18.40 | 368 | 0.75 | 18.40/73.60 | grid |
| `mobile-bill` | 2 | 11 | 11 | 18.40 | 368 | 0.50 | 18.40/377.40 | irregular |
| `purchase-order` | 0 | 13 | 12 | 18.40 | 368 | 1.00 | 18.40/18.40 | grid |
| `report-2col-table-spanning-both-columns` | 0 | 7 | 7 | 18.40 | 368 | 0.50 | 18.40/278.00 | irregular |
| `table-with-merged-cells` | 0 | 12 | 11 | 18.40 | 368 | 1.00 | 18.40/18.40 | grid |
| `table-with-no-header-row` | 0 | 26 | 26 | 18.40 | 368 | 1.00 | 18.40/18.40 | grid |
| `two-tables-stacked-with-no-gap` | 0 | 13 | 13 | 18.40 | 368 | 0.92 | 18.40/20.40 | grid |

The four tables with **no row pitch at all** are single-row tables (`315_gazette_notification` 4090 tw, `61_two_col_abstract_spanning` 4722 tw, `legal-pleading-us-01` 6370 and 14763 tw): one row is a page box, and a pitch needs two. The four **box** tables and the thirteen **irregular** ones are tables whose rows are section blocks, not a grid — their rows are hundreds of points apart and the declaration is the *line* pitch inside the block, so it cannot be compared to a row pitch.

## 4. Declared vs measured, per document

`D` is the declared height covering the most rows of that document's largest grid table, `P` the measured pitch, `D−P` the declaration's error against the source (negative = the declaration is **shorter** than the source's own row spacing), `laid` the height the writer's own `laidTw()` law says Google lays that declaration at, and `laid−P` the error that law implies.

| document | rows at D | D (twips) | P (twips) | D−P (pt) | verdict | laid (twips) | laid−P (pt) | med_dy |
|---|---:|---:|---:|---:|---|---:|---:|---:|
| `16_right_aligned_amounts_txtpos` | 13 | 380 | 380 | +0.00 | exact | 390 | +0.50 | +12.1 |
| `22_invoice_four_columns_txtpos` | 12 | 380 | 380 | +0.00 | exact | 390 | +0.50 | +15.4 |
| `25_signature_block_underscores_txtpos` | 5 | 290 | 300 | -0.50 | declaration shorter | 300 | +0.00 | +9.8 |
| `303_discharge_summary` | 5 | 290 | 300 | -0.50 | declaration shorter | 300 | +0.00 | +20.5 |
| `320_balance_sheet_statutory` | 16 | 280 | 280 | +0.00 | exact | 300 | +1.00 | +14.5 |
| `325_demat_holdings_statement` | 8 | 290 | 300 | -0.50 | declaration shorter | 300 | +0.00 | +17.7 |
| `341_shipping_manifest` | 25 | 260 | 260 | +0.00 | exact | 270 | +0.50 | +16.4 |
| `362_price_list_dense` | 28 | 168 | 168 | +0.00 | exact | 180 | +0.60 | +7.7 |
| `370_offer_letter` | 5 | 350 | 366 | -0.80 | declaration shorter | 360 | -0.30 | +12.3 |
| `402_calendar_month_grid` | 6 | 1240 | 1240 | +0.00 | exact | 1260 | +1.00 | +14.0 |
| `41_coloured_headings_white_bg` | 4 | 350 | 360 | -0.50 | declaration shorter | 360 | +0.00 | +10.0 |
| `71_invoice_space_aligned_no_rules` | 9 | 350 | 360 | -0.50 | declaration shorter | 360 | +0.00 | +4.2 |
| `73_marksheet_subject_marks_grade` | 8 | 380 | 380 | +0.00 | exact | 390 | +0.50 | +5.8 |
| `electricity-bill` | 8 | 360 | 368 | -0.40 | declaration shorter | 375 | +0.35 | +18.1 |
| `eway-bill` | 7 | 360 | 368 | -0.40 | declaration shorter | 375 | +0.35 | +33.1 |
| `gst-invoice-3line-items` | 5 | 350 | 368 | -0.90 | declaration shorter | 360 | -0.40 | +31.3 |
| `insurance-policy-schedule` | 4 | 350 | 368 | -0.90 | declaration shorter | 360 | -0.40 | +24.9 |
| `invoice-line-items-qty-rate-amount` | 8 | 360 | 368 | -0.40 | declaration shorter | 375 | +0.35 | +27.8 |
| `landscape-page-inside-portrait-document` | 6 | 360 | 368 | -0.40 | declaration shorter | 375 | +0.35 | +9.7 |
| `marksheet-subject-left-marks-right` | 6 | 280 | 280 | +0.00 | exact | 300 | +1.00 | +20.2 |
| `marksheet-university-consolidated` | 6 | 350 | 368 | -0.90 | declaration shorter | 360 | -0.40 | +11.0 |
| `mobile-bill` | 5 | 350 | 368 | -0.90 | declaration shorter | 360 | -0.40 | +16.4 |
| `purchase-order` | 7 | 360 | 368 | -0.40 | declaration shorter | 375 | +0.35 | +32.0 |
| `table-with-merged-cells` | 8 | 360 | 368 | -0.40 | declaration shorter | 375 | +0.35 | +15.5 |
| `table-with-no-header-row` | 16 | 360 | 368 | -0.40 | declaration shorter | 375 | +0.35 | +11.1 |
| `two-tables-stacked-with-no-gap` | 7 | 360 | 368 | -0.40 | declaration shorter | 375 | +0.35 | +14.5 |

## 5. Which overshoot, which undershoot, which cannot be measured

Across the **35 grid tables** — in **26 of the 35** documents that declare a row height — **0 overshoot** the source pitch, **26 undershoot** it (by 0.4–0.9 pt) and **9 are exact**; **21 documents cannot be measured at all: 12 because the emitted `.docx` has no table, and 9 because their tables are page boxes or section blocks whose rows are not a regularly spaced grid (`27_two_column_left_short_txtpos`, `315_gazette_notification`, `316_contract_with_schedules`, `61_two_col_abstract_spanning`, `63_three_column_brochure`, `annual-review-2col-uneven-columns`, `bus-timetable-station-left-times-right`, `legal-pleading-us-01`, `report-2col-table-spanning-both-columns`)**.

**No document overshoots.** The 8 that declare exactly the source pitch are `16_right_aligned_amounts_txtpos`, `22_invoice_four_columns_txtpos`, `320_balance_sheet_statutory`, `341_shipping_manifest`, `362_price_list_dense`, `402_calendar_month_grid`, `73_marksheet_subject_marks_grade`, `marksheet-subject-left-marks-right`; the other 18 declare it 0.4–0.9 pt **shorter**, which is the opposite of a row laid too tall.

**In one sentence: no document's declared `w:trHeight` is taller than the source row pitch it sits on** — the declaration is the source pitch rounded to twips and then lowered or left equal, never raised — so the row-height hypothesis, read as "the engine declares a row too tall", is refuted for every one of the 26 documents whose table is measurable, and the remaining 21 cannot be measured for the reasons above.

## 6. The one mechanism the numbers point at — stated as a hypothesis

**Hypothesis.** The declaration is not an independent quantity: it is the source's own row pitch re-expressed in twips and then lowered by a fixed 8–10 twip "rung", so it can never be the thing that pushes a row down. What pushes a row down is the **renderer's 0.75 pt staircase**: Google lays a declared height at `laidTw(d) = (round(d/15)+1)*15` (the writer's own law, `DocxWriter.java::laidTw()`), one 15-twip bucket above the declaration. A declaration deliberately 0.4–0.5 pt short is lifted back onto or above the pitch by that bucket, and because each row's top is the running sum of the declared heights, the residual — 0 to +1.0 pt per row in the tables measured here — accumulates to the foot of the table. Under this hypothesis the displacement is a renderer quantisation rather than a bad row height, and the only quantity that would move is where the declaration sits inside its 0.75 pt bucket. That is a description of a mechanism, not a proposal: nothing here says a change should be made, and the numbers below do not support the mechanism strongly enough to justify one.

### The numbers the hypothesis is tested on

Per document with a grid table: `drift/row` is `laid − P` for the modal declaration, and the two `predicted` columns are that drift accumulated over `rows at D` (half-way down the table, and at its foot). If the staircase were the mover, `predicted at mid-table` would track `med_dy`.

| document | rows at D | drift/row (pt) | predicted at mid-table (pt) | predicted at foot (pt) | med_dy | worst_dy |
|---|---:|---:|---:|---:|---:|---:|
| `16_right_aligned_amounts_txtpos` | 13 | +0.500 | +3.25 | +6.50 | +12.1 | +36.3 |
| `22_invoice_four_columns_txtpos` | 12 | +0.500 | +3.00 | +6.00 | +15.4 | +42.5 |
| `25_signature_block_underscores_txtpos` | 5 | +0.000 | +0.00 | +0.00 | +9.8 | +43.3 |
| `303_discharge_summary` | 5 | +0.000 | +0.00 | +0.00 | +20.5 | +24.9 |
| `320_balance_sheet_statutory` | 21 | +0.881 | +9.25 | +18.50 | +14.5 | +146.7 |
| `325_demat_holdings_statement` | 8 | +0.000 | +0.00 | +0.00 | +17.7 | +56.7 |
| `341_shipping_manifest` | 25 | +0.500 | +6.25 | +12.50 | +16.4 | +323.9 |
| `362_price_list_dense` | 28 | +0.600 | +8.40 | +16.80 | +7.7 | +11.1 |
| `370_offer_letter` | 5 | -0.300 | -0.75 | -1.50 | +12.3 | +15.3 |
| `402_calendar_month_grid` | 6 | +1.000 | +3.00 | +6.00 | +14.0 | +23.6 |
| `41_coloured_headings_white_bg` | 7 | +0.000 | +0.00 | +0.00 | +10.0 | +15.0 |
| `71_invoice_space_aligned_no_rules` | 9 | +0.000 | +0.00 | +0.00 | +4.2 | +26.9 |
| `73_marksheet_subject_marks_grade` | 8 | +0.500 | +2.00 | +4.00 | +5.8 | +9.7 |
| `electricity-bill` | 11 | +0.145 | +0.80 | +1.59 | +18.1 | +71.7 |
| `eway-bill` | 11 | +0.077 | +0.42 | +0.85 | +33.1 | +151.5 |
| `gst-invoice-3line-items` | 5 | -0.400 | -1.00 | -2.00 | +31.3 | +106.0 |
| `insurance-policy-schedule` | 7 | -0.400 | -1.40 | -2.80 | +24.9 | +143.8 |
| `invoice-line-items-qty-rate-amount` | 8 | +0.350 | +1.40 | +2.80 | +27.8 | +65.3 |
| `landscape-page-inside-portrait-document` | 6 | +0.350 | +1.05 | +2.10 | +9.7 | +76.6 |
| `marksheet-subject-left-marks-right` | 10 | +0.600 | +3.00 | +6.00 | +20.2 | +131.1 |
| `marksheet-university-consolidated` | 13 | -0.400 | -2.60 | -5.20 | +11.0 | +158.7 |
| `mobile-bill` | 8 | -0.400 | -1.60 | -3.20 | +16.4 | +164.3 |
| `purchase-order` | 7 | +0.350 | +1.22 | +2.45 | +32.0 | +164.2 |
| `table-with-merged-cells` | 8 | +0.350 | +1.40 | +2.80 | +15.5 | +20.5 |
| `table-with-no-header-row` | 16 | +0.350 | +2.80 | +5.60 | +11.1 | +371.7 |
| `two-tables-stacked-with-no-gap` | 7 | +0.350 | +1.22 | +2.45 | +14.5 | +50.5 |

### Evidence for

* **The declaration tracks the pitch, not the content.** All 35 grid declarations are the pitch rounded to twips minus a fixed offset: `D−P` takes only five values — -0.9, -0.8, -0.5, -0.4, +0.0 pt — and **none of them is positive**. A declaration chosen for content reasons would not be a function of the source pitch like this.
* **`laidTw` puts 24 of the 35 grid tables at or above the pitch** (17 above, 7 exactly at it, 11 below): the staircase converts a deliberate undershoot into a per-row overshoot of 0 to +1.0 pt.
* **The sign is right.** 41 of the 47 have `med_dy > 0` — laid too low — which is the direction a per-row overshoot accumulates in.
* **The declaration is not what LibreOffice reacts to.** LibreOffice honours `w:trHeight` itself under `hRule="atLeast"`, with no staircase, and it is clean on 16 of the 47 — so on those 16 the same declaration produces no displacement at all, which is what a renderer-side quantisation predicts and a bad row height does not.

### Evidence against

* **The predicted accumulation does not predict the displacement.** Taking, per document, `drift/row × grid rows / 2` as the predicted `med_dy`, Pearson's r against the store's `med_dy` is **−0.21** over the 26 documents with a grid table, and **−0.32** with the five zero-drift documents removed. If the staircase were the mechanism the sign would be positive.
* **Five documents predict zero drift and still fail**: `303_discharge_summary` (5 rows declared at exactly the pitch, `med_dy` 20.5), `325_demat_holdings_statement` (17.7), `41_coloured_headings_white_bg` (10.0), `25_signature_block_underscores_txtpos` (9.8), `71_invoice_space_aligned_no_rules` (4.2). On these the row height is not the mover.
* **Five documents predict negative drift and are strongly positive anyway**: `gst-invoice-3line-items` (laid 0.4 pt *under* the pitch, `med_dy` +31.3), `insurance-policy-schedule` (+24.9), `mobile-bill` (+16.4), `marksheet-university-consolidated` (+11.0), `370_offer_letter` (+12.3).
* **The class is not Google-only.** 31 of the 47 also fail `18_displacement` in LibreOffice (`benchmarks/gverify-lo/<name>.json`), where no staircase exists. A Google-only quantisation cannot be the whole story for those 31, whatever it does in Google.
* **12 of the 47 have no table at all**, and three of them (`413_tagged_pdf_actualtext`, `414_transparency_softmask`, `415_inline_images`) share `med_dy` 15.8 and `worst_dy` 21.8 with two matched runs each — a row height cannot be their cause.
* **The comparison is not dimensionally clean.** `trHeight` is a row box, the measurement is a baseline pitch; a constant offset between the two is not excluded (1.3), so the "never taller" result above is exact only up to that offset.

### What the numbers do not settle

The staircase is a claim about the **rendered** row pitch, and no rendered pitch was measured here — `laid` is the writer's formula, not a reading of a Google or LibreOffice page. The discriminating measurement is the same baseline clustering run on the rendered PDF of the 35: if the rendered pitch is `laidTw(D)` while the source is `P`, the hypothesis stands document by document, and the residual `laid−P` per row predicts `worst_dy` at the foot of the table. If the rendered pitch is `P` on the documents with zero predicted drift, the displacement in those five is elsewhere on the page and the row-height search space is smaller than 35.

## 7. Reproducing every number in this file

```bash
# 1. the tree (read-only use: nothing below writes to it)
git clone --depth 1 https://github.com/kavopdf/app.git /scratch/work/CS
cd /scratch/work/CS && git rev-parse HEAD        # f75cf193a1d2376b06bcd57749977e4390a06b44

# 2. the 244 source PDFs from the corpus-v1 release assets (244 PDFs, 0 missing)
bash tools/p2w-bench/corpus-fetch.sh

# 3. a JDK 17 + PDFBox-Android, then the engine (out/ConvertOne)
bash tools/p2w-bench/build-engine.sh

# 4. convert the 47 into /scratch/work/p2w/out, one JVM per document
cd tools/engine-verify && export PATH=/scratch/work/.p2w-jdk/jdk/bin:$PATH
CP=out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar
java -cp $CP ConvertOne /scratch/work/p2w/corpus/303_discharge_summary.pdf /scratch/work/p2w/out

# 5. the measurement: pitch + declarations  -> /scratch/work/measured.json
python3 /scratch/work/measure.py
# 6. the roll-up: classification, laidTw, LibreOffice cross-check -> /scratch/work/rollup.json
python3 /scratch/work/final_analysis.py && python3 /scratch/work/rollup.py
```

The three scripts are reproduced in full in the appendix, so this file needs nothing from that sandbox except PyMuPDF (`python3 -m pip install pymupdf`) and the corpus. Their path constants are at the top of each — `CS=/scratch/work/CS`, `CORPUS=/scratch/work/p2w/corpus`, `OUT=/scratch/work/p2w/out` — and must be changed if the clone or the outputs live elsewhere. `measure.py` also needs the `benchmarks/gverify/*.json` stores, which travel with the clone.

### How the 47 are selected (the same rule the 21 Dec finding uses)

```python
import json, glob, os
one = [os.path.basename(p)[:-5] for p in sorted(glob.glob('benchmarks/gverify/*.json'))
       if json.load(open(p)).get('status') == 'ok'
       and json.load(open(p)).get('failed') == ['18_displacement']]
print(len(one))   # 47
```

## 8. Known limits of this file

* Two documents (`303_discharge_summary`, `417_rotate180_and_mirrored`) do not reproduce from the tree byte-for-byte; their declarations are read from the rebuild (section 0).
* `417_rotate180_and_mirrored` has no table, so its row-height reading is empty either way.
* Pitch is measured on the **source** PDF only. No rendered `.docx` was measured; see 6, "What the numbers do not settle".
* The corpus is the published one (`corpus-fetch.sh` verifies 244 of 244 against `benchmarks/RANKING.csv`); if a document's PDF is replaced upstream, its pitch must be re-measured.

## Appendix A — `measure.py` (declarations + anchored pitch)

```python
#!/usr/bin/env python3
"""Measure, per document: declared w:trHeight in the emitted .docx, and the source PDF's own
row pitch (baseline-to-baseline between consecutive table rows), from PyMuPDF.

Writes /scratch/work/measured.json. Every number in the report comes from this file.
"""
import json, glob, os, re, statistics, sys, zipfile
import pymupdf

CS = "/scratch/work/CS"
CORPUS = "/scratch/work/p2w/corpus"
OUT = "/scratch/work/p2w/out"
TOL = 1.0          # pt: baselines closer than this are the same row

NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

import xml.etree.ElementTree as ET


def docx_tables(path):
    """[(table_idx, [(trHeight_val, hRule, row_text), ...]), ...] for every w:tbl in the doc."""
    z = zipfile.ZipFile(path)
    root = ET.fromstring(z.read("word/document.xml"))
    out = []
    for ti, tbl in enumerate(root.iter(NS + "tbl")):
        rows = []
        for tr in tbl.findall(NS + "tr"):
            th = tr.find(NS + "trPr/" + NS + "trHeight")
            val = int(th.get(NS + "val")) if th is not None else None
            rule = th.get(NS + "hRule") if th is not None else None
            texts = []
            for tc in tr.findall(NS + "tc"):
                for t in tc.iter(NS + "t"):
                    texts.append(t.text or "")
            rows.append((val, rule, " ".join(texts)))
        out.append((ti, rows))
    return out


TOK = re.compile(r"[A-Za-z0-9][A-Za-z0-9.,%/:-]{2,}")


def tokens(s):
    return [t for t in TOK.findall(s)]


def page_rows(doc):
    """[[(baseline, joined_text), ...] per page], baselines clustered at TOL."""
    pages = []
    for pg in doc:
        raw = []
        for b in pg.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                for s in l["spans"]:
                    if s["text"].strip():
                        raw.append((s["origin"][1], s["text"]))
        raw.sort()
        clusters = []
        for y, txt in raw:
            if clusters and abs(y - clusters[-1][0]) <= TOL:
                clusters[-1][1].append(txt)
            else:
                clusters.append([y, [txt]])
        pages.append([(round(y, 2), " ".join(t)) for y, t in clusters])
    return pages


def pitch_for_doc(name):
    pdf = os.path.join(CORPUS, name + ".pdf")
    dx = os.path.join(OUT, name + ".docx")
    rec = {"name": name, "pdf": os.path.basename(pdf), "docx": os.path.basename(dx)}
    if not os.path.exists(dx):
        rec["error"] = "no docx"
        return rec
    tables = docx_tables(dx)
    rec["n_tables"] = len(tables)
    rec["tables"] = []
    for ti, rows in tables:
        vals = [r[0] for r in rows]
        rec["tables"].append({
            "table": ti, "n_rows": len(rows),
            "trheights": sorted({v for v in vals if v is not None}),
            "hrules": sorted({r[1] for r in rows if r[1]}),
        })
    if not os.path.exists(pdf):
        rec["error"] = "no pdf"
        return rec
    doc = pymupdf.open(pdf)
    rec["pages"] = len(doc)
    pages = page_rows(doc)

    # --- table-anchored row matching -------------------------------------
    per_table = []
    for ti, rows in tables:
        best = None
        for pi, pr in enumerate(pages):
            bl = [b for b, _ in pr]
            tx = [t for _, t in pr]
            hit = []
            for ri, (val, rule, rtxt) in enumerate(rows):
                toks = tokens(rtxt)
                if not toks:
                    hit.append(None); continue
                want = max(toks, key=len)
                cand = [i for i, t in enumerate(tx) if want in t]
                hit.append(bl[cand[0]] if len(cand) == 1 else (bl[cand[0]] if cand else None))
            n = sum(1 for h in hit if h is not None)
            if best is None or n > best[1]:
                best = (pi, n, hit)
        pi, nmatch, hit = best
        # consecutive deltas of matched rows on that page
        ys = [h for h in hit]
        deltas = []
        for a, b in zip(ys, ys[1:]):
            if a is not None and b is not None and b > a:
                deltas.append(round(b - a, 2))
        per_table.append({"table": ti, "page": pi + 1, "rows": len(rows),
                          "matched": nmatch, "deltas": deltas})
    rec["anchored"] = per_table

    # --- fallback: multi-column band on the whole page --------------------
    bands = []
    for pi, pr in enumerate(pages):
        n = len(pr)
        # row has >=2 spans? we lost span counts; approximate by >=2 token groups -> use text
        # length as a weak signal is wrong, so recompute span counts
        bands.append(None)
    rec["pages_rows"] = [len(p) for p in pages]
    return rec


def span_counts(doc):
    """per page: list of (baseline, n_spans) clusters - needed for the band method."""
    out = []
    for pg in doc:
        raw = []
        for b in pg.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                for s in l["spans"]:
                    if s["text"].strip():
                        raw.append((s["origin"][1], s["text"]))
        raw.sort()
        cl = []
        for y, txt in raw:
            if cl and abs(y - cl[-1][0]) <= TOL:
                cl[-1][1] += 1
            else:
                cl.append([y, 1])
        out.append([(round(y, 2), n) for y, n in cl])
    return out


def band_pitch(name):
    """Largest run of consecutive >=2-span rows with near-constant spacing, per page."""
    pdf = os.path.join(CORPUS, name + ".pdf")
    doc = pymupdf.open(pdf)
    best = None
    for pi, rows in enumerate(span_counts(doc)):
        i = 0
        while i < len(rows):
            if rows[i][1] < 2:
                i += 1; continue
            j = i
            while j + 1 < len(rows) and rows[j + 1][1] >= 2:
                j += 1
            seg = [r[0] for r in rows[i:j + 1]]
            if len(seg) >= 2:
                ds = [round(b - a, 2) for a, b in zip(seg, seg[1:])]
                med = statistics.median(ds)
                keep = [d for d in ds if abs(d - med) <= 0.2 * med]
                if best is None or len(seg) > best[1]:
                    best = (pi + 1, len(seg), med, min(ds), max(ds), len(keep), len(ds))
            i = j + 1
    return best


if __name__ == "__main__":
    names = []
    for p in sorted(glob.glob(os.path.join(CS, "benchmarks/gverify/*.json"))):
        d = json.load(open(p))
        if d.get("status") == "ok" and d.get("failed") == ["18_displacement"]:
            names.append(os.path.basename(p)[:-5])
    res = []
    for n in names:
        r = pitch_for_doc(n)
        r["band"] = band_pitch(n) if os.path.exists(os.path.join(CORPUS, n + ".pdf")) else None
        res.append(r)
        print(n, r.get("n_tables"), r.get("anchored"), r.get("band"), flush=True)
    json.dump(res, open("/scratch/work/measured.json", "w"), indent=1)
```

## Appendix B — `final_analysis.py` + `rollup.py` (classification and `laidTw`)

```python
#!/usr/bin/env python3
"""Build the final per-document record: declared trHeight per table (with row coverage),
measured source row pitch, verdict. Writes /scratch/work/final.json + prints a draft table.
"""
import json, glob, os, collections, zipfile
import xml.etree.ElementTree as ET

NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
OUT = "/scratch/work/p2w/out"
M = {r["name"]: r for r in json.load(open("/scratch/work/measured.json"))}
G = {}
for p in glob.glob("/scratch/work/CS/benchmarks/gverify/*.json"):
    G[os.path.basename(p)[:-5]] = json.load(open(p))


def rows_of(path):
    root = ET.fromstring(zipfile.ZipFile(path).read("word/document.xml"))
    out = []
    for tbl in root.iter(NS + "tbl"):
        rows = []
        for tr in tbl.findall(NS + "tr"):
            th = tr.find(NS + "trPr/" + NS + "trHeight")
            rows.append((int(th.get(NS + "val")) if th is not None else None,
                         th.get(NS + "hRule") if th is not None else None))
        out.append(rows)
    return out


def mode(xs, q=0.1):
    c = collections.Counter(round(x / q) * q for x in xs)
    v, n = c.most_common(1)[0]
    return round(v, 2), n


def laidTw(d):
    return (round(d / 15) + 1) * 15


final = []
for n, m in M.items():
    g = G[n]
    disp = g.get("displacement") or {}
    rec = {"name": n, "med_dy": disp.get("med_dy"), "worst_dy": disp.get("worst_dy"),
           "n_out": disp.get("n_out"), "pages": g.get("pages"),
           "has_tbl": m["n_tables"] > 0, "tables": []}
    docx_rows = rows_of(os.path.join(OUT, n + ".docx")) if os.path.exists(os.path.join(OUT, n + ".docx")) else []
    anch = {a["table"]: a for a in m.get("anchored", [])}
    for ti, rows in enumerate(docx_rows):
        vals = [v for v, r in rows if v is not None]
        a = anch.get(ti, {})
        deltas = a.get("deltas") or []
        t = {"table": ti, "n_rows": len(rows),
             "decl": sorted({v for v in vals}),
             "hrules": sorted({r for v, r in rows if r}),
             "matched": a.get("matched"), "page": a.get("page"),
             "deltas": deltas}
        if vals:
            c = collections.Counter(vals)
            t["D"], t["D_rows"] = c.most_common(1)[0]
        if deltas:
            P, nn = mode(deltas)
            t["P"], t["reg"] = P, round(nn / len(deltas), 2)
            t["P_min"], t["P_max"] = min(deltas), max(deltas)
        # verdict per table
        if t.get("D") is None:
            t["verdict"] = "no-trHeight"
        elif t.get("P") is None or len(deltas) < 1:
            t["verdict"] = "no-row-pitch"
        elif t["reg"] < 0.5:
            t["verdict"] = "irregular-rows"
        else:
            d_tw = t["D"]
            p_tw = t["P"] * 20
            t["delta_tw"] = round(d_tw - p_tw, 1)
            if abs(d_tw - p_tw) <= 10:
                t["verdict"] = "matches"
            elif d_tw > p_tw:
                t["verdict"] = "overshoot"
            else:
                t["verdict"] = "undershoot"
            t["laid"] = laidTw(d_tw)
            t["laid_minus_pitch_tw"] = t["laid"] - p_tw
        rec["tables"].append(t)
    final.append(rec)

json.dump(final, open("/scratch/work/final.json", "w"), indent=1)
for rec in final:
    print(rec["name"], rec["med_dy"], rec["worst_dy"], rec["has_tbl"])
    for t in rec["tables"]:
        print("    t%d rows=%d D=%s(%s rows) P=%s reg=%s min/max=%s/%s -> %s delta=%s laid-pitch=%s" % (
            t["table"], t["n_rows"], t.get("D"), t.get("D_rows"), t.get("P"), t.get("reg"),
            t.get("P_min"), t.get("P_max"), t["verdict"], t.get("delta_tw"),
            t.get("laid_minus_pitch_tw")))
```

```python
#!/usr/bin/env python3
"""Doc-level roll-up: classify tables, compare declared trHeight with the measured source pitch,
and cross-check against the LibreOffice store. Writes /scratch/work/rollup.json."""
import json, glob, os, statistics, collections

F = json.load(open("/scratch/work/final.json"))
LO = {}
for p in glob.glob("/scratch/work/CS/benchmarks/gverify-lo/*.json"):
    d = json.load(open(p))
    LO[os.path.basename(p)[:-5]] = d


def cls(t):
    if t.get("D") is None:
        return "no-trHeight"
    if t.get("P") is None or not t.get("deltas"):
        return "no-row-pitch"
    if t["P"] * 20 < t["D"] / 3.0 or t["n_rows"] <= 2 and t["D"] / 20.0 > 3 * t["P"]:
        return "box"
    if t["reg"] < 0.6:
        return "irregular"
    if abs(t["D"] - t["P"] * 20) > 40:
        return "box"
    return "grid"


roll = []
for rec in F:
    n = rec["name"]
    g = LO.get(n) or {}
    disp_lo = g.get("displacement") or {}
    out = {"name": n, "med_dy": rec["med_dy"], "worst_dy": rec["worst_dy"],
           "n_out": rec["n_out"], "pages": rec["pages"], "has_tbl": rec["has_tbl"],
           "lo_med_dy": disp_lo.get("med_dy"), "lo_worst_dy": disp_lo.get("worst_dy"),
           "lo_failed": g.get("failed"), "tables": []}
    grid_rows = 0
    drift_sum = 0.0
    for t in rec["tables"]:
        c = cls(t)
        t["cls"] = c
        if c == "grid":
            t["delta_pt"] = round((t["D"] - t["P"] * 20) / 20.0, 2)
            t["laid"] = (round(t["D"] / 15) + 1) * 15
            t["laid_pt"] = round(t["laid"] / 20.0, 2)
            t["laid_minus_pitch_pt"] = round((t["laid"] - t["P"] * 20) / 20.0, 2)
            grid_rows += t["D_rows"]
            drift_sum += t["D_rows"] * t["laid_minus_pitch_pt"]
        out["tables"].append(t)
    out["grid_rows"] = grid_rows
    if grid_rows:
        out["drift_per_row_pt"] = round(drift_sum / grid_rows, 3)
        out["accum_foot_pt"] = round(out["drift_per_row_pt"] * grid_rows, 2)
        out["accum_mid_pt"] = round(out["drift_per_row_pt"] * grid_rows / 2, 2)
    roll.append(out)

json.dump(roll, open("/scratch/work/rollup.json", "w"), indent=1)

print("doc                      med_dy  lo_med  gridRows drift/row  accumMid  accumFoot")
for r in roll:
    print("%-24s %6s %7s %8s %9s %9s %9s" % (r["name"][:24], r["med_dy"], r["lo_med_dy"],
          r["grid_rows"], r.get("drift_per_row_pt"), r.get("accum_mid_pt"), r.get("accum_foot_pt")))
print()
cnt = collections.Counter(cls(t) for r in roll for t in r["tables"])
print("table classes:", dict(cnt))
```
