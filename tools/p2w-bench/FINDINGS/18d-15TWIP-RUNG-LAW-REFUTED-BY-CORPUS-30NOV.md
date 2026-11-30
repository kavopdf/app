# RUNG-LAW TEST — does `pitch mod 15 == 0` predict a pass on `18_displacement`?

**Subject:** kavopdf `app` @ `f4ce54f257d15f1c` (shallow clone, read-only). **Date:** 30 Nov 2026.

## 1. Verdict

**REFUTED.** `pitch mod 15 == 0` does not predict a pass on `18_displacement`. On the committed store it is
*worse than guessing "fail" for every document*: 75/139 = 54.0% accuracy against a
69.8% base rate, with 41 false positives. Fisher exact on the 2x2 gives p = 0.85 — no association.
Both worked examples in the claim are wrong on the committed data, and one of them is wrong in both
directions at once (see §4).

## 2. What was measured, and from where

| datum | file | notes |
|---|---|---|
| pass/fail of `18_displacement` in Google | `benchmarks/gverify/<doc>.json` -> `failed[]` | 214 files; 213 measured on one engine (`f4ce54f257d15f1c`, 29 Nov). **This is the measurement store** |
| table row pitch, in pt | `benchmarks/DISP-TABLE.csv` -> `declared_row_pt` | documented in `tools/p2w-bench/FINDINGS/18-DISPLACEMENT-CENSUS-26-SOLO-ROW-HEIGHT-29NOV-agent.md` §3 as *"the page's own row pitch"*; twips = pt x 20 |
| number of table rows | `benchmarks/DISP-TABLE.csv` -> `docx_table_rows` | |

No `.docx` is committed anywhere in the repo (`find . -name '*.docx'` -> 0 files), so the pitch cannot be
re-read from `w:trHeight` directly. `DISP-TABLE.csv` is the only committed pitch measurement, and it carries
**one pitch per document** — documents with mixed row pitches are not representable in it.

Joining the two stores on document name: **139 documents** have both a measured `18` result and a pitch.
67 documents were measured but carry no pitch (no table); 8 store entries are
`page_count_refused` and carry no check result, so they are excluded rather than counted as passes.

**Staleness caveat, stated up front:** `DISP-TABLE.csv`'s own `google_fail_18` column disagrees with the
`gverify` store on **47 of 213** documents. The store is the later, per-document measurement (29 Nov),
so the store is used as ground truth throughout. §7 re-runs the test on the stale CSV column as a check —
the verdict does not change (it gets worse).

## 3. The contingency table

Prediction under test: **PASS iff `pitch_tw mod 15 == 0`**, FAIL otherwise.

| | actually PASS | actually FAIL | total |
|---|---:|---:|---:|
| **predicted PASS** (`mod 15 == 0`) | **19** | **41** | 60 |
| **predicted FAIL** (`mod 15 != 0`) | **23** | **56** | 79 |
| total | 42 | 97 | 139 |

### Confusion matrix

| cell | count | meaning |
|---|---:|---|
| **true positives** | 19 | predicted pass, passed |
| **false positives** | 41 | predicted pass, **failed** — the claim's refutations |
| **true negatives** | 56 | predicted fail, failed |
| **false negatives** | 23 | predicted fail, **passed** |

- Accuracy **54.0%**; sensitivity (pass caught) **45.2%**; specificity (fail caught) **57.7%**.
- Base rate: 97/139 = **69.8%** fail. A constant "FAIL" predictor scores **69.8%** and beats the law.
- Within the `mod 15 == 0` group the fail rate is **41/60 = 68.3%**;
  within the `mod 15 != 0` group it is **56/79 = 70.9%**. The two groups are indistinguishable.

Fail rate by residue, showing there is no monotone or banded structure to be found:

| `pitch_tw mod 15` | documents | failed | fail rate |
|---:|---:|---:|---:|
| 0 | 60 | 41 | 68% |
| 1 | 1 | 0 | 0% |
| 2 | 5 | 1 | 20% |
| 3 | 2 | 1 | 50% |
| 4 | 2 | 0 | 0% |
| 5 | 20 | 18 | 90% |
| 6 | 2 | 2 | 100% |
| 7 | 2 | 1 | 50% |
| 8 | 2 | 1 | 50% |
| 9 | 1 | 1 | 100% |
| 10 | 34 | 26 | 76% |
| 11 | 2 | 1 | 50% |
| 12 | 3 | 2 | 67% |
| 13 | 3 | 2 | 67% |

Residue 0 fails at the base rate. Residues 1 and 4 never fail, residue 5 fails 90% of the time, residue 10
fails 76% — and residues 5 and 10 are the ones the claim says must fail, which is why they lift the
"predicted FAIL" column to a respectable-looking true-negative count. That column is doing no work: it is
a restatement of the base rate on a skewed sample.

## 4. The claim's own worked examples are wrong

| claim says | committed store says |
|---|---|
| `303_discharge_summary`, pitch **300 tw**, `300 mod 15 = 0`, **passes 47/47** | pitch 300 tw confirmed (`declared_row_pt` 15.0). `gverify/303_discharge_summary.json`: **46/47, FAILS `18_displacement`**, med_dy +0.9, worst 3.1, bad page [0]. It passes 47/47 **only after an unlanded, reverted patch** (`f91d932a078993fe`) documented in `FINDINGS/18-DISPLACEMENT-RULED-PERROW-BORDER-29NOV.md` — and that patch's mechanism is *declare the row net of its own rule and fill the cell*, not a pitch residue |
| `314_tender_rfp_boq`, pitch **320 tw**, `320 mod 15 = 5`, residual −0.25 pt/row, **fails** | pitch is **300 tw**, not 320 (`declared_row_pt` 15.0), so `mod 15 = 0`, not 5. It **PASSES** `18_displacement` (44/47; fails `42_justification_edges`, `60_text_column_right_edge`, `63_table_rows`) |

So example 1 has the outcome backwards, and example 2 has the *pitch* backwards. The two documents the
claim offers as a clean contrast have **the same pitch and the same residue** and land on **opposite
outcomes** — that is the single strongest refutation, and it needs no statistics:

| document | pitch | `mod 15` | `18_displacement` |
|---|---:|---:|---|
| `303_discharge_summary` | 15.00 pt = 300 tw | 0 | **FAIL** |
| `314_tender_rfp_boq` | 15.00 pt = 300 tw | 0 | **PASS** |

A second natural pair cuts the other way, on the pitch the claim says must fail:

| document | pitch | `mod 15` | rows | `18_displacement` | med_dy | worst_dy |
|---|---:|---:|---:|---|---:|---:|
| `342_packing_list` | 16.00 pt = 320 tw | 5 | 5 | **FAIL** | 0.4 | 3.0 |
| `305_vaccination_certificate` | 16.00 pt = 320 tw | 5 | 4 | **PASS** | 0.2 | 1.8 |

Both are 320 tw. One fails, one passes. `305_vaccination_certificate` is a direct counter-example to the
claim's second worked example at the exact pitch it names.

## 5. Every counter-example, named

### 5a. False positives — predicted PASS (`mod 15 == 0`), actually FAIL (41 documents)

| document | pitch pt | pitch tw | `mod 15` | rows | `18` | med_dy | worst_dy |
|---|---:|---:|---:|---:|---|---:|---:|
| `25_signature_block_underscores_txtpos` | 15.00 | 300 | 0 | 10 | FAIL | -1.3 | 15.0 |
| `301_lab_report_panel` | 15.00 | 300 | 0 | 14 | FAIL | 1.6 | 8.8 |
| `303_discharge_summary` | 15.00 | 300 | 0 | 5 | FAIL | 0.9 | 3.1 |
| `325_demat_holdings_statement` | 15.00 | 300 | 0 | 12 | FAIL | 2.2 | 7.9 |
| `326_itr_computation` | 15.00 | 300 | 0 | 16 | FAIL | 3.9 | 6.7 |
| `330_cad_drawing_sheet` | 15.00 | 300 | 0 | 12 | FAIL | -30.9 | 82.6 |
| `332_bom_on_drawing` | 15.00 | 300 | 0 | 7 | FAIL | -6.5 | 6.5 |
| `340_bill_of_lading` | 15.00 | 300 | 0 | 3 | FAIL | -4.2 | 5.6 |
| `344_customs_declaration` | 15.00 | 300 | 0 | 9 | FAIL | -3.8 | 4.4 |
| `381_incident_report_timeline` | 15.00 | 300 | 0 | 12 | FAIL | 3.5 | 8.0 |
| `40_devanagari_shaping_font` | 15.00 | 300 | 0 | 7 | FAIL | 0.8 | 3.5 |
| `76_devanagari_table` | 15.00 | 300 | 0 | 6 | FAIL | 6.0 | 8.7 |
| `04_stamp_180deg_upside_down` | 18.00 | 360 | 0 | 9 | FAIL | -4.4 | 6.3 |
| `07_stamp_over_table` | 18.00 | 360 | 0 | 12 | FAIL | -4.0 | 4.3 |
| `10_stamp_as_image` | 18.00 | 360 | 0 | 7 | FAIL | -1.8 | 3.1 |
| `14_stamp_chars_positioned_td` | 18.00 | 360 | 0 | 7 | FAIL | -3.0 | 4.2 |
| `30_mixed_font_sizes_one_baseline_txtpos` | 18.00 | 360 | 0 | 6 | FAIL | 2.3 | 4.2 |
| `318_court_summons_form` | 18.00 | 360 | 0 | 3 | FAIL | -2.1 | 2.6 |
| `343_air_waybill` | 18.00 | 360 | 0 | 2 | FAIL | 0.5 | 3.2 |
| `38_faux_bold_italic_synthesised` | 18.00 | 360 | 0 | 5 | FAIL | -3.8 | 4.7 |
| `56_table_indented_from_margin` | 18.00 | 360 | 0 | 9 | FAIL | -10.5 | 118.5 |
| `59_landscape_mixed_portrait` | 18.00 | 360 | 0 | 6 | FAIL | -4.1 | 6.0 |
| `71_invoice_space_aligned_no_rules` | 18.00 | 360 | 0 | 14 | FAIL | 1.1 | 6.7 |
| `admit-card` | 18.00 | 360 | 0 | 11 | FAIL | 1.7 | 3.8 |
| `balance-sheet-and-profit-loss` | 18.00 | 360 | 0 | 47 | FAIL | -15.9 | 160.0 |
| `bank-statement-5-pages` | 18.00 | 360 | 0 | 125 | FAIL | -54.1 | 350.0 |
| `boq-tender-bill-of-quantities` | 18.00 | 360 | 0 | 26 | FAIL | 0.8 | 4.5 |
| `delivery-challan` | 18.00 | 360 | 0 | 8 | FAIL | 0.7 | 2.8 |
| `eway-bill` | 18.00 | 360 | 0 | 24 | FAIL | -3.4 | 5.2 |
| `form16-part-b` | 18.00 | 360 | 0 | 31 | FAIL | -0.7 | 160.0 |
| `gst-invoice-3line-items` | 18.00 | 360 | 0 | 13 | FAIL | -2.5 | 3.5 |
| `gst-invoice-multipage-item-table` | 18.00 | 360 | 0 | 42 | FAIL | -52.2 | 164.6 |
| `landscape-page-inside-portrait-document` | 18.00 | 360 | 0 | 11 | FAIL | -1.6 | 3.1 |
| `marksheet-university-consolidated` | 18.00 | 360 | 0 | 21 | FAIL | -0.6 | 2.6 |
| `mutual-fund-statement` | 18.00 | 360 | 0 | 31 | FAIL | 0.2 | 123.0 |
| `property-tax-receipt` | 18.00 | 360 | 0 | 21 | FAIL | 0.1 | 2.9 |
| `salary-slip-corporate` | 18.00 | 360 | 0 | 22 | FAIL | 0.3 | 4.8 |
| `table-across-page-break-repeated-header` | 18.00 | 360 | 0 | 45 | FAIL | -38.4 | 399.6 |
| `table-with-no-header-row` | 18.00 | 360 | 0 | 26 | FAIL | 0.7 | 4.0 |
| `two-tables-stacked-with-no-gap` | 18.00 | 360 | 0 | 13 | FAIL | -1.2 | 2.9 |
| `very-long-single-column-table` | 18.00 | 360 | 0 | 99 | FAIL | -3.0 | 650.5 |

### 5b. False negatives — predicted FAIL (`mod 15 != 0`), actually pass (23 documents)

| document | pitch pt | pitch tw | `mod 15` | rows | `18` | med_dy | worst_dy |
|---|---:|---:|---:|---:|---|---:|---:|
| `302_radiology_report` | 10.32 | 206 | 11 | 4 | pass | -2.2 | 2.6 |
| `383_api_docs_page` | 14.00 | 280 | 10 | 13 | pass | 0.3 | 2.2 |
| `305_vaccination_certificate` | 16.00 | 320 | 5 | 4 | pass | 0.2 | 1.8 |
| `bus-timetable-station-left-times-right` | 16.40 | 328 | 13 | 33 | pass | 1.1 | 3.0 |
| `01_stamp_rotated_15deg_upright` | 17.00 | 340 | 10 | 9 | pass | 0.6 | 3.3 |
| `74_balance_sheet_indented_subitems` | 17.00 | 340 | 10 | 10 | pass | 0.6 | 2.5 |
| `316_contract_with_schedules` | 17.60 | 352 | 7 | 5 | pass | 0.7 | 2.6 |
| `33_sans_nondefault_body` | 19.00 | 380 | 5 | 6 | pass | -2.2 | 3.0 |
| `36_embedded_subset_font` | 20.00 | 400 | 10 | 7 | pass | 0.0 | 3.2 |
| `50_invoice_coloured_total_row` | 20.00 | 400 | 10 | 10 | pass | -1.9 | 2.9 |
| `402_calendar_month_grid` | 62.00 | 1240 | 10 | 6 | pass | 0.7 | 2.2 |
| `39_small_caps_letter_spacing` | 72.10 | 1442 | 2 | 1 | pass | 1.0 | 1.7 |
| `27_two_column_left_short_txtpos` | 89.33 | 1787 | 2 | 4 | pass | 0.3 | 0.7 |
| `55_sidebar_box_beside_body` | 106.60 | 2132 | 2 | 3 | pass | 0.7 | 1.1 |
| `315_gazette_notification` | 141.15 | 2823 | 3 | 1 | pass | 0.8 | 1.3 |
| `54_two_column_body_full_width_header_footer` | 164.65 | 3293 | 8 | 1 | pass | 0.3 | 0.8 |
| `61_two_col_abstract_spanning` | 207.60 | 4152 | 12 | 1 | pass | 0.5 | 1.0 |
| `67_two_col_with_sidebar` | 222.97 | 4459 | 4 | 2 | pass | 0.1 | 0.2 |
| `361_product_catalogue_grid` | 240.50 | 4810 | 10 | 2 | pass | 0.4 | 0.6 |
| `annual-review-2col-uneven-columns` | 255.20 | 5104 | 4 | 3 | pass | 0.7 | 1.0 |
| `62_two_col_newsletter_pull_quote` | 322.55 | 6451 | 1 | 1 | pass | 1.3 | 2.9 |
| `20_numbered_list_separate_column_txtpos` | 403.25 | 8065 | 10 | 1 | pass | 0.5 | 0.9 |
| `product-catalogue-code-left-price-right` | 715.60 | 14312 | 2 | 1 | pass | 0.7 | 2.2 |

Read §5b with care: several of those pitches (403.25 pt, 715.60 pt, 322.55 pt) are plainly not row
pitches — they are the full height of a **single-row** table, recorded in the same column. That is a
defect in the pitch column, not evidence for the law, and §6 restricts to multi-row tables to be fair.

## 6. Restricting to documents where the law could plausibly apply

The law is about *rows*, so it deserves the best case the data can give it. Restricting to documents the
repo itself attributes to `table-row` (`attribution == table-row` in `DISP-TABLE.csv`), i.e. those whose
`18` failure is already known to be carried by table rows:

| | actually PASS | actually FAIL |
|---|---:|---:|
| predicted PASS | 13 | 24 |
| predicted FAIL | 5 | 32 |

n = 74, accuracy **60.8%**, and **24 of the 37** on-grid documents
still fail. The law does not improve on the restricted set; the false-positive list there includes
`303_discharge_summary`, `boq-tender-bill-of-quantities`, `gst-invoice-3line-items`, `salary-slip-corporate`,
`eway-bill`, `delivery-challan`, `admit-card`, `marksheet-university-consolidated`, `property-tax-receipt` and
more.

A tighter set (>= 3 rows and a pitch in the plausible 10-25 pt band): 115 documents, 87 fails, law accuracy
**56.5%** against a 75.7% base rate.

## 7. Robustness

| variant | accuracy | note |
|---|---:|---|
| store (`gverify`) + `DISP-TABLE` pitch, all 139 docs with a pitch | **54.0%** | primary result |
| `attribution == table-row` only (74 docs) | **60.8%** | best case for the law |
| >= 3 rows, pitch 10-25 pt (115 docs) | **56.5%** | best case for the law |
| `DISP-TABLE.csv`'s own (stale) `google_fail_18` column, 143 docs | **41.3%** | TP 14, FP 46, TN 45, FN 38 |

Every variant lands at or below the constant-"fail" baseline. The verdict is not an artefact of which
store column is used.

## 8. The competing explanations

Discrimination measured as AUC over the same 139 documents (97 fail), for structural predictors only —
`med_dy`/`worst_dy` are the *measurement* of the failure and using them would be circular:

| predictor | AUC | reading |
|---|---:|---|
| **number of table rows** (`docx_table_rows`) | **0.669** | the only predictor with real signal: more rows -> more likely to fail. Best single threshold `rows < 3` gives 74.1% accuracy (thr 3), against a 69.8% base rate |
| **total table height** (`rows x pitch`) | 0.466 | no signal; height in twips does not rank the outcomes |
| pitch itself (twips) | 0.302 | signal, but **inverted and confounded**: low AUC is driven by single-row documents, whose "pitch" is a whole-table height |
| `pitch_tw mod 15` (residue as an ordinal) | 0.541 | indistinguishable from chance (0.5) |

**Does row count or total table height predict better than `mod 15`? Row count does, modestly; total
table height does not.** Neither is a law — 74.1% against a 69.8% base rate is a weak prior, not a
mechanism, and it is confounded with page count and document size. What the data supports is the repo's own
statement that the failure is *cumulative flow past the table* (the larger the table, the more chances to
drift), not any single row's residue.

## 9. The claim's mechanism is also contradicted by the repo's own fitted law

The claim is a distortion of a real construct. `FINDINGS/18-DISPLACEMENT-RULED-PERROW-BORDER-29NOV.md` gives
the fitted Google law in twips:

    laid_r = 15 * round((w:trHeight_r + rule_r) / 15)

Three things differ from the claim:

1. **The rung is taken on `trHeight + rule`, not on the pitch.** The claim omits the row's rule, which is
   the whole reason a 300 tw declaration lays 315 tw in Google (20 rungs -> 21). `303` is the repo's own
   worked example of that: pitch on a rung, laid one rung off.
2. **It is nearest-rung, both signs** — `16_right_aligned_amounts_txtpos` declares 19.00 pt and Google lays
   18.75, a *negative* delta (`18-displacement-DOMINANT-SUBCAUSE-27NOV-agent.md` §R15). A nearest-rung
   function cannot make the sign of the error depend on whether the pitch divides 15.
3. **The residual does not accumulate.** The same file, on `320` (pitch 14.00 pt, off-grid): *"per-row
   rounding ramps +0.25 pt a row; carrying the remainder makes two rows at 14.25 then one at 13.50,
   averaging 14.00 with a running error under half a rung"* — and `18-displacement-RELAY-CENSUS-27NOV-relay.md`:
   *"The residue need not accumulate: each row picks its own rung, so a run of rows averages"* out. That is
   the exact clause the claim asserts and the repo asserts the opposite, with the numbers.

So the claim is refuted on three independent grounds: the data (no association, p = 0.85), the worked
examples (both misdescribed), and the repo's own fitted law (wrong variable, wrong sign behaviour, and an
explicit measured statement that the residue is bounded, not accumulating).

## 10. What would settle it beyond doubt, and what is missing

Committed data cannot do two things this claim needs:

- **The actual `w:trHeight` values.** No `.docx` is committed. `declared_row_pt` is one number per document;
  a document with mixed row pitches (a body table at 18 pt and a footer table at 15 pt) is collapsed to a
  single value, so "the pitch" is not always well defined. Re-deriving `w:trHeight` per row from the
  emitted files, then testing residue per *table* rather than per *document*, is the correct unit and is not
  possible from this repo as committed.
- **The laid height per row.** The test above is on the *declared* pitch. The claim is about the *laid*
  height landing on a rung. Only `med_dy`/`worst_dy` per document are committed, not per-row laid heights;
  a per-row probe (`probe-docx.sh` -> Drive -> `verify_google.py`) on a handful of rows at 300/305/310/315/320
  tw would settle the mechanism in one round trip. That was not run: it needs a JDK build and Drive, both
  out of scope here.

Neither gap can rescue the claim: the counter-examples in §4 and §5 are whole-document outcomes on a single
engine, and no per-row refinement changes which documents passed.

## 11. Verdict

**REFUTED** — `pitch mod 15 == 0` does not predict a pass on `18_displacement`: 19 true positives, 41 false
positives, 56 true negatives, 23 false negatives (54.0% accuracy against a 69.8% base rate, Fisher p = 0.85),
with `303_discharge_summary` (300 tw, `mod 15 = 0`, **fails**) and `314_tender_rfp_boq` (300 tw, `mod 15 = 0`,
**passes**) as the decisive pair, and `305_vaccination_certificate` (320 tw, `mod 15 = 5`, **passes**) breaking
the claim's own second example.
