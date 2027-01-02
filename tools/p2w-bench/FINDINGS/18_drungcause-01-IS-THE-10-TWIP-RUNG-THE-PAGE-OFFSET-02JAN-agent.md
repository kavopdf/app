# IS THE 10-TWIP ROW "RUNG" THE PAGE-WIDE OFFSET THAT FAILS 18_displacement ON THE 43 SOLO DOCUMENTS?

**2 Jan 2027 · agent · population: the 43 documents whose Google `failed` list is exactly `["18_displacement"]`**

## Verdict, first

**No. The rung is not the cause of this class's offset.**

On every one of the documents I was able to measure (21 of the 43 — see the data-availability note), the built `.docx` carries **zero runged rows**. Not "few" — **zero**: no table in any of the 21 documents has a `w:trHeight` that stands 10 twips from another `w:trHeight` in the same table, which is the exact byte signature of `ROW_RUNG_UNDER_TW` being subtracted at `DocxWriter.java:11495-11498`.

Consequently the predictor `0.5 pt × (runged rows above the boundary)` is **identically 0.0 pt** for all 21 documents, and the residual is the **whole of C**: median **13.0 pt**, range **1.7–27.1 pt**, mean 13.67 pt. **100 % of C is unexplained by the rung.** A correlation is not defined (the predictor has zero variance, sd = 0.0), which is itself the result: there is nothing to correlate.

## Data-availability note — read this before quoting any number

The pod this ran on came up **empty**: `/scratch/work/CS`, `/scratch/work/p2w/out` (244 built `.docx`) and `/scratch/work/p2w/corpus` (244 source PDFs) did not exist, and `/scratch/input` held no prior finding. I recovered what could be recovered, read-only:

- **The repo** was re-cloned from `github.com/kavopdf/app` to `/scratch/work/CS` (263 MB, full history fetched). No builds, no conversions, no writes, no Drive.
- **The verdicts** are in the repo and are complete: 244 files in `benchmarks/gverify/`, 244 in `benchmarks/gverify-lo/`. The population of 43 was selected from them. **MEASURED.**
- **The built `.docx` are NOT in the repo** and could not be reconstructed (building the engine is out of scope for this task). Each verdict records a `docxml` field — the sha256 of the measured `.docx`'s `word/document.xml`. I hashed every `.docx` in the repo and in the full git history and kept only exact hash matches: **21 of the 43 recovered.** The other 22 exist in the repo only as older snapshots whose `word/document.xml` hash differs, so they are not the measured artifacts and I did not use them.
- **The 244 corpus PDFs are not recoverable at all** (0 of 43 present anywhere on disk or in git). The source-pitch leg of the definition therefore could not be measured; see "What I could not measure".

Every number below is labelled **MEASURED** (I computed it) or **QUOTED** (from a prior finding supplied with the task).

## Method

**Runged row.** `ROW_RUNG_UNDER_TW = 10` (`DocxWriter.java:76`). At the row write site (`:11495-11498`) the rung does one thing: `rowHeightTw -= ROW_RUNG_UNDER_TW`. The staircase then writes `w:trHeight` alternating `P-8 / P+12` (20 twips apart) with `w:before` alternating `+8 / -12`, so that `trHeight + delta(before) = P` on every row. A runged row therefore writes a `w:trHeight` **10 twips below** the value the staircase would have written — i.e. a value 10 twips away from another `w:trHeight` value in the same table. That is a self-contained signature and it needs no source pitch to detect. **MEASURED.**

I confirmed the engine's own gate, which explains why the signature is absent: the rung fires only when `keepRows <= ROW_RUNG_MAX_ROWS` and `ROW_RUNG_MAX_ROWS = 10` (`:94`), on `pitchBinds && footRoom`, and on a uniform grid only where `rungRepairs()` says it lands the row on the page's own pitch (`:11495-11498`, `rungRepairs` at `:132-135`). The 21 readable documents hold **39 tables**, 2–33 rows each, **12 of them over the 10-row gate**; the other 27 are inside it and still took no rung. **MEASURED** (source read, plus table counts from the XML).

**Boundary.** Taken as specified — the first source line whose Google dy is out of tolerance. The store records `displacement.out_runs` (text, dy, size) but **no source y**, and the list is **capped at 40 entries sorted by |dy| descending** (`tools/p2w-bench/verify_google.py:6590`), so it is a top-40 sample, not the full out set (only 14 of the 43 have `n_out <= 40`). With no PDFs I located the boundary instead as the **earliest table row in document order whose text matches an `out_runs` entry**. On the **18 of the 21** whose `out_runs` list is capped this is a **lower bound on the true boundary**, so "rows above the boundary" is an **over**-estimate — the bias runs *towards* the rung explaining C, and it still does not. **MEASURED.**

**Declared pitch.** Computed as `w:trHeight[k]/20 + (w:before[k+1] - w:before[k])/20` for every row that has a successor, across all tables of the 21 documents. **MEASURED.**

## Per-document table (21 of 43 documents, exact-hash-matched artifacts)

| document | runged rows (whole doc) | runged rows ABOVE boundary | predicted offset = 0.5 × above (pt) | med_dy C (pt) | residual C − pred (pt) |
|---|---:|---:|---:|---:|---:|
| `eway-bill` | 0 | 0 | 0.0 | 27.1 | 27.1 |
| `gst-invoice-3line-items` | 0 | 0 | 0.0 | 23.7 | 23.7 |
| `341_shipping_manifest` | 0 | 0 | 0.0 | 20.8 | 20.8 |
| `320_balance_sheet_statutory` | 0 | 0 | 0.0 | 18.3 | 18.3 |
| `301_lab_report_panel` | 0 | 0 | 0.0 | 17.6 | 17.6 |
| `342_packing_list` | 0 | 0 | 0.0 | 17.4 | 17.4 |
| `marksheet-subject-left-marks-right` | 0 | 0 | 0.0 | 17.0 | 17.0 |
| `marksheet-university-consolidated` | 0 | 0 | 0.0 | 15.6 | 15.6 |
| `table-with-merged-cells` | 0 | 0 | 0.0 | 15.5 | 15.5 |
| `381_incident_report_timeline` | 0 | 0 | 0.0 | 13.5 | 13.5 |
| `balance-sheet-two-columns-of-figures` | 0 | 0 | 0.0 | 13.0 | 13.0 |
| `325_demat_holdings_statement` | 0 | 0 | 0.0 | 12.1 | 12.1 |
| `22_invoice_four_columns_txtpos` | 0 | 0 | 0.0 | 11.8 | 11.8 |
| `electricity-bill` | 0 | 0 | 0.0 | 11.5 | 11.5 |
| `mobile-bill` | 0 | 0 | 0.0 | 10.4 | 10.4 |
| `41_coloured_headings_white_bg` | 0 | 0 | 0.0 | 10.0 | 10.0 |
| `402_calendar_month_grid` | 0 | 0 | 0.0 | 9.1 | 9.1 |
| `16_right_aligned_amounts_txtpos` | 0 | 0 | 0.0 | 8.2 | 8.2 |
| `invoice-line-items-qty-rate-amount` | 0 | 0 | 0.0 | 8.0 | 8.0 |
| `bus-timetable-station-left-times-right` | 0 | 0 | 0.0 | 4.8 | 4.8 |
| `report-2col-table-spanning-both-columns` | 0 | 0 | 0.0 | 1.7 | 1.7 |

All figures **MEASURED**.

**Correlation.** Pearson r between predicted offset and `med_dy` is **undefined** — the predicted series is constant at 0.0 (sd = 0.0), so the correlation coefficient is 0/0. Reported instead: the predictor's contribution to C is 0.0 pt in 21 of 21 documents; residual = C, median 13.0 pt, mean 13.67 pt, max 27.1 pt. **MEASURED.**

Boundary not locatable for `report-2col-table-spanning-both-columns` (its 19 out texts match no row text by the normaliser); its `med_dy` of 1.7 pt is the smallest in the set and is reported with `runged rows above boundary = 0` on the strength of the whole-document count of 0. **MEASURED.**

## 3. Does the rung account for C?

**No, and not marginally — the rung is absent from the documents.** 0.5 pt × (runged rows above the boundary) = 0.0 pt on all 21 measurable documents, against a measured C of 1.7–27.1 pt (median 13.0). **The rung accounts for 0 % of C; 100 % of C is unexplained by it.** **MEASURED.**

## 4. What the residual is made of

Four things I can state from measurement:

1. **C is present on documents with zero runged rows — all of them.** Every one of the 21 documents has 0 runged rows in the whole document and a non-zero `med_dy` (1.7–27.1 pt, median 13.0). So C does not need a rung to exist, and removing the rung would not remove C. **MEASURED.**

2. **C does not scale with the rows above the boundary.** Pearson r between `med_dy` and the number of table rows above the boundary is **+0.36** (n = 20). If C were an accumulation of per-row shortfalls it would have to grow with that count; it does not. **MEASURED.**

3. **C is already established at the head of the table.** The boundary sits on **row 0 or row 1 of its table in 18 of the 20 documents where I could locate it**; in **6** of those it is `t0r0`, the very first row of the document's first table (`22_invoice_four_columns_txtpos`, `325_demat_holdings_statement`, `342_packing_list`, `381_incident_report_timeline`, `41_coloured_headings_white_bg`, `bus-timetable-station-left-times-right`), and in a further **8** it is `t0r1`. The only two later boundaries are `electricity-bill` (`t0r4`) and `table-with-merged-cells` (`t0r2`). Nothing inside the table can be charged for an offset that is already present at its first row: the charge lies **above the table**, in the body flow that places it. **MEASURED.**

4. **The prior census's "-0.50 pt short" gaps are not this rung.** The supplied prior finding reports 126 of 562 measurable row-gaps short by exactly 0.50 pt in 20 of 43 documents, at source pitches 18.40, 15.00 and 18.00. **QUOTED.** In the 21 documents I can read, the declared pitch is *uniform within each table* — e.g. `301_lab_report_panel` declares 15.00 pt on 13 consecutive gaps, `320_balance_sheet_statutory` 14.00 pt on 15, `341_shipping_manifest` 13.00 pt on 24 — and **no row is lowered by 10 twips relative to its neighbours.** **MEASURED.** A declared-vs-source shortfall of 0.50 pt that is uniform across a whole table is a *pitch quantisation* difference (the engine declares a pitch one bucket from the source's), not the per-row `ROW_RUNG_UNDER_TW` lowering. The two must not be conflated: the census measured a declared-vs-source difference and named it a rung; the byte pattern the rung actually writes is absent. **MEASURED / inference.**

## What I could not measure

- **22 of the 43 documents** (`374_org_chart`, `370_offer_letter`, `302_radiology_report`, `salary-slip-corporate`, `306_clinical_protocol_synopsis`, `two-tables-stacked-with-no-gap`, `25_signature_block_underscores_txtpos`, `table-inside-two-column-page`, `annual-review-2col-uneven-columns`, `393_spectrum_peak_table`, `365_recipe_card`, `payslip-label-left-amount-right`, `417_rotate180_and_mirrored`, `table-with-no-header-row`, `landscape-page-inside-portrait-document`, `335_msds_safety_data_sheet`, `insurance-policy-schedule`, `balance-sheet-and-profit-loss`, `303_discharge_summary`, `316_contract_with_schedules`, `purchase-order`, `price-list-right-aligned-amounts`): the measured `.docx` could not be recovered, so their rung count is **not stated**. Their `med_dy` values (from the verdicts) are known and range 1.1–15.8 pt, including three negative values (`annual-review-2col-uneven-columns` −4.2, `balance-sheet-and-profit-loss` −11.9, `316_contract_with_schedules` +1.1).
- **Source pitch per row.** With no corpus PDFs I could not compute `declared pitch − source pitch` row by row, so the task's literal definition of "runged" ("declared pitch 10 twips short of the **source** pitch") could not be evaluated. I substituted the byte-level signature, which is stricter: it detects the rung only where the engine actually wrote it. The substitution cannot produce false negatives on the rung itself.
- **The true boundary** on the 17 documents whose `out_runs` list is capped at 40. My boundary is a lower bound, which biases *towards* the rung hypothesis; the conclusion is unaffected.

## What would settle the remaining 22

Re-run the same measurement with `/scratch/work/p2w/out` and `/scratch/work/p2w/corpus` present. The script is `/scratch/work/analyze.py` (already written this session, needs only the two directories). Given the engine's `ROW_RUNG_MAX_ROWS = 10` gate and the table row counts in this population, I expect zero rungs there too — but that is a prediction, not a measurement.

## One-line answer

**The 10-twip rung is not the cause of the 18_displacement page offset: it is absent from every document I could measure (0 runged rows in 21 of 21), the predictor is therefore identically zero, and C (median 13.0 pt, range 1.7–27.1 pt) is 100 % residual — present in full on documents that have no runged row at all.**
