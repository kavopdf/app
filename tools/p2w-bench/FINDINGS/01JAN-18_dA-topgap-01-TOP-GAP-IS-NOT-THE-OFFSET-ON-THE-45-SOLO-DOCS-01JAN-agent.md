# Top-gap census — the 45 documents whose only failing check is 18_displacement

## What was measured, and from what

* **Population**: `benchmarks/gverify/*.json` in kavopdf/app (HEAD clone), documents whose
  `failed` == `["18_displacement"]` — 45 of 244. All 45 are built at
  `/scratch/work/p2w/out/<name>.docx` from `/scratch/work/p2w/corpus/<name>.pdf`
  (corpus built with `tools/p2w-bench/pod-prep.sh`, 244/244 converted).
* **Displacement numbers** are Google's own: `med_dy`, `worst_dy`, `n_out`, `runs_matched`,
  `pages[]` and `out_runs[]` from each verdict's `displacement` block
  (`dy = render baseline − source baseline`, so + means the render sits lower).
* **Vertical position of each out run** was recovered by matching the `out_runs[].text`
  string against the text spans of the source PDF (`out_runs` carries no y of its own).
  Matches were accepted only where the string occurs exactly once on the page (and, for the
  three multi-page documents, exactly once in the whole document). Where the string repeats
  (short table-cell words like `GP`, `HC`, `20'`) the run was dropped, so the per-page
  profiles below are built from the unambiguous subset; the group statistics (`F`, `U`,
  `IQR`) are computed from the verdict's own `out_runs` list and are not affected.
* **Top gap**: `word/document.xml` of each built .docx — the first paragraph of the first
  bad page (`w:br w:type="page"` boundary, or the first block of `w:body` for page 1),
  reading `w:pPr/w:spacing/@w:before` in twips / 20 = pt.

## Grouping rule (stated so it can be re-run)

Per document (per bad page for the three multi-page documents, using that page's
`pages[]` row for coverage and that page's out runs for the dy distribution):

* `F` = n_out / runs — how much of the page is out.
* `U` = share of the out runs whose |dy| is within max(2 pt, 20 %) of the median |dy|.
* `IQR` = inter-quartile range of |dy| ÷ median |dy|; `same-sign` = share of out runs
  displaced in the direction of the median.

| group | rule |
|---|---|
| **block** | F ≥ 0.75 and U ≥ 0.60 and IQR ≤ 0.35 and same-sign ≥ 0.70 — nearly every run out, by one displacement |
| **drift** | F ≥ 0.65 and U < 0.35 and worst_dy ≥ 1.8·|med_dy| and same-sign ≥ 0.70 — the displacement grows down the page |
| **other** | everything else: a page-top offset *plus* accumulation, a two-level / stepped displacement, only part of the page out, or too few runs |

## Counts

| group | documents |
|---|---|
| **block** | **11** |
| **drift** | **15** |
| **other** | **19** |
| total | 45 |

**Block (11)**: 342_packing_list, 393_spectrum_peak_table, 73_marksheet_subject_marks_grade,
annual-review-2col-uneven-columns, balance-sheet-and-profit-loss,
balance-sheet-two-columns-of-figures, bus-timetable-station-left-times-right,
gst-invoice-3line-items, insurance-policy-schedule,
landscape-page-inside-portrait-document, two-tables-stacked-with-no-gap.
Their |med_dy| runs 4.1 → 23.7 pt (one is negative: annual-review −4.2, i.e. 4.2 pt upward).
The tightest are balance-sheet-two-columns-of-figures (13.0 pt, 90/94 runs out, IQR 0.02)
and annual-review-2col-uneven-columns (−4.2 pt, 42/44 out, IQR 0.00 — the same dy from 6 %
to 100 % of the page).

**Drift (15)**: 25_signature_block_underscores_txtpos, 301_lab_report_panel,
306_clinical_protocol_synopsis, 320_balance_sheet_statutory, 341_shipping_manifest,
electricity-bill, eway-bill, marksheet-subject-left-marks-right,
marksheet-university-consolidated, mobile-bill, payslip-label-left-amount-right,
price-list-right-aligned-amounts, purchase-order, salary-slip-corporate,
table-with-no-header-row.
In all 15 the topmost out run sits 15–69 % of the way down the page (median 41 %), i.e. the
top of the page is inside tolerance and the displacement grows to the bottom; the
worst_dy / |med_dy| ratio runs 1.8× → 33× (price-list 565.9 pt worst against med_dy 15.8;
table-with-no-header-row 371.7 against 11.1).

**Other (19)**: 16_right_aligned_amounts_txtpos, 22_invoice_four_columns_txtpos,
302_radiology_report, 303_discharge_summary, 316_contract_with_schedules,
325_demat_holdings_statement, 334_patent_document, 335_msds_safety_data_sheet,
365_recipe_card, 370_offer_letter, 374_org_chart, 381_incident_report_timeline,
402_calendar_month_grid, 417_rotate180_and_mirrored, 41_coloured_headings_white_bg,
invoice-line-items-qty-rate-amount, report-2col-table-spanning-both-columns,
table-inside-two-column-page, table-with-merged-cells.
Sub-shapes, from the per-run profiles:
* *offset + accumulation* (page top already out, growing down): 16_right_aligned
  (7.6 → 13.7 pt over the top half, worst 32.7), 22_invoice_four_columns (11.2 → 21.6,
  worst 38.9), 302_radiology_report (9.1 → 21.0), 325_demat (12.1 flat, then 17.6–20.6),
  41_coloured_headings (5.8 → 15.0), invoice-line-items (8.7 → 13.2), table-with-merged-cells
  (15.5 → 20.0), 303_discharge_summary (2.8 → 8.1, then a flat 15.0 for the rest of the page).
* *two-level / stepped*: 381_incident_report_timeline (13.5 then 19.7), 402_calendar_month_grid
  (rows alternating ≈7–10 and ≈17–19).
* *part of the page only*: 370_offer_letter (24/36 out, the bottom 55 % at 9.1–10.7),
  316_contract_with_schedules (19/42 out, bottom quarter at 8–10), 335_msds (17/47, bottom
  12 %), 374_org_chart (top at 3–4, the middle at 39–52),
  table-inside-two-column-page (40/64), report-2col-table-spanning-both-columns (19/90).
* *too few out runs to tell*: 334_patent_document (2/32), 365_recipe_card (17/45).
* *rotated pages*: 417_rotate180_and_mirrored (8/8 out, page 1 +14.4 → +51.5 and page 2
  −9.9 → −46.9, opposite signs, so the document-level med_dy of 2.3 is a sign-cancelling
  artefact).

## The top gap (w:before on the page's first paragraph)

* **42 of 45** documents have `w:before = 0` on the first paragraph of the first bad page —
  no page-top gap is written there at all, although the source page's top text starts
  14.0–63.0 pt down the sheet in those documents.
* **3 of 45** carry a non-zero value, and all three are the multi-page documents:
  * 417_rotate180_and_mirrored — 1227 tw = **61.35 pt** (source page-1 top text at 61.9 pt)
  * balance-sheet-and-profit-loss — 777 tw = **38.85 pt** (source page-1 top text at 52.5 pt)
  * landscape-page-inside-portrait-document — bad page 2, 880 tw = **44.0 pt**
    (source page-2 top text at 55.4 pt)
* In **45 of 45** the first block of the page is a `w:p` that is a **direct child of `w:body`**;
  **no** page in this set starts with a `w:tbl`. (Where the page's top text lives in a table
  lower down, e.g. 393_spectrum_peak_table, the top of the page is still a body paragraph.)

## The comparison asked for

* **Block-shifted documents with |med_dy − page-top w:before| ≤ 2 pt: 0 of 11.**
  The smallest gap in the block group is 4.1 pt (73_marksheet_subject_marks_grade: med_dy 4.1,
  w:before 0). For the two multi-page block documents the gap is 50.75 pt
  (balance-sheet-and-profit-loss: med_dy −11.9, w:before 38.85) and 37.7 pt
  (landscape: med_dy 6.3, w:before 44.0).
* Across all 45, **no** document has med_dy within 2 pt of its page-top w:before.
* **Documents that would plausibly become clean if Google honoured the page-top w:before: 0.**
  In 42 documents the value is 0, so honouring it changes nothing. In the 3 with a non-zero
  value the measured displacement is not that value either: 417 shows +14.4 → +51.5 pt
  (page 1) against 61.35; balance-sheet-and-profit-loss shows a flat +27.0 pt on page 1
  against 38.85; landscape page 2 shows 8.3–11.1 pt against 44.0.

## Files

* `topgap-census.csv` — one row per document: name, group, med_dy, worst_dy, n_out/runs,
  page_top_w_before_pt, abs_med_dy_minus_w_before_pt, starts_with_table.
* Working scripts and intermediates (page-start parse, PDF text matching, per-run profiles)
  are in `/scratch/work/`: `classify.py`, `topgap.py`, `build_final.py`, `final2.json`,
  `bands.json`, `quart.json`.
