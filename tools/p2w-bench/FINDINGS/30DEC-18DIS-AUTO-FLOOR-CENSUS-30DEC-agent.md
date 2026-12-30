# 30 Dec 2026 - census of the 50 Google documents that fail ONLY `18_displacement`

**Question.** The box-exact line-box arm in `DocxWriter.java` was just widened (commit `939dea2b5`)
from *no `wps:wsp`* to *no anchored text*, capped at 18 pt. Its **AUTO** branch
(`boxExactFace`, `DocxWriter.java:437`) still carries a `size < 9.5f` floor. For each of the 50
documents whose only Google failure is `18_displacement`, what is on the table if that floor is
dropped?

**Repo / tree.** `kavopdf/app` at HEAD `d0e57fd` (main). Read-only: nothing in the clone was
modified, committed or pushed. Build and conversion were done in a scratch copy
(`/scratch/work/build`), the corpus was fetched with `tools/p2w-bench/corpus-fetch.sh`
(244 PDFs), the engine built with `tools/p2w-bench/build-engine.sh`, and the 50 `.docx` rebuilt
with `ConvertAll` into `/scratch/work/p2w/out` (the path the store expects).

**Store.** `benchmarks/gverify/<stem>.json` at HEAD. `failed == ["18_displacement"]` selects
exactly 50 of the 244 records.

**Provenance check on the bytes.** 48 of the 50 rebuilt `word/document.xml` sha256 match the
record's `docxml`. Two do not - `303_discharge_summary` and `417_rotate180_and_mirrored` - and
their records are also stamped with an older engine (`dc5072e4a11656a6`, 27 Dec) rather than the
tree engine `617f6a1e08ffe11c`. Their verdict numbers below are the store's as written, but they
were measured on bytes this tree does not emit, so treat them as stale.

## The check, for reference

`verify_google.py:6506-6555`: per page, `_tol(size) = min(max(0.35*size, 1.5), 4.5)` pt;
`n_out` = runs displaced further than their own tolerance; `budget = max(2, ceil(0.05*n_runs))`;
`worst_over_tolerance = max(|dy| / _tol(size))`; `TAIL_FACTOR = 2.0`. A page fails when
`n_out > budget`, or `n_out == n_runs` (every run out), or `worst_over_tolerance > 2.0`.
`worst_over_tolerance` is therefore size-normalised, not a pt figure.

## (a) wps:wsp and anchored text

`anchoredText()` (`DocxWriter.java:404`) scans each `<wp:anchor>`...`</wp:anchor>` segment for
`<w:t>`, `<w:t ` or `<a:t>`. **All 50 documents return false**: none carries anchored text, so
all 50 are inside the widened (no-anchored-text) scope and, where their type is <= 18 pt, in the
arm's population. 48 of the 50 do carry `wps:wsp` elements - but they are empty drawn rectangles
(`behindDoc="1"`, `<wp:wrapNone/>`, no `txbxContent`, no text), which is why the widened scope
reaches them at all. Two carry no `wps:wsp`: `362_price_list_dense` and
`417_rotate180_and_mirrored`.

## (b) auto-rule DejaVu paragraphs below 9.5 pt

Counted from `word/document.xml`: paragraphs whose `w:pPr/w:spacing` has `w:lineRule="auto"`
and whose **tallest run** is a DejaVu face at a `w:sz` below 19 half-points (9.5 pt) - the same
tallest-run rule `boxExactFace` uses. Two columns, because they are not the same thing:

- **`<9.5 auto`** - every DejaVu face below the floor.
- **`<9.5 Serif`** - the subset `boxExactFace` can actually reach: it returns true only for
  `"DejaVuSerif".equals(faceName(f))` (`DocxWriter.java:441`). A `DejaVuSans` or
  `DejaVuSansMono` paragraph is excluded by the FACE test, not the size test, so dropping the
  floor does nothing for it.

**Only 9 of the 50 have any `<9.5 Serif` paragraph.** For the other 41, dropping the floor in
`boxExactFace` changes no byte of the document.

## The 50, one row each

| # | document | wps:wsp | anchored text | auto paras | <9.5 auto | <9.5 Serif | n_out | budget | worst_dy | worst_over_tol | pages got/want |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `16_right_aligned_amounts_txtpos` | 17 | no | 7 | 0 | 0 | 53 | 4 | 32.7 | 10.37 | 1/1 |
| 2 | `22_invoice_four_columns_txtpos` | 4 | no | 10 | 0 | 0 | 59 | 4 | 38.9 | 11.68 | 1/1 |
| 3 | `25_signature_block_underscores_txtpos` | 2 | no | 17 | 0 | 0 | 26 | 2 | 40.8 | 13.72 | 1/1 |
| 4 | `27_two_column_left_short_txtpos` | 3 | no | 31 | 0 | 0 | 12 | 2 | 5.3 | 1.72 | 1/1 |
| 5 | `29_dot_leaders_txtpos` | 3 | no | 18 | 0 | 0 | 12 | 3 | 9.3 | 2.41 | 1/1 |
| 6 | `301_lab_report_panel` | 108 | no | 14 | 12 | 2 | 86 | 5 | 68.6 | 24.50 | 1/1 |
| 7 | `302_radiology_report` | 2 | no | 21 | 19 | 6 | 30 | 2 | 21.0 | 9.22 | 1/1 |
| 8 | `303_discharge_summary` | 21 | no | 20 | 18 | 5 | 37 | 3 | 15.6 | 6.39 | 1/1 |
| 9 | `306_clinical_protocol_synopsis` | 95 | no | 0 | 0 | 0 | 67 | 4 | 101.9 | 38.82 | 1/1 |
| 10 | `316_contract_with_schedules` | 1 | no | 1 | 0 | 0 | 19 | 3 | 9.8 | 3.48 | 1/1 |
| 11 | `320_balance_sheet_statutory` | 80 | no | 7 | 6 | 1 | 72 | 4 | 143.0 | 57.86 | 1/1 |
| 12 | `325_demat_holdings_statement` | 74 | no | 6 | 4 | 0 | 82 | 5 | 48.6 | 19.27 | 1/1 |
| 13 | `334_patent_document` | 10 | no | 28 | 28 | 14 | 2 | 2 | 25.9 | 10.58 | 1/1 |
| 14 | `335_msds_safety_data_sheet` | 21 | no | 0 | 0 | 0 | 17 | 3 | 13.3 | 5.87 | 1/1 |
| 15 | `341_shipping_manifest` | 301 | no | 4 | 3 | 0 | 274 | 16 | 328.3 | 151.27 | 1/1 |
| 16 | `342_packing_list` | 37 | no | 16 | 15 | 3 | 50 | 3 | 18.6 | 7.59 | 1/1 |
| 17 | `362_price_list_dense` | 0 | no | 2 | 1 | 0 | 255 | 13 | 11.1 | 4.54 | 1/1 |
| 18 | `365_recipe_card` | 1 | no | 15 | 14 | 5 | 17 | 3 | 17.4 | 5.86 | 1/1 |
| 19 | `370_offer_letter` | 1 | no | 5 | 3 | 2 | 24 | 2 | 10.7 | 3.59 | 1/1 |
| 20 | `374_org_chart` | 24 | no | 9 | 8 | 0 | 20 | 2 | 52.2 | 24.45 | 1/1 |
| 21 | `381_incident_report_timeline` | 49 | no | 12 | 11 | 4 | 60 | 4 | 58.5 | 22.30 | 1/1 |
| 22 | `393_spectrum_peak_table` | 20 | no | 0 | 0 | 0 | 23 | 2 | 15.3 | 6.74 | 1/1 |
| 23 | `402_calendar_month_grid` | 48 | no | 3 | 2 | 0 | 36 | 3 | 18.6 | 4.93 | 1/1 |
| 24 | `417_rotate180_and_mirrored` | 0 | no | 0 | 0 | 0 | 8 | 4 | 51.5 | 13.37 | 2/2 |
| 25 | `41_coloured_headings_white_bg` | 2 | no | 10 | 0 | 0 | 29 | 2 | 15.0 | 4.28 | 1/1 |
| 26 | `53_single_space_body_15_headings` | 2 | no | 21 | 0 | 0 | 7 | 2 | 4.8 | 1.51 | 1/1 |
| 27 | `61_two_col_abstract_spanning` | 4 | no | 37 | 0 | 0 | 26 | 2 | 8.6 | 2.78 | 1/1 |
| 28 | `73_marksheet_subject_marks_grade` | 2 | no | 7 | 0 | 0 | 58 | 4 | 11.8 | 3.76 | 1/1 |
| 29 | `annual-review-2col-uneven-columns` | 3 | no | 43 | 0 | 0 | 42 | 3 | 13.3 | 4.10 | 1/1 |
| 30 | `balance-sheet-and-profit-loss` | 4 | no | 17 | 0 | 0 | 168 | 10 | 40.0 | 15.99 | 2/2 |
| 31 | `balance-sheet-two-columns-of-figures` | 5 | no | 8 | 0 | 0 | 90 | 5 | 13.6 | 5.46 | 1/1 |
| 32 | `bus-timetable-station-left-times-right` | 36 | no | 7 | 0 | 0 | 169 | 9 | 119.4 | 51.68 | 1/1 |
| 33 | `electricity-bill` | 15 | no | 7 | 0 | 0 | 118 | 7 | 65.2 | 25.86 | 1/1 |
| 34 | `eway-bill` | 19 | no | 7 | 0 | 0 | 124 | 7 | 162.1 | 72.35 | 1/1 |
| 35 | `gst-invoice-3line-items` | 9 | no | 16 | 0 | 0 | 103 | 6 | 98.3 | 42.55 | 1/1 |
| 36 | `insurance-policy-schedule` | 16 | no | 8 | 0 | 0 | 97 | 6 | 93.8 | 38.29 | 1/1 |
| 37 | `invoice-line-items-qty-rate-amount` | 5 | no | 14 | 0 | 0 | 82 | 5 | 30.9 | 11.61 | 1/1 |
| 38 | `landscape-page-inside-portrait-document` | 6 | no | 31 | 0 | 0 | 92 | 7 | 76.6 | 31.10 | 3/3 |
| 39 | `legal-pleading-us-01` | 8 | no | 106 | 0 | 0 | 25 | 3 | 7.7 | 2.19 | 2/2 |
| 40 | `marksheet-subject-left-marks-right` | 5 | no | 9 | 0 | 0 | 85 | 6 | 90.6 | 33.20 | 1/1 |
| 41 | `marksheet-university-consolidated` | 5 | no | 12 | 0 | 0 | 150 | 9 | 163.3 | 64.79 | 1/1 |
| 42 | `mobile-bill` | 15 | no | 8 | 0 | 0 | 107 | 6 | 174.9 | 78.07 | 1/1 |
| 43 | `payslip-label-left-amount-right` | 9 | no | 7 | 0 | 0 | 97 | 6 | 91.4 | 38.40 | 1/1 |
| 44 | `price-list-right-aligned-amounts` | 42 | no | 6 | 0 | 0 | 162 | 11 | 565.9 | 199.63 | 1/1 |
| 45 | `purchase-order` | 5 | no | 20 | 0 | 0 | 99 | 6 | 105.4 | 43.01 | 1/1 |
| 46 | `report-2col-table-spanning-both-columns` | 2 | no | 37 | 0 | 0 | 19 | 5 | 5.1 | 1.84 | 1/1 |
| 47 | `salary-slip-corporate` | 13 | no | 9 | 0 | 0 | 150 | 8 | 49.6 | 19.14 | 1/1 |
| 48 | `table-with-merged-cells` | 3 | no | 7 | 0 | 0 | 82 | 5 | 20.5 | 8.13 | 1/1 |
| 49 | `table-with-no-header-row` | 2 | no | 5 | 0 | 0 | 196 | 11 | 371.7 | 143.52 | 1/1 |
| 50 | `two-tables-stacked-with-no-gap` | 8 | no | 4 | 0 | 0 | 67 | 4 | 50.5 | 19.48 | 1/1 |

### (c) the 18_displacement numbers

`n_out` is the store's document total (sum over failing pages); `budget` is the sum of the
per-page budgets; `worst_dy` is the store's document `worst_dy` in pt; `worst_over_tolerance` is
the maximum over failing pages. One document has `every_run_out` true -
`417_rotate180_and_mirrored`, 4 of 4 runs out on each of its two pages - and it has no auto-rule
paragraph at all and is one of the two stale records, so it is out of scope for the floor drop.

### (d) page-count

`pages` (got) is Google's render page count, `want` is the source PDF's; they agree on all 50.
**46 of the 50 are one page** (got = want = 1). Four are not:

| document | got | want |
|---|---|---|
| `417_rotate180_and_mirrored` | 2 | 2 |
| `balance-sheet-and-profit-loss` | 2 | 2 |
| `landscape-page-inside-portrait-document` | 3 | 3 |
| `legal-pleading-us-01` | 2 | 2 |

So for 46 of the 50 there is no page-count headroom to lose: any rewrite of the auto box that
adds height to a one-page document is a `01_page_count` refusal, not a partial loss. The four
multi-page documents have slack. None of those four has a `<9.5 auto` paragraph at all (let alone
a `<9.5 Serif` one), so every document the floor drop would actually rewrite is a one-page
document, where a taller box is a `01_page_count` refusal rather than a partial loss.

## Ranking: would dropping the 9.5 pt floor in the AUTO branch plausibly make it CLEAN?

A document becomes CLEAN when **both** scored clauses are satisfied on every page:
`n_out <= budget` and `worst_over_tolerance <= 2.0` (and no page with every run out). So the
distance to clean is the worse of the two ratios:

    ratio = max( worst_over_tolerance / 2.0 , n_out / budget )

Lower is closer. Two filters apply before the ratio means anything:

1. **The floor must be what is blocking the arm.** Only a document with `<9.5 Serif` > 0 has
   any paragraph the floor drop would rewrite. 41 of 50 fail this filter and cannot move at all.
2. **The arm must already be running on this document.** All 50 pass (no anchored text).

### The 9 documents that survive filter 1, ranked

| rank | document | <9.5 Serif / auto | n_out | budget | n_out/budget | worst_over_tol | tol/2.0 | ratio |
|---|---|---|---|---|---|---|---|---|
| 1 | `334_patent_document` | 14/28 | 2 | 2 | 1.00 | 10.58 | 5.29 | **5.29** |
| 2 | `365_recipe_card` | 5/15 | 17 | 3 | 5.67 | 5.86 | 2.93 | **5.67** |
| 3 | `370_offer_letter` | 2/5 | 24 | 2 | 12.00 | 3.59 | 1.79 | **12.00** |
| 4 | `303_discharge_summary` | 5/20 | 37 | 3 | 12.33 | 6.39 | 3.19 | **12.33** |
| 5 | `302_radiology_report` | 6/21 | 30 | 2 | 15.00 | 9.22 | 4.61 | **15.00** |
| 6 | `381_incident_report_timeline` | 4/12 | 60 | 4 | 15.00 | 22.30 | 11.15 | **15.00** |
| 7 | `342_packing_list` | 3/16 | 50 | 3 | 16.67 | 7.59 | 3.79 | **16.67** |
| 8 | `301_lab_report_panel` | 2/14 | 86 | 5 | 17.20 | 24.50 | 12.25 | **17.20** |
| 9 | `320_balance_sheet_statutory` | 1/7 | 72 | 4 | 18.00 | 57.86 | 28.93 | **28.93** |

### Top 5

**1. `334_patent_document`** - 14 of its 28 auto paragraphs are DejaVuSerif below 9.5 pt.

- `n_out` 2 against a budget of 2 (excess 0, 1.0x over).
- `worst_over_tolerance` 10.58 against 2.0 (5.29x over); worst_dy 25.9 pt.
- ratio 5.29. Page count 1 (want 1).

**2. `365_recipe_card`** - 5 of its 15 auto paragraphs are DejaVuSerif below 9.5 pt.

- `n_out` 17 against a budget of 3 (excess 14, 5.7x over).
- `worst_over_tolerance` 5.86 against 2.0 (2.93x over); worst_dy 17.4 pt.
- ratio 5.67. Page count 1 (want 1).

**3. `370_offer_letter`** - 2 of its 5 auto paragraphs are DejaVuSerif below 9.5 pt.

- `n_out` 24 against a budget of 2 (excess 22, 12.0x over).
- `worst_over_tolerance` 3.59 against 2.0 (1.79x over); worst_dy 10.7 pt.
- ratio 12.00. Page count 1 (want 1).

**4. `303_discharge_summary`** - 5 of its 20 auto paragraphs are DejaVuSerif below 9.5 pt.

- `n_out` 37 against a budget of 3 (excess 34, 12.3x over).
- `worst_over_tolerance` 6.39 against 2.0 (3.19x over); worst_dy 15.6 pt.
- ratio 12.33. Page count 1 (want 1).
- **stale record** - measured on bytes this tree does not emit.

**5. `302_radiology_report`** - 6 of its 21 auto paragraphs are DejaVuSerif below 9.5 pt.

- `n_out` 30 against a budget of 2 (excess 28, 15.0x over).
- `worst_over_tolerance` 9.22 against 2.0 (4.61x over); worst_dy 21.0 pt.
- ratio 15.00. Page count 1 (want 1).

The one to try first is `334_patent_document`: `n_out` 2 against a budget of 2 is already
**inside** the budget, `every_run_out` is false, and the whole failure is the tail clause
(`worst_over_tolerance` 10.58 vs 2.0). It has 14 `<9.5 Serif` paragraphs and 28 below-floor
auto paragraphs in total, so the floor drop reaches the largest share of its type of any
document in the set.

`365_recipe_card` is second: 14 of its 15 auto paragraphs are DejaVu below 9.5 pt and 5 of those
are DejaVuSerif (the reachable face), and both clauses are missed but by the least combined margin
of the multi-clause cases (n_out 17 vs 3, worst 5.86).

`370_offer_letter` is third and is the one with the most direct evidence: attempt 71 already
moved it 26 -> 24 through the widened exact arm, and only 2 of its 5 auto paragraphs are
Serif-below-floor, so the floor drop is a small further move on top of a measured gain. Its
`worst_over_tolerance` (3.59) is the lowest of the nine.

### What the ranking does NOT say

- It is a **distance** ranking, not a prediction. No document here was re-measured in Google;
  the numbers are the store's at HEAD. Only 4 of the 244 documents moved at attempt 71, so the
  expected yield of a further scope widening on this set is small and should be measured, not
  assumed.
- A document whose out-runs sit in **table cells** may be governed by the cell arm
  (`boxExactCellEm`, already capped at `CELLBOX_MAX_PT = 9.5f`) rather than the flow AUTO
  branch; dropping the floor in `boxExactFace` alone would not move those paragraphs.
- `out_runs[]` in the store is truncated at 40 entries, so `n_out` is the reliable count and the
  out-run list is a sample, not the population.
- Dropping the floor widens the arm on 46 one-page documents (d), where a taller box is a
  `01_page_count` refusal. That risk is not in the ratio and has to be paid separately.

## Reproduce

    bash tools/p2w-bench/corpus-fetch.sh
    bash tools/p2w-bench/build-engine.sh
    java -cp <cp> ConvertAll <shard-of-the-50-pdfs> /scratch/work/p2w/out
    # then read word/document.xml out of each .docx and the store record beside it

Scripts used for the census: `/scratch/work/an/census.py`, `/scratch/work/an/report.py`
(scratch only, not part of the deliverable).
