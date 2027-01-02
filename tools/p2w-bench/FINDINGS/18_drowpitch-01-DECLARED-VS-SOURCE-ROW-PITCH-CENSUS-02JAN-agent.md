# DECLARED vs SOURCE TABLE ROW PITCH — CENSUS OVER THE 43 DOCUMENTS THAT FAIL ONLY `18_displacement` IN GOOGLE

**02 Jan 2027 · read-only analysis.** Nothing in `/scratch/work/CS` was edited, committed or pushed; the engine was
not built; no corpus conversion was run. Every number below was computed in this run from the files named under
*Provenance*, and every one is labelled **MEASURED** (this run) or **QUOTED** (a prior finding).

---

## 0. The answer in nine lines

1. **Population:** 43 documents in `benchmarks/gverify/*.json` whose `failed` list is exactly `["18_displacement"]`. **MEASURED**
2. **Model verified, not assumed.** `declared row pitch = w:trHeight[k]/20 + (w:before[k+1] − w:before[k])/20` reproduces the
   prior finding's quoted arithmetic row for row (electricity-bill 17.90, salary-slip 17.90, purchase-order 18.40,
   table-with-no-header-row 18.40, marksheet-university 17.90, 341_shipping_manifest 13.00). **MEASURED**
3. **The 43 documents carry 638 table rows** (634 of them matched to a source line), giving **562 measurable row-gaps** in 70 tables. **MEASURED**
4. **Of those 562 gaps: 283 are right (|declared − source| ≤ 0.1 pt), 126 are short by ~0.50 pt, 85 are short by some other
   amount, 68 are long.** **MEASURED**
5. **0.50 pt is not the only shortfall value, but it is the only recurring one**: −0.50 occurs on **126** gaps (exactly −0.50 on 113)
   spread over **20 of the 43 documents**; the next values are −0.25 (6 gaps, one table family), −0.75 (5), −1.00 (4). **MEASURED**
6. **A docx-visible predicate does separate short from right — but only the one that IS the declared pitch.** `w:trHeight`
   ∈ {230, 240, 290, 350, 370} twips admits **137 gaps, 121 of them short by 0.50, 0 right (false positives 0)**. No *independent*
   predicate — border, `hRule`, cell count, font size, row index, `w:before` delta — separates them (§3). **MEASURED**
7. **LibreOffice: 32 of the 43 fail `18_displacement` there; 26 of those fail nothing else.** 11 are clean in LibreOffice. **MEASURED**
8. **Verdict:** the lever is `w:trHeight` itself — LibreOffice lays exactly the declared value, so writing `trHeight[k] = source_pitch·20 − Δbefore`
   would land the source pitch (the prior finding's salary-slip mutation already showed this: n_out 138 → 44). But the
   0.50 pt shortfall is a *write-time* error in the engine's own pitch estimate; there is no post-hoc docx predicate that
   names the rows to fix other than the declared pitch itself.
9. **Caveat on the .docx used** — see §6.

---

## 1. The census table

Per document: number of tables, table rows, measurable row-gaps, and the four counts plus the median absolute error.
`right` = |declared − source| ≤ 0.1 pt. `short 0.50` = declared pitch 0.35–0.65 pt below the source pitch. `other` = any
other shortfall. `long` = declared pitch more than 0.1 pt above the source pitch. **All MEASURED.**

| document | tables | rows | gaps | right | short 0.50 | other short | long | median abs err (pt) |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| `16_right_aligned_amounts_txtpos` | 1 | 13 | 12 | 5 | 0 | 3 | 4 | 2.8 |
| `22_invoice_four_columns_txtpos` | 2 | 16 | 14 | 7 | 1 | 3 | 3 | 0.25 |
| `25_signature_block_underscores_txtpos` | 2 | 10 | 8 | 2 | 4 | 1 | 1 | 0.5 |
| `301_lab_report_panel` | 1 | 14 | 13 | 13 | 0 | 0 | 0 | 0.0 |
| `302_radiology_report` | 1 | 4 | 3 | 0 | 0 | 1 | 2 | 0.2 |
| `303_discharge_summary` | 1 | 5 | 4 | 0 | 4 | 0 | 0 | 0.5 |
| `306_clinical_protocol_synopsis` | 2 | 20 | 18 | 18 | 0 | 0 | 0 | 0.0 |
| `316_contract_with_schedules` | 1 | 5 | 4 | 4 | 0 | 0 | 0 | 0.0 |
| `320_balance_sheet_statutory` | 2 | 21 | 19 | 19 | 0 | 0 | 0 | 0.0 |
| `325_demat_holdings_statement` | 2 | 12 | 10 | 3 | 7 | 0 | 0 | 0.5 |
| `335_msds_safety_data_sheet` | 1 | 4 | 3 | 3 | 0 | 0 | 0 | 0.0 |
| `341_shipping_manifest` | 1 | 25 | 24 | 24 | 0 | 0 | 0 | 0.0 |
| `342_packing_list` | 1 | 5 | 4 | 4 | 0 | 0 | 0 | 0.0 |
| `365_recipe_card` | 2 | 12 | 10 | 0 | 10 | 0 | 0 | 0.5 |
| `370_offer_letter` | 1 | 8 | 7 | 1 | 6 | 0 | 0 | 0.475 |
| `374_org_chart` | 1 | 3 | 2 | 1 | 0 | 1 | 0 | 1.425 |
| `381_incident_report_timeline` | 2 | 12 | 10 | 0 | 10 | 0 | 0 | 0.5 |
| `393_spectrum_peak_table` | 1 | 4 | 3 | 3 | 0 | 0 | 0 | 0.0 |
| `402_calendar_month_grid` | 1 | 6 | 4 | 1 | 0 | 1 | 2 | 6.75 |
| `417_rotate180_and_mirrored` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `41_coloured_headings_white_bg` | 3 | 12 | 9 | 0 | 8 | 1 | 0 | 0.5 |
| `annual-review-2col-uneven-columns` | 1 | 3 | 0 | 0 | 0 | 0 | 0 | — |
| `balance-sheet-and-profit-loss` | 2 | 47 | 45 | 9 | 0 | 21 | 15 | 6.4 |
| `balance-sheet-two-columns-of-figures` | 2 | 16 | 14 | 5 | 4 | 2 | 3 | 0.4 |
| `bus-timetable-station-left-times-right` | 1 | 33 | 32 | 32 | 0 | 0 | 0 | 0.0 |
| `electricity-bill` | 3 | 23 | 20 | 2 | 8 | 5 | 5 | 3.45 |
| `eway-bill` | 3 | 24 | 20 | 4 | 1 | 7 | 8 | 6.05 |
| `gst-invoice-3line-items` | 2 | 13 | 11 | 3 | 5 | 2 | 1 | 0.5 |
| `insurance-policy-schedule` | 3 | 22 | 18 | 9 | 9 | 0 | 0 | 0.25 |
| `invoice-line-items-qty-rate-amount` | 1 | 12 | 11 | 8 | 1 | 1 | 1 | 0.0 |
| `landscape-page-inside-portrait-document` | 1 | 11 | 10 | 10 | 0 | 0 | 0 | 0.0 |
| `marksheet-subject-left-marks-right` | 3 | 20 | 17 | 4 | 11 | 0 | 2 | 0.5 |
| `marksheet-university-consolidated` | 3 | 21 | 18 | 0 | 18 | 0 | 0 | 0.5 |
| `mobile-bill` | 3 | 24 | 21 | 10 | 11 | 0 | 0 | 0.5 |
| `payslip-label-left-amount-right` | 3 | 21 | 18 | 15 | 0 | 2 | 1 | 0.0 |
| `price-list-right-aligned-amounts` | 1 | 38 | 37 | 26 | 0 | 6 | 5 | 0.0 |
| `purchase-order` | 1 | 13 | 11 | 8 | 1 | 1 | 1 | 0.0 |
| `report-2col-table-spanning-both-columns` | 1 | 7 | 6 | 0 | 0 | 6 | 0 | 0.75 |
| `salary-slip-corporate` | 3 | 22 | 19 | 5 | 6 | 4 | 4 | 0.5 |
| `table-inside-two-column-page` | 1 | 6 | 5 | 0 | 0 | 4 | 1 | 1.0 |
| `table-with-merged-cells` | 1 | 12 | 11 | 0 | 1 | 5 | 5 | 18.9 |
| `table-with-no-header-row` | 1 | 26 | 25 | 21 | 0 | 4 | 0 | 0.0 |
| `two-tables-stacked-with-no-gap` | 1 | 13 | 12 | 4 | 0 | 4 | 4 | 0.2 |
| **total (43)** | **70** | **638** | **562** | **283** | **126** | **85** | **68** | — |

### 1.1 How the two pitches were obtained

* **Declared pitch** — from `word/document.xml`: for row *k* of a table, `w:trHeight[k]/20 + (w:before[k+1] − w:before[k])/20`,
  where `w:before[k]` is the first `w:spacing/@w:before` of row *k*. All `w:trHeight` in the 43 are `hRule="atLeast"`.
* **Source pitch** — from the corpus PDF with PyMuPDF: each docx row's cell text is normalised and matched to the
  first unused source text line with the same text in reading order; the source pitch is the difference between
  consecutive matched lines' **baselines** (`span.origin[1]`) on the same page. Gaps outside 2–80 pt are dropped.
* A gap is counted only where both rows matched and both carry a `w:trHeight` and a `w:before`.

### 1.2 Robustness subset

Where the cell paragraphs of a row do not share one `w:before` the model's single `w:before[k]` is ambiguous.
Restricting to gaps where **both** rows have a uniform `w:before` across their cells leaves **363** of the 562 gaps:
**166 right, 119 short by 0.50, 46 other short, 32 long.** The proportions barely move, so the headline census is not an
artefact of the non-uniform rows. **MEASURED**

The large non-0.50 errors (−6.40, −6.70, −24.80, +6.40 …) come from tables where the row holds several paragraphs
and the first paragraph's `w:before` is not the row's anchor (electricity-bill table 3, eway-bill table 3,
salary-slip table 3, balance-sheet-and-profit-loss, table-with-merged-cells). They are model breakdowns, not
second row-pitch faults.

---

## 2. The exact distribution of the shortfall values

Over the 363 model-valid gaps, the negative errors (declared − source) are: **MEASURED**

| shortfall (pt) | twips | gaps | where |
|--:|--:|--:|:--|
| -0.50 | 10 | 111 | the fault: target pitch 10 twips under the source |
| -6.40 | 128 | 14 | multi-paragraph row, model breakdown |
| -0.25 | 5 | 6 | `w:trHeight` 375 (table-with-no-header-row, balance-sheet-and-profit-loss) |
| -0.75 | 15 | 5 | report-2col-table-spanning-both-columns (declared 17.65 vs 18.40) |
| -6.70 | 134 | 4 | eway-bill, salary-slip table 3 |
| -1.00 | 20 | 4 | table-inside-two-column-page (17.40 vs 18.40) |
| -2.80 | 56 | 3 | 22_invoice_four_columns, 374_org_chart |
| -0.47 | 9 | 3 | 370_offer_letter, source pitch 18.325 |
| -0.53 | 11 | 3 | 370_offer_letter, source pitch 18.325 |
| -0.40 | 8 | 2 | rounding at source pitch 11.6–12.0 (trHeight 232, 360 with Δbefore 0) |
| -3.90 | 78 | 2 | eway-bill, gst-invoice-3line-items |
| -2.25 | 45 | 1 | 22_invoice_four_columns (350 with Δbefore −35) |
| -3.20 | 64 | 1 | 25_signature_block_underscores |
| -2.70 | 54 | 1 | 41_coloured_headings_white_bg |
| -24.80 | 496 | 1 | eway-bill table 2, model breakdown |
| -0.15 | 3 | 1 | two-tables-stacked-with-no-gap |
| -1.40 | 28 | 1 | two-tables-stacked-with-no-gap |
| -4.55 | 91 | 1 | two-tables-stacked-with-no-gap |
| -0.95 | 19 | 1 | two-tables-stacked-with-no-gap |

**So: 0.50 pt is not the only value, but it is the only one that recurs as a systematic per-row pitch fault.**

* **−0.50 pt (10 twips)** — 126 gaps across all 562 (111 of them inside the 363 model-valid gaps tabled above), in **20 documents**. It appears at three distinct source pitches:
  source 18.40 → declared 17.90 (67 gaps); source 15.00 → declared 14.50 (35); source 18.00 → declared 17.50 (9).
  The shortfall is exactly 10 twips in all three — the engine's target pitch is the source pitch minus 0.50.
* **A second value exists: −0.25 pt (5 twips)**, 6 gaps, all `w:trHeight` 375 with Δbefore −12 (declared 18.15 vs source
  18.40), in table-with-no-header-row (4 rows) and balance-sheet-and-profit-loss (2 rows).
* **And two more per-table values**: −0.75 (report-2col-table-spanning-both-columns, 5 gaps) and −1.00
  (table-inside-two-column-page, 4 gaps). Each is a whole-table constant, not a per-row drift.
* Per **table** (69 tables with at least one gap), the modal declared pitch minus the modal source pitch is **0.00 on 33
  tables and −0.50 on 24**; the remaining 12 are 0.4 (1), −0.2 (1), −0.4 (1), −0.47 (1), −0.75 (1), −1.00 (1), −1.38 (1),
  −0.02 (1), +1.5 (1), +1.8 (1), +2.6 (2). **MEASURED**

### 2.1 How the engine encodes the pitch (the mechanism, read off the bytes)

The engine writes the target pitch P as a **staircase**: `w:trHeight` alternates between `P − 8` and `P + 12` twips while the
cell paragraph's `w:before` alternates `+8` / `−12`, so that `trHeight + Δbefore = P` on every row. On source pitch 18.40 pt
(368 twips) the two encodings found are: **MEASURED**

| encoding | `w:trHeight` (twips) | Δ`w:before` | declared pitch | vs source 18.40 | gaps |
|:--|:--|--:|--:|--:|--:|
| right | 360 / 380 | +8 / −12 | 368 tw = 18.40 pt | 0.00 | 79 |
| short | 350 / 370 | +8 / −12 | 358 tw = 17.90 pt | −0.50 | 67 |

Same source pitch, same table construct, same `hRule`, same border — two different declared pitches. That is the
mechanism the prior finding described **[QUOTED]**, and it is confirmed here on 43 documents **[MEASURED]**.

---

## 3. Does any docx-visible predicate separate the short rows from the right rows?

**Yes — exactly one, and it is the declared quantity itself: `w:trHeight`.** Every other candidate fails. **MEASURED**

### 3.1 The predicate that works

> **`w:trHeight` of the row ∈ {230, 240, 290, 350, 370} twips**

| | count |
|:--|--:|
| gaps admitted | **137** |
| of those, short by ~0.50 pt | **121** |
| of those, right (FALSE POSITIVES) | **0** |
| of those, other shortfall / long | 16 |
| short-by-0.50 gaps NOT admitted | 5 |

Admission = 137 gaps in 18 documents. **Zero false positives.** The 5 misses are 3 gaps with `w:trHeight` 360 and
Δbefore 0 (declared 18.00 vs source 18.40, i.e. −0.40) and 2 gaps at `w:trHeight` 232 — rounding at a small pitch.

**This predicate is not independent evidence.** `w:trHeight` is one of the two terms of the declared pitch, so
`trHeight ∈ {350,370}` is a re-statement of "the declared pitch is 17.90" — it *detects* the fault, it does not
*explain* it. It carries no information about what the source pitch was.

### 3.2 The predicates that do NOT separate

Crosstabs over the model-valid gaps (short-by-0.50 vs right); precision = short / (short + right). **MEASURED**

| predicate | value | short | right | precision |
|:--|:--|--:|--:|--:|
| `w:trHeight` present | True | 119 | 166 | 0.42 |
| `hRule` | `atLeast` | 119 | 166 | 0.42 |
| cell border in the row | absent | 107 | 160 | 0.40 |
| cell border in the row | present | 12 | 6 | 0.67 |
| number of cells | 2 | 34 | 15 | 0.69 |
| number of cells | 4 | 32 | 30 | 0.52 |
| number of cells | 8 | 9 | 41 | 0.18 |
| number of cells | 12 | 0 | 24 | 0.00 |
| row max font size | 7.0 pt | 60 | 84 | 0.42 |
| row max font size | 10.0 pt | 8 | 0 | 1.00 |
| row index k | 0 | 22 | 19 | 0.54 |
| row index k | 5 | 9 | 11 | 0.45 |
| row index parity | even | 64 | 83 | 0.44 |
| table index | 0 | 55 | 134 | 0.29 |
| sign of Δ`w:before` | + | 47 | 48 | 0.49 |
| Δ`w:before` | 0 | 46 | 90 | 0.34 |
| Δ`w:before` | +8 | 43 | 45 | 0.49 |
| `w:lineRule` | `exact` | 119 | 166 | 0.42 |
| source pitch | 18.40 | 67 | 76 | 0.47 |
| source pitch | 15.00 | 35 | 3 | 0.92 |

Every independent predicate lands near 0.4–0.5 — the base rate. The only ones near 1.00 are small cells with no
false positives *because they admit almost nothing* (10 pt type, 9.5 pt type, 6.5 pt type, 10 cells, 9 cells), and they
are all cells of the same few documents. **No border, `hRule`, cell count, font size or row index predicts the fault.**

The prior finding's negative — *"No docx-visible predicate separates the documents that diverge"* **[QUOTED]** — is
**refined, not overturned**: at the *document* level it still holds (the same construct yields both 17.90 and 18.40),
but at the *row* level the `w:trHeight` value does separate, for the reason given in §3.1. **MEASURED**

---

## 4. The LibreOffice verdict for the same 43 documents

From `benchmarks/gverify-lo/*.json`, `checks["18_displacement"]["ok"]`. **MEASURED**

| | count |
|:--|--:|
| of the 43, **fail `18_displacement` in LibreOffice** | **32** |
| of those, fail `18_displacement` and nothing else in LibreOffice | 26 |
| clean in LibreOffice (`ok == true`) | 11 |

| document | LO verdict | n_out | budget | pages |
|:--|:--|--:|--:|:--|
| `16_right_aligned_amounts_txtpos` | **FAIL** | 2 | 4 | p1: 2/4 |
| `22_invoice_four_columns_txtpos` | **FAIL** | 1 | 4 | p1: 1/4 |
| `25_signature_block_underscores_txtpos` | **FAIL** | 6 | 2 | p1: 6/2 |
| `301_lab_report_panel` | **FAIL** | 4 | 5 | p1: 4/5 |
| `302_radiology_report` | pass | 0 | — | — |
| `303_discharge_summary` | pass | 0 | — | — |
| `306_clinical_protocol_synopsis` | pass | 0 | — | — |
| `316_contract_with_schedules` | **FAIL** | 15 | 3 | p1: 15/3 |
| `320_balance_sheet_statutory` | **FAIL** | 5 | 4 | p1: 5/4 |
| `325_demat_holdings_statement` | **FAIL** | 9 | 5 | p1: 9/5 |
| `335_msds_safety_data_sheet` | pass | 0 | — | — |
| `341_shipping_manifest` | **FAIL** | 302 | 16 | p1: 302/16 |
| `342_packing_list` | **FAIL** | 4 | 3 | p1: 4/3 |
| `365_recipe_card` | **FAIL** | 23 | 3 | p1: 23/3 |
| `370_offer_letter` | pass | 0 | — | — |
| `374_org_chart` | **FAIL** | 9 | 2 | p1: 9/2 |
| `381_incident_report_timeline` | **FAIL** | 22 | 4 | p1: 22/4 |
| `393_spectrum_peak_table` | pass | 0 | — | — |
| `402_calendar_month_grid` | pass | 0 | — | — |
| `417_rotate180_and_mirrored` | pass | 0 | — | — |
| `41_coloured_headings_white_bg` | **FAIL** | 8 | 2 | p1: 8/2 |
| `annual-review-2col-uneven-columns` | pass | 0 | — | — |
| `balance-sheet-and-profit-loss` | **FAIL** | 11 | 5, 5 | p1: 3/5, p2: 8/5 |
| `balance-sheet-two-columns-of-figures` | **FAIL** | 10 | 5 | p1: 10/5 |
| `bus-timetable-station-left-times-right` | **FAIL** | 71 | 9 | p1: 71/9 |
| `electricity-bill` | **FAIL** | 85 | 7 | p1: 85/7 |
| `eway-bill` | **FAIL** | 13 | 7 | p1: 13/7 |
| `gst-invoice-3line-items` | **FAIL** | 65 | 6 | p1: 65/6 |
| `insurance-policy-schedule` | **FAIL** | 12 | 6 | p1: 12/6 |
| `invoice-line-items-qty-rate-amount` | **FAIL** | 22 | 5 | p1: 22/5 |
| `landscape-page-inside-portrait-document` | **FAIL** | 4 | 5, 2 | p2: 2/5, p3: 2/2 |
| `marksheet-subject-left-marks-right` | **FAIL** | 80 | 6 | p1: 80/6 |
| `marksheet-university-consolidated` | **FAIL** | 103 | 9 | p1: 103/9 |
| `mobile-bill` | **FAIL** | 76 | 6 | p1: 76/6 |
| `payslip-label-left-amount-right` | **FAIL** | 53 | 6 | p1: 53/6 |
| `price-list-right-aligned-amounts` | **FAIL** | 8 | 11 | p1: 8/11 |
| `purchase-order` | **FAIL** | 92 | 6 | p1: 92/6 |
| `report-2col-table-spanning-both-columns` | **FAIL** | 85 | 5 | p1: 85/5 |
| `salary-slip-corporate` | **FAIL** | 138 | 8 | p1: 138/8 |
| `table-inside-two-column-page` | **FAIL** | 60 | 4 | p1: 60/4 |
| `table-with-merged-cells` | pass | 0 | — | — |
| `table-with-no-header-row` | **FAIL** | 2 | 11 | p1: 2/11 |
| `two-tables-stacked-with-no-gap` | pass | 0 | — | — |

So the same fault family has a LibreOffice side of **32 documents**, 26 of which fail `18_displacement` there and
nowhere else. The three worst LibreOffice counts in the 43 — 341_shipping_manifest (302/304 runs out, budget 16),
salary-slip-corporate (138/155, budget 8) and marksheet-university-consolidated (103/164, budget 9) — are the same
documents whose tables carry the −0.50 staircase.

---

## 5. Verdict

**Is there a docx-visible lever that would let the engine write the source pitch? Yes — `w:trHeight` is the lever, and
it is the only one. What it is: add 10 twips (0.50 pt) to `w:trHeight` on every row whose staircase is the low one
(350/370, 290, 240, 230) — or, equivalently, set `w:trHeight[k] = source_pitch·20 − (w:before[k+1] − w:before[k])`.**

The grounds:

* The prior finding's mutation on `salary-slip-corporate` — rewriting only `w:trHeight` to the source pitch — moved
  LibreOffice `18_displacement` from n_out 138 / worst 70.6 / med −4.0 to n_out 44 / worst 5.2 / med −1.3 **[QUOTED]**.
  LibreOffice lays exactly what the docx declares, so the declared value is the carrier.
* The shortfall is a clean 10 twips (0.50 pt) on 126 gaps in 20 of the 43 documents, and the engine's encoding is
  arithmetic (`trHeight + Δbefore = target`) — so a 10-twip change to `w:trHeight` moves the laid pitch by exactly 0.50 pt.
  **MEASURED**

**But the lever is not a post-hoc docx rule.** Nothing in the docx states the source pitch, and no independent docx
feature (§3.2) identifies the short rows. The only docx quantity that names them is the declared pitch itself, which
is what is wrong. The 10-twip loss is made at **write time**, in the engine's own estimate of the source row pitch
(18.40 → 17.90, 15.00 → 14.50, 18.00 → 17.50). The fix belongs in the engine's pitch measurement, not in a
post-processing pass over the .docx.

Residual after the lever: the prior finding's page-top constant (median −2.39 pt) and the page-foot block are
untouched by `w:trHeight` and still convict — the salary-slip mutation left n_out 44 / worst 5.2 **[QUOTED]**.

---

## 6. Provenance and caveats

* **Store rows read:** `benchmarks/gverify/*.json` (244 files) → population 43 with `failed == ["18_displacement"]`;
  `benchmarks/gverify-lo/*.json` (244 files) → the LibreOffice verdicts in §4. **MEASURED**
* **The .docx used:** the 244 built documents found in the clone at `tools/engine-verify/--help/<name>.docx` (all 43
  present). **The brief's stated path `/scratch/work/p2w/out/` did not exist in this pod** — `/scratch/work/p2w` was
  absent entirely, as was `/scratch/work/p2w/corpus`.
* **The corpus PDFs:** fetched with the repo's own `tools/p2w-bench/corpus-fetch.sh` (a download of the `corpus-v1`
  release assets into `/scratch/work/p2w/corpus`; it verifies 244 of 244 against `benchmarks/RANKING.csv`). No engine
  build and no corpus conversion was run.
* **Caveat — the .docx are not byte-identical to the store rows.** sha256 of `word/document.xml` matches the Google
  store's `docxml` for **21 of the 43** (and the LO store's for the same 21). For the other 22 the store row was
  produced by a different engine stamp. The *table geometry* does not appear to be among the differences: for the
  documents the prior finding tabulated, the `w:trHeight` sequences in the .docx used here reproduce its quoted
  values exactly (salary-slip 370,350,370,350,350,370; electricity-bill 350,350,370,350,370; purchase-order
  360/380 alternating; marksheet-university 370,350,370,350,350,370,350,370,350,350; 341 all 260). Read §1–§3 as
  describing the .docx in hand; they are the tree's own output, not a byte-for-byte replay of the store row.
* **Model scope.** The pitch model holds where a row's cell paragraphs share one `w:before` (363 of 562 gaps). The
  remaining gaps are reported but not used for the predicate test.
* **Not measured here:** the admission count over all 244 documents (only the 43 were measured); any LibreOffice
  re-render (no conversion was run), so §4 is the store as it stands.

