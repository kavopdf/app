# 18_dcompen-02 — the COMPENSATION CEILING on the 44 solo-`18_displacement` documents

Sub-agent `18_dcompen-02`, 02 Jan 2027. Read-only on the engine: no engine change, no commit, no
push, no Google render. Everything Google-side is either the stored verdict in
`benchmarks/gverify/<name>.json` or a law **measured** in an earlier finding and named below.
The layout numbers are a **simulation** of the `.docx` the tree emits at HEAD, calibrated against
the stored verdicts.

---

## 0. The answer in one line

**2 of the 44** would become clean if every one of the measured Google vertical-layout laws were
compensated exactly in the emitted `.docx`: **`303_discharge_summary`** and
**`73_marksheet_subject_marks_grade`**. The 42 others still fail `18_displacement` — on every one
of them the worst run is still **1.28x to 186.6x** its own tolerance after the compensation, and the
count of over-tolerance runs still exceeds the page budget on 41 of the 42.

Adding the one measured-but-not-in-the-brief term — the baseline **inside** the box (`L5`, measured
at 7.0 and 7.5 pt Arial only) — raises the ceiling to **4 of 44** (`+393_spectrum_peak_table`,
`+402_calendar_month_grid`). That variant is reported separately in §5 and is weaker evidence.

**The law that carries the most is `L4`, the `w:trHeight` bucket**: 359.8 pt of the 977.5 pt total,
the largest term in 20 of the 44 documents, present in 42 of them — and it clears **0** documents on
its own. **No single law clears more than one document** (see §4).

---

## 1. The population, computed from the store (not from any finding)

    benchmarks/gverify/*.json : 244 verdicts
    failed == []              :  48
    failed == ["18_displacement"] : 44   <- the population of this finding

The 44 are listed in §3. Two facts about the store as it stands at HEAD, both measured this run:

* `sha256(word/document.xml)` of the rebuilt `/scratch/work/p2w/out/<name>.docx` equals the
  `docxml` field of the verdict for **44 of 44** (0 mismatches). The file I walked is the file
  Google rendered.
* the store is **fresher than the 02 Jan ceiling finding**: 6 of the 44 carry a `2027-01-02`
  stamp, 3 of them (`25_signature_block_underscores_txtpos`, `73_marksheet_subject_marks_grade`,
  `table-with-no-header-row`) at `04:49` on engine `8eaed717a7692fbb` — the same engine hash
  `corpus-convert.py` reports for the tree at HEAD. `73_marksheet_subject_marks_grade` is one of
  them and its verdict moved from `n_out 54 / worst_dy 8.0` to **`n_out 6 / worst_dy 4.3`**
  (`worst_over_tolerance` 1.37, budget 4). That is why it is a near miss here and was not one in
  the earlier finding.
* `total` checks in the store is **47** for 30 of the 44 and **42** for the other 14 (two
  `checks_stamp`s). "Clean" below means `failed == []` — every check the document is offered
  passes; the brief's "42/42" is the older stamp.

---

## 2. The laws, their constants and their arithmetic

All six are taken from findings in this directory; none was re-measured here.

| id | law | source finding | per-item arithmetic |
|---|---|---|---|
| **L1** | Google lays a line box of `r_face x w:sz` for a paragraph carrying runs whose `w:lineRule="exact"` (it ignores `w:line` under `exact`) — including paragraphs inside a table cell, whose box is ~1.15 em for the face | `02JAN-EXACT-LINE-FAMILY-...`, `18_dtrheight-exact-01-...`, `02JAN-GOOGLE-HONOURS-W-LINE-UNDER-AUTO-...` | `excess = r_face*sz - w:line/20`, signed |
| **L2** | an EMPTY paragraph whose `w:lineRule="exact"` is charged `max(2.65 pt, 2.29 x declared)` | `02JAN-EXACT-LINE-FAMILY-...` §2 (probe `31DEC-...-SPACER-EXACT-LINE-IS-2.29X-...`) | `excess = max(2.65, 2.29*L/20) - L/20` |
| **L3** | under `w:lineRule="auto"` Google honours `w:line` as `pitch = (w:line/240) x r_face x sz`; the engine's own declared model uses 1.15 em | `02JAN-GOOGLE-HONOURS-W-LINE-UNDER-AUTO-...` (ratio 1.00000 on a 7-point ladder x 2 faces x 2 sizes) | `excess = (w:line/240)*(r_face-1.15)*sz` |
| **L4** | `w:trHeight` is laid at `max(round(d/15)*15/20, cell content)` **plus 0.75 pt per row** for a table whose `insideH` border is `single sz=3` (1.0 pt for `sz=4`, 0 for `nil`/`none`); `hRule="exact"` is laid exactly as `atLeast` | `18_ddbefore-trheight-01-...` (probe B: 300->15.00, 350->17.25, 400->20.25, 500->24.75), `18_dtrheight-exact-01-...` (the border term, and `exact` == `atLeast` on 32 rows) | `excess = max(bucket+border, content_G) - max(d/20, content_D)` |
| **w:before** | honoured 1:1, no floor, no rounding | `18_ddbefore-trheight-01-...` probe A (8 values, 10..300 tw) | `excess = 0` — carries nothing, as it should |
| **L5** (variant only) | the baseline **inside** an exact paragraph's box: Google `0.9891 x r_face x sz` (7.96 pt at 7.0 pt Arial, 8.53 pt at 7.5 pt), the engine `0.8 x declared box` (`LINE_BASE`) | `02JAN-EXACT-LINE-FAMILY-...` §3 terms 8 and 9 | `excess = 0.9891*r_face*sz - 0.8*w:line/20`, per run, does not accumulate |

`r_face` (measured): Arial 1.1499, Times New Roman 1.1499, DejaVuSans 1.21533, DejaVuSerif 1.2002,
Courier New 1.1328. The 44 documents use only Arial (2278 runs), DejaVuSans (1103), Times New Roman
(614), DejaVuSerif (93), Courier New (39) and **DejaVuSansMono (4, `r_face` not stated in any
finding — carried at 1.21533, the DejaVuSans value)**. `w:lineRule` is `exact` 3535 times and
`auto` 506 times; there is no `atLeast` line.

**Absorption (the one modelling choice with leverage).** A row's advance is `max(row height, tallest
cell content)`, and the cell content is built from the *Google* boxes when L1/L3 are active. A cell
paragraph whose Google box stays under the row's `w:trHeight` therefore moves nothing but its own
baseline; one that exceeds it grows the row and moves everything below. This is the same choice the
02 Jan ceiling finding made and the stored `dy` supports (its §1).

---

## 3. The per-document table — all 44

`L1..L4` are the document totals of each law's excess in points (signed). `sum` is the total
compensable excess the document carries. `n_out` is the stored count (`out_runs` holds at most the
**top 40 by |dy|**; 29 of the 44 have `n_out > 40`, so their sampled list is a sample).
`pred n_out / budget` and `pred worst |res|/tol` are the simulation's prediction **after exact
compensation**, over the sampled out runs, against the check's own rule
(`verify_google.py` `18_displacement`: a page fails when `n_out > budget = max(2, ceil(0.05*n))`,
or every run is out, or `max|dy|/tol > 2.0`, with `tol(size) = clamp(0.35*size, 1.5, 4.5)`).

| document | laws in play | L1 | L2 | L3 | L4 | sum | stored n_out | pred n_out / budget | pred worst abs(res)/tol | clears |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|:--:|
| 73_marksheet_subject_marks_grade | L1+L2+L4 | 0.35 | 2.52 | -0.01 | -1.75 | **0.86** | 6 | 0 / 4 | 0.57 | **YES** |
| 303_discharge_summary | L2+L3+L4 | 0.00 | 7.05 | 9.91 | 2.50 | **19.46** | 37 | 0 / 3 | 0.93 | **YES** |
| 41_coloured_headings_white_bg | L1+L2+L3+L4 | 11.99 | 4.75 | -0.01 | -3.00 | **16.23** | 29 | 7 / 2 | 1.28 | no |
| 370_offer_letter | L1+L2+L3+L4 | -2.22 | 4.13 | 2.68 | 5.50 | **10.09** | 24 | 6 / 2 | 1.32 | no |
| annual-review-2col-uneven-columns | L2+L4 | 0.00 | 2.60 | -0.01 | 0.35 | **2.94** | 42 | 40 / 3 | 1.56 | no |
| report-2col-table-spanning-both-columns | L2+L3+L4 | 0.00 | 3.22 | -0.03 | 6.50 | **9.70** | 19 | 19 / 5 | 1.83 | no |
| 393_spectrum_peak_table | L2+L4 | 0.01 | 9.57 | 0.00 | 4.00 | **13.58** | 23 | 23 / 2 | 1.91 | no |
| 302_radiology_report | L1+L2+L3 | 1.13 | 3.87 | 10.43 | 0.00 | **15.43** | 30 | 30 / 2 | 2.62 | no |
| 402_calendar_month_grid | L2+L3+L4 | 0.00 | 3.10 | 2.29 | 7.50 | **12.88** | 36 | 10 / 3 | 2.92 | no |
| 316_contract_with_schedules | L1+L2+L3+L4 | -3.85 | 3.29 | 0.38 | 2.00 | **1.82** | 19 | 19 / 3 | 3.09 | no |
| balance-sheet-two-columns-of-figures | L2+L4 | 0.00 | 7.50 | -0.01 | -0.25 | **2.70** | 90 | 40 / 5 | 3.81 | no |
| 365_recipe_card | L2+L3+L4 | 0.00 | 5.70 | 5.22 | -3.00 | **8.28** | 17 | 10 / 3 | 4.09 | no |
| table-inside-two-column-page | L2+L4 | 0.00 | 2.60 | -0.00 | -0.20 | **2.40** | 40 | 31 / 4 | 4.51 | no |
| 335_msds_safety_data_sheet | L1+L2+L4 | 0.09 | 8.13 | 0.00 | 2.00 | **10.21** | 17 | 17 / 3 | 4.55 | no |
| 342_packing_list | L2+L3+L4 | 0.00 | 3.03 | 7.01 | 2.50 | **12.54** | 50 | 40 / 3 | 4.71 | no |
| invoice-line-items-qty-rate-amount | L2+L3+L4 | 0.00 | 8.32 | -0.01 | 11.00 | **19.31** | 82 | 35 / 5 | 5.38 | no |
| 374_org_chart | L1+L2+L3+L4 | 4.59 | 28.96 | 4.07 | 0.75 | **37.86** | 20 | 13 / 2 | 6.16 | no |
| 22_invoice_four_columns_txtpos | L1+L2+L4 | 9.74 | 9.44 | -0.01 | -1.50 | **18.17** | 59 | 37 / 4 | 6.26 | no |
| table-with-merged-cells | L1+L2+L4 | 29.25 | 6.39 | -0.01 | 6.75 | **42.38** | 82 | 27 / 5 | 7.89 | no |
| 16_right_aligned_amounts_txtpos | L1+L2+L4 | 7.64 | 1.87 | -0.01 | -1.00 | **8.51** | 53 | 39 / 4 | 8.20 | no |
| 325_demat_holdings_statement | L2+L3+L4 | 0.00 | 8.13 | 3.59 | 8.00 | **19.72** | 82 | 10 / 5 | 12.64 | no |
| salary-slip-corporate | L2+L4 | 0.00 | 12.53 | -0.01 | 13.70 | **26.23** | 150 | 14 / 8 | 12.87 | no |
| electricity-bill | L2+L4 | 0.00 | 10.26 | -0.00 | 21.25 | **31.50** | 118 | 17 / 7 | 15.15 | no |
| 381_incident_report_timeline | L2+L3+L4 | 0.00 | 6.19 | 6.04 | 6.00 | **18.23** | 60 | 32 / 4 | 15.93 | no |
| two-tables-stacked-with-no-gap | L2+L4 | 0.00 | 4.84 | -0.00 | 12.25 | **17.08** | 67 | 32 / 4 | 17.23 | no |
| 301_lab_report_panel | L2+L3+L4 | 0.00 | 6.97 | 7.22 | 10.50 | **24.69** | 86 | 38 / 5 | 24.17 | no |
| 25_signature_block_underscores_txtpos | L1+L2+L3+L4 | 12.12 | 4.84 | -0.02 | -0.25 | **17.95** | 26 | 14 / 2 | 24.66 | no |
| marksheet-subject-left-marks-right | L1+L2+L4 | 4.70 | 24.87 | -0.00 | 10.75 | **39.57** | 85 | 40 / 6 | 26.26 | no |
| 417_rotate180_and_mirrored | L1 | 107.44 | 0.00 | 0.00 | 0.00 | **107.44** | 8 | 8 / 4 | 27.36 | no |
| 306_clinical_protocol_synopsis | L1+L2+L4 | 0.04 | 15.61 | 0.00 | 20.00 | **35.65** | 67 | 39 / 4 | 27.58 | no |
| insurance-policy-schedule | L2+L4 | 0.00 | 10.51 | -0.01 | 20.25 | **30.76** | 97 | 25 / 6 | 32.63 | no |
| gst-invoice-3line-items | L1+L2+L4 | 6.90 | 11.31 | -0.01 | 6.50 | **24.10** | 103 | 29 / 6 | 35.95 | no |
| balance-sheet-and-profit-loss | L2+L3+L4 | 0.00 | 7.63 | -0.01 | 44.00 | **51.62** | 168 | 40 / 10 | 36.18 | no |
| landscape-page-inside-portrait-document | L2+L3+L4 | 0.00 | 7.80 | -0.03 | 9.75 | **17.52** | 92 | 25 / 7 | 38.57 | no |
| purchase-order | L2+L3+L4 | 0.00 | 6.77 | -0.01 | 12.00 | **18.76** | 99 | 13 / 6 | 39.84 | no |
| payslip-label-left-amount-right | L2+L4 | 0.00 | 12.98 | -0.01 | 0.90 | **12.05** | 97 | 5 / 6 | 43.47 | no |
| bus-timetable-station-left-times-right | L2+L4 | 0.00 | 2.52 | -0.01 | 3.30 | **5.81** | 169 | 10 / 9 | 54.20 | no |
| marksheet-university-consolidated | L2+L4 | 0.00 | 10.19 | -0.01 | 19.75 | **29.93** | 150 | 39 / 9 | 60.50 | no |
| 320_balance_sheet_statutory | L2+L3+L4 | 0.00 | 7.74 | 3.61 | 18.50 | **29.85** | 72 | 40 / 4 | 69.85 | no |
| eway-bill | L1+L2+L4 | 6.90 | 12.13 | -0.01 | 17.00 | **35.42** | 124 | 27 / 7 | 88.17 | no |
| mobile-bill | L2+L4 | 0.00 | 9.80 | -0.01 | 22.25 | **32.05** | 107 | 35 / 6 | 92.37 | no |
| table-with-no-header-row | L2+L4 | 0.00 | 2.52 | -0.00 | 24.50 | **27.02** | 180 | 36 / 11 | 100.16 | no |
| 341_shipping_manifest | L2+L3+L4 | 0.00 | 7.35 | 2.34 | 12.50 | **22.19** | 274 | 40 / 16 | 141.67 | no |
| price-list-right-aligned-amounts | L1+L2+L4 | 31.59 | 2.13 | -0.00 | 5.70 | **37.01** | 162 | 13 / 11 | 186.62 | no |

`clears` = predicted `n_out <= sum(budget over the bad pages)` **and** predicted worst ratio <= 2.0.
The pessimistic variant (counting the unsampled tail, `n_out - 40`, as still out) gives the **same 2**
documents, and the strict variant (`n_out == 0` on the sampled runs) also gives the same 2.

Rows are ordered by the predicted worst ratio. `417_rotate180_and_mirrored` has no table at all
(`L4 = 0.00`) and its 107.44 pt of `L1` is 8 runs on body paragraphs; `table-inside-two-column-page`
is the one document whose flow walk fails to map 9 of its 40 sampled out runs (§7).

### The two that clear

| document | excess | what the compensation does to the stored tail |
|---|---:|---|
| `303_discharge_summary` | 19.46 pt (L2 7.05 + L3 9.91 + L4 2.50) | the 37 out runs go to worst residual **2.59 pt** against a 2.80 pt tolerance; `Resident Medical Officer` 15.65 -> **-0.75**, `WARNING SIGNS: ...` 14.99 -> **-0.89**, the medication-table cells 14.96 -> **+2.59**. Predicted `n_out` 0, budget 3. |
| `73_marksheet_subject_marks_grade` | 0.86 pt (L1 0.35 + L2 2.52 + L4 -1.75) | its 6 out runs are all header-row cells (`Code`, `Subject`, `Max`, `Secured`, `Grade`, `Result`), dy 4.30, charge 2.52, residual **1.78** against a 3.15 pt tolerance. Predicted `n_out` 0, budget 4. |

---

## 4. The headline numbers

| scenario | documents that clear (of 44) |
|---|---:|
| **all of L1+L2+L3+L4 compensated exactly** | **2** — `303_discharge_summary`, `73_marksheet_subject_marks_grade` |
| all of L1..L4 plus the L5 baseline term | 4 — adds `393_spectrum_peak_table`, `402_calendar_month_grid` |
| L1 alone (exact line box = `r_face x sz`) | **0** |
| L2 alone (empty exact-line spacer `max(2.65, 2.29 x declared)`) | **1** — `73_marksheet_subject_marks_grade` |
| L3 alone (auto line pitch `r_face` vs 1.15) | **0** |
| L4 alone (`w:trHeight` bucket + border) | **0** |
| L5 alone (baseline inside the box) | **1** — `73_marksheet_subject_marks_grade` |

The corpus total of the compensable excess over the 44 is **977.5 pt** (mean 22.2 pt/document):
L1 **228.4**, L2 **331.6**, L3 **64.6**, L4 **359.8**. Of the 1511 sampled out runs, 447 (29.6 %)
would come inside their tolerance; 0 are inside it today. 42 of the 44 documents have their median
`|residual|` smaller than their median `|dy|` after the compensation (median over the 44:
**14.64 pt -> 4.19 pt**) — the laws are real and large, and they are simply not the whole of the
displacement.

**Why the ceiling is this low.** The compensation is a *whole-page* shift of a few points; the
conviction is *concentrated*. On `41_coloured_headings_white_bg` (the best of the 42 non-clearers)
the model's charge is 15.03 pt against a stored `dy` of 14.97 — a residual of -0.06 pt — but 7 of
its 29 sampled runs still sit 1.28x their tolerance out, against a page budget of 2. On
`balance-sheet-two-columns-of-figures` the model charges only 2.70 pt (the L2 spacer 7.50 is
cancelled by 16 borderless rows that the L4 bucket lays *shorter* than declared) and all 40 sampled
runs stay 3.81x out.

---

## 5. The law that carries the most — `L4`, the `w:trHeight` bucket

| law | total excess over the 44 | documents where it is the largest term | documents it is present in | documents it clears alone |
|---|---:|---:|---:|---:|
| **L4 `w:trHeight` bucket + border** | **359.8 pt** | **20** | 42 | 0 |
| L2 empty exact-line spacer | 331.6 pt | 13 | 43 | 1 |
| L1 exact line box = `r_face x sz` | 228.4 pt | 8 | 17 | 0 |
| L3 auto line pitch | 64.6 pt | 3 | 20 | 0 |
| L5 baseline inside the box (variant) | 7945.6 pt over every run, not a flow term | — | 42 | 1 |

`L4`'s arithmetic, measured on the 642 `w:tr` rows of the 44:

    laid_G(row) = max( round(d/15)*15/20 , tallest cell content )  +  border
    declared(row) = max( d/20 , tallest cell content )

    gross positive  373.3 pt      gross negative  -13.5 pt      net 359.8 pt
    mean 0.56 pt/row,  largest document total 44.00 pt (balance-sheet-and-profit-loss, 47 rows)

`round(d/15)*15/20` is the nearest 0.75 pt bucket (probe B, 15 rows, < 0.001 pt); `border` is
2 x sz/8 pt (0.75 pt for the 16 `sz=3` tables, 1.0 pt for the 29 `sz=4` tables, 0 for the 25 `nil`
tables) and it is charged for `hRule="exact"` exactly as for `atLeast` (32 rows, identical to
0.0001 pt, and Google rewrites `exact` as `atLeast` on the round trip).

**It is the largest term and it clears nothing.** `L4` alone clears 0 of 44 — the same answer the
row-staircase finding reached from the stored `dy` with a different implementation
(`18_drowstair-01-...`: 0 of 44 on the per-row model, 1 on the crude whole-document subtraction).
The 44 documents carry **648 `w:tr` elements**; this walk scores **642** of them as flow items
because 6 sit inside the single nested table, which is consumed as cell content instead. The two
walks agree on the verdict.

---

## 6. Validation of the simulation (three documents, against the stored `dy`)

The simulator is `/scratch/work/w/sim.py` (walk) + `drive.py` (attribution and verdict). It was
calibrated before any ceiling was quoted.

1. **Reproduces an independent implementation exactly.** The 02 Jan ceiling finding
   (`02JAN-EXACT-LINE-LEVER-CEILING-...`) computed per-document terms a/b/c from its own walk.
   Mine gives, for `balance-sheet-two-columns-of-figures`: **L2 = 7.50** against its term a
   **7.50**; for `table-with-merged-cells`: **L2 = 6.39** against its term a **6.39** and
   **L1 = 29.25** against its term b **29.25**. Three independent numbers, exact to the twip.
   (It also reproduces its `303_discharge_summary` term c 9.90 against my L3 9.91, and its
   predicted `n_out 0 / worst 0.83` against my `0 / 0.93`.)
2. **Collapses the measured `dy` on the documents whose excess is large.** `41_coloured_headings_white_bg`:
   stored `dy` 14.97 -> modelled charge 15.03 -> residual **-0.06** (tolerance 3.50); 14.28 ->
   13.83 -> 0.45; 13.58 -> 12.63 -> 0.95. `303_discharge_summary`: 15.65 -> 16.40 -> **-0.75**,
   14.99 -> 15.88 -> -0.89, 14.96 -> 12.37 -> 2.59. Over all 44 the median `|dy|` of the sampled out
   runs falls 14.64 -> 4.19 pt, and falls on 42 of the 44.
3. **Reproduces the one measured ramp.** `18_ddbefore-trheight-01` records that
   `41_coloured_headings_white_bg` declares `w:trHeight 350` against an 18.0 pt pitch and that its
   `dy` falls ~0.70 pt a row because `round(350/15)*15 = 345 = 17.25`. My walk lays that row at
   **-0.25 pt** where the content does not bind and +1.20 pt where it does (the cell box, L1) — the
   same bucket, the same sign, the same two regimes.

Honest limits of the calibration: the check is on **residuals**, and the residual is not zero
anywhere — it is the part of `dy` no law here explains (the page-foot block and the constant page
offset of `18_dresid-02-01-...`, the engine's own modelling error, and the matcher artifact on
duplicated cell text).

---

## 7. What is and is not computable from the `.docx` alone

**Computable from `word/document.xml` alone (and computed here):**

* every paragraph's `w:before`, `w:after`, `w:line`, `w:lineRule`, run sizes and faces, and whether
  it carries runs or is empty — so **L1, L2, L3** exactly;
* every row's `w:trHeight`, `hRule`, `w:tblBorders/insideH`, and the tallest cell content — so
  **L4** exactly;
* the flow order of paragraphs and rows, and hence the cumulative excess above any text;
* the per-run **L5** term, once the 0.9891 constant is granted (it is not derivable from the docx).

**Not computable from the `.docx` — the numbers come from the store, or are simulation:**

* **`dy` itself.** `med_dy`, `worst_dy`, `n_out`, `runs_matched`, `pages[].budget` and `out_runs`
  are read from `benchmarks/gverify/<name>.json`; there is no Google render in this run. The
  absolute render baselines are not in the store — only `dy`, and only for the **top 40** runs by
  `|dy|`.
* **The runs that were already inside tolerance.** They are not stored, and subtracting a positive
  excess pushes a `dy ~ 0` run *up*, so the corrected `n_out` can only be **larger** than the count
  I compute over the sampled out runs. **Every "clears" number here is therefore an upper bound**,
  exactly as in `18_drowstair-01-...`. This makes the 2 safe in the direction that matters and the
  42 conservative in the other.
* **Attribution of a stored `out_run` to a paragraph.** Text prefix match (the store truncates at 40
  characters), then a monotone assignment inside each group of runs sharing a candidate set, by
  `dy` order. 1502 of the 1511 sampled out runs match a paragraph; the 9 that do not are all in
  `table-inside-two-column-page`, whose flow walk is invalid anyway (a landscape page inside a
  portrait document, `18_ddeclared-vs-source-01-...` §5) — those 9 are charged the document total.
* **The per-run baseline term L5.** Its constant is measured at two points only (7.0 and 7.5 pt
  Arial, `02JAN-EXACT-LINE-FAMILY-...` terms 8/9) and is applied to every face here; the 4-of-44
  variant rests on it. It is also why adding L5 makes some documents *worse* (it can be negative):
  `salary-slip-corporate` goes from 14 to 39 out runs, `table-with-merged-cells` from 27 to 36.
* **The unexplained residual.** `18_dresid-02-01-...` measures a constant page offset of +5.5 pt
  median on top of the staircase, a real page-foot block (-83 to -192 pt) and a matcher artifact
  that wraps `dy` by whole row pitches on duplicated cell text. None of those is a vertical-layout
  law over the `.docx`, and none is compensated here — which is why 42 documents keep a worst run
  far outside tolerance.
* **Whether an engine change can actually write the compensated docx.** This finding computes what
  the *arithmetic* would be if it could. It does not build or render the arm. (One caveat is
  already measured: on `balance-sheet-two-columns-of-figures` no single spacer value closes the
  document — `02JAN-EXACT-LINE-FAMILY-...` §5, seven Google variants.)

---

## 8. What the numbers say to the next run

* The vertical-layout laws are **worth 977.5 pt of the 44 documents' displacement** and they close
  **2 documents, not 44**. The remaining 42 are not short of a law; they are short of the residual
  named in `18_dresid-02-01-...`: a page-foot trailing block (negative, -83 to -192 pt), a constant
  page offset of +5.5 pt median, and the matcher's `dy` on duplicated cell text.
* **Do not spend a run on the `w:trHeight` bucket alone** — 359.8 pt of excess, the largest term in
  20 of the 44, and it clears 0 of 44 on its own (the same conclusion as `18_drowstair-01-...`).
* The two documents that do clear are both **near misses in the store** (`73_marksheet` at
  `worst_over_tolerance` 1.37 with `n_out` 6 against a budget of 4; `303_discharge_summary` at
  `worst_dy` 15.6 with a 15.0 median). They are where a compensation would land first.

---

## 9. Scripts (all under `/scratch/work/w`, not committed)

| script | what it does |
|---|---|
| `sim.py` | the walk and the laws: `para`, `box`, `baseline_within`, `table_rows`, `row_height`, `flow`, `slots` |
| `drive.py` | `run_doc(name, laws)` — per-law excess, attribution of the stored `out_runs`, predicted verdict |
| `runall.py`, `final.py` | the seven law-sets over the 44 -> `final44.json` |
| `perlaw.py` | per-document per-law totals -> `perlaw.json` |
| `stats.py`, `stats2.py` | L4 gross/net, L5 totals, the validation medians |
| `table.py`, `mktable.py` | the §3 table -> `table44.json`, `table44.md` |
| `survey.py`, `tblsurvey.py` | the face / lineRule / tblBorders / trHeight survey quoted in §2 |

    git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
    bash tools/p2w-bench/corpus-fetch.sh                 # 244 PDFs, 0 missing
    bash tools/p2w-bench/jdk-fetch.sh
    bash tools/p2w-bench/build-engine.sh                 # ConvertAll ready
    python3 tools/p2w-bench/corpus-convert.py --ensure   # 244 .docx in 2.2 min
    python3 /scratch/work/w/final.py                     # the ceiling

Working-tree note: the only tracked file that differs after the setup is
`tools/p2w-bench/TRACE.md`, which the repo's own `build-engine.sh` appends to; nothing in the
engine, the bench or the verdict store was modified by this run, and nothing was committed or
pushed.
