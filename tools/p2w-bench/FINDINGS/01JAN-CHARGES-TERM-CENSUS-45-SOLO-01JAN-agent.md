# 01 JAN — every vertical charge the built .docx declares, per document, on the 45 solo
## `18_displacement` documents, and which of them explains the stored `med_dy`

**agent, 01 Jan 2027. Read-only on the clone; nothing committed.**

Scope: the 45 documents in `benchmarks/gverify/*.json` whose `failed == ["18_displacement"]`.
The `.docx` were rebuilt from the tree engine (commit `0bdea96f2`) after
`corpus-fetch.sh` + `jdk-fetch.sh` + `build-engine.sh` + a ConvertAll pass over the 45 PDFs,
and the rebuild is the MEASURED bytes: 43 of the 45 rebuilt `word/document.xml` hash
(`docxml` in the verdict JSON) to the stored value. The two that do not —
`303_discharge_summary` and `417_rotate180_and_mirrored` — hash to the same value from the
tree engine AND from the engine at their verdict date (`e62d3309d`, 27 Dec 03:20), so the
stored `docxml` for those two was not produced by any engine state I can rebuild; their
census below is of the tree's bytes, and that is the one gap in this file.

Sign convention as given: `dy = render_baseline_y − source_baseline_y`, positive = the render
sits LOW. A charge Google lays BIGGER than declared therefore shows up as a POSITIVE med_dy.

## 1. What the three contested charge laws say

| | law | where it is written |
|---|---|---|
| **A** | an exact line box is charged `max(2.65 pt, 2.29 × declared)` | DocxWriter.java:10688-10690 (ATTEMPT 114 comment), FINDINGS/31DEC-…-ATT94-SPACER-EXACT-LINE-IS-2.29X-NOT-21.6PCT-31DEC-fixer.md |
| **B** | `2.5873 × max(L/240, 0.06)` pt | DocxWriter.java:10622 and :10657, SPACER_SPEND_FRAC's justification |
| **C** | a text line's exact box is floored at `1.15 × font size` | tools/p2w-bench/linebox.py, F_FACTOR = 11.5, FACE_EM table |

### Which measurement supports which

**A is the best-measured of the three, and three independent measurements support it.**

* The synthetic probe of attempt 94 (`spacerprobe.docx`, one Google render, release
  `p2w-att94-spacerprobe-31dec`): a chain of Times New Roman 10 pt markers separated by one
  empty `sz=2` paragraph. Marker-to-marker advance minus the control advance, per arm:
  `line=69 exact` → 7.59 pt for a 3.45 pt declaration (2.20×); `line=47 exact` → 5.17 pt for
  2.35 pt (2.20×); `line=1 exact` → 2.65 pt (the floor); `line=240 auto` → 2.65 pt.
  That is `max(2.65, 2.29 × L)` — and `w:before` 1:1 to the twip (158 tw = 7.90 pt, twice).
* Five corpus documents, hand-edited, rendered through Drive (same finding, §2): 303, 342,
  320, 301, 325 give implied line boxes 7.89 / 5.38 / 8.14 / 12.26 / 8.86 pt for declared
  3.45 / 2.35 / 3.56 / 5.36 / 3.87 pt — 2.29× on all five.
* The 19 Dec dose-response on `59_landscape_mixed_portrait` (L = 118/200/400 tw, `w:before`
  pinned at 0): charge linear at 0.1148 pt/twip, i.e. `2.296 × (L/20) − 2.77`, and the
  `300_prescription_rx` portrait control agrees to 0.02 pt. Same slope as A; the 20 Dec
  renders (`362_price_list_dense` 1.70×, `59_landscape` 1.70×) are the same slope read off
  two endpoints.

**B is supported by exactly one construct-fit, and by nothing else.** It is the fit in
`tools/p2w-bench/FINDINGS/18_displacement-WBEFORE-IS-1TO1-GOOGLE-1005-agentA.md:161` —
`h = h0 · max(L/240, 0.06)`, `h0 = 1.1499 · s_eff = 2.5873 pt` for a 1 pt mark — plus the
22 Nov `68_journal_wide_table_spanning` reading (144 pt declared arrives as 30.2 pt, 21.6 %).
Its own finding says it holds for `lineRule="auto"` and is wrong by 10× for `exact`
(ATT94 §3: at L=69 tw B predicts 0.744 pt, Google charged 7.60; at L=1 B predicts 0.1552 pt,
Google charged 2.65).

**C is supported by one live Google render.** `linebox.py` docstring, 21 Dec 2026,
`415_inline_images`: control `+11.68 / +23.69` pt on lines 1 and 2, the pass `−0.32`. The
1.15 em figure is read off 11 pt Arial → 12.65 pt, and FACE_EM carries the per-face values
(Arial / Times New Roman 1.1499, Courier New 1.1328, DejaVuSans 1.2153, …).

### The three laws disagree by 10-17× on every value this corpus actually contains

85 body-level empty exact-line paragraphs across the 45 documents. Their `w:line` values,
and what each law charges for one of them:

| L (twips) | L (pt) | n | law A | law B | A/B |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.05 | 20 | 2.65 | 0.155 | 17.1 |
| 21 | 1.05 | 2 | 2.65 | 0.226 | 11.7 |
| 24 | 1.20 | 2 | 2.75 | 0.259 | 10.6 |
| 39 | 1.95 | 8 | 4.47 | 0.420 | 10.6 |
| 48 | 2.40 | 7 | 5.50 | 0.517 | 10.6 |
| 69 | 3.45 | 1 | 7.90 | 0.744 | 10.6 |
| 75 | 3.75 | 3 | 8.59 | 0.809 | 10.6 |
| 114 | 5.70 | 2 | 13.05 | 1.229 | 10.6 |
| 129 | 6.45 | 1 | 14.77 | 1.391 | 10.6 |
| 449 | 22.45 | 1 | 51.41 | 4.840 | 10.6 |

The two agree only at L = 240 tw, which occurs in none of the 45 documents. Any of the 45 can
therefore discriminate them; none of them can be explained by both.

## 2. Which law the corpus data itself supports, and which it contradicts

Per document I evaluated the cumulative charge ABOVE THE MEDIAN PARAGRAPH, because the stored
`med_dy` is `median(render_origin_y − source_origin_y)` over matched runs
(`verify_google.py:6577`) — a median over the flow, not a total. Compare its mean against
the observed mean `med_dy` of 10.29 pt (sd 7.41, min −11.9, max 27.1):

| law applied to its own construct | mean predicted | mean observed | Pearson | Spearman | residual sd (no fit) |
|---|---:|---:|---:|---:|---:|
| A, body spacers | 9.93 | 10.29 | 0.345 | 0.530 | 8.61 |
| B, body spacers | 0.85 | 10.29 | 0.464 | 0.554 | 7.14 |
| C, text floor | 10.26 | 10.29 | -0.108 | 0.178 | 22.51 |

* **A is consistent with the corpus in magnitude**: its predicted mean, 9.93 pt, is within
  0.36 pt of the observed 10.29 pt, with no free constant. It is the only one of the three
  that predicts the right SIZE of displacement from the bytes alone.
* **B is inconsistent with the corpus data.** If B were the law, the exact-line spacers these
  45 documents declare would move the median run by 0.85 pt on average. The stored medians
  average 10.29 pt. B is **12.1× too small** to be the charge; its 0.464 correlation is an
  ordering coincidence (both A and B are monotone in the same L), not a magnitude match.
* **C is inconsistent with the corpus data as a driver of med_dy.** Its cumulative charge is
  exactly 0.00 pt on 22 of the 45 documents, and those 22 carry med_dy from −4.2 to +20.8 pt
  (341_shipping_manifest 20.8, 306_clinical_protocol_synopsis 20.0,
  marksheet-university-consolidated 15.6, 303_discharge_summary 15.0). Where C is large it
  points the WRONG WAY: balance-sheet-and-profit-loss has 98.15 pt of text-floor excess above
  the median and med_dy −11.9 (the render sits HIGH), and its correlation is negative
  (−0.108 Pearson, 0.178 Spearman). The 1.15 em floor is real on the two lines it was measured
  on, but it is not what these 45 documents are displaced by.

## 3. The per-document census

`bE` = body-level empty `w:p` with `w:lineRule="exact"`; `cE` = the same inside a `w:tc`;
`subF` = text paragraphs whose exact `w:line` is below the FACE_EM floor for their own face and
size (linebox.py `floor_tw_face`; a face not in FACE_EM falls back to 1.15 × size);
`trH` = `w:trHeight` rows; `cumA/cumB/cumF` = the charge above the median paragraph under
law A / B / C. All in pt.

| document | med_dy | bE n | bE Σline | bE Σbefore | bE ΣlawA | bE ΣlawB | cE n | cE ΣlawA | subF n | subF Σexcess | trH n | trH Σ | cumA | cumB | cumF |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| eway-bill | 27.1 | 3 | 9.40 | 21.55 | 21.53 | 2.027 | 0 | 0.00 | 59 | 429.05 | 24 | 384.50 | 17.29 | 1.628 | 37.10 |
| gst-invoice-3line-items | 23.7 | 3 | 6.80 | 15.50 | 18.11 | 1.611 | 5 | 13.25 | 71 | 475.70 | 13 | 181.50 | 18.11 | 1.611 | 27.90 |
| 341_shipping_manifest | 20.8 | 1 | 5.70 | 13.20 | 13.05 | 1.229 | 0 | 0.00 | 0 | 0.00 | 25 | 325.00 | 13.05 | 1.229 | 0.00 |
| 306_clinical_protocol_synopsis | 20.0 | 3 | 12.10 | 18.70 | 27.71 | 2.609 | 22 | 58.30 | 0 | 0.00 | 20 | 313.00 | 13.05 | 1.229 | 0.00 |
| insurance-policy-schedule | 19.0 | 3 | 8.15 | 18.65 | 18.66 | 1.757 | 3 | 7.95 | 63 | 475.65 | 22 | 398.50 | 14.43 | 1.358 | 52.85 |
| 320_balance_sheet_statutory | 18.3 | 2 | 6.00 | 13.75 | 13.74 | 1.294 | 15 | 39.75 | 64 | 16.00 | 21 | 289.00 | 18.84 | 1.397 | 3.00 |
| 301_lab_report_panel | 17.6 | 1 | 5.40 | 12.45 | 12.37 | 1.164 | 8 | 21.20 | 62 | 15.50 | 14 | 210.00 | 20.32 | 1.630 | 2.00 |
| 342_packing_list | 17.4 | 1 | 2.35 | 5.45 | 5.38 | 0.507 | 0 | 0.00 | 35 | 8.75 | 5 | 80.00 | 5.38 | 0.507 | 1.25 |
| marksheet-subject-left-marks-right | 17.0 | 5 | 15.35 | 35.30 | 40.22 | 3.599 | 0 | 0.00 | 4 | 10.20 | 20 | 309.00 | 25.44 | 2.301 | 3.20 |
| price-list-right-aligned-amounts | 15.8 | 1 | 1.65 | 3.75 | 3.78 | 0.356 | 0 | 0.00 | 64 | 78.40 | 38 | 592.80 | 3.78 | 0.356 | 15.60 |
| marksheet-university-consolidated | 15.6 | 3 | 7.90 | 18.15 | 18.09 | 1.703 | 0 | 0.00 | 0 | 0.00 | 21 | 375.50 | 14.31 | 1.348 | 0.00 |
| table-with-merged-cells | 15.5 | 1 | 4.95 | 11.40 | 11.34 | 1.067 | 14 | 37.10 | 44 | 332.20 | 12 | 220.00 | 21.94 | 1.688 | 30.20 |
| 303_discharge_summary | 15.0 | 3 | 3.55 | 7.90 | 13.20 | 1.054 | 0 | 0.00 | 20 | 5.00 | 5 | 72.50 | 0.00 | 0.000 | 0.00 |
| two-tables-stacked-with-no-gap | 14.5 | 1 | 3.75 | 8.60 | 8.59 | 0.809 | 0 | 0.00 | 60 | 337.00 | 13 | 240.75 | 8.59 | 0.809 | 42.05 |
| 381_incident_report_timeline | 13.5 | 2 | 4.80 | 11.00 | 10.99 | 1.035 | 0 | 0.00 | 48 | 12.00 | 12 | 174.00 | 5.50 | 0.517 | 1.25 |
| balance-sheet-two-columns-of-figures | 13.0 | 2 | 3.85 | 8.80 | 11.35 | 0.975 | 13 | 34.45 | 0 | 0.00 | 16 | 190.80 | 16.65 | 1.285 | 0.00 |
| 302_radiology_report | 12.6 | 1 | 3.00 | 6.85 | 6.87 | 0.647 | 4 | 10.60 | 12 | 3.40 | 4 | 42.00 | 12.17 | 0.957 | 1.15 |
| 325_demat_holdings_statement | 12.1 | 2 | 6.30 | 14.50 | 14.43 | 1.358 | 0 | 0.00 | 0 | 0.00 | 12 | 172.00 | 8.93 | 0.841 | 0.00 |
| 393_spectrum_peak_table | 12.1 | 2 | 5.45 | 12.45 | 15.02 | 1.320 | 0 | 0.00 | 0 | 0.00 | 4 | 56.00 | 12.37 | 1.164 | 0.00 |
| 22_invoice_four_columns_txtpos | 11.8 | 3 | 5.35 | 12.10 | 14.79 | 1.298 | 0 | 0.00 | 44 | 41.60 | 16 | 298.00 | 4.69 | 0.442 | 5.10 |
| electricity-bill | 11.5 | 3 | 7.95 | 18.25 | 18.21 | 1.714 | 6 | 15.90 | 36 | 271.80 | 23 | 418.00 | 18.21 | 1.714 | 0.00 |
| table-with-no-header-row | 11.1 | 1 | 3.75 | 8.60 | 8.59 | 0.809 | 0 | 0.00 | 0 | 0.00 | 26 | 477.00 | 8.59 | 0.809 | 0.00 |
| salary-slip-corporate | 10.8 | 3 | 7.75 | 17.85 | 20.28 | 1.815 | 0 | 0.00 | 27 | 203.85 | 22 | 362.30 | 14.79 | 1.298 | 0.00 |
| mobile-bill | 10.4 | 3 | 7.60 | 17.40 | 17.40 | 1.639 | 0 | 0.00 | 0 | 0.00 | 24 | 434.50 | 13.05 | 1.229 | 0.00 |
| 41_coloured_headings_white_bg | 10.0 | 3 | 3.20 | 7.20 | 7.95 | 0.690 | 0 | 0.00 | 20 | 50.00 | 12 | 210.00 | 5.30 | 0.464 | 12.50 |
| 25_signature_block_underscores_txtpos | 9.8 | 2 | 1.85 | 66.70 | 6.77 | 0.543 | 0 | 0.00 | 10 | 34.00 | 10 | 146.50 | 4.12 | 0.388 | 3.40 |
| purchase-order | 9.6 | 1 | 5.25 | 12.15 | 12.02 | 1.132 | 26 | 68.90 | 76 | 573.80 | 13 | 220.00 | 12.02 | 1.132 | 52.85 |
| 370_offer_letter | 9.1 | 1 | 3.20 | 7.35 | 7.33 | 0.690 | 0 | 0.00 | 16 | 4.50 | 8 | 155.00 | 7.33 | 0.690 | 0.60 |
| 402_calendar_month_grid | 9.1 | 1 | 2.40 | 5.45 | 5.50 | 0.517 | 11 | 29.15 | 15 | 127.50 | 6 | 372.00 | 8.15 | 0.673 | 12.80 |
| 16_right_aligned_amounts_txtpos | 8.2 | 1 | 1.45 | 3.20 | 3.32 | 0.313 | 15 | 39.75 | 35 | 29.75 | 13 | 247.00 | 16.57 | 1.089 | 1.70 |
| invoice-line-items-qty-rate-amount | 8.0 | 1 | 6.45 | 14.95 | 14.77 | 1.391 | 12 | 31.80 | 0 | 0.00 | 12 | 220.00 | 14.77 | 1.391 | 0.00 |
| payslip-label-left-amount-right | 7.3 | 4 | 8.10 | 18.45 | 21.08 | 1.891 | 3 | 7.95 | 0 | 0.00 | 21 | 277.20 | 17.76 | 1.578 | 0.00 |
| landscape-page-inside-portrait-document | 6.3 | 3 | 0.15 | 15.45 | 7.95 | 0.466 | 0 | 0.00 | 0 | 0.00 | 11 | 203.00 | 5.30 | 0.310 | 0.00 |
| bus-timetable-station-left-times-right | 4.8 | 1 | 1.95 | 4.40 | 4.47 | 0.420 | 0 | 0.00 | 0 | 0.00 | 33 | 541.20 | 4.47 | 0.420 | 0.00 |
| 374_org_chart | 4.5 | 1 | 22.45 | 52.35 | 51.41 | 4.840 | 1 | 2.65 | 6 | 13.80 | 3 | 21.00 | 0.00 | 0.000 | 0.00 |
| 73_marksheet_subject_marks_grade | 4.1 | 1 | 0.05 | 16.65 | 2.65 | 0.155 | 0 | 0.00 | 6 | 2.10 | 9 | 172.00 | 2.65 | 0.155 | 0.35 |
| table-inside-two-column-page | 2.5 | 1 | 0.05 | 0.00 | 2.65 | 0.155 | 1 | 9.16 | 0 | 0.00 | 1 | 399.20 | 0.00 | 0.000 | 0.00 |
| 335_msds_safety_data_sheet | 2.3 | 1 | 6.30 | 14.60 | 14.43 | 1.358 | 0 | 0.00 | 0 | 0.00 | 4 | 52.00 | 0.00 | 0.000 | 0.00 |
| 417_rotate180_and_mirrored | 2.3 | 1 | 0.05 | 0.00 | 2.65 | 0.155 | 0 | 0.00 | 8 | 107.50 | 0 | 0.00 | 2.65 | 0.155 | 53.75 |
| report-2col-table-spanning-both-columns | 1.7 | 1 | 2.50 | 5.65 | 5.72 | 0.539 | 1 | 2.65 | 0 | 0.00 | 7 | 122.75 | 0.00 | 0.000 | 0.00 |
| 334_patent_document | 1.2 | 0 | 0.00 | 0.00 | 0.00 | 0.000 | 0 | 0.00 | 0 | 0.00 | 0 | 0.00 | 0.00 | 0.000 | 0.00 |
| 365_recipe_card | 1.2 | 3 | 2.45 | 5.35 | 8.15 | 0.673 | 0 | 0.00 | 24 | 7.20 | 12 | 174.00 | 5.50 | 0.517 | 3.00 |
| 316_contract_with_schedules | 1.1 | 1 | 2.55 | 5.80 | 5.84 | 0.550 | 0 | 0.00 | 15 | 3.75 | 5 | 88.00 | 0.00 | 0.000 | 0.00 |
| annual-review-2col-uneven-columns | -4.2 | 1 | 0.05 | 0.00 | 2.65 | 0.155 | 2 | 5.30 | 0 | 0.00 | 3 | 704.65 | 0.00 | 0.000 | 0.00 |
| balance-sheet-and-profit-loss | -11.9 | 3 | 3.95 | 8.90 | 11.58 | 0.996 | 36 | 95.40 | 75 | 566.25 | 47 | 862.50 | 30.97 | 1.973 | 98.15 |

### Where the body-level spacers sit in the flow

85 in total. **69 sit immediately before a `w:tbl`** (they are the table spacer the emitter
writes at DocxWriter.java:10646-10700). The other 16 are not followed by a table:
22_invoice_four_columns_txtpos@9, 303_discharge_summary@22 and @23, 306_clinical_protocol_synopsis@7
(this one is `line=80`, not a hairline), 365_recipe_card@19, 393_spectrum_peak_table@6,
417_rotate180_and_mirrored@4, annual-review-2col-uneven-columns@6,
balance-sheet-and-profit-loss@9, gst-invoice-3line-items@7,
landscape-page-inside-portrait-document@15 and @21, marksheet-subject-left-marks-right@5 and
@8, payslip-label-left-amount-right@5, table-inside-two-column-page@5 — all with
`w:before="0" w:line="1"`.

### The in-cell empty exact paragraphs

198 of them across the 45 documents; **197 carry `w:line="1"`** and one carries 80
(306_clinical_protocol_synopsis). Under law A every one of the 197 is charged the 2.65 pt
floor, so 306's 22 of them alone would be 58.30 pt of charge; its med_dy is 20.0.

### The `w:trHeight` rows

642 rows carry a `w:trHeight` across the 45 documents, 638 of them `hRule="atLeast"` and 4
`hRule="exact"`; Σ `w:trHeight` = 11804.65 pt. No document's declaration is taller than the
source pitch (that is the already-recorded refutation of the row-height arm).

## 4. Correlation of every term with the stored med_dy

n = 45. Pearson is on the raw values; Spearman on ranks.

| term | Pearson r | Spearman ρ |
|---|---:|---:|
| `cum_spacerB` — charge above the MEDIAN paragraph — law B, body spacers | 0.464 | 0.554 |
| `body_empty_exact_line_pt` — the same — Σ w:line (pt) | 0.353 | 0.515 |
| `cum_spacerA` — charge above the MEDIAN paragraph — law A, body spacers | 0.345 | 0.530 |
| `n_tables` — tables — count | 0.343 | 0.323 |
| `body_empty_chargeB_pt` — the same — Σ law B: 2.5873 × max(L/240, 0.06) pt | 0.336 | 0.497 |
| `trheight_exact_n` — the same, hRule="exact" — count | -0.332 | -0.087 |
| `body_empty_chargeA_pt` — the same — Σ law A: max(2.65, 2.29 × declared line pt) | 0.322 | 0.492 |
| `n_out` — runs outside tolerance (stored) | 0.311 | 0.460 |
| `text_subfloor_n` — text w:p, exact line below the FACE_EM floor — count | 0.308 | 0.320 |
| `body_empty_exact_n` — body-level empty w:p, w:lineRule="exact" — count | 0.269 | 0.268 |
| `body_empty_exact_total_pt` — the same — Σ (w:before + w:line) (pt) | 0.266 | 0.450 |
| `rw_B` — run-weighted charge above the MEDIAN RUN — law B | 0.251 | 0.484 |
| `runs_matched` — runs matched (stored) | 0.249 | 0.348 |
| `rows_at_median` — table rows above the median paragraph — count | 0.236 | 0.483 |
| `cell_empty_exact_line_pt` — the same — Σ w:line (pt) | -0.210 | 0.077 |
| `body_empty_exact_before_pt` — the same — Σ w:before (pt) | 0.209 | 0.406 |
| `rw_A` — run-weighted charge above the MEDIAN RUN — law A | 0.179 | 0.454 |
| `trheight_atleast_n` — the same, hRule="atLeast" — count | 0.176 | 0.449 |
| `trheight_n` — w:tr w:trHeight rows — count | 0.163 | 0.446 |
| `n_rows` — all w:tr rows — count | 0.163 | 0.446 |
| `text_subfloor_body_n` — the same, body-level only — count | -0.163 | -0.069 |
| `text_subfloor_excess_pt` — the same — Σ (floor − w:line) (pt)  [law C] | 0.142 | 0.240 |
| `cell_empty_chargeB_pt` — the same — Σ law B | -0.142 | 0.097 |
| `cell_empty_chargeA_pt` — the same — Σ law A | -0.136 | 0.104 |
| `trheight_sum_pt` — the same — Σ w:trHeight (pt) | -0.130 | 0.174 |
| `cell_empty_exact_n` — in-cell empty w:p, w:lineRule="exact" — count | -0.128 | 0.108 |
| `cum_subface` — charge above the MEDIAN paragraph — law C, text floor | -0.108 | 0.178 |
| `rw_F` — run-weighted charge above the MEDIAN RUN — law C | -0.081 | 0.203 |
| `cell_empty_exact_before_pt` — the same — Σ w:before (pt) | nan | nan |

## 5. The best single term, and what it leaves behind

**Best single term: `cum_spacerB` — the body-level exact-line spacer charge above the median
paragraph, summed under law B.** Pearson r = **0.464**, Spearman ρ = **0.554**, on a med_dy
sd of 7.41. Least squares `med_dy = 5.483 × cum_spacerB + 5.629` gives R² = **0.215** and a
residual sd of **6.56 pt**; unscaled (coefficient forced to 1) the residual sd is 7.14 pt.

Read that honestly: the best of 29 declared-byte terms explains 22 % of the variance, and only
with a free slope of 5.48 — a factor that contradicts its own magnitude. The honest ranking is:

| term | Pearson | Spearman | mean predicted vs 10.29 observed |
|---|---:|---:|---|
| `cum_spacerB` (law B, above median) | 0.464 | 0.554 | 0.85 — 12× low |
| `cum_spacerA` (law A, above median) | 0.345 | 0.530 | 9.93 — matches |
| `cum_spacerA + 0.75 × rows_at_median` (the engine's 0.75 pt/row quantum) | 0.332 | 0.563 | 15.3 — 1.5× high |
| `cum_spacerA + cum_subface` | 0.017 | 0.451 | 20.2 |
| `cum_subface` (law C) | −0.108 | 0.178 | 10.26 — but negative correlation |
| `rows_at_median` | 0.236 | 0.483 | — |
| `cell_empty_chargeA_pt` | −0.136 | 0.104 | — |

The OLS intercept is the other half of the answer: with `cum_spacerA` the fit is
`med_dy = 0.335 × cum_spacerA + 6.967` (R² 0.119, residual sd 6.95), i.e. **there is a
~+7 pt offset that no declared exact-line charge in the .docx accounts for**. Eight documents
carry zero body-spacer charge AND zero text-floor charge above the median and still read
−4.2 (annual-review-2col-uneven-columns), +1.1 (316_contract_with_schedules), +1.2
(334_patent_document), +1.7 (report-2col-table-spanning-both-columns), +2.3
(335_msds_safety_data_sheet), +2.5 (table-inside-two-column-page), +4.5 (374_org_chart) and
+15.0 (303_discharge_summary).

### Which term the next attempt should target, and which it must not

The next attempt on this class should target **the body-level exact-line spacer paragraph —
the empty `w:p` with `w:lineRule="exact"` and an `sz=2` mark, 69 of the 85 sitting immediately
before a `w:tbl`** — and should model it with law A, `max(2.65 pt, 2.29 × declared)`, because
that is the only one of the three contested laws whose predicted size (mean 9.93 pt against an
observed 10.29 pt) matches the corpus without a free constant, and because it is the only
construct the .docx declares whose charge correlates positively with the stored med_dy at all
(r 0.345, ρ 0.530; and law B's better r 0.464 buys nothing, since its magnitude is 12× too
small to be the charge). It must NOT target the **1.15 × font-size text floor of linebox.py
(law C)**: that term is exactly zero on 22 of the 45 documents that still carry up to +20.8 pt
of median displacement, its correlation is negative, and on the one document where it is
largest (balance-sheet-and-profit-loss, 98.15 pt above the median) the render sits 11.9 pt
HIGH, so acting on it would move the class the wrong way — and it must not spend the
2.5873 × max(L/240, 0.06) law as a charge, which ATT94 already refuted for `exact` lines and
which this census confirms is 12.1× below the observed displacement; nor the in-cell empty
exact paragraphs (r −0.136) or `w:trHeight` (r 0.163, and already refuted). The ceiling is
stated plainly: even the best term leaves a residual sd of 6.56 pt against a med_dy sd of 7.41,
and roughly 7 pt of the mean displacement has no declared carrier in `word/document.xml` at
all, so a spacer-only arm cannot clear this class on its own.

## 6. Reproducing this

```
git clone https://github.com/kavopdf/app /scratch/work/CS
bash tools/p2w-bench/corpus-fetch.sh          # 244 PDFs, 0 missing
bash tools/p2w-bench/jdk-fetch.sh             # JDK 17 from adoptium
bash tools/p2w-bench/build-engine.sh
# the 45 solo PDFs converted in 4 shards of symlinks with ConvertAll -> /scratch/work/p2w/out
python3 /scratch/work/census.py               # section 3 columns
python3 /scratch/work/cumcharge.py            # cumA / cumB / cumF
python3 /scratch/work/features.py             # section 4 table
python3 /scratch/work/runweighted.py          # rw_A / rw_B / rw_F (run-weighted)
```

`docxml` check: 43 of 45 rebuilt `word/document.xml` sha256 equal the stored `docxml`;
303_discharge_summary and 417_rotate180_and_mirrored do not, from the tree engine or from
`e62d3309d`. Those two documents' rows are the tree's bytes, not the bytes the 27 Dec
verdicts scored.
