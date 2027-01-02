# Is the table-header `w:before` systematically too large on the 44 solo-`18_displacement` documents?

**Read-only agent, 02 Jan 2027. Nothing committed, nothing pushed.**

## What was measured, and how

* **Population.** The 44 documents in `benchmarks/gverify/*.json` whose `failed == ["18_displacement"]`
  (244 verdict files in total, 44 solo-18, 143 more that also fail 18 plus others).
* **The .docx.** `corpus-fetch.sh` (244 PDFs, 0 missing) → `jdk-fetch.sh` → `build-engine.sh` →
  `corpus-convert.py --ensure -j 2`: **244 .docx converted in 2.0 min**, engine key `8eaed717a7692fbb`.
  That is the same engine string every one of the 44 stored verdicts carries, and the
  **sha256 of `word/document.xml` matches the stored `docxml` for 44 of 44** documents. So the bytes
  read here are byte-identical to the bytes Google scored: every number below is a property of the
  measured document, not of a rebuild.
* **The header row** = the first `w:tr` of the first `w:tbl` in `word/document.xml`; the value read is
  `w:pPr/w:spacing/@w:before` on each `w:p` inside that row's `w:tc`s.
* **Google charge** (the law the hypothesis rests on, and the repo's term C):
  `w:before/20 + 1.15 × run size`, because Google ignores `w:line` inside a cell and lays its own box
  (`FINDINGS/18_ddbefore-trheight-01`: `w:before` is honoured **1:1** at every value, no floor, no
  quantisation). Declared pitch = `(w:before + w:line)/20`.

---

## 1. Distribution of the first-table header row's cell `w:before` over the 44

**43 of 44 have a first table.** `417_rotate180_and_mirrored` has no `w:tbl` at all (8 out runs, no
header row exists to carry the error).

| statistic (max `w:before` in row 0, twips) | value |
|---|---|
| min | 5 (0.25 pt) |
| median | 69 (3.45 pt) |
| max | 314 (15.70 pt) |
| exactly 200 | **1 document** (`73_marksheet_subject_marks_grade`) |
| 0–49 | 5 docs |
| 50–99 | 22 docs |
| 100–149 | 6 docs |
| 150–199 | 5 docs |
| 200+ | 5 docs |

33 of the 43 rows are uniform (one `w:before` on every cell paragraph); 10 are mixed (e.g.
`table-inside-two-column-page` 29/32/56/123/238). **29 of the 43 documents have every row-0 cell
paragraph at ≤ 120 twips**, i.e. the 200 → 120 clamp is a **no-op** on them.

The per-document table (sorted by the largest `w:before` in row 0):

| document | row-0 cell `w:before` (tw, distinct) | cell paras | run size (pt) | `w:trHeight` (pt) | Google charge (pt) | charge - declared pitch (pt) | n_out |
|---|---|---:|---:|---:|---:|---:|---:|
| `370_offer_letter` | 0/75/314 | 3 | 8.5 | 30.5 | 25.475 | -0.88 | 24 |
| `402_calendar_month_grid` | 270 | 3 | 11 | 62 | 26.15 | +12.00 | 36 |
| `table-inside-two-column-page` | 29/32/56/123/238 | 33 | 8.5 | 399.2 | 21.675 | -2.23 | 40 |
| `table-with-merged-cells` | 54/238 | 4 | 7 | 18 | 19.95 | -0.95 | 82 |
| `73_marksheet_subject_marks_grade` | 200 | 6 | 9 | 20 | 20.35 | +0.35 | 6 |
| `annual-review-2col-uneven-columns` | 53/179/193 | 35 | 9 | 415.2 | 20 | -1.65 | 42 |
| `22_invoice_four_columns_txtpos` | 190 | 4 | 9 | 19 | 19.85 | +0.85 | 59 |
| `balance-sheet-and-profit-loss` | 190 | 4 | 7 | 18 | 17.55 | +7.55 | 168 |
| `purchase-order` | 186 | 8 | 7 | 18 | 17.35 | +7.55 | 99 |
| `price-list-right-aligned-amounts` | 156 | 4 | 8.5 | 15.6 | 17.575 | +1.97 | 162 |
| `41_coloured_headings_white_bg` | 144 | 2 | 10 | 17.5 | 18.7 | +2.50 | 29 |
| `bus-timetable-station-left-times-right` | 100/108/141 | 5 | 8.5 | 16.4 | 16.825 | -0.38 | 169 |
| `16_right_aligned_amounts_txtpos` | 134 | 3 | 9 | 19 | 17.05 | -0.25 | 53 |
| `two-tables-stacked-with-no-gap` | 130 | 5 | 7 | 18 | 14.55 | +3.55 | 67 |
| `balance-sheet-two-columns-of-figures` | 116/128 | 6 | 7 | 16 | 14.45 | -0.70 | 90 |
| `25_signature_block_underscores_txtpos` | 120 | 2 | 9.5 | 14.5 | 16.925 | +3.42 | 26 |
| `365_recipe_card` | 79 | 2 | 8.5 | 14.5 | 13.725 | -0.28 | 17 |
| `landscape-page-inside-portrait-document` | 79 | 8 | 7 | 19 | 12 | -0.70 | 92 |
| `salary-slip-corporate` | 79 | 4 | 7 | 18.5 | 12 | -0.70 | 150 |
| `342_packing_list` | 78 | 7 | 7 | 16 | 11.95 | -0.20 | 50 |
| `payslip-label-left-amount-right` | 68/77 | 4 | 7.5 | 12.6 | 12.475 | -0.58 | 97 |
| `316_contract_with_schedules` | 69 | 3 | 8 | 17.6 | 12.65 | -0.25 | 19 |
| `eway-bill` | 69 | 2 | 6 | 11 | 10.35 | -0.65 | 124 |
| `gst-invoice-3line-items` | 69 | 3 | 6 | 11 | 10.35 | -0.65 | 103 |
| `303_discharge_summary` | 67 | 4 | 8 | 14.5 | 12.55 | -0.25 | 37 |
| `325_demat_holdings_statement` | 66 | 6 | 7 | 14.5 | 11.35 | -0.45 | 82 |
| `marksheet-university-consolidated` | 66 | 4 | 7 | 17.5 | 11.35 | -0.45 | 150 |
| `invoice-line-items-qty-rate-amount` | 63 | 6 | 7.5 | 18 | 11.775 | -0.32 | 82 |
| `381_incident_report_timeline` | 62 | 4 | 7.5 | 14.5 | 11.725 | -0.22 | 60 |
| `electricity-bill` | 62 | 4 | 7 | 17.5 | 11.15 | -0.70 | 118 |
| `insurance-policy-schedule` | 62 | 4 | 7 | 17.5 | 11.15 | -0.70 | 97 |
| `mobile-bill` | 62 | 4 | 7 | 17.5 | 11.15 | -0.70 | 107 |
| `report-2col-table-spanning-both-columns` | 62 | 7 | 7 | 17.25 | 11.15 | -0.70 | 19 |
| `table-with-no-header-row` | 62 | 8 | 7 | 18 | 11.15 | -0.70 | 180 |
| `301_lab_report_panel` | 59 | 5 | 8 | 15 | 12.15 | -0.25 | 86 |
| `341_shipping_manifest` | 55 | 12 | 6 | 13 | 9.65 | -0.40 | 274 |
| `320_balance_sheet_statutory` | 53 | 4 | 7.5 | 14 | 11.275 | -0.22 | 72 |
| `374_org_chart` | 50 | 3 | 7 | 11 | 10.55 | -0.45 | 20 |
| `marksheet-subject-left-marks-right` | 41/49 | 2 | 8 | 11.5 | 11.65 | -0.25 | 85 |
| `306_clinical_protocol_synopsis` | 45 | 2 | 7.5 | 17 | 10.875 | -0.47 | 67 |
| `302_radiology_report` | 35 | 4 | 7 | 10 | 9.8 | -0.20 | 30 |
| `393_spectrum_peak_table` | 15 | 5 | 7.5 | 14 | 9.375 | -0.47 | 23 |
| `335_msds_safety_data_sheet` | 5 | 4 | 7 | 13 | 8.3 | -0.70 | 17 |
| `417_rotate180_and_mirrored` | no table | — | — | — | — | — | 8 |

**Answer to Q1: no, it is not systematically too large.** The modal header `w:before` is 62–69 twips
(3.1–3.45 pt) and the median is 3.45 pt. `73_marksheet`'s 200 twips (10 pt) is the **5th largest of
43** and the only document at exactly 200.

## 2. Is there a docx-visible predicate that identifies the "+4 pt error"?

**No.** Three things say so, all numeric:

**a. The docx-visible overcharge on the header cell is at most 1 pt on 34 of 43 documents, and on
`73_marksheet` it is 0.35 pt — the 9th largest of 43.**

`overcharge = (w:before/20 + 1.15×size) − (w:before + w:line)/20` = `1.15×size − w:line/20`, the
amount by which Google's charge exceeds the pitch the document declares. For `73_marksheet`:
`10.00 + 10.35 − 20.00 = +0.35 pt`. Largest values in the class: `402_calendar_month_grid` +12.00,
`balance-sheet-and-profit-loss` +7.55, `purchase-order` +7.55, `two-tables-stacked-with-no-gap` +3.55,
`25_signature_block_underscores_txtpos` +3.42. **Only 9 of 43 are positive at all**; the other 34
declare a pitch Google does not exceed. So the quantity that the "+4.348 pt" would have to be is not
in the document: 4.348 is the gap between the render and the **source PDF's** baseline
(header baseline 158.0 pt, row 1 at 178.0 pt, i.e. a 20.0 pt pitch drawn in the source), and the
docx carries no source baseline to compare against.

**b. The two predicates that do pick out `73_marksheet` do not separate anything.**

| predicate (read off `word/document.xml`, no render) | admits over 44 | admits over 244 | members (solo) |
|---|---:|---:|---|
| every row-0 cell paragraph has `w:before >= 200` tw | **1** | **11** | `73_marksheet_subject_marks_grade` |
| row-0 cell paragraph pitch `(before+line) == w:trHeight` | 7 | 21 | 22_invoice_four_columns_txtpos, 302_radiology_report, 374_org_chart, 73_marksheet_subject_marks_grade, eway-bill, gst-invoice-3line-items, price-list-right-aligned-amounts |
| the above, and `lineRule="exact"`, and `before >= 200` | **1** | **4** | `73_marksheet_subject_marks_grade` |
| Google charge `(before + 1.15×size) > w:trHeight` | 8 | 31 | 22_invoice, 25_signature_block, 41_coloured_headings, 73_marksheet, bus-timetable, marksheet-subject-left-marks-right, price-list-right-aligned-amounts, table-with-merged-cells |
| `w:before > w:trHeight` | 0 | 0 | — |
| every row-0 cell paragraph has `w:before >= 120` tw | 8 | 48 | — |

The 11 documents admitted by `w:before >= 200` over all 244 are: `20_numbered_list_separate_column_txtpos`
(254), `36_embedded_subset_font` (200), `42_table_coloured_header_alternating_rows` (200),
`600_reviewed_invoice_with_annotations` (269), `73_marksheet_subject_marks_grade` (200),
`79_inr_indian_digit_grouping_table` (240), `legal-lineno-table-04` (280), `legal-pleading-us-01` (204),
`script-devanagari-heavy-08` (272), `script-gujarati-04` (254), `script-tamil-01` (306).

The structural predicate (`pitch == trHeight`, i.e. the engine filled the whole row height with the
cell paragraph's pitch) is the only one tied to a mechanism — but the 7 solo documents it admits have
measured header-row displacements of **−24.86, −9.91, +4.30, +5.84…+38.91, +80.81 pt**: it separates
nothing.

**c. The measured header-row displacement is not a constant +4 pt.** Matching the stored
`displacement.out_runs` to the row-0 cell texts: **22 of the 43 tabled documents have at least one
header-row out run**, and their `dy` runs from **−24.86 to +181.83 pt** (`table-with-no-header-row`),
median of those 22 per-document header `dy` values = +10.04 pt. **Exactly one document has the header row as its
entire out-run set: `73_marksheet` (6 of 6 out runs, all at +4.30, `med_dy` 0.3).** That
"header-only, +4 pt" shape is unique in the class, not typical of it.

So the only docx-visible predicate that singles out `73_marksheet` is the threshold on the value
itself (`w:before >= 200` tw, 1/44 and 11/244) — and it is a proxy for "there are ≥ 4 pt of `w:before`
available to remove without dropping below the 6 pt floor", not for "4 pt is owed". Nothing in
`word/document.xml` distinguishes the second from the first.

## 3. Arithmetic prediction for the other solo-18 documents

**I could not measure in Google from this sandbox**, so the following is arithmetic only.
`GOOGLEDRIVE_CREATE_FILE` needs a platform-staged `s3key`; handing it the sandbox path
`/scratch/output/<file>.docx` is refused with *"The file key does not belong to this project or
session"*, and no staging tool is exposed here. The variant `.docx` was built
(`w:before` 200 → 120 on all 6 row-0 cell paragraphs of `73_marksheet`; the string
`w:before="200" w:after="0" w:line="200" w:lineRule="exact"` occurs **6 times**, all in row 0, all
replaced) but could not be rendered.

Arithmetic, from the stored Google `out_runs` (`dy` of each out run) and the 1:1 `w:before` law:
shifting a row-0 cell paragraph's `w:before` down to 120 tw removes `(before − 120)/20` pt from
**that row only**; every other run keeps its `dy`; a run clears when `|dy| <= clamp(0.35×size, 1.5, 4.5)`.

| document | shift available (pt) | out runs left | n_out | page budget |
|---|---:|---:|---:|---:|
| `73_marksheet_subject_marks_grade` | 4.00 | **0** | 6 | 4 |
| `402_calendar_month_grid` | 7.50 | 36 | 36 | 3 |
| `370_offer_letter` | 9.70 | 23 | 24 | 2 |
| `table-inside-two-column-page` | 5.90 | 40 | 40 | 4 |
| `table-with-merged-cells` | 5.90 | 82 | 82 | 5 |
| `annual-review-2col-uneven-columns` | 3.65 | 42 | 42 | 3 |
| `22_invoice_four_columns_txtpos` | 3.50 | 59 | 59 | 4 |
| `balance-sheet-and-profit-loss` | 3.50 | 168 | 168 | 5 |
| `purchase-order` | 3.30 | 99 | 99 | 6 |
| `price-list-right-aligned-amounts` | 1.80 | 162 | 162 | 11 |
| `41_coloured_headings_white_bg` | 1.20 | 29 | 29 | 2 |
| `bus-timetable-station-left-times-right` | 1.05 | 169 | 169 | 9 |
| `16_right_aligned_amounts_txtpos` | 0.70 | 53 | 53 | 4 |
| `two-tables-stacked-with-no-gap` | 0.50 | 67 | 67 | 4 |
| `balance-sheet-two-columns-of-figures` | 0.40 | 90 | 90 | 5 |
| the other 28 tabled documents | 0.00 | unchanged | 17–274 | 2–16 |
| `417_rotate180_and_mirrored` | no table | 8 | 8 | 2 |

* **15 of 43 documents have any removable `w:before` at all** (`before > 120`); on the other 28 the
  lever is a no-op.
* **Only `73_marksheet_subject_marks_grade` goes to 0 out runs.** Its 6 out runs are the 6 header-row
  runs; each is at +4.30 pt with a 3.15 pt tolerance, and a 4.00 pt upward shift leaves 0.30 pt.
* The next best, `402_calendar_month_grid`, still has **36 out runs against a page budget of 3** after
  its largest possible 7.50 pt shift; `370_offer_letter` has 23 against a budget of 2; every other
  document has 19–274. No other document can clear on this lever alone, and the margin is not close.
* **Caveat on the counts:** the stored `out_runs` array is capped at 40 entries (30 of the 44 documents
  store exactly 40 while `n_out` is as high as 274), so the "out runs left" figures for those
  documents are floors, not exact counts. That only strengthens the conclusion. A second caveat: the
  shift is upward only, so a run that was already slightly negative (above the source) moves further
  out; that can only add out runs, never remove them.

**Answer to Q3: no other solo-18 document is predicted to clear**, and none is close — the lever moves
one row by at most 9.7 pt while 28 of the 43 documents have 17 or more out runs and a page budget of
2–16.

---

## Bottom line

1. Header-row cell `w:before` over the 44: median **69 twips (3.45 pt)**, min 5, max 314, exactly 200 in
   **one** document (`73_marksheet`). Not systematically too large; `73_marksheet` is an outlier.
2. **No docx-visible predicate identifies the +4 pt error.** The docx-visible overcharge on the header
   cell is ≤ 1 pt on 34 of 43 documents and **+0.35 pt** on `73_marksheet`. `w:before >= 200` on every
   row-0 cell paragraph admits **1 of 44** and **11 of 244**, but it is a threshold on the same value,
   not a detector. `pitch == w:trHeight` admits 7/44 and 21/244 and separates nothing.
3. Arithmetic only (Google not measurable here): the 200 → 120 clamp predicts a clear on **1 of 44**
   (`73_marksheet`, 6 → 0), a no-op on 28, and no clear on any other.
