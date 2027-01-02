# 18_displacement — where the vertical offset is acquired, 43 documents (02 Jan 2027)

Read-only analysis. No repo file was modified, committed or pushed; no Google or Drive upload.

## 0. The answer in one block

**The acquisition points do NOT cluster on one docx element kind.** Over the 43 documents whose only
failing Google check is `18_displacement`, the text at which the accumulated Google-vs-declared drift
first crosses that text's own tolerance sits under:

| element kind at the acquisition point | documents | mean excess of that element |
|---|---:|---:|
| empty exact-line spacer | 23 | +4.75 pt |
| text paragraph, auto line | 16 | +0.48 pt |
| text paragraph, exact line | 1 | +17.75 pt |
| trHeight row | 1 | +0.50 pt |
| (no crossing in the model) | 2 | - |

So: **23 of 43** acquire it at an empty `w:lineRule="exact"` spacer paragraph, **16 of 43** at an
ordinary text paragraph carrying a `w:lineRule="auto"` line, 1 at a text paragraph with an exact line,
1 at a `w:trHeight` table row, and 2 never cross in the model at all.

The single element that carries the most weight above the acquisition point (largest single excess in
the flow above the first out text) is the empty exact-line spacer on **32 of 43** (mean share 64 % of
the drift at that point); on 5 it is an auto-line text paragraph, 2 a trHeight row, 1 an exact-line text
paragraph, 1 has no single element (baseline offset inside the box only), 2 never cross.

## 1. The named construct

**If the engine wrote the EMPTY `w:lineRule="exact"` spacer paragraph the way Google lays it —
`w:line` set to the 23 tw box that the measured `max(2.65 pt, 2.29 x declared)` charge floors at, with
the rest of the pitch moved into `w:before` (which Google honours 1:1) — 23 of the 43 documents would
lose the term at their acquisition point.** The count 23 is the number of rows in the table of §3 whose
acquisition element is that spacer; it is counted, not guessed.

Honest ceiling, measured with the same model: zeroing that spacer's excess everywhere leaves only
**1 of the 43** (`table-with-no-header-row`) with no out-of-tolerance text anywhere in the flow. On the
other 22 the drift simply resumes further down, at the next carrier. Zeroing the excess of the
*text paragraphs with runs under `w:lineRule="exact"`* (Google lays `r_face x w:sz` instead of the
declared `w:line`) clears the first out text on **23 of 43**; zeroing the `auto` line excess
(`(w:line/240) x (r_face - 1.15) x sz`, the DejaVuSans 1.2153 em term) clears 13 of 43; zeroing the
`w:trHeight` bucket excess clears 5 of 43. No single one of the four reaches the 2-of-44 ceiling the
02 Jan `18_dcompen-02` finding reported for compensating all four laws at once.

## 2. How the measurement was made

Population: `benchmarks/gverify/*.json`, `failed == ["18_displacement"]` -> **43 documents** (244 verdicts).
Corpus rebuilt from scratch: `corpus-fetch.sh` (244 PDFs, 0 missing), JDK fetched, engine built from
the tree at HEAD, the 43 converted with the repo's own `corpus-convert.py` `convert_shard` (so the
carrier merge / page-fit / row-gap / linebox post-passes the benchmark applies are applied here too).

**Declared flow** (`word/document.xml`): `y` starts at `w:pgMar/@w:top`; per paragraph `y += w:before`, box
= `w:line/20` for `exact`, `(w:line/240) x 1.15 x sz` for `auto`, baseline inside the box `0.8 x box`
(`exact`) or `0.936 x sz` (`auto`), then `y += box + w:after` (docDefaults `after=120` when absent); per
table row height = `max(w:trHeight, tallest cell content)`; `w:tblCellMar`, `w:trHeight/@hRule`, and the
`insideH` border are read.

**Google flow**, using only the measured laws named in the brief and in the 02 Jan findings:
`exact` with runs -> box `r_face x w:sz`, baseline `0.9891 x box`; `exact` empty -> `max(2.65, 2.29 x declared)`;
`auto` -> `(w:line/240) x r_face x w:sz`; `w:trHeight` -> `max(round(d/15)*15/20 + border, cell content)` with
`border = 0.75 pt` where `insideH` is `single sz=3`; `w:before` 1:1. `r_face`: Arial/Times 1.1499,
DejaVuSans 1.21533, DejaVuSerif 1.2002, Courier New 1.1328.

**Source**: PyMuPDF `page.get_text("dict")` span `origin[1]`, matched to the docx text and to the
stored `out_runs` text.

**Acquisition point** = the first text in flow order whose drift `g_y - decl_y` exceeds that text's own
tolerance `clamp(0.35*sz, 1.5, 4.5)`; the **acquisition element** = the element at which the cumulative
drift first carries that text over its tolerance (not merely the element with the largest excess).

**Cross-check against the stored verdicts.** The stored `out_runs` list is the top 40 by `|dy|`, so it is
a sample on 29 of the 43 (`n_out > 40`) and cannot by itself locate the first out text. It was used as a
check on the model: for every out run that matched a docx text within 8 pt of its source y, the residual
`stored dy - model drift` was taken per document. Median |residual| = **2.92 pt** over 42 documents
(<= 1 pt: 4; <= 2 pt: 13; <= 3 pt: 23; <= 5 pt: 32; <= 10 pt: 40). The residual is largely a constant
per document, i.e. a term the model still misses on that document — the localisation is therefore good
to the element and not to the tenth of a point. One document
(`landscape-page-inside-portrait-document`) has no stored out run that matches a docx text within 8 pt.

## 3. The table (43 rows)

`dy first out` is the model drift at the first out-of-tolerance text (the size of the jump acquired by
that point). `excess` is that element's own Google-minus-declared advance — the term the construct
would remove. `stored min |dy|` is the smallest |dy| in the stored `out_runs` for that document (the
run nearest the tolerance line; the stored list holds only the 40 largest).

| # | document | first out text (decl y) | sz | dy first out | tol | acquisition element | its declared value | its excess | stored min abs dy |
|---:|---|---|---:|---:|---:|---|---|---:|---:|
| 1 | 16_right_aligned_amounts_txtpos | 01-04-2025 (156.0) | 9.0 | 3.62 | 3.15 | empty exact-line spacer | w:line=29 w:lineRule=exact (declared box 1.45 pt) w:before=64 tw | +1.87 | 6.26 |
| 2 | 22_invoice_four_columns_txtpos | A4 copier paper, 75 GSM, 500 sheets per  (193.9) | 9.0 | 5.27 | 3.15 | empty exact-line spacer | w:line=41 w:lineRule=exact (declared box 2.05 pt) w:before=92 tw | +2.64 | 11.18 |
| 3 | 25_signature_block_underscores_txtpos | Desizing and scouring (418.0) | 9.5 | 7.11 | 3.32 | empty exact-line spacer | w:line=36 w:lineRule=exact (declared box 1.8 pt) w:before=82 tw | +2.32 | 5.98 |
| 4 | 306_clinical_protocol_synopsis | Sponsor (55.5) | 7.5 | 9.10 | 2.62 | empty exact-line spacer | w:line=114 w:lineRule=exact (declared box 5.7 pt) w:before=264 tw | +7.35 | 19.02 |
| 5 | 335_msds_safety_data_sheet | Component (430.2) | 7.0 | 9.63 | 2.45 | empty exact-line spacer | w:line=126 w:lineRule=exact (declared box 6.3 pt) w:before=292 tw | +8.13 | 11.00 |
| 6 | 393_spectrum_peak_table | Peak (338.0) | 7.5 | 8.71 | 2.62 | empty exact-line spacer | w:line=108 w:lineRule=exact (declared box 5.4 pt) w:before=249 tw | +6.97 | 3.57 |
| 7 | 41_coloured_headings_white_bg | Groundnut oil, wooden ghani, 1 litre (190.0) | 10.0 | 5.72 | 3.50 | empty exact-line spacer | w:line=22 w:lineRule=exact (declared box 1.1 pt) w:before=48 tw | +1.55 | 4.42 |
| 8 | balance-sheet-two-columns-of-figures | EQUITY AND LIABILITIES (118.1) | 7.0 | 5.86 | 2.45 | empty exact-line spacer | w:line=76 w:lineRule=exact (declared box 3.8 pt) w:before=176 tw | +4.90 | 13.04 |
| 9 | bus-timetable-station-left-times-right | Shivshahi  ·  AC seater (106.1) | 8.0 | 3.85 | 2.80 | empty exact-line spacer | w:line=39 w:lineRule=exact (declared box 1.95 pt) w:before=88 tw | +2.52 | 5.78 |
| 10 | electricity-bill | Consumer number (86.7) | 7.0 | 6.18 | 2.45 | empty exact-line spacer | w:line=81 w:lineRule=exact (declared box 4.05 pt) w:before=187 tw | +5.22 | 21.87 |
| 11 | eway-bill | FROM (CONSIGNOR) (94.5) | 6.0 | 8.01 | 2.10 | empty exact-line spacer | w:line=112 w:lineRule=exact (declared box 5.6 pt) w:before=259 tw | +7.22 | 28.13 |
| 12 | gst-invoice-3line-items | SUPPLIER (94.8) | 6.0 | 3.81 | 2.10 | empty exact-line spacer | w:line=47 w:lineRule=exact (declared box 2.35 pt) w:before=106 tw | +3.03 | 23.68 |
| 13 | insurance-policy-schedule | Policy number (87.0) | 7.0 | 6.57 | 2.45 | empty exact-line spacer | w:line=87 w:lineRule=exact (declared box 4.35 pt) w:before=201 tw | +5.61 | 20.60 |
| 14 | invoice-line-items-qty-rate-amount | # (155.8) | 7.5 | 9.69 | 2.62 | empty exact-line spacer | w:line=129 w:lineRule=exact (declared box 6.45 pt) w:before=299 tw | +8.32 | 8.72 |
| 15 | landscape-page-inside-portrait-document | Sl. (896.9) | 7.0 | 6.15 | 2.45 | empty exact-line spacer | w:line=1 w:lineRule=exact (declared box 0.05 pt) w:before=0 tw | +2.60 | 8.32 |
| 16 | marksheet-subject-left-marks-right | Name of candidate (88.3) | 7.5 | 6.53 | 2.62 | empty exact-line spacer | w:line=80 w:lineRule=exact (declared box 4 pt) w:before=185 tw | +5.16 | 27.43 |
| 17 | marksheet-university-consolidated | Seat no. (110.1) | 7.0 | 7.09 | 2.45 | empty exact-line spacer | w:line=92 w:lineRule=exact (declared box 4.6 pt) w:before=211 tw | +5.93 | 20.11 |
| 18 | mobile-bill | Mobile number (84.7) | 7.0 | 5.80 | 2.45 | empty exact-line spacer | w:line=75 w:lineRule=exact (declared box 3.75 pt) w:before=173 tw | +4.84 | 14.51 |
| 19 | payslip-label-left-amount-right | Employee name (87.0) | 7.0 | 5.54 | 2.45 | empty exact-line spacer | w:line=71 w:lineRule=exact (declared box 3.55 pt) w:before=164 tw | +4.58 | 9.34 |
| 20 | price-list-right-aligned-amounts | Tri-ply frying pan, 24 cm, induction bas (117.7) | 8.0 | 4.98 | 2.80 | empty exact-line spacer | w:line=33 w:lineRule=exact (declared box 1.65 pt) w:before=75 tw | +2.13 | 26.12 |
| 21 | report-2col-table-spanning-both-columns | Region (365.6) | 7.0 | 4.17 | 2.45 | empty exact-line spacer | w:line=50 w:lineRule=exact (declared box 2.5 pt) w:before=113 tw | +3.22 | 2.73 |
| 22 | salary-slip-corporate | Employee code (103.2) | 7.0 | 7.80 | 2.45 | empty exact-line spacer | w:line=106 w:lineRule=exact (declared box 5.3 pt) w:before=246 tw | +6.84 | 17.03 |
| 23 | table-with-merged-cells | Region (100.9) | 7.0 | 7.14 | 2.45 | empty exact-line spacer | w:line=99 w:lineRule=exact (declared box 4.95 pt) w:before=228 tw | +6.39 | 15.50 |
| 24 | 301_lab_report_panel | SAMPLE (90.5) | 7.0 | 2.48 | 2.45 | text paragraph, auto line | w:line=240 w:lineRule=auto w:before=59 tw sz=7 pt | +0.46 | 19.09 |
| 25 | 302_radiology_report | PATIENT NAME (96.3) | 7.0 | 7.68 | 2.45 | text paragraph, auto line | w:line=240 w:lineRule=auto w:before=66 tw sz=7.5 pt | +0.49 | 9.07 |
| 26 | 303_discharge_summary | DIAGNOSIS (90.5) | 7.0 | 2.48 | 2.45 | text paragraph, auto line | w:line=240 w:lineRule=auto w:before=59 tw sz=7 pt | +0.46 | 2.75 |
| 27 | 320_balance_sheet_statutory | Particulars (97.7) | 7.5 | 8.34 | 2.62 | text paragraph, auto line | w:line=240 w:lineRule=auto w:before=273 tw sz=9 pt | +0.59 | 19.26 |
| 28 | 325_demat_holdings_statement | ISIN (102.0) | 7.0 | 9.13 | 2.45 | text paragraph, auto line | w:line=240 w:lineRule=auto w:before=46 tw sz=7.5 pt | +0.49 | 12.12 |
| 29 | 341_shipping_manifest | S.No (56.0) | 6.0 | 10.22 | 2.10 | text paragraph, auto line | w:line=283 w:lineRule=auto w:before=0 tw sz=13 pt | +1.00 | 28.26 |
| 30 | 342_packing_list | Carton nos. (116.5) | 7.0 | 8.21 | 2.45 | text paragraph, auto line | w:line=240 w:lineRule=auto w:before=0 tw sz=13 pt | +0.85 | 11.28 |
| 31 | 365_recipe_card | Paneer, grated (116.0) | 8.5 | 5.77 | 2.97 | text paragraph, auto line | w:line=240 w:lineRule=auto w:before=0 tw sz=20 pt | +1.00 | 3.09 |
| 32 | 370_offer_letter | Ms. Ananya Rao (143.5) | 10.5 | 4.44 | 3.67 | text paragraph, auto line | w:line=240 w:lineRule=auto w:before=124 tw sz=7.5 pt | +0.49 | 7.05 |
| 33 | 374_org_chart | Reports to MD (104.3) | 5.5 | 2.06 | 1.92 | text paragraph, auto line | w:line=100 w:lineRule=auto w:before=0 tw sz=5.5 pt | +0.15 | 2.72 |
| 34 | 381_incident_report_timeline | SUMMARY (98.1) | 7.0 | 2.50 | 2.45 | text paragraph, auto line | w:line=240 w:lineRule=auto w:before=239 tw sz=7 pt | +0.46 | 13.54 |
| 35 | 402_calendar_month_grid | 1 (132.0) | 11.0 | 18.09 | 3.85 | text paragraph, auto line | w:line=240 w:lineRule=auto w:before=0 tw sz=20 pt | +1.31 | 6.93 |
| 36 | balance-sheet-and-profit-loss | Particulars (121.8) | 7.0 | 10.07 | 2.45 | text paragraph, auto line | w:line=240 w:lineRule=auto w:before=777 tw sz=12 pt | -0.00 | 24.01 |
| 37 | purchase-order | Sl. (152.2) | 7.0 | 14.33 | 2.45 | text paragraph, auto line | w:line=240 w:lineRule=auto w:before=0 tw sz=12 pt | -0.00 | 10.87 |
| 38 | table-inside-two-column-page | Weights sum to 1.00. Baseline is the bui (117.0) | 6.5 | 5.16 | 2.27 | text paragraph, auto line | w:line=240 w:lineRule=auto w:before=0 tw sz=7 pt | -0.00 | 2.72 |
| 39 | two-tables-stacked-with-no-gap | Carton (97.1) | 7.0 | 9.20 | 2.45 | text paragraph, auto line | w:line=240 w:lineRule=auto w:before=0 tw sz=11 pt | -0.00 | 14.36 |
| 40 | 417_rotate180_and_mirrored | Page 1 - rotated 180 degrees (61.9) | 16.0 | 17.68 | 4.50 | text paragraph, exact line | w:line=13 w:lineRule=exact w:before=1227 tw sz=16 pt | +17.75 | 9.88 |
| 41 | table-with-no-header-row | 06-10-2026 (169.5) | 7.0 | 2.71 | 2.45 | trHeight row | w:trHeight=360 tw hRule=atLeast -> declared 18 pt, Google-law 18.5 pt | +0.50 | 13.73 |
| 42 | 316_contract_with_schedules | - (0.0) | - | - | - | no crossing | - | - | 7.05 |
| 43 | annual-review-2col-uneven-columns | - (0.0) | - | - | - | no crossing | - | - | 3.07 |

## 4. Aggregation

| element kind | documents | share | mean excess (the jump it adds) | median | range |
|---|---:|---:|---:|---:|---|
| empty exact-line spacer | 23 | 53% | +4.75 pt | +4.90 pt | +1.55 .. +8.32 |
| text paragraph, auto line | 16 | 37% | +0.48 pt | +0.47 pt | -0.00 .. +1.31 |
| text paragraph, exact line | 1 | 2% | +17.75 pt | +17.75 pt | +17.75 .. +17.75 |
| trHeight row | 1 | 2% | +0.50 pt | +0.50 pt | +0.50 .. +0.50 |
| (no crossing in the model) | 2 | 5% | - | - | - |

Drift at the first out text: median **6.53 pt**, range 2.06 .. 18.09 pt (n = 41).

The 23 spacer acquisitions are one construct with one declared shape: an empty `w:p` whose
`w:spacing` carries `w:lineRule="exact"` with a small `w:line` (the 23 values run from 22 to 129 tw,
declared box 1.1 to 6.45 pt) and the rest of the pitch in `w:before` (48 to 299 tw). Google charges
`max(2.65, 2.29 x declared)` for it; the mean excess is +4.75 pt, and on `table-with-merged-cells`
(w:line=99, declared 4.95 pt) it is +6.39 pt, on `invoice-line-items-qty-rate-amount` (w:line=129,
declared 6.45 pt) +8.32 pt.

The 16 auto-line acquisitions are a different construct and a weaker one: an ordinary text paragraph
with `w:lineRule="auto"`, where the only excess is the face term `(w:line/240) x (r_face - 1.15) x sz`
(DejaVuSans 1.2153 em against the writer's 1.15 em). Its own excess is only ~+0.48 pt on average; the
drift is the sum of many such paragraphs above it, so no single element accounts for those 16.

## 5. What is not claimed

* The Google flow is a simulation of the measured laws, not a render. The residual check (§2) puts it
  within ~3 pt of the stored dy at the median document; on 9 of 42 documents the median residual is
  worse than 5 pt, and on those the named element is the best-supported candidate, not a proof.
* `out_runs` is the top 40 by |dy|, so the stored verdicts cannot be used alone to find the first out
  text on the 29 documents with `n_out > 40`.
* `annual-review-2col-uneven-columns` and `316_contract_with_schedules` never cross tolerance in the
  model (max drift 0.64 pt and 2.61 pt); `table-inside-two-column-page` and
  `balance-sheet-and-profit-loss` are multi-column / multi-page and the single-flow walk is known from
  the 02 Jan finding not to describe them.
* The 16 documents whose acquisition is an auto-line paragraph cannot be attributed to one element; the
  construct named in §1 does not cover them.

## 6. Provenance

* Verdicts: `benchmarks/gverify/*.json` in `kavopdf/app` at HEAD.
* .docx: rebuilt in this run from the tree's engine with the repo's own converter.
* Scripts: `/scratch/work/acq.py` (docx + source model), `/scratch/work/final.py` (census),
  `/scratch/work/cf.py` (single-kind counterfactual).
* Findings read: `tools/p2w-bench/FINDINGS/02JAN-EXACT-LINE-FAMILY-IS-THE-OVERCHARGE-UNIFORM-OFFSET-DECOMPOSED-02JAN-agent.md`,
  `18_ddeclared-vs-source-01-...`, `18_dcompen-02-...`, `18_drowpitch-01-...`, `18_ddbefore-trheight-01-...`.
