# One-check-from-clean census — gverify store, 244 records

**Question.** Is `18_displacement` really the only failing check that has at least one document failing
*only* that check?

**Answer: yes.** Exactly one check id in the whole store has solo documents — `18_displacement`, with
**46** documents. Every other check id that ever fails has **0** solo documents.

Computed from `/scratch/input/solo18.zip` → `gverify/*.json` (244 records) with Python. Nothing in the
store was modified.

---

## 1. The census table (checks with solo count ≥ 1)

| rank | failing check id | documents failing ONLY this check |
|---:|---|---:|
| 1 | `18_displacement` | 46 |

**Checks with count ≥ 1: `18_displacement` only.**

## 2. Full census, all 35 check ids that appear in any `failed` list

Listed for completeness; every row except the first is zero.

| check id | solo count | check id | solo count | check id | solo count |
|---|---:|---|---:|---|---:|
| `18_displacement` | **46** | `14_filled_shapes` | 0 | `38_list_markers` | 0 |
| `04_chars_missing` | 0 | `17_matched_runs` | 0 | `42_justification_edges` | 0 |
| `05_chars_extra` | 0 | `23_line_pitch` | 0 | `43_within_10pt_x` | 0 |
| `10_font_sizes` | 0 | `25_invisible_text` | 0 | `44_header_footer` | 0 |
| `13_text_colours` | 0 | `26_text_overlap` | 0 | `45_char_accuracy` | 0 |
| `27_text_off_page` | 0 | `47_margins` | 0 | `53_embedded_faces` | 0 |
| `31_pages_lost_their_text` | 0 | `51_field_values` | 0 | `59_shape_anchor` | 0 |
| `32_stroke_lines` | 0 | `52_outline` | 0 | `60_text_column_right_edge` | 0 |
| `34a_span_size_match` | 0 | `62_table_columns` | 0 | `63_table_rows` | 0 |
| `34b_span_colour_match` | 0 | `64_table_span_across` | 0 | `65_table_span_down` | 0 |
| `34c_span_weight_match` | 0 | `66_table_cell_width` | 0 | `36_underline_rules` | 0 |
| `37_super_subscript` | 0 | `46_text_crossing_rule` | 0 | | |

(35 distinct check ids appear in `failed`. `00_page_count` never appears in any `failed` list.)

## 3. Totals

| quantity | count |
|---|---:|
| total records | **244** |
| `status == "ok"` | **244** (100 %) |
| clean — `failed == []` | **46** |
| solo — `len(failed) == 1` | **46** (all of them `18_displacement`) |
| refused / page-count-failed | **0** |
| `rc == 0` | 46 (exactly the clean set) |
| `rc == 1` | 198 |

**Refused / page-count-failed = 0.** Every one of the 244 records has `status == "ok"`, every record has
`pages == want`, and `00_page_count` does not occur in any `failed` list. (There is no `refused` status
value anywhere in the store.)

Distribution of `len(failed)`: 0 → 46, 1 → 46, 2 → 50, 3 → 29, 4 → 20, 5 → 15, 6 → 11, 7 → 7, 8 → 8,
9 → 3, 10 → 5, 11 → 1, 17 → 1, 21 → 1, 23 → 1. Sum = 244.

`18_displacement` appears in **189** of 244 records overall; of those, 46 have it as their only failure.

## 4. Independent recomputation (second and third ways)

Three independent routes, all agreeing exactly:

| method | what it counts | clean | solo `18_displacement` | other solo checks |
|---|---|---:|---:|---:|
| A — from the `failed` list | `len(failed)==0` / `==1` | 46 | 46 | 0 |
| B — from `passed`/`total` | `total - passed == 0` / `== 1` | 46 | 46 | 0 |
| C — from `rc` and `passed` | `rc==0` / (`rc==1` and `passed==total-1`) | 46 | 46 | 0 |

Checks performed:

- For all 244 records, `total - passed == len(failed)` — **0 mismatches**, so the arithmetic count and
  the list agree record by record.
- `rc == 0` ⟺ `failed == []` for all 244 records — **0 exceptions**.
- Histogram of `total - passed` equals the histogram of `len(failed)` in every bucket.
- Method C's 46 records are all `failed == ["18_displacement"]`.
- No record has a duplicate check id inside its own `failed` list (0 records), so no dedup ambiguity.
- No record has a null/empty-name duplicate: 244 files, 244 unique names.

**Discrepancies found: none inside the store.** Two discrepancies against the accompanying documents:

1. **`FINDINGS/31DEC-18DIS-CONSTANT-VS-GROWING-47-SOLO-AGENT.md` says 47 solo-18 documents; the store
   has 46.** The difference is exactly one document, `61_two_col_abstract_spanning`. In the store that
   record is now **clean**: `passed 42 / total 42`, `failed == []`, `rc 0`, `at 2026-12-31T17:52:06`,
   engine `10be193b706f4471` (newer than the `dc5072e4a11656a6` engine the findings cite). So the
   findings census is stale by one document, and the clean count of 46 already includes it. Every other
   one of the findings' 47 names is present in the store's solo set, and the store's solo set contains
   nothing the findings do not name.
2. **The suite is not uniformly 42 checks per record.** `total` is 42 in 155 records, 47 in 79, 41 in 8
   and 44 in 2. `passed` ranges 24–46. This does not change the census (the count is taken from each
   record's own `failed` list), but "the 42-check suite" is a per-record total, not a constant.

## 5. Verdict on the claim

**The claim "no open class other than 18_displacement can move the clean count" is TRUE from this
data**: 46 of 244 documents fail exactly one check, that check is `18_displacement` in all 46 cases,
and no other check id has a single solo document — so no other class can move the clean count by being
fixed on its own. Fixing `18_displacement` alone could move the clean count from 46 to at most 92.

## 6. Example documents for the top-5 checks by solo count

Only one check has any solo documents, so the "top 5" list has one entry; the other four positions are
empty (count 0, no examples exist).

**1. `18_displacement` — 46 solo documents.** Five examples (all `failed == ["18_displacement"]`):

| document | passed/total | med_dy | worst_dy | n_out | record date |
|---|---|---:|---:|---:|---|
| `balance-sheet-two-columns-of-figures` | 41/42 | +13.0 | 13.6 | 90 | 2026-12-27 |
| `annual-review-2col-uneven-columns` | 41/42 | -4.2 | 6.9 | 42 | 2026-12-31 |
| `362_price_list_dense` | 41/42 | +4.4 | 7.9 | 255 | 2026-12-31 |
| `bus-timetable-station-left-times-right` | 41/42 | +4.8 | 119.4 | 169 | 2026-12-27 |
| `gst-invoice-3line-items` | 46/47 | +23.7 | 98.3 | 103 | 2026-12-27 |

A sixth near-miss worth naming: `334_patent_document`, 41/42, `n_out` 2 against a budget of 2 — a
single run 25.9 pt out. (The findings file `31DEC-18_DISPLACEMENT-334-GAP-IS-25PT-SHORT-IN-BOTH-RENDERERS-31DEC-fixer.md`
diagnoses it; its 41/42 and `failed == ["18_displacement"]` match the store record exactly.)

**2–5. (no check has solo documents)** — no examples exist.

The 46 solo documents, sorted, for reference:
`16_right_aligned_amounts_txtpos`, `22_invoice_four_columns_txtpos`,
`25_signature_block_underscores_txtpos`, `301_lab_report_panel`, `302_radiology_report`,
`303_discharge_summary`, `306_clinical_protocol_synopsis`, `316_contract_with_schedules`,
`320_balance_sheet_statutory`, `325_demat_holdings_statement`, `334_patent_document`,
`335_msds_safety_data_sheet`, `341_shipping_manifest`, `342_packing_list`, `362_price_list_dense`,
`365_recipe_card`, `370_offer_letter`, `374_org_chart`, `381_incident_report_timeline`,
`393_spectrum_peak_table`, `402_calendar_month_grid`, `417_rotate180_and_mirrored`,
`41_coloured_headings_white_bg`, `73_marksheet_subject_marks_grade`,
`annual-review-2col-uneven-columns`, `balance-sheet-and-profit-loss`,
`balance-sheet-two-columns-of-figures`, `bus-timetable-station-left-times-right`,
`electricity-bill`, `eway-bill`, `gst-invoice-3line-items`, `insurance-policy-schedule`,
`invoice-line-items-qty-rate-amount`, `landscape-page-inside-portrait-document`, `marksheet-subject-left-marks-right`,
`marksheet-university-consolidated`, `mobile-bill`, `payslip-label-left-amount-right`,
`price-list-right-aligned-amounts`, `purchase-order`, `report-2col-table-spanning-both-columns`,
`salary-slip-corporate`, `table-inside-two-column-page`, `table-with-merged-cells`,
`table-with-no-header-row`, `two-tables-stacked-with-no-gap`.
