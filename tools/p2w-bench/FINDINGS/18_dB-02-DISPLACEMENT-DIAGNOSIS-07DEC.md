# Displacement diagnosis: what is actually behind 18, 27, 04 and 44

**Repo** `kavopdf/app` @ `9bdb3e4` (07 Dec 2026), cloned read-only. **Store**: `benchmarks/gverify/*.json`, **244 documents**. **Engine in the store**: `fcd536d1c5423b13` (236 docs); 6 carry `e2e92d44fae74de4`, 2 carry `f4ce54f257d15f1c`. 8 of the 244 have `status = page_count_refused` and were scored on nothing.

Every number below is printed by two scripts against the committed JSON — `final.py` (counts, matrix, shape buckets, page patterns) and `recommend.py` (sub-shapes, one-check-away by shape, the yield table) — both in the analysis working directory, neither shipped with this file. Nothing here was estimated, and nothing was built, rendered or run.

---

## 0. The answer

**Several constructs, not one — but they collapse into two families, and the vertical one is 1.8× the other.**

- **Vertical placement** (`18_displacement` + `27_text_off_page`, and the `18`-linked half of `44`): **120 documents**. `18` is the hub: 19 documents fail `27`, and **18 of those 19 also fail `18`** (P(18|27) = 0.95). `27` is the severity tail of `18`, not a separate fault.
- **Character loss** (`04_chars_missing`, and the `04`-linked half of `44`): **66 documents**, 17 of which fail none of the other three. Different population (stamps, certificate borders, Indic scripts, nested XObjects), different mechanism.
- **`44_header_footer` is never an independent defect in this store**: **0 of its 22 documents fail it alone** among the four, and every one of the 22 also fails `04` and/or `18`. It is a *symptom*, and it is the one check of the four a fix should not be aimed at.

Inside the vertical family, the shape split is **70 RAMP / 34 CONSTANT / 8 PAGE-BLOCK / 7 SCATTERED / 1 no-dy-runs**. The single largest *mechanism* is the **per-row pitch ramp** (the engine writes the page's own row pitch into `w:trHeight`; Google lays a `w:trHeight` on a 0.75 pt staircase, so every row is laid 0.25–1.0 pt too tall and the error accumulates down the table): **70 documents**, of which 12 are one check from clean.

The `CONSTANT` bucket has **more fully-cleanable documents** (13 vs 12) but it is **not one construct**: its per-document offsets run from **-89.0 to +8.0 pt with both signs**, so no single constant reaches more than one document.

---

## 1. What each check measures

Read from `tools/p2w-bench/verify_google.py` at this commit.

| check | what it measures (thresholds and geometry) |
|---|---|
| `18_displacement` | Population = **upright** source runs (`|sin(angle)| ≤ 0.02`, so 180° lines count, slanted/curved ones do not), matched to the Google render and keyed in reading space; `dy` = render baseline origin − source baseline origin (`roy`, **not** the ink top). Per-run tolerance `_tol(size) = clamp(0.35·size, 1.5, 4.5) pt` (2.2 pt at 6.3 pt type, 2.6 at 7.5, 4.2 at 12). **A page fails** when `n_out > max(2, ceil(0.05 · matched upright runs on that page))`, **or** every run on the page is out, **or** any single run is out by more than `TAIL_FACTOR = 2.0` × its own tolerance. Document fails if any page fails. A page with upright source runs but no matched runs also fails (text lost, not moved). |
| `27_text_off_page` | Counts text runs whose bbox leaves the **paper**: `x < −1 or y < −1 or x1 > W+1 or y1 > H+1` (1 pt slop), measured the same way on the source and on the render. Fails only when **render count > source count** — text the conversion pushed off the page. There is no tolerance beyond the 1 pt slop, and no distance-based threshold: a run 0.5 pt over the edge counts exactly as much as one 300 pt over. |
| `04_chars_missing` | **Zero-tolerance character multiset** over the whole document: `Counter(norm_text(source)) − Counter(norm_text(render))` must be empty. One missing character fails the document. Unit is the character, not the word (a word boundary belongs to the extractor, not the document). Geometry plays no part. |
| `44_header_footer` | Band = a text **line** whose bbox-top sits at `y/H < 0.10` or `> 0.90`. Judged population = band lines that **repeat on ≥2 source pages**, digit-normalised (`Page 1` ≡ `Page 2`); if nothing repeats, all source band lines are used. A claimed line is honoured if the same text is on the same page (exact / substring / `SequenceMatcher ≥ 0.9`) **and** either it is itself in a band **or** it is within `2 × clamp(0.35·size, 1.5, 4.5) pt` of its source `y`. Fails if any claimed band line is lost or dropped. |

Two consequences that matter for everything below: `18` is a **per-page budget over a per-run tolerance**, so a page 0.2 pt over its budget and a page displaced 69 pt both read `render=1`; and `27`/`44` are **relative to the source**, so text the source already placed badly is not a defect.

---

## 2. The matrix

Failure counts over the 244 documents:

| check | documents failing | share of 244 |
|---|---:|---:|
| `18_displacement` | **119** | 48.8 % |
| `27_text_off_page` | **19** | 7.8 % |
| `04_chars_missing` | **66** | 27.0 % |
| `44_header_footer` | **22** | 9.0 % |
| *union of the four* | **146** | 59.8 % |
| *fails none of the four* | **98** | 40.2 % |

### 2.1 The 4 x 4 co-occurrence matrix (documents failing both; diagonal = the row total)

| | `18` | `27` | `04` | `44` | row total |
|---|---:|---:|---:|---:|---:|
| **`18`** | **—** | **18** | **40** | **13** | **119** |
| **`27`** | **18** | **—** | **9** | **8** | **19** |
| **`04`** | **40** | **9** | **—** | **18** | **66** |
| **`44`** | **13** | **8** | **18** | **—** | **22** |

### 2.2 Conditional structure — which check rides on which

| relation | value | reading |
|---|---:|---|
| P(`18` \| `27`) | 18/19 = 0.95 | `27` almost never fires without `18` — it is the tail of `18` |
| P(`27` \| `18`) | 18/119 = 0.15 | only 15 % of `18` documents push text off the paper |
| P(`18` \| `44`) | 13/22 = 0.59 | `44` is half vertical-placement |
| P(`04` \| `44`) | 18/22 = 0.82 | and half character loss |
| P(`44` \| `04`) | 18/66 = 0.27 | only 27 % of `04` documents also lose a header |
| P(`44` \| `18` or `04`) | 22/22 = 1.00 | **every** `44` document is already failed by one of the other two |

### 2.3 How many of the four each document fails

| # of the four failed | documents |
|---:|---:|
| 0 | 98 |
| 1 | 88 |
| 2 | 40 |
| 3 | 14 |
| 4 | 4 |

The full document × check matrix, and the triples, are reproduced by `final.py`; the triples are `18∧27∧04 = 9`, `18∧27∧44 = 8`, `18∧04∧44 = 9`, `27∧04∧44 = 4`, all four = 4.

---

## 3. Constant, growing or scattered

Population: the **120** documents failing `18` and/or `27`. Evidence is each record's `displacement.out_runs` (per-run `dy`, worst 40) reduced to a **ladder**: `levels` = distinct `dy` values, `step` = median gap between adjacent levels, `spread` = max − min, `sign` = share of out-runs sharing a direction.

The rule, and its validation. The same three statistics, computed on the 17 documents `FINDINGS/ONE-CHECK-CLUSTER-18_displacement-04DEC-research.md` published labels for, **reproduce that file's numbers to the digit** (e.g. `320` = 17 levels / step 0.50 / spread 9.98; `marksheet-university` = 2 / 0.02 / 0.02; `price-list` = 13 / 0.05 / 0.70). Thresholds chosen to separate those published labels with no exceptions:

- **CONSTANT** — `levels ≤ 3` or `step < 0.05`: the out-runs sit on one or a few discrete values, no continuum. A block displaced as a unit.
- **GROWING** — `levels ≥ 5`, `step ≥ 0.05`, `sign ≥ 0.60`: `dy` walks through ≥5 distinguishable steps in one direction. Sub-split by `step`: **RAMP** (`step ≤ 1.0 pt` — a per-row/per-line accumulation) vs **PAGE-BLOCK** (`step > 1.0 pt` — discrete whole-page jumps, i.e. page breaks and page-top gaps).
- **SCATTERED** — `levels ≥ 4`, `step ≥ 0.05`, `sign < 0.60`: several values, no consistent direction.

| bucket | documents | fails `18` | fails `27` | one check from clean | `med_dy` range |
|---|---:|---:|---:|---:|---|
| **RAMP** | 70 | 70 | 5 | 12 | -34.0 … +37.6 pt |
| **CONSTANT** | 34 | 34 | 7 | 13 | -89.0 … +8.0 pt |
| **PAGE-BLOCK** | 8 | 8 | 4 | 0 | -54.6 … +11.1 pt |
| **SCATTERED** | 7 | 7 | 2 | 0 | -61.0 … +2.6 pt |
| **no-out-runs** | 1 | 0 | 1 | 0 | +0.1 … +0.1 pt |
| *total* | **120** | 119 | 19 | 25 | |

A `TRUNC` mark below means the document had more than 40 out-runs, so the ladder is computed on the **worst 40** — for those documents `spread` is a lower bound and `levels` undercounts. Truncation keeps the extremes, which widens `spread` and raises `levels`, so it biases **toward GROWING**: the labels at risk are the truncated CONSTANT ones (10 of the 34) and the truncated SCATTERED ones (2 of the 7). Nothing truncated is counted as a hard RAMP without saying so.

Page indices in the tables below are **0-based**: `[0]` is page 1. `ᵀ` marks a truncated ladder.

### 3.1 GROWING / RAMP — `dy` accumulates down the page in sub-point steps (70 documents)

| document | `med_dy` | `worst_dy` | n_out / runs | bad pages | levels / step / spread |
|---|---:|---:|---|---|---|
| `eq-mixed-06` ᵀ | +3.9 | 309.1 | 100/194 | [0] | 24 / 0.12 / 302.69 |
| `script-tamil-01` ᵀ | +9.3 | 288.9 | 45/54 | [0] | 19 / 0.23 / 283.44 |
| `601_fillable_admission_form` | +25.9 | 238.3 | 23/23 | [0] | 14 / 0.11 / 286.39 |
| `one-page-rotated-180-degrees` ᵀ | -1.1 | 201.2 | 58/121 | [1] | 14 / 0.31 / 149.34 |
| `balance-sheet-and-profit-loss` ᵀ | -15.9 | 160.0 | 87/172 | [1] | 9 / 0.36 / 108.90 |
| `form16-part-b` ᵀ | -0.7 | 160.0 | 59/113 | [1] | 12 / 0.50 / 110.90 |
| `checkbox-acroform-08` | +33.7 | 124.2 | 32/32 | [0] | 18 / 0.11 / 159.04 |
| `mutual-fund-statement` ᵀ | +0.2 | 123.0 | 138/256 | [0, 1] | 8 / 0.91 / 74.10 |
| `56_table_indented_from_margin` ᵀ | -13.5 | 119.2 | 44/51 | [0] | 16 / 0.31 / 124.50 |
| `bank-statement-horizontal-rules-only` ᵀ | +9.3 | 107.3 | 172/197 | [0] | 14 / 0.30 / 130.57 |
| `330_cad_drawing_sheet` | -32.4 | 83.3 | 32/38 | [0] | 9 / 0.75 / 50.93 |
| `57_centred_title_page_left_body_pages` | -34.0 | 69.4 | 15/30 | [1] | 13 / 0.07 / 0.99 |
| `eq-fraction-03` | +2.3 | 65.1 | 39/129 | [0] | 33 / 0.13 / 74.80 |
| `600_reviewed_invoice_with_annotations` ᵀ | +37.6 | 61.1 | 56/56 | [0] | 18 / 0.50 / 27.75 |
| `06_rect_paid_stamp_red_transparent` ᵀ | -6.4 | 57.4 | 87/108 | [0] | 16 / 0.07 / 65.25 |
| `68_journal_wide_table_spanning` ᵀ | -32.6 | 35.5 | 61/74 | [0] | 8 / 0.19 / 2.94 |
| `360_restaurant_menu` ᵀ | -4.1 | 29.1 | 62/66 | [0] | 10 / 0.25 / 46.56 |
| `80_gstin_pan_cin_ifsc_table` ᵀ | -12.3 | 24.6 | 54/62 | [0] | 29 / 0.35 / 15.19 |
| `eq-display-02` ᵀ | +1.5 | 23.7 | 45/142 | [0] | 14 / 0.38 / 18.82 |
| `365_recipe_card` | -6.5 | 23.0 | 34/45 | [0] | 23 / 0.14 / 29.25 |
| `07_stamp_over_table` ᵀ | -7.0 | 21.6 | 62/77 | [0] | 14 / 0.28 / 14.60 |
| `341_shipping_manifest` ᵀ | +2.4 | 21.4 | 194/304 | [0] | 7 / 0.50 / 14.50 |
| `25_signature_block_underscores_txtpos` | -2.8 | 17.4 | 18/37 | [0] | 10 / 0.34 / 13.90 |
| `320_balance_sheet_statutory` ᵀ | +7.2 | 16.2 | 54/73 | [0] | 17 / 0.50 / 9.98 |
| `323_credit_card_statement` ᵀ | +4.4 | 14.3 | 42/71 | [0] | 12 / 1.00 / 10.85 |
| `322_mutual_fund_factsheet` | +1.2 | 12.1 | 31/76 | [0] | 13 / 0.73 / 8.46 |
| `13_stamp_non_english` | -8.6 | 11.7 | 17/25 | [0] | 8 / 0.23 / 3.62 |
| `373_leave_application_form` | -8.4 | 11.3 | 30/32 | [0] | 16 / 0.25 / 7.06 |
| `374_org_chart` | +0.1 | 11.0 | 10/21 | [0] | 5 / 0.39 / 2.86 |
| `403_crossword_puzzle` | -7.7 | 10.6 | 14/27 | [0] | 8 / 0.25 / 2.83 |
| `406_passport_mrz_page` | -8.8 | 10.3 | 28/30 | [0] | 16 / 0.17 / 3.54 |
| `333_datasheet_spec_tables` ᵀ | +6.7 | 9.6 | 99/122 | [0] | 10 / 0.23 / 2.06 |
| `04_stamp_180deg_upside_down` | -6.2 | 9.2 | 27/48 | [0] | 12 / 0.16 / 3.12 |
| `eq-integral-04` ᵀ | +3.1 | 9.0 | 66/161 | [0] | 17 / 0.15 / 4.48 |
| `boq-horizontal-rules-only` ᵀ | +4.4 | 8.9 | 114/152 | [0] | 11 / 0.30 / 2.47 |
| `price-list-2col-dense-right-aligned` ᵀ | +5.8 | 8.8 | 218/253 | [0] | 13 / 0.05 / 0.70 |
| `41_coloured_headings_white_bg` | -4.3 | 8.6 | 20/36 | [0] | 11 / 0.54 / 4.64 |
| `22_invoice_four_columns_txtpos` | -1.1 | 8.0 | 13/71 | [0] | 7 / 0.27 / 2.25 |
| `59_landscape_mixed_portrait` | -6.3 | 8.0 | 38/55 | [1] | 11 / 0.14 / 2.47 |
| `78_mixed_english_devanagari_line` | +4.2 | 8.0 | 20/38 | [0] | 14 / 0.21 / 3.79 |
| `eq-inline-01` | +1.7 | 7.5 | 12/150 | [0] | 10 / 0.14 / 3.14 |
| `marksheet-subject-left-marks-right` ᵀ | -5.9 | 7.4 | 102/109 | [0] | 5 / 0.25 / 1.04 |
| `314_tender_rfp_boq` | -1.9 | 7.2 | 35/78 | [0] | 12 / 0.58 / 4.58 |
| `75_merged_header_cell_three_columns` | +4.2 | 7.2 | 37/51 | [0] | 10 / 0.69 / 12.72 |
| `14_stamp_chars_positioned_td` ᵀ | -5.2 | 6.9 | 42/49 | [0] | 10 / 0.27 / 3.22 |
| `gst-invoice-horizontal-rules-only` ᵀ | +4.3 | 6.9 | 58/80 | [0] | 13 / 0.19 / 2.64 |
| `300_prescription_rx` | -5.6 | 6.6 | 37/49 | [0] | 15 / 0.15 / 2.62 |
| `306_clinical_protocol_synopsis` | -0.4 | 6.6 | 36/75 | [0] | 8 / 1.00 / 10.18 |
| `checkbox-ticked-06` | +2.2 | 6.5 | 10/43 | [0] | 7 / 0.12 / 0.84 |
| `38_faux_bold_italic_synthesised` | -5.3 | 6.3 | 39/44 | [0] | 11 / 0.07 / 1.71 |
| `script-mixed-indian-07` | +4.7 | 6.1 | 19/26 | [0] | 13 / 0.20 / 2.93 |
| `10_stamp_as_image` | -4.1 | 5.9 | 38/52 | [0] | 11 / 0.11 / 2.52 |
| `405_sheet_music_lyrics` | +2.3 | 5.7 | 17/37 | [0] | 6 / 0.30 / 2.07 |
| `76_devanagari_table` | +3.7 | 5.7 | 16/65 | [0] | 10 / 0.21 / 1.98 |
| `script-bengali-02` | +2.3 | 5.7 | 7/28 | [0] | 5 / 0.40 / 1.61 |
| `340_bill_of_lading` | -4.2 | 5.6 | 33/50 | [0] | 11 / 0.30 / 8.58 |
| `351_omr_answer_sheet` ᵀ | +3.7 | 5.6 | 63/66 | [0] | 12 / 0.25 / 2.25 |
| `legal-pleading-us-01` | +2.0 | 5.4 | 12/112 | [0, 1] | 12 / 0.12 / 1.13 |
| `08_two_overlapping_stamps` | -3.3 | 5.0 | 16/25 | [0] | 9 / 0.15 / 1.78 |
| `salary-slip-corporate` | +0.5 | 5.0 | 16/155 | [0] | 6 / 0.10 / 2.43 |
| `23_timetable_grid_txtpos` | -3.1 | 4.9 | 33/66 | [0] | 6 / 0.50 / 1.75 |
| `question-paper-marks-right-margin` | +2.6 | 4.9 | 21/65 | [0] | 10 / 0.19 / 1.75 |
| `29_dot_leaders_txtpos` | +0.7 | 4.8 | 8/52 | [0] | 5 / 0.47 / 1.82 |
| `311_fir_police_form` ᵀ | -3.2 | 4.7 | 50/68 | [0] | 6 / 0.44 / 1.50 |
| `eway-bill` ᵀ | -2.7 | 4.7 | 67/129 | [0] | 6 / 0.28 / 1.50 |
| `74_balance_sheet_indented_subitems` | +1.5 | 4.6 | 15/54 | [0] | 5 / 0.25 / 1.00 |
| `344_customs_declaration` ᵀ | -3.8 | 4.4 | 61/63 | [0] | 7 / 0.07 / 1.05 |
| `01_stamp_rotated_15deg_upright` | +2.1 | 4.3 | 24/81 | [0] | 7 / 0.06 / 1.25 |
| `brochure-3col-with-sidebar-box` | +0.9 | 4.1 | 13/87 | [0] | 7 / 0.30 / 1.47 |
| `balance-sheet-two-columns-of-figures` | -0.5 | 4.0 | 10/94 | [0] | 5 / 0.12 / 6.93 |

### 3.2 GROWING / PAGE-BLOCK — discrete whole-page jumps (8 documents)

| document | `med_dy` | `worst_dy` | n_out / runs | bad pages | levels / step / spread |
|---|---:|---:|---|---|---|
| `very-long-single-column-table` ᵀ | -4.5 | 650.5 | 330/511 | [1, 2] | 19 / 18.65 / 792.95 |
| `table-across-page-break-repeated-header` ᵀ | -39.1 | 399.6 | 251/466 | [1, 2] | 5 / 37.05 / 349.60 |
| `bank-statement-5-pages` ᵀ | -54.6 | 350.0 | 460/585 | [1, 2, 3, 4] | 18 / 2.50 / 292.90 |
| `gst-invoice-multipage-item-table` ᵀ | -52.2 | 164.6 | 256/373 | [1, 2, 3] | 10 / 16.90 / 110.40 |
| `eq-matrix-05` ᵀ | +6.5 | 117.9 | 54/76 | [0] | 21 / 1.72 / 128.74 |
| `64_newspaper_uneven_columns_ad_boxes` ᵀ | -23.7 | 58.6 | 68/77 | [0] | 28 / 1.76 / 36.26 |
| `77_arabic_rtl_document` | +11.1 | 34.3 | 12/22 | [0] | 5 / 5.66 / 23.14 |
| `newsletter-3col-header-footer` | +1.2 | 26.5 | 18/129 | [0] | 5 / 3.37 / 21.17 |

### 3.3 CONSTANT — a block displaced as a unit (34 documents)

| document | `med_dy` | `worst_dy` | n_out / runs | bad pages | levels / step / spread |
|---|---:|---:|---|---|---|
| `602_bookmarked_annual_report` | -69.2 | 144.1 | 20/24 | [1, 2] | 12 / 0.02 / 150.08 |
| `416_many_tiny_pages` ᵀ | -89.0 | 89.1 | 897/900 | [1, 2, 3, 4…] | 1 / 0.00 / 0.00 |
| `legal-pleading-us-02` ᵀ | +0.9 | 75.3 | 43/80 | [0, 1] | 32 / 0.03 / 80.60 |
| `table-inside-two-column-page` ᵀ | +8.0 | 69.2 | 46/64 | [0] | 23 / 0.01 / 79.40 |
| `417_rotate180_and_mirrored` | +0.3 | 60.9 | 3/7 | [1] | 3 / 0.11 / 0.22 |
| `academic-paper-ieee-2col-abstract` ᵀ | -58.4 | 60.0 | 62/81 | [1] | 17 / 0.01 / 1.00 |
| `58_header_rule_footer_rule` | +0.1 | 47.2 | 9/19 | [1] | 8 / 0.03 / 0.43 |
| `legal-indian-court-03` ᵀ | +0.8 | 41.2 | 59/110 | [0, 1] | 33 / 0.02 / 1.85 |
| `price-list-right-aligned-amounts` ᵀ | +4.3 | 8.1 | 149/201 | [0] | 32 / 0.02 / 2.29 |
| `332_bom_on_drawing` ᵀ | -6.5 | 6.5 | 49/50 | [0] | 1 / 0.00 / 0.00 |
| `bus-timetable-station-left-times-right` ᵀ | +4.2 | 5.9 | 155/177 | [0] | 24 / 0.01 / 0.72 |
| `353_admit_card` | -3.5 | 5.6 | 23/44 | [0] | 10 / 0.03 / 2.15 |
| `383_api_docs_page` | +2.3 | 5.4 | 24/56 | [0] | 14 / 0.03 / 3.07 |
| `363_warranty_card` | +0.5 | 5.1 | 11/30 | [0] | 9 / 0.02 / 8.46 |
| `newspaper-2col-fullwidth-headline` ᵀ | +4.6 | 5.1 | 55/61 | [0] | 22 / 0.02 / 0.60 |
| `script-kannada-05` | +0.9 | 4.9 | 3/33 | [0] | 1 / 0.00 / 0.00 |
| `30_mixed_font_sizes_one_baseline_txtpos` | +0.9 | 4.2 | 3/38 | [0] | 2 / 1.16 / 1.16 |
| `42_table_coloured_header_alternating_rows` | +2.1 | 4.1 | 6/61 | [0] | 1 / 0.00 / 0.00 |
| `72_bank_statement_no_rules_right_amounts` | -1.0 | 3.5 | 7/80 | [0] | 2 / 0.25 / 0.25 |
| `52_one_cm_margin_wide_body` | +0.4 | 3.4 | 3/38 | [0] | 1 / 0.00 / 0.00 |
| `35_four_typefaces_one_page` | +1.8 | 3.3 | 5/52 | [0] | 1 / 0.00 / 0.00 |
| `393_spectrum_peak_table` | -1.3 | 3.3 | 5/24 | [0] | 1 / 0.00 / 0.00 |
| `343_air_waybill` | +0.5 | 3.2 | 8/38 | [0] | 3 / 0.40 / 0.80 |
| `364_event_ticket` | -1.3 | 3.2 | 4/20 | [0] | 4 / 0.04 / 0.25 |
| `335_msds_safety_data_sheet` | +0.5 | 3.1 | 8/47 | [0] | 2 / 0.50 / 0.50 |
| `70_magazine_drop_cap_photo_caption` | +2.9 | 3.1 | 6/24 | [0] | 5 / 0.03 / 0.20 |
| `landscape-page-inside-portrait-document` | -1.6 | 3.1 | 24/124 | [1] | 2 / 0.50 / 0.50 |
| `342_packing_list` | +0.4 | 3.0 | 10/51 | [0] | 8 / 0.02 / 0.46 |
| `gst-invoice-3line-items` ᵀ | -1.9 | 2.9 | 53/106 | [0] | 3 / 2.75 / 5.50 |
| `property-tax-receipt` | +0.1 | 2.9 | 8/104 | [0] | 6 / 0.01 / 0.31 |
| `two-tables-stacked-with-no-gap` | -1.2 | 2.9 | 5/72 | [0] | 1 / 0.00 / 0.00 |
| `delivery-challan` | +0.7 | 2.8 | 6/83 | [0] | 3 / 0.19 / 0.38 |
| `318_court_summons_form` | -2.1 | 2.6 | 12/26 | [0] | 1 / 0.00 / 0.00 |
| `marksheet-university-consolidated` | -0.6 | 2.6 | 16/164 | [0] | 2 / 0.02 / 0.02 |

### 3.4 SCATTERED — no consistent direction (7 documents)

| document | `med_dy` | `worst_dy` | n_out / runs | bad pages | levels / step / spread |
|---|---:|---:|---|---|---|
| `324_loan_amortisation_schedule` ᵀ | -2.7 | 275.2 | 1089/1496 | [0, 1, 2, 3…] | 4 / 185.15 / 445.15 |
| `412_page_labels_roman` | -61.0 | 61.1 | 12/15 | [1, 2, 3, 4] | 4 / 0.10 / 0.25 |
| `404_sudoku_grid` | -0.0 | 8.9 | 15/33 | [0] | 5 / 1.85 / 15.95 |
| `journal-2col-with-footnotes` | +2.6 | 7.2 | 6/71 | [0] | 4 / 0.94 / 4.62 |
| `375_attendance_register` ᵀ | -0.2 | 4.0 | 177/459 | [0] | 4 / 0.98 / 7.21 |
| `372_timesheet_grid` | -2.9 | 3.6 | 36/68 | [0] | 4 / 0.25 / 0.75 |
| `payslip-label-left-amount-right` | -0.4 | 3.0 | 16/116 | [0] | 4 / 0.10 / 0.30 |

### 3.5 no `dy` at all (1 document)

| document | `med_dy` | `worst_dy` | n_out / runs | bad pages | levels / step / spread |
|---|---:|---:|---|---|---|
| `12_stamp_across_page_break` | +0.1 | 2.6 | 0/48 | — | — |

### 3.6 A third construct visible in the page pattern: the page-top gap

**8 documents** have **page 1 clean and only pages 2+ out**, shifted **up** by 34–89 pt — a whole-page translation, not a ramp:

| document | `med_dy` | bad pages |
|---|---:|---|
| `416_many_tiny_pages` | -89.0 | [1, 2, 3, 4, 5, 6 … +293 more] |
| `602_bookmarked_annual_report` | -69.2 | [1, 2] |
| `412_page_labels_roman` | -61.0 | [1, 2, 3, 4] |
| `academic-paper-ieee-2col-abstract` | -58.4 | [1] |
| `bank-statement-5-pages` | -54.6 | [1, 2, 3, 4] |
| `gst-invoice-multipage-item-table` | -52.2 | [1, 2, 3] |
| `table-across-page-break-repeated-header` | -39.1 | [1, 2] |
| `57_centred_title_page_left_body_pages` | -34.0 | [1] |

The repo already root-caused this shape (`FINDINGS/GOOGLE-DROPS-THE-PAGE-TOP-GAP-AND-THE-SECTION-MARGIN-RESTORES-IT-03DEC-fixer.md`): Google drops the page-top gap, so every page after the first starts higher than the source by roughly the top margin. It is **one construct covering 8 documents** — cheaper per document than any ramp, because it is one number.

---

## 4. The one-check-away documents

Two populations, because the wording admits both readings.

### 4.1 Fails exactly ONE of the four checks (88 documents)

| check | documents |
|---|---:|
| `18_displacement` | 70 |
| `27_text_off_page` | 1 |
| `04_chars_missing` | 17 |
| `44_header_footer` | 0 |
| **total** | **88** |

### 4.2 One check from CLEAN — fails one of the four and nothing else at all

| check | documents |
|---|---:|
| `18_displacement` | 25 |
| `27_text_off_page` | 0 |
| `04_chars_missing` | 1 |
| `44_header_footer` | 0 |
| **total** | **26** |

Cross-referenced against `benchmarks/DOCS-RANKING-GOOGLE.md`: that file lists **34** documents with `checks left == 1`, and the store gives **34** — the same 34, of which **25** fail `18_displacement`, **1** fails `04_chars_missing`, and **8** fail a check outside these four (`60_text_column_right_edge`, `47_margins`, `46_text_crossing_rule`, `13_text_colours`, `59_shape_anchor`).

**Caveat on that file.** It is a build product stamped `engine 00af61aaa2cdc786`, while every JSON in `benchmarks/gverify/` carries `fcd536d1c5423b13`. Diffing its table against the store, **3 of its 157 rows disagree**: `391_survey_questionnaire_grid` (file: `13_text_colours`; store: `45_char_accuracy`), `310_court_judgment` (file: 2 failures; store: **clean**), `318_court_summons_form` (file: 8 failures; store: 6). The `checks left == 1` summary table is consistent with the store; the per-document check lists are not, on those three. **Use the JSON, not the markdown.**

The 25 `18`-only documents, by shape:

| document | shape | `med_dy` | `worst_dy` | n_out / matched runs (whole doc) | levels / step / spread |
|---|---|---:|---:|---|---|
| `table-inside-two-column-page` | CONSTANT | +8.0 | 69.2 | 46/64 | 23 / 0.01 / 79.40 |
| `bus-timetable-station-left-times-right` | CONSTANT | +4.2 | 5.9 | 155/177 | 24 / 0.01 / 0.72 |
| `363_warranty_card` | CONSTANT | +0.5 | 5.1 | 11/30 | 9 / 0.02 / 8.46 |
| `30_mixed_font_sizes_one_baseline_txtpos` | CONSTANT | +0.9 | 4.2 | 3/38 | 2 / 1.16 / 1.16 |
| `72_bank_statement_no_rules_right_amounts` | CONSTANT | -1.0 | 3.5 | 7/80 | 2 / 0.25 / 0.25 |
| `343_air_waybill` | CONSTANT | +0.5 | 3.2 | 8/38 | 3 / 0.40 / 0.80 |
| `335_msds_safety_data_sheet` | CONSTANT | +0.5 | 3.1 | 8/47 | 2 / 0.50 / 0.50 |
| `70_magazine_drop_cap_photo_caption` | CONSTANT | +2.9 | 3.1 | 6/24 | 5 / 0.03 / 0.20 |
| `landscape-page-inside-portrait-document` | CONSTANT | -1.6 | 3.1 | 24/124 | 2 / 0.50 / 0.50 |
| `342_packing_list` | CONSTANT | +0.4 | 3.0 | 10/51 | 8 / 0.02 / 0.46 |
| `gst-invoice-3line-items` | CONSTANT | -1.9 | 2.9 | 53/106 | 3 / 2.75 / 5.50 |
| `two-tables-stacked-with-no-gap` | CONSTANT | -1.2 | 2.9 | 5/72 | 1 / 0.00 / 0.00 |
| `marksheet-university-consolidated` | CONSTANT | -0.6 | 2.6 | 16/164 | 2 / 0.02 / 0.02 |
| `341_shipping_manifest` | RAMP | +2.4 | 21.4 | 194/304 | 7 / 0.50 / 14.50 |
| `320_balance_sheet_statutory` | RAMP | +7.2 | 16.2 | 54/73 | 17 / 0.50 / 9.98 |
| `403_crossword_puzzle` | RAMP | -7.7 | 10.6 | 14/27 | 8 / 0.25 / 2.83 |
| `price-list-2col-dense-right-aligned` | RAMP | +5.8 | 8.8 | 218/253 | 13 / 0.05 / 0.70 |
| `41_coloured_headings_white_bg` | RAMP | -4.3 | 8.6 | 20/36 | 11 / 0.54 / 4.64 |
| `marksheet-subject-left-marks-right` | RAMP | -5.9 | 7.4 | 102/109 | 5 / 0.25 / 1.04 |
| `306_clinical_protocol_synopsis` | RAMP | -0.4 | 6.6 | 36/75 | 8 / 1.00 / 10.18 |
| `340_bill_of_lading` | RAMP | -4.2 | 5.6 | 33/50 | 11 / 0.30 / 8.58 |
| `legal-pleading-us-01` | RAMP | +2.0 | 5.4 | 12/112 | 12 / 0.12 / 1.13 |
| `29_dot_leaders_txtpos` | RAMP | +0.7 | 4.8 | 8/52 | 5 / 0.47 / 1.82 |
| `eway-bill` | RAMP | -2.7 | 4.7 | 67/129 | 6 / 0.28 / 1.50 |
| `74_balance_sheet_indented_subitems` | RAMP | +1.5 | 4.6 | 15/54 | 5 / 0.25 / 1.00 |

The single `04`-only document is `381_incident_report_timeline`. `27` and `44` have **no** one-check-away documents at all — nothing in this store can be finished by fixing `27` or `44` alone.

---

## 5. Ranked recommendation

Ordered by **expected value = fully-clean yield discounted by whether the construct is one lever**, not by raw size: `04_chars_missing` touches 66 documents but finishes 1, so it ranks below an 8-document construct that finishes 2 with one number. Both raw columns are given so the ordering can be re-derived or disputed. "free of the four" = documents left failing none of 18/27/04/44; "fully clean" = documents left failing nothing at all.

| rank | construct | documents it touches | → free of the four | → fully clean | is it ONE lever? |
|---|---|---:|---:|---:|---|
| 1 | **Per-row pitch ramp** (`w:trHeight` declared as the page pitch; Google lays a 0.75 pt staircase above it) | **70** | 43 | **12** | Yes — one write site in `DocxWriter.table()`, and the law is measured |
| 2 | **Constant block offset** (a band/totals block displaced as a unit) | **34** | 19 | **13** | **No** — offsets span -89.0 … +8.0 pt, both signs |
| 3 | **Page-top gap** (Google drops it; pages 2+ start 34–89 pt high) | **8** | **2** | **2** | Yes — one page margin, already root-caused |
| 4 | **Character loss** (`04_chars_missing`) | **66** | 17 | **1** | **No** — stamps, Indic scripts, XObjects, ornate borders |
| 5 | **Page-block jumps** (multi-page overflow) | 8 | 3 | 0 | No — per-document overflow |
| 6 | **`27_text_off_page` on its own** | 19 | 1 | 0 | No — 18 of 19 are the tail of `18` |
| 7 | **`44_header_footer` on its own** | 22 | 0 | 0 | **No — never fires alone; it is a symptom** |

**Recommendation, in order:**

1. **The row-pitch ramp.** 70 documents carry it and 12 of them go clean on it alone; it is a single write site with a measured law, and it is the only construct here that is both large and mechanically singular. It is also the construct the repo has already refuted *three* wrong fixes for (`18-RAMP-IS-REFUTED-AND-THE-DRIFT-HAS-A-SIGN-05DEC-relay.md`) — the sign is per document, so the fix must read `writtenRowsTw` against the page's own table extent before choosing a direction.
2. **The page-top gap.** 8 documents, one number, and it is the only construct here that finishes a document outright on its own with **no free parameter at all**: `412_page_labels_roman` and `416_many_tiny_pages` fail nothing but `18` and `27`, both of which the gap produces, so clearing it takes those two to clean. Best yield per unit of work on the board.
3. **The constant block offset.** 34 documents and the highest fully-clean yield (13), but it is not a lever: it is a *shape* that several different constructs produce (a header band, a totals block, a signature block). Treat it as a triage label, not a fix.
4. **Nothing at all for `44_header_footer`.** Zero of its 22 documents can be finished by fixing it, and every one is already failed by `18` or `04`. Any work aimed at `44` is work aimed at `18` or `04` through a longer route.

**If exactly one construct is to be named:** the per-row pitch ramp — **70 documents touched, 12 finished outright.** It does not clear 'most' of the 146 documents that fail one of the four (that would need 70/146 = 48 %), and saying otherwise would be wrong. There is no single construct behind most of these documents; there is one family behind 82 % of them and two mechanisms inside that family.

---

## 6. What this does NOT prove

1. **The shape labels are a heuristic on 40 numbers, not a measurement of the page.** `out_runs` is the worst 40 runs and carries no `y`; the true constant/growing test is a regression of `dy` on `y` (the `FIT dy = a + b·y` line in `tools/p2w-bench/dy.py`), and `dy.py` needs the source PDF **and the Google-exported PDF**, of which only the source is committed (155 PDFs, zero Google exports). **No per-run `y` exists in this repository.** A document labelled RAMP here is a document whose `dy` ladder is a continuum; that is strong evidence of accumulation and it is not proof of it.
2. **Nothing was rendered, built or re-measured.** Every number is read out of committed JSON produced by an earlier Google export on engine `fcd536d1c5423b13`. Whether a given document still fails today is not tested here.
3. **Shape is not cause.** A RAMP says the displacement accumulates; it does not say the accumulator is `w:trHeight` rather than `w:line`, cell padding, `w:before`, or the substituted face's ascent. The staircase law was measured on **4 tables in 3 documents** by an earlier run; this analysis cannot extend that to the other 66 RAMP documents without their `.docx`, and only **11 `.docx` are committed** for 244 documents.
4. **The one check I could partially corroborate is the mechanism, not the effect.** Of the 4 shipped `.docx` I could read, all 4 declare table rows as `w:trHeight ... w:hRule="atLeast"` and every distinct declaration sits **0.4–1.0 pt below its own 0.75 pt staircase member** (`marksheet-subject-left-marks-right`: 240/280/350/370 tw → +1.00/+0.50/+0.75/+0.50; `340_bill_of_lading`: 290 tw → +0.50; `80_gstin_pan_cin_ifsc_table`: 280/320 → +1.00/+0.50; `payslip-label-left-amount-right`: 232–348 tw → +0.4…+0.9). The mechanism is present and uniform. That the excess *accumulates to the failure* on any particular document still needs a Google render.
5. **`04_chars_missing` is not diagnosed here.** It is counted and separated, not explained. Its population looks thematically distinct (stamps, certificates, Indic scripts, nested XObjects) but that is an observation about the document names and the exclusive list, not a measurement.
6. **`44_header_footer`'s "symptom" reading is an association, not a causal claim.** 22/22 co-occur is strong, but a shared upstream construct that fails both `44` and `04` would produce the same table.
7. **`benchmarks/DOCS-RANKING-GOOGLE.md` is stale against the store** on 3 of 157 rows and is stamped with a different engine. Any conclusion drawn from that file alone — including which documents are cheapest — inherits that error.
8. **The store is not one engine.** 8 of 244 documents are `page_count_refused` and scored nothing; 8 carry a different engine. They are counted in the denominators above, because that is what the store says, and they cannot fail a check they were never offered — so the true failure rate on the 236 scored documents is slightly higher than reported.

---

## Appendix — reproduction

```
python3 final.py           # counts, matrix, shape buckets, page patterns
python3 recommend.py       # sub-shapes, one-check-away by shape, the yield table
python3 validate_ladder.py # reproduces the repo's published ladder metrics
```

Inputs: every `benchmarks/gverify/*.json` (244 files), `benchmarks/DOCS-RANKING-GOOGLE.md` (parsed and diffed, not trusted), and `tools/p2w-bench/verify_google.py` (read for the check definitions). No PDF is opened, no `.docx` is converted, `soffice` is never invoked.

Ladder validation, verbatim: the 17 documents labelled in `FINDINGS/ONE-CHECK-CLUSTER-18_displacement-04DEC-research.md` re-derive to that file's own levels / step / spread on 17 of 17, and the rule above reproduces its RAMP/BLOCK split on 17 of 17.
