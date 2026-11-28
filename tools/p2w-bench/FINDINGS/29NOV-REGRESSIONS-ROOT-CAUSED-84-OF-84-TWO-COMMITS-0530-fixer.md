# REGRESSION ROOTS — p2w PDF→Word benchmark, 15 Nov baseline → HEAD `01a7c99f` (28 Nov)

Read-only analysis. Nothing in `app/` or `tools/` was modified and nothing was committed. All
patched engines were built in copies (`/scratch/work/patched*`); the repo's working tree is clean.

Every number below is either read from a committed CSV (`benchmarks/RANKING.csv`,
`RANKING-BASELINE.csv`, `tools/p2w-bench/txt/RANKING-TXT*.csv`) or measured by me from the engine's
own output. Where a number is an inference it says so.

---

## 1. What "regression" actually means here

`tools/p2w-bench/regress.py` defines two different things, one per format.

**`.docx` — `share5` went up.** `read_rank()` reads `share5` from `benchmarks/RANKING.csv` and
`RANKING-BASELINE.csv`. The docstring: *"share5 is the share of the page's ink that sits more than
5 px from where the page drew it, so a larger number is a worse document."* The gate refuses any
movement upward: *"a document at 40 may not drift to 40.1."*

The renderer matters and it is **not LibreOffice**. `probe.py:310` `score_share5()` — *"share@5px on
the GOOGLE render"* — computes it by publishing the .docx to Google Docs, exporting, and calling
`p2w.position()`. `RANKING.csv` therefore measures Google's layout. (The report's "LibreOffice
proxy" line is a *separate* column.)

**`.txt` — a check that used to pass now fails.** `read_txt()` compares `failed_ids` sets against
`RANKING-TXT-BASELINE.csv`.

### The quoted line, reproduced

    $ python3 tools/p2w-bench/report.py
    | Corpus improvement vs 15 Nov | -17.93% — mean 6.15 → 7.25 |
    | Regressions | 82 — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |

I measured the same quantity straight from the CSVs (212 documents present in both tables):

| | value |
|:--|--:|
| mean `share5`, baseline | **6.1506** |
| mean `share5`, current | **7.2534** |
| change | **−17.93 %** (worse) |
| rows whose `share5` rose | **84** |
| rows whose `share5` fell | 47 |

So the −17.93 % and the 6.15 → 7.25 reproduce exactly.

**Two corrections to the framing of this task:**

1. **The three names are not `.txt` check ids.** `table-with-no-header-row`,
   `boq-tender-bill-of-quantities` and `very-long-single-column-table` are *document* names in the
   corpus, and they are the **three largest `share5` increases** in the whole table (+46.87, +34.85,
   +34.27). They are all `.txt`-clean: `RANKING-TXT.csv` and its baseline both give them
   `applicable=10/9/11, failed=0`. They are a docx-side, visual-displacement story.
2. **84 rows rose, the report prints 82.** `regress.py` has exactly one branch that removes a row
   from the "worse" list without fixing it — `_allowed`, when Google's 42-check failure count
   improved on the same document. That branch needs `benchmarks/gverify` data from the tree the
   report was generated on, which no longer exists; so *84 measured / 82 printed / 2 allowed* is the
   only consistent reading, but the identity of the 2 is **not measurable now** (inferred, not
   measured).

---

## 2. Method (what I actually ran)

`pod-prep` was done step by step, not skipped: `corpus-fetch.sh` → 214 PDFs; `jdk-fetch.sh` →
OpenJDK 17.0.21.1; the PDFBox-Android 2.0.27.0 AAR + BouncyCastle 1.72 jars; AAR unzip (14 AFM
assets); stubs; engine `javac`. `ConvertAll` converts the whole corpus in one JVM (214 files,
0 failed, ~5 min), which is why I did not need repeated `corpus-slice` calls.

I built **four** engines and converted all 214 PDFs with each:

| engine | what it is | purpose |
|:--|:--|:--|
| `out_old` | `ead0d0ef` (15 Nov 09:04, the commit `f6ab6874` names as *"the only state that reproduces the 15 Nov ranking exactly"*) | the "before" |
| `out_head` | HEAD `01a7c99f` (last engine commit `99fefe2a`) | the "after" |
| `out_patch` | HEAD with the cell-fill block disabled | falsification test A |
| `out_patchB` | HEAD with `ROW_RUNG_UNDER_TW = 0` | falsification test B |
| `out_patchAB` | HEAD with both | the combined revert |

`git worktree` at `ead0d0ef` gave me the old engine without touching the repo. All comparisons are
on the **unzipped `word/document.xml`**, not a render — as instructed.

---

## 3. The 84, clustered

`git log --since=2026-11-15 -- app/src/main/java` gives 47 commits. I diffed every one of the 214
documents' `document.xml` between `out_old` and `out_head` and classified every difference by the
attribute that changed. Exactly **two** changes move anything vertically:

| change | introduced by | docs it fires on | of those, regressed |
|:--|:--|--:|--:|
| **cell `w:before` raised to fill the row** | `33863086` (27 Nov 11:57) | 74 | **58** (78 %) |
| **`w:trHeight` declared 10 tw under the pitch** | `8fb4f503` (27 Nov 02:14) | 62 | **31** (50 %) |
| neither fires | — | 96 | **0** |

**All 84 regressions fall into the first two rows, and none into "neither".** The partition is exact:

| cluster | docs | of which cross back to clean (`share5 ≤ 1.0`) | largest increase |
|:--|--:|--:|--:|
| **A — cell fill only** | **53** | **29** | +25.20 |
| **B — row rung only** | **26** | 6 | +46.87 |
| A+B both | 5 | 1 | +4.73 |
| | **84** | **36** | |

Two changes that fire widely are **not** implicated by any measurement:
- the **spacer split** (`SPACER_SPEND_FRAC = 0.70`, same commit `8fb4f503`) rewrites `w:spacing` in
  203 of 214 documents, but the **total** `w:before + w:line` is unchanged in **every** one of the 84
  and in all 214 (measured: `Δ = 0` in all cases; e.g. `0 + 247` → `172 + 75`). It is height-neutral
  as declared. It *may* still change Google's layout (the commit argues `w:line` is drawn at 21.6 %
  and `w:before` 1:1), but that is unmeasurable without a Google render, so I attribute **0
  documents** to it.
- **per-row `tcBorders`** (`139599fd`, 18 Nov) fires on 59 documents; it adds ink, not height, and no
  regression is attributable to it.

### Cluster A — cell fill (53 documents, the top cluster)

Ranked by `share5` increase. "raise/cell" is the average `w:before` increase per cell, in px at
150 DPI — 5 px is the threshold `share5` uses.

| document | before | after | Δ | cells | Δ w:before (tw) | raise/cell (px) |
|:--|--:|--:|--:|--:|--:|--:|
| `price-list-2col-dense-right-aligned` | 2.69 | 27.89 | +25.20 | 245 | +13077 | 5.6 |
| `03_stamp_vertical_90deg` | 16.98 | 34.38 | +17.40 | 89 | +3025 | 3.5 |
| `360_restaurant_menu` | 34.43 | 50.18 | +15.75 | 64 | +3444 | 5.6 |
| `bus-timetable-station-left-times-right` | 0.27 | 11.40 | +11.13 | 165 | +10428 | 6.6 |
| `price-list-right-aligned-amounts` | 1.79 | 12.37 | +10.58 | 152 | +7264 | 5.0 |
| `73_marksheet_subject_marks_grade` | 0.00 | 7.95 | +7.95 | 54 | +3792 | 7.3 |
| `79_inr_indian_digit_grouping_table` | 0.74 | 7.77 | +7.03 | 34 | +2544 | 7.8 |
| `35_four_typefaces_one_page` | 2.19 | 9.10 | +6.91 | 35 | +2590 | 7.7 |
| `06_rect_paid_stamp_red_transparent` | 0.00 | 6.90 | +6.90 | 84 | +5376 | 6.7 |
| `33_sans_nondefault_body` | 4.49 | 10.73 | +6.24 | 18 | +1332 | 7.7 |
| `36_embedded_subset_font` | 0.00 | 4.91 | +4.91 | 14 | +930 | 6.9 |
| `payslip-label-left-amount-right` | 5.59 | 10.47 | +4.88 | 81 | +4096 | 5.3 |
| `74_balance_sheet_indented_subitems` | 0.03 | 4.80 | +4.77 | 30 | +1500 | 5.2 |
| `10_stamp_as_image` | 0.00 | 4.68 | +4.68 | 35 | +2280 | 6.8 |
| `80_gstin_pan_cin_ifsc_table` | 2.01 | 6.45 | +4.44 | 55 | +2351 | 4.5 |
| `56_table_indented_from_margin` | 0.00 | 4.13 | +4.13 | 36 | +2248 | 6.5 |
| `16_right_aligned_amounts_txtpos` | 0.00 | 3.83 | +3.83 | 50 | +2440 | 5.1 |
| `02_stamp_rotated_15deg_upleft` | 0.00 | 3.68 | +3.68 | 65 | +4026 | 6.5 |
| `22_invoice_four_columns_txtpos` | 0.00 | 3.49 | +3.49 | 56 | +2532 | 4.7 |
| `59_landscape_mixed_portrait` | 0.00 | 3.47 | +3.47 | 30 | +1930 | 6.7 |
| `406_passport_mrz_page` | 3.45 | 6.79 | +3.34 | 22 | +1084 | 5.1 |
| `390_wide_data_appendix` | 0.03 | 3.23 | +3.20 | 399 | +20349 | 5.3 |
| `13_stamp_non_english` | 0.01 | 3.00 | +2.99 | 12 | +736 | 6.4 |
| `374_org_chart` | 5.92 | 8.84 | +2.92 | 9 | +258 | 3.0 |
| `363_warranty_card` | 10.58 | 13.29 | +2.71 | 12 | +546 | 4.7 |
| `42_table_coloured_header_alternating_rows` | 0.00 | 2.39 | +2.39 | 48 | +3516 | 7.6 |
| `41_coloured_headings_white_bg` | 0.00 | 2.16 | +2.16 | 24 | +996 | 4.3 |
| `30_mixed_font_sizes_one_baseline_txtpos` | 0.00 | 1.90 | +1.90 | 12 | +772 | 6.7 |
| `38_faux_bold_italic_synthesised` | 0.01 | 1.86 | +1.85 | 30 | +1896 | 6.6 |
| `314_tender_rfp_boq` | 0.00 | 1.59 | +1.59 | 54 | +3132 | 6.0 |
| `52_one_cm_margin_wide_body` | 0.00 | 1.59 | +1.59 | 18 | +996 | 5.8 |
| `72_bank_statement_no_rules_right_amounts` | 0.00 | 1.57 | +1.57 | 71 | +2594 | 3.8 |
| `14_stamp_chars_positioned_td` | 3.89 | 5.45 | +1.56 | 35 | +2280 | 6.8 |
| `364_event_ticket` | 0.25 | 1.64 | +1.39 | 12 | +546 | 4.7 |
| `302_radiology_report` | 0.00 | 1.36 | +1.36 | 12 | +514 | 4.5 |
| `365_recipe_card` | 0.02 | 1.30 | +1.28 | 24 | +1392 | 6.0 |
| `01_stamp_rotated_15deg_upright` | 0.00 | 1.27 | +1.27 | 42 | +2316 | 5.7 |
| `333_datasheet_spec_tables` | 0.07 | 1.23 | +1.16 | 46 | +2484 | 5.6 |
| `balance-sheet-two-columns-of-figures` | 0.57 | 1.61 | +1.04 | 83 | +3544 | 4.4 |
| `08_two_overlapping_stamps` | 0.11 | 1.12 | +1.01 | 10 | +632 | 6.6 |
| `04_stamp_180deg_upside_down` | 0.00 | 0.96 | +0.96 | 27 | +1643 | 6.3 |
| `07_stamp_over_table` | 1.82 | 2.75 | +0.93 | 54 | +2352 | 4.5 |
| `29_dot_leaders_txtpos` | 0.00 | 0.89 | +0.89 | 10 | +648 | 6.7 |
| `362_price_list_dense` | 0.03 | 0.82 | +0.79 | 255 | +8202 | 3.4 |
| `50_invoice_coloured_total_row` | 0.00 | 0.75 | +0.75 | 41 | +2282 | 5.8 |
| `326_itr_computation` | 0.63 | 1.36 | +0.73 | 28 | +1512 | 5.6 |
| `383_api_docs_page` | 0.30 | 0.80 | +0.50 | 31 | +1492 | 5.0 |
| `403_crossword_puzzle` | 0.00 | 0.38 | +0.38 | 14 | +612 | 4.6 |
| `question-paper-marks-right-margin` | 0.44 | 0.62 | +0.18 | 12 | +408 | 3.5 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 26.99 | +0.11 | 56 | +2444 | 4.5 |
| `323_credit_card_statement` | 0.00 | 0.09 | +0.09 | 2 | +106 | 5.5 |
| `25_signature_block_underscores_txtpos` | 0.03 | 0.04 | +0.01 | 20 | +870 | 4.5 |
| `351_omr_answer_sheet` | 0.00 | 0.01 | +0.01 | 60 | +3240 | 5.6 |

The three documents `33863086` was written to fix are **themselves in this list**:
`362_price_list_dense` 0.03 → 0.82, `16_right_aligned_amounts_txtpos` 0.00 → 3.83,
`36_embedded_subset_font` 0.00 → 4.91. The commit bought them a check (`41/42 → 42/42` on Google's
42-check set) and cost every one of them `share5`.

**Mechanism.** `DocxWriter.table()` computes the row's shortfall and then raises the cell's leading
by exactly that shortfall:

```java
int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
        && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
    cellBeforeTw = rowHeightTw - cellBoxTw;     // before + line now == trHeight exactly
}
```

`w:before` is a top margin *inside the cell*. Raising it by the shortfall moves the cell's text
down by the shortfall **without changing the row's height** — the row is still held at `trHeight`.
Measured across all 58 affected regressions, the per-cell raise is **median 5.62 px, min 2.99, max
8.65** (57 of 58 fall in a 3–9 px band). That band straddles 5 px, which is why 78 % of the documents
it fires on cross the threshold and 22 % do not.

I tested the obvious "shrink the bound" repair and it **does not work**: the commit's own
beneficiaries have *maximum* raises of 46, 74 and 77 tw (4.8, 7.7, 8.0 px), which sit inside the
regression range of 31–85 tw. No threshold on the shortfall separates the two populations. (Pearson
r between per-cell raise and `share5` increase is 0.077 — the size of the shift does not predict the
damage either; how much of the page's ink is in table cells does.)

### Cluster B — the row rung (26 documents, and the three named ones)

| document | before | after | Δ | rows | Δ Σ trHeight (tw) | in pt |
|:--|--:|--:|--:|--:|--:|--:|
| `table-with-no-header-row` | 0.61 | 47.48 | +46.87 | 26 | -260 | -13.0 |
| `boq-tender-bill-of-quantities` | 7.10 | 41.95 | +34.85 | 26 | -260 | -13.0 |
| `very-long-single-column-table` | 6.87 | 41.14 | +34.27 | 99 | -990 | -49.5 |
| `balance-sheet-and-profit-loss` | 6.20 | 36.69 | +30.49 | 47 | -470 | -23.5 |
| `table-across-page-break-repeated-header` | 9.41 | 33.52 | +24.11 | 45 | -450 | -22.5 |
| `electricity-bill` | 16.24 | 36.78 | +20.54 | 23 | -230 | -11.5 |
| `salary-slip-factory-wages` | 18.09 | 35.15 | +17.06 | 23 | -230 | -11.5 |
| `property-tax-receipt` | 10.78 | 27.45 | +16.67 | 21 | -210 | -10.5 |
| `mutual-fund-statement` | 12.05 | 27.80 | +15.75 | 31 | -310 | -15.5 |
| `form16-part-b` | 12.32 | 26.45 | +14.13 | 31 | -310 | -15.5 |
| `mobile-bill` | 18.48 | 30.09 | +11.61 | 24 | -240 | -12.0 |
| `bank-statement-5-pages` | 3.09 | 14.14 | +11.05 | 125 | -1250 | -62.5 |
| `marksheet-university-consolidated` | 16.78 | 27.14 | +10.36 | 21 | -210 | -10.5 |
| `insurance-policy-schedule` | 13.29 | 22.66 | +9.37 | 22 | -220 | -11.0 |
| `invoice-line-items-qty-rate-amount` | 4.90 | 12.06 | +7.16 | 12 | -120 | -6.0 |
| `311_fir_police_form` | 0.00 | 5.59 | +5.59 | 13 | -130 | -6.5 |
| `two-tables-stacked-with-no-gap` | 17.20 | 21.93 | +4.73 | 13 | -130 | -6.5 |
| `404_sudoku_grid` | 0.27 | 3.63 | +3.36 | 9 | -90 | -4.5 |
| `table-with-rotated-header` | 6.42 | 9.56 | +3.14 | 13 | -130 | -6.5 |
| `332_bom_on_drawing` | 0.00 | 2.83 | +2.83 | 7 | -70 | -3.5 |
| `gst-invoice-multipage-item-table` | 10.44 | 11.56 | +1.12 | 42 | -420 | -21.0 |
| `306_clinical_protocol_synopsis` | 0.00 | 1.11 | +1.11 | 11 | -110 | -5.5 |
| `375_attendance_register` | 0.01 | 1.07 | +1.06 | 13 | -130 | -6.5 |
| `23_timetable_grid_txtpos` | 5.16 | 5.58 | +0.42 | 7 | -70 | -3.5 |
| `344_customs_declaration` | 0.61 | 0.98 | +0.37 | 9 | -90 | -4.5 |
| `372_timesheet_grid` | 0.00 | 0.22 | +0.22 | 7 | -70 | -3.5 |

Plus 5 documents where **both** fire — the rung lowers `rowHeightTw`, which is the same variable the
cell fill raises the leading to, so the two compound:

| document | before | after | Δ | rows | Δ Σ trHeight |
|:--|--:|--:|--:|--:|--:|
| `purchase-order` | 5.30 | 14.34 | +9.04 | 12 | −120 tw |
| `370_offer_letter` | 3.47 | 7.63 | +4.16 | 8 | −80 tw |
| `eway-bill` | 0.91 | 4.08 | +3.17 | 18 | −180 tw |
| `40_devanagari_shaping_font` | 10.48 | 11.23 | +0.75 | 2 | −20 tw |
| `300_prescription_rx` | 0.06 | 0.51 | +0.45 | 5 | −50 tw |

**Mechanism.** Field `ROW_RUNG_UNDER_TW = 10` (line 54), applied once per row at line 6601:

```java
if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW)
    rowHeightTw -= ROW_RUNG_UNDER_TW;
```

Every pitch-bound row is declared **10 twips (0.5 pt) shorter than the pitch it is reproducing**.
The loss is cumulative down the table, and everything below the table moves up by the total.
Measured `Δ Σ trHeight`, exact in every case:

| document | rows | Δ | in pt |
|:--|--:|--:|--:|
| `very-long-single-column-table` | 99 | −990 tw | **−49.5** |
| `bank-statement-5-pages` | 125 | −1250 tw | **−62.5** |
| `table-with-no-header-row` | 26 | −260 tw | **−13.0** |
| `boq-tender-bill-of-quantities` | 26 | −260 tw | **−13.0** |
| `balance-sheet-and-profit-loss` | 47 | −470 tw | −23.5 |

13 pt is 27 px and 49.5 pt is 103 px at 150 DPI — the header block stays put and everything from the
table down is displaced, which is exactly the `share5` ≈ 41–47 shape these documents show.

**Provenance of the 10 twips.** The commit message: *"Google lays a declared w:trHeight about 1.5x
the declaration's own change: on mobile-bill, declared 360 lays 19.15 pt, 350 lays 18.40, 340 lays
18.15 and 380 lays 19.90."* That is a 4-point fit on **one** document whose pitch is 18.40 pt
(368 tw). On every document in cluster B the declared height **already equals the pitch** (360 tw =
18.0 pt), so subtracting anything is an arithmetic error against the pitch, not a correction of it.

### Structure signatures

Cluster A: 1 table in 30 of 53 docs, 2 in 17, 3+ in 6; 3–41 rows (median 10). Every
one is a **ruled,
single-line-per-cell table with a header row** — price lists, stamp boxes, GSTIN/PAN tables,
marksheets, payslips, restaurant menus. The common shape is "many small cells, each holding one line
shorter than its row".

Cluster B: 1 table in 10 of 26, 3 in 8; 7–125 rows, and the damage scales with row count. The
signature is a **tall, uniform-pitch table** (a register, a statement, a long bill of quantities)
where a per-row 0.5 pt error accumulates into tens of points. `very-long-single-column-table` is the
canonical case: 3 pages × ~35 rows, one table per page, repeated header.

---

## 4. Falsification tests (run, not proposed)

Each patched engine was built in a copy and the **whole 214-document corpus** re-converted.

### Test A — disable the cell-fill block (`DocxWriter.java:7011`)

| claim | result |
|:--|:--|
| restores the 53 A-only regressions to the 15 Nov cell geometry | **53 / 53 exactly** |
| changes no page-break or section count anywhere | **0 of 214** |
| changes no other document's output | **FALSIFIED** — 71 of 214 change; 13 are documents that are *not* currently regressions |

### Test B — `ROW_RUNG_UNDER_TW = 0`

| claim | result |
|:--|:--|
| restores the 26 B-only regressions' `trHeight` | **26 / 26 exactly** |
| restores the three named documents fully (cell geometry too) | **yes, identical to 15 Nov** |
| changes no page-break or section count anywhere | **0 of 214** |
| changes no other document's output | **FALSIFIED** — 61 of 214 change; 30 are not currently regressions |

### Test A+B — both hunks reverted

| claim | result |
|:--|:--|
| restores **all** regressions to the exact 15 Nov geometry | **84 / 84** |
| changes no page-break or section count anywhere | **0 of 214** |
| blast radius | 118 of 214 documents' geometry changes; **34** of those are not currently regressions |

So the honest, falsifiable statement is **not** "changes nothing else". It is:

> Reverting `ROW_RUNG_UNDER_TW` (line 54 / 6601) and the cell-fill block (7010–7014) in
> `DocxWriter.table()` restores all 84 regressions — including all three named documents — to their
> exact 15 Nov `document.xml` geometry, and changes the page count of **none** of the 214 documents.
> It also restores the 15 Nov geometry of 34 documents that are not currently regressions, which
> includes the handful these commits were written to improve (`mobile-bill`, `electricity-bill`,
> `362_price_list_dense`, `16_right_aligned_amounts_txtpos`, `36_embedded_subset_font`).

That last sentence is the real finding: **this is a trade, not a bug, and the trade was never
authorised.** Both commits pass Google's 42-check set on their own 3–5 documents and pay for it in
`share5` on 53–58 others. `regress.py`'s own docstring forbids exactly this: *"A fix that improves 20
documents and damages 1 is not a fix, it is a trade, and nobody authorised the trade."*

---

## 5. Ranked clusters

Ranked by number of documents restored to their 15 Nov state, with the "becomes clean" count second.

| # | cluster | failing metric | docs restored | docs crossing back to clean | engine code | mechanism |
|--:|:--|:--|--:|--:|:--|:--|
| **1** | **cell `w:before` raised to fill the row** (`33863086`) | `share5` ↑ | **53** (58 involved) | **29** | `DocxWriter.java:7010–7014`, inside `table()` (6011–7286), cell loop from 6634 | cell leading raised by the row shortfall → text sits 3–9 px lower inside an unchanged row |
| **2** | **row rung: `trHeight` 10 tw under pitch** (`8fb4f503`) | `share5` ↑ | **26** (31 involved) | 6 | field `DocxWriter.java:54`, applied `6601`, in `table()` | every row 0.5 pt short of its pitch, cumulative: −13 to −62.5 pt per table |
| 3 | spacer 70 % split (`8fb4f503`, `SPACER_SPEND_FRAC` line 58, used 6171) | none measurable | 0 | 0 | `DocxWriter.java:6171` | total `before+line` unchanged in all 214 → height-neutral as declared; Google-side effect unmeasurable here |
| 4 | per-row `tcBorders` separator (`139599fd`) | none measurable | 0 | 0 | — | adds ink, not height |
| 5 | A+B both | `share5` ↑ | 5 | 1 | both of the above | the rung feeds `rowHeightTw`, which feeds the cell fill |

---

## 6. Highest-leverage cluster and the change I would test

**Cluster 1, the cell fill.** 53 documents restored, 29 of them back to clean, versus 26/6 for the
rung. It is also the one whose own beneficiaries are all in the regression list.

The exact change to test, in `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`,
`private static void table(StringBuilder sb, PdfToWord.Table t, Ctx ctx)` (line 6011), lines
**7010–7014**:

```java
// current
int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
        && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
    cellBeforeTw = rowHeightTw - cellBoxTw;
}

// test
if (false && vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
        && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
    cellBeforeTw = rowHeightTw - cellBoxTw;
}
```

Then: rebuild, `ConvertAll` the 214 PDFs, diff `word/document.xml` against the `ead0d0ef` output,
and confirm (a) the 53 documents are byte-identical in cell geometry to 15 Nov, (b) page-break and
`sectPr` counts are unchanged in all 214, (c) exactly which 13 non-regression documents move — and
then re-measure those 13 through Google before landing, because that is the group the gate exists to
protect.

Because the blast radius of the isolated revert is 13 documents, the change should **not** be landed
on the docx table alone. My recommendation is to revert both hunks (`ROW_RUNG_UNDER_TW = 0` and the
cell-fill block) together and re-open `18_displacement` with the constraint that any replacement must
not raise `w:before` inside a cell whose row already carries a `trHeight`.

---

## 7. What I could not measure

- **`share5` itself.** It is computed on a Google Docs render (`probe.py:310`). I have no Google
  render in this sandbox, so I never claim a document "returns to clean" as a measurement — those
  counts are read from `RANKING-BASELINE.csv`, i.e. from the committed 15 Nov score, on the
  assumption that restoring the 15 Nov `document.xml` restores the 15 Nov score. For the 84
  regressions that assumption is checked structurally (the restored geometry is byte-identical in
  every height-bearing attribute) but not by re-rendering.
- **LibreOffice.** Not used. The instruction says prefer reading the .docx XML, and `soffice` was not
  needed: every claim here is an attribute-level fact about `word/document.xml`.
- **The identity of the 2 documents between "84 measured" and "82 reported"** — see §1.
- **The `.txt` side.** It is not part of this regression set: 209 of 214 documents are clean and the
  5 failures are `t12_word_invention`-class, unchanged between `RANKING-TXT.csv` and its baseline.

## 8. Open questions

- Whether the 34 collateral documents in the combined revert (and the 13 in the isolated one) were
  *better* on 15 Nov or better *now*. That needs a Google re-measure of those specific documents;
  `benchmarks/gverify/*.json` at HEAD records the current 42-check result, but there is no committed
  15 Nov gverify baseline to compare it against, so the direction of that trade is **not stated**
  by any data in the repo.
- Whether the 2 "allowed" regressions were the same 2 documents whose Google check count improved
  under `33863086`. The working tree that produced the report no longer exists.
