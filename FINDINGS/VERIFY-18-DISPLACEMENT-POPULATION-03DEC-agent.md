# VERIFY-18-DISPLACEMENT-POPULATION

Independent audit of the committed Google-Docs verification store at
`benchmarks/gverify/*.json` in `github.com/kavopdf/app`
(clone commit `336244a`, `--depth 1`). Read-only: no file in the repository was modified.

---

## 1. The claim tested

A claim made by another run this session:

- **(a)** exactly **20** documents have `failed` equal to exactly the one-element list `["18_displacement"]`.
- **(b)** of those, **13** have a shipped `.docx` declaring only font families Google Docs carries, and **7** are DejaVu-only.

The instruction was to test the claim adversarially rather than confirm it.

---

## 2. Method

1. `git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS`, all work inside that tree.
2. `python3` + `glob` + `json` over `benchmarks/gverify/*.json` (no manual reading of files).
3. Store profiled before counting:
   - **224** JSON files total.
   - Keys present: `name` (224), `status` (224), `at` (224), `engine` (224), `checks` (224),
     `rc` (216), `passed` (216), `total` (216), `failed` (216), `displacement` (216),
     `pages`/`want`/`extra_pages`/`export` (8 each).
   - `status` values: `ok` = **216**, `page_count_refused` = **8**.
   - `engine` values: `e2e92d44fae74de4` = 218, `f4ce54f257d15f1c` = 6 (over all 224 files).
4. **Exclusions applied.** The 8 `page_count_refused` files carry no `passed`/`total`/`failed` keys
   at all, so they cannot enter any count. They are excluded from every number below and named in §6.
   **All counts below are over the 216 scored (`status: "ok"`) documents.**
5. Exact-match test: `d["failed"] == ["18_displacement"]` — list equality, order and length included.
   No name collisions exist (224 distinct `name` values), so files and documents are 1:1.

**Schema discrepancy worth recording:** the briefing describes `checks` as a dict of
check id -> `{source, render, ok}`. In the committed store `checks` is a **string**
(e.g. `"390200-1796251995"`), not a dict. No per-check `source`/`render` payload is
committed anywhere in these files, which is why claim (b) cannot be reconstructed from them.

---

## 3. Exact numbers

### 3.1 Claim (a) — documents with `failed == ["18_displacement"]`

**True count: 21** (over the 216 scored documents). The claim of 20 is **wrong by one**.

| # | document (`name`) | engine | passed | total | `at` (UTC) |
|---|---|---|---|---|---|
| 1 | `320_balance_sheet_statutory` | e2e92d44fae74de4 | 46 | 47 | 2026-12-02T23:08:09 |
| 2 | `325_demat_holdings_statement` | e2e92d44fae74de4 | 46 | 47 | 2026-12-02T23:08:19 |
| 3 | `341_shipping_manifest` | e2e92d44fae74de4 | 46 | 47 | 2026-12-02T23:09:08 |
| 4 | `403_crossword_puzzle` | e2e92d44fae74de4 | 41 | 42 | 2026-12-03T00:16:00 |
| 5 | `303_discharge_summary` | e2e92d44fae74de4 | 46 | 47 | 2026-12-03T00:37:33 |
| 6 | `342_packing_list` | e2e92d44fae74de4 | 46 | 47 | 2026-12-03T00:37:37 |
| 7 | `306_clinical_protocol_synopsis` | e2e92d44fae74de4 | 46 | 47 | 2026-12-03T00:37:40 |
| 8 | `70_magazine_drop_cap_photo_caption` | e2e92d44fae74de4 | 41 | 42 | 2026-12-03T01:13:38 |
| 9 | `71_invoice_space_aligned_no_rules` | e2e92d44fae74de4 | 41 | 42 | 2026-12-03T01:13:40 |
| 10 | `72_bank_statement_no_rules_right_amounts` | e2e92d44fae74de4 | 41 | 42 | 2026-12-03T01:13:42 |
| 11 | `74_balance_sheet_indented_subitems` | e2e92d44fae74de4 | 41 | 42 | 2026-12-03T01:13:47 |
| 12 | `bus-timetable-station-left-times-right` | e2e92d44fae74de4 | 41 | 42 | 2026-12-03T01:14:39 |
| 13 | `eway-bill` | e2e92d44fae74de4 | 46 | 47 | 2026-12-03T01:14:47 |
| 14 | `gst-invoice-3line-items` | e2e92d44fae74de4 | 46 | 47 | 2026-12-03T01:14:52 |
| 15 | `landscape-page-inside-portrait-document` | e2e92d44fae74de4 | 46 | 47 | 2026-12-03T01:15:13 |
| 16 | `marksheet-university-consolidated` | e2e92d44fae74de4 | 46 | 47 | 2026-12-03T01:15:27 |
| 17 | `price-list-2col-dense-right-aligned` | e2e92d44fae74de4 | 41 | 42 | 2026-12-03T01:26:15 |
| 18 | `table-inside-two-column-page` | e2e92d44fae74de4 | 46 | 47 | 2026-12-03T01:26:43 |
| 19 | `table-with-no-header-row` | e2e92d44fae74de4 | 46 | 47 | 2026-12-03T01:26:50 |
| 20 | `two-tables-stacked-with-no-gap` | e2e92d44fae74de4 | 46 | 47 | 2026-12-03T01:26:58 |
| 21 | **`legal-pleading-us-01`** | e2e92d44fae74de4 | **41** | **42** | **2026-12-03T02:59:58** |

**What breaks the claim:** `legal-pleading-us-01` (row 21). It is `status: "ok"`, `rc: 1`,
`failed: ["18_displacement"]` exactly, and is the only one of the 21 written after 01:27 on
2026-12-03 — the other 20 all carry `at` timestamps of 2026-12-02T23:08 through 2026-12-03T01:26.
A run that read the store before that 02:59:58 write would legitimately have seen 20.
That is a timing explanation, not a defence of the claim: **as the store stands committed, the
count is 21.**

No other filter rescues 20 — all 21 have `rc = 1`, `status = "ok"`, distinct names, and
name == filename stem.

### 3.2 Claim (b) — 13 font-clean / 7 DejaVu-only

**NOT TESTABLE from this repository. No number is reported.**

- The generated/shipped `.docx` files are not committed. `find . -iname '*.docx'` over the whole
  tree returns exactly **4** files, all under `benchmarks/gverify-stage/`:
  `383_api_docs_page.docx`, `80_gstin_pan_cin_ifsc_table.docx`,
  `marksheet-subject-left-marks-right.docx`, `payslip-label-left-amount-right.docx`.
- **None of these 4 corresponds to any of the 21 documents** in §3.1 (checked by exact filename
  match against all 21 names). So even the 4 committed docx cannot classify a single member of the set.
- The store itself carries no font data: `checks` is a version string, and there is no
  font-family field in any of the 224 JSON files.

Therefore the split "13 vs 7" is **not stated** in anything I can verify, and I do not assert it.
Note that 13 + 7 = 20, i.e. claim (b) is internally consistent with the *wrong* total from (a);
it inherits that error in its denominator.

---

## 4. Question 1 — `engine`, `passed`, `total` for every document failing exactly `["18_displacement"]`

All 21 documents are on **one** engine.

| engine | count | documents and their `passed`/`total` |
|---|---|---|
| **`e2e92d44fae74de4`** | **21** | 13 documents at **46 / 47** and 8 documents at **41 / 42** (full per-document breakdown in §3.1) |
| `f4ce54f257d15f1c` | 0 | — |

Sub-splits inside the single engine:

- **46 / 47 (13 documents):** `303_discharge_summary`, `306_clinical_protocol_synopsis`,
  `320_balance_sheet_statutory`, `325_demat_holdings_statement`, `341_shipping_manifest`,
  `342_packing_list`, `eway-bill`, `gst-invoice-3line-items`, `landscape-page-inside-portrait-document`,
  `marksheet-university-consolidated`, `table-inside-two-column-page`, `table-with-no-header-row`,
  `two-tables-stacked-with-no-gap`.
- **41 / 42 (8 documents):** `403_crossword_puzzle`, `70_magazine_drop_cap_photo_caption`,
  `71_invoice_space_aligned_no_rules`, `72_bank_statement_no_rules_right_amounts`,
  `74_balance_sheet_indented_subitems`, `bus-timetable-station-left-times-right`,
  `legal-pleading-us-01`, `price-list-2col-dense-right-aligned`.

**Answer: 21 documents are on the most common engine, `e2e92d44fae74de4`** — which is also the
only engine present in this set.

---

## 5. Question 2 — other documents failing `18_displacement` with only allowed companions

Criterion: `failed` contains `18_displacement` **plus at least one other check**, and every other
check in the list is in `{59_shape_anchor, 27_text_off_page, 26_text_overlap, 46_text_crossing_rule, 23_line_pitch}`.

**Answer: YES — 22 such documents** (none of them is in the 21 of §3.1).

| document | `failed` |
|---|---|
| `22_invoice_four_columns_txtpos` | `["18_displacement", "46_text_crossing_rule"]` |
| `23_timetable_grid_txtpos` | `["18_displacement", "59_shape_anchor"]` |
| `300_prescription_rx` | `["18_displacement", "59_shape_anchor"]` |
| `30_mixed_font_sizes_one_baseline_txtpos` | `["18_displacement", "59_shape_anchor"]` |
| `324_loan_amortisation_schedule` | `["18_displacement", "27_text_off_page", "59_shape_anchor"]` |
| `351_omr_answer_sheet` | `["18_displacement", "59_shape_anchor"]` |
| `35_four_typefaces_one_page` | `["18_displacement", "59_shape_anchor"]` |
| `372_timesheet_grid` | `["18_displacement", "59_shape_anchor"]` |
| `374_org_chart` | `["18_displacement", "26_text_overlap", "59_shape_anchor"]` |
| `393_spectrum_peak_table` | `["18_displacement", "59_shape_anchor"]` |
| `412_page_labels_roman` | `["18_displacement", "27_text_off_page"]` |
| `416_many_tiny_pages` | `["18_displacement", "27_text_off_page"]` |
| `42_table_coloured_header_alternating_rows` | `["18_displacement", "59_shape_anchor"]` |
| `52_one_cm_margin_wide_body` | `["18_displacement", "59_shape_anchor"]` |
| `56_table_indented_from_margin` | `["18_displacement", "59_shape_anchor"]` |
| `59_landscape_mixed_portrait` | `["18_displacement", "59_shape_anchor"]` |
| `64_newspaper_uneven_columns_ad_boxes` | `["18_displacement", "23_line_pitch", "26_text_overlap"]` |
| `68_journal_wide_table_spanning` | `["18_displacement", "59_shape_anchor"]` |
| `balance-sheet-and-profit-loss` | `["18_displacement", "27_text_off_page"]` |
| `brochure-3col-with-sidebar-box` | `["18_displacement", "59_shape_anchor"]` |
| `marksheet-subject-left-marks-right` | `["18_displacement", "46_text_crossing_rule"]` |
| `newsletter-3col-header-footer` | `["18_displacement", "26_text_overlap", "59_shape_anchor"]` |

(All 22 are on engine `e2e92d44fae74de4`.)

Composition of the 22: **18 have exactly one companion** check and **4 have two companions**
(`324_loan_amortisation_schedule`, `374_org_chart`, `64_newspaper_uneven_columns_ad_boxes`,
`newsletter-3col-header-footer`); none has three or more. Widening the criterion to include `18_displacement` with
*zero* companions (i.e. the §3.1 set) gives 21 + 22 = **43** documents failing `18_displacement`
alongside only checks from that set.

Context on the check itself: `18_displacement` appears in **113** of the 216 scored documents'
`failed` lists — it is by far the most common failure and is not specific to this family.

---

## 6. The 8 excluded `page_count_refused` documents (named, never counted)

These carry no `passed`/`total`/`failed`, so they are excluded from every count above:

| document | pages | want | engine |
|---|---|---|---|
| `041122-Account_Opening_Form` | 11 | 9 | e2e92d44fae74de4 |
| `05_round_company_seal_curved_text` | 2 | 1 | f4ce54f257d15f1c |
| `350_question_paper` | 2 | 1 | f4ce54f257d15f1c |
| `401_trifold_brochure` | 2 | 1 | f4ce54f257d15f1c |
| `60_page_border` | 2 | 1 | f4ce54f257d15f1c |
| `Account_Opening_Form_Fillable_filled` | 11 | 9 | e2e92d44fae74de4 |
| `Prakashan_Print_Fidelity_Handbook` | 11 | 10 | f4ce54f257d15f1c |
| `itr-computation-with-slab-table` | 2 | 1 | f4ce54f257d15f1c |

---

## 7. Verdicts

| claim | verdict | basis |
|---|---|---|
| **(a)** exactly 20 documents have `failed == ["18_displacement"]` | **REFUTED** | The true count over the 216 scored documents is **21**. `legal-pleading-us-01` is the 21st (41/42, `at` 2026-12-03T02:59:58, the latest of the set); the other 20 all predate 01:27 that day, which is the likeliest origin of the wrong figure. |
| **(b)** of those 20, 13 font-clean and 7 DejaVu-only | **NOT TESTABLE / not stated** | The shipped `.docx` files are not committed. Only 4 `.docx` files exist in the whole repo, all in `benchmarks/gverify-stage/`, and none of them is one of the 21 documents. The store carries no font-family data (`checks` is a version string, not a per-check dict). No number is asserted. |

**Overall: PARTLY.** Claim (a) is refuted with an exact, reproducible count of 21 and a named
document that breaks it; claim (b) cannot be verified from this repository and is reported as
not stated rather than estimated.

---

## 8. Reproduction

```bash
git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
cd /scratch/work/CS
python3 -c "
import json,glob
d=[json.load(open(f)) for f in sorted(glob.glob('benchmarks/gverify/*.json'))]
s=[x for x in d if x['status']!='page_count_refused']
e=[x for x in s if x['failed']==['18_displacement']]
print(len(d), len(s), len(e))          # 224 216 21
print([x['name'] for x in e])
"
```
