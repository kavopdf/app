# 18_displacement — mechanism census of the 44 documents whose only failing Google check it is

**Run:** read-only analysis, 23 Dec 2026. No build, no engine change, no Google Drive call.
Every number below is printed from a named file by a script in this run. Where a quantity could not
be obtained it says **not determined**.

---

## 0. The population, and where the numbers come from

| quantity | value | source |
|---|---:|---|
| documents in the Google store | 244 | `benchmarks/gverify/*.json`, 244 files |
| documents failing `18_displacement` | 208 | `benchmarks/gverify/*.json`, field `failed` |
| documents failing exactly one check | 45 | same |
| of those, whose single failure is `18_displacement` | **44** | same |
| the one other single-failure document | 1 | `44_coloured_underlined_hyperlinks`, fails `40_link_targets` |
| engine hash stamped on the records | `64b0ff96fafdab9b` | `benchmarks/gverify/<doc>.json` → `engine` |
| matched runs across the 44 | 3,411 | `displacement.runs_matched`, summed |
| runs out across the 44 | 2,900 | `displacement.n_out`, summed |
| LOW (render sits below source, `med_dy > 0`) | 38 | `displacement.med_dy` |
| HIGH (`med_dy < 0`) | 6 | same |
| documents with `worst_dy ≥ 100` pt | 9 | `displacement.worst_dy` |
| documents whose `out_runs` list is truncated at 40 | 23 | `displacement.n_out > 40` |

The check's own standard, read from `tools/p2w-bench/verify_google.py` (the `18_displacement` block,
`_tol`, `TAIL_FACTOR` and the `page_report` loop):

* a run is **out** if its baseline origin is further than `_tol(size) = clamp(0.35*size, 1.5, 4.5)` pt
  from the source baseline, in reading space;
* a page **fails** if `n_out > budget` where `budget = max(2, ceil(0.05*n))`, **or** every run on the
  page is out, **or** the worst run exceeds `TAIL_FACTOR = 2.0` times its own tolerance;
* `dy = render_roy - source_roy`, and `roy` grows **down** the page, so **positive dy = render sits low**.

Two properties of the stored record shape everything that follows, and both are stated in the source:

1. **`out_runs` is the top 40 by `|dy|`**, sorted descending — `_out` is built and then sliced `[:40]`
   (`verify_google.py`, the `out_runs = [...]` line). For the 23 documents with `n_out > 40` this list
   is the **worst 40 runs, not a sample**, so it cannot be used to say "most runs are fine", and any
   statistic computed on it is conditioned on being large.
2. **`n_out` is summed only over FAILING pages** — `page_report` is appended only inside the
   `if _fails:` branch. So `n_out / runs_matched` is a coverage of the *failing* pages, not of the
   document.

---

## 1. What could not be measured, and what was done instead

**The store carries no per-run y coordinate.** `dy` is stored, `roy` is not. So the phrase "the render
grows with each line" cannot be *observed* in this store; it can only be *inferred* from the shape of
the distribution of `|dy|` across the displaced runs. That inference is what §2 does, and §2 says
where it is weak.

Three further limits, all of which bear on §4:

* **The corpus PDFs are not present.** `/scratch/work/p2w/corpus` does not exist and is not in the
  repository (it is fetched by `tools/p2w-bench/corpus-fetch.sh`, which needs Google Drive — out of
  scope for this run). So the source-PDF side of question 2 is **not determined from the corpus**;
  structure was read from the built `.docx` instead (see the next point).
* **The built `.docx` is not provably the measured build.** The store's `docxml` field is a sha256
  (`082d94c9…` for `eway-bill`) that matches **neither** the sha256 of the repo `.docx` file **nor**
  the sha256 of its `word/document.xml`: 0 of the 44 `.docx` in `tools/engine-verify/--help/` reproduce
  their stored `docxml`. Structure (does the document have a table, an image) is build-stable, so §4
  uses it; nothing in §4 depends on the bytes being identical.
* **A prior census of this same class exists and is used as an independent cross-check**, not as an
  authority: `tools/p2w-bench/FINDINGS/18-DISPLACEMENT-RESIDUAL-CLASSES-22-OF-47-ARE-A-PER-LINE-PITCH-SHORTFALL-20DEC-agent.md`
  ("the prior census"). It classified **47** documents on engine `76ea28c21e01ef34` into four classes.
  The store has since been **re-measured** on `64b0ff96fafdab9b` and the population is now **44**
  (41 shared, 3 new, 6 gone). The numbers have moved materially — e.g. `bus-timetable` `med_dy` 10.1 →
  4.8, `303_discharge_summary` 19.2 → 15.0, `eway-bill` 33.1 → 27.1, `334_patent_document` `n_out`
  18 → 2 — so the classification below is **re-derived from the current store** and then compared.

---

## 2. The classification rule

The brief asks for three shapes. The prior census's four classes map onto them exactly, and the
mapping is used so the two documents do not disagree about vocabulary:

| brief's shape | prior census class | what it means |
|---|---|---|
| **(a) uniform block shift** | (i) constant offset, whole page **+** (ii) constant offset starting at a table top | every displaced run sits at *one* level; dy does not depend on position |
| **(b) monotonic accumulation down the page** | (iii) growth down the page | displaced runs form a *graded ladder*; dy rises with position |
| **(c) small tail** | (iv) localised, a few runs, one region | most runs inside tolerance; the verdict rests on a minority |

Class (i) and (ii) are merged because both are a **constant** offset — (ii) merely begins partway down
the page — and a constant is a constant: it is the same lever that removes it.

The deciding statistics, all computed from the store (script: `stats.py`, `classify.py` in this run):

* `cover = n_out / runs_matched`
* `S = max|dy| / median|dy|` over the reported out-runs — how much the displaced runs disagree
* `n_distinct` — the number of distinct `|dy|` levels among the out-runs
* `step` — the median gap between consecutive distinct sorted `|dy|` levels
* `ap_cv` — the coefficient of variation of those gaps. **`ap_cv ≈ 0` is the signature of an exact
  arithmetic progression**, i.e. a per-line ramp, and it is the sharpest instrument here
* `slack_min` — the smallest out-run's distance beyond *its own* tolerance. A value near 0 means the
  ramp is crossing the tolerance line at its bottom end, which a constant offset cannot do

Assignment order: **(c)** if the document's out-runs are a small minority (`cover ≤ 0.20` with
`n_out ≤ 12`) or every run of a very short page is out; else **(b)** if `ap_cv ≤ 0.10` with
`n_distinct ≥ 8`, or if the displaced runs form a graded ladder rather than one modal level; else
**(a)**.

Where this rule and the prior census disagreed (8 of the 41 shared documents) the actual level lists
were printed and inspected one by one (§3.1). Five of those eight resolved in favour of the prior
class on the evidence, two were genuine re-measurements, and one was a class boundary that does not
matter to the brief (both sides map to shape (a)).

**The cut is not a natural break, and this should be said plainly.** The distribution of `S` across
the 44 is continuous from 1.05 to 19.38 with no gap wider than 1.64× (`bus-timetable` 11.80 → 19.38).
The three shapes are therefore assigned by a *stated criterion applied to a continuum*, not read off a
bimodality. The evidence strings in §3 exist so a reader can re-cut the borderline cases.

---

## 3. The 44, one row each

Legend. `med` = `displacement.med_dy` (signed pt). `worst` = `displacement.worst_dy` (pt).
`out/runs` = `displacement.n_out` / `displacement.runs_matched`. `cover` = out/runs. `S`, `ndist`,
`step` as §2. `modal` = the most populated `|dy|` level (±0.35 pt) and its share **of the reported
list**, which is the worst-40 subset for the 23 documents marked `T`. `tbl%` = share of the built
document's characters that sit inside a `w:tbl`. `img` = number of `a:blip` images in the built
document. Every column is from `benchmarks/gverify/<doc>.json` except `tbl%` and `img`, which are from
`tools/engine-verify/--help/<doc>.docx` (`word/document.xml`).

### (a) uniform block shift — 18 documents

| document | med | worst | out/runs | cover | S | ndist | step | modal (share of list) | tbl% | img |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| `mobile-bill` T | 10.4 | 174.9 | 107/112 | 0.96 | 9.02 | 18 | 0.75 | 20.22 ×6 (15%), range 14.51–174.87 | 67 | 0 |
| `marksheet-university-consolidated` T | 15.6 | 163.3 | 150/164 | 0.91 | 7.92 | 13 | 3.02 | 20.27 ×24 (60%), range 20.11–163.26 | 57 | 0 |
| `eway-bill` T | 27.1 | 162.1 | 124/129 | 0.96 | 4.79 | 10 | 3.56 | 33.33 ×7 (18%), range 28.13–162.07 | 74 | 0 |
| `insurance-policy-schedule` T | 19.0 | 154.3 | 99/107 | 0.93 | 7.10 | 16 | 0.50 | 20.85 ×13 (32%), range 20.63–154.30 | 67 | 0 |
| `bus-timetable-station-left-times-right` T | 4.8 | 119.4 | 169/177 | 0.95 | 19.38 | 23 | 0.03 | 6.11 ×34 (85%), range 5.78–119.39 | 75 | 0 |
| `purchase-order` T | 9.6 | 105.4 | 102/106 | 0.96 | 8.19 | 18 | 0.28 | 13.09 ×14 (35%), range 11.37–105.37 | 35 | 0 |
| `gst-invoice-3line-items` T | 23.7 | 98.3 | 103/106 | 0.97 | 4.06 | 7 | 8.95 | 24.18 ×15 (38%), range 23.68–98.28 | 51 | 0 |
| `landscape-page-inside-portrait-document` T | 9.7 | 76.6 | 92/107 | 0.86 | 5.93 | 8 | 0.75 | 12.43 ×8 (20%), range 11.68–76.64 | 21 | 0 |
| `two-tables-stacked-with-no-gap` T | 14.5 | 50.5 | 67/72 | 0.93 | 3.08 | 9 | 0.43 | 15.66 ×10 (25%), range 14.36–50.46 | 65 | 0 |
| `16_right_aligned_amounts_txtpos` T | 8.2 | 32.7 | 53/64 | 0.83 | 3.38 | 13 | 0.72 | 8.55 ×12 (30%), range 6.26–32.65 | 65 | 0 |
| `invoice-line-items-qty-rate-amount` T | 8.0 | 30.9 | 82/87 | 0.94 | 2.88 | 13 | 0.42 | 11.47 ×10 (25%), range 8.72–30.87 | 45 | 0 |
| `342_packing_list` T | 17.4 | 18.6 | 50/51 | 0.98 | 1.07 | 15 | 0.17 | 18.12 ×18 (45%), range 11.28–18.60 | 35 | 0 |
| `370_offer_letter` | 12.8 | 15.8 | 26/35 | 0.74 | 1.19 | 18 | 0.27 | 13.08 ×11 (42%), range 3.91–15.83 | 24 | 0 |
| `73_marksheet_subject_marks_grade` T | 7.9 | 11.8 | 58/64 | 0.91 | 1.41 | 7 | 0.25 | 8.15 ×18 (45%), range 7.65–11.85 | 45 | 0 |
| `362_price_list_dense` T | 7.7 | 11.1 | 255/258 | 0.99 | 1.45 | 2 | 3.45 | 7.67 ×37 (92%), range 7.67–11.12 | 95 | 0 |
| `27_two_column_left_short_txtpos` | −2.5 | 5.3 | 12/33 | 0.36 | 1.43 | 10 | 0.33 | 3.18 ×6 (50%), range 3.15–5.30 | 64 | 0 |
| `report-2col-table-spanning-both-columns` | 1.7 | 5.1 | 19/90 | 0.21 | 1.39 | 17 | 0.11 | 3.42 ×11 (58%), range 2.73–5.09 | 10 | 0 |
| `53_single_space_body_15_headings` | −2.1 | 4.8 | 7/23 | 0.30 | 1.08 | 7 | 0.17 | 4.48 ×4 (57%), range 3.72–4.83 | 0 | 0 |

**Why this is a block shift, not a ramp.** The modal level holds a large share of the list and the
remainder is a sparse *escalating tail*, not a ladder: `362_price_list_dense` is 37 of 40 at exactly
7.67 with 3 at 11.12; `bus-timetable` is 34 of 40 inside 5.78–6.11 with 5 outliers out to 119.4;
`marksheet-university-consolidated` is 24 of 40 at 20.27 with a 16-run tail to 163.3. A per-line ramp
would put *no* large mass at a single level. The `S` values are large for these documents precisely
because the tail is far out, not because the body is graded — which is why `S` alone cannot be the
classifier and the modal share is reported alongside it.

### (b) monotonic accumulation down the page — 20 documents

| document | med | worst | out/runs | cover | S | ndist | step | modal (share of list) | tbl% | img |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| `table-with-no-header-row` T | 11.1 | 371.7 | 196/215 | 0.91 | 11.80 | 20 | 1.25 | 21.50 ×5 (12%), range 20.36–371.71 | 77 | 0 |
| `341_shipping_manifest` T | 20.8 | 328.3 | 274/304 | 0.90 | 10.85 | 23 | 7.72 | 28.74 ×9 (22%), range 28.26–328.26 | 86 | 0 |
| `320_balance_sheet_statutory` T | 18.3 | 143.0 | 72/73 | 0.99 | 5.50 | 18 | 1.00 | 19.26 ×4 (10%), range 19.26–143.00 | 67 | 0 |
| `marksheet-subject-left-marks-right` T | 17.0 | 90.6 | 85/109 | 0.78 | 2.96 | 23 | 0.20 | 30.46 ×13 (32%), range 27.43–90.63 | 63 | 0 |
| `electricity-bill` T | 11.5 | 65.2 | 118/125 | 0.94 | 2.59 | 16 | 0.65 | 22.57 ×5 (12%), range 21.87–65.17 | 66 | 0 |
| `325_demat_holdings_statement` T | 12.1 | 48.6 | 82/84 | 0.98 | 2.76 | 6 | 1.00 | 12.12 ×19 (48%), range 12.12–48.57 | 72 | 0 |
| `25_signature_block_underscores_txtpos` | 9.8 | 40.8 | 26/39 | 0.67 | 1.59 | 14 | 1.48 | 37.63 ×6 (23%), range 5.98–40.83 | 24 | 0 |
| `22_invoice_four_columns_txtpos` T | 11.8 | 38.9 | 59/71 | 0.83 | 2.71 | 16 | 0.81 | 13.22 ×9 (22%), range 11.18–38.85 | 59 | 0 |
| `316_contract_with_schedules` | 7.6 | 34.3 | 30/42 | 0.71 | 2.23 | 21 | 0.43 | 15.74 ×7 (23%), range 3.69–34.30 | 9 | 0 |
| `table-with-merged-cells` T | 15.5 | 20.5 | 82/87 | 0.94 | 1.09 | 6 | 1.25 | 17.25 ×8 (20%), range 15.50–20.50 | 50 | 0 |
| `402_calendar_month_grid` | 9.1 | 18.6 | 36/46 | 0.78 | 1.88 | 11 | 0.22 | 9.13 ×9 (25%), range 6.93–18.63 | 59 | 0 |
| `303_discharge_summary` | 15.0 | 15.6 | 37/45 | 0.82 | 1.05 | 17 | 0.49 | 14.96 ×21 (57%), range 2.75–15.65 | 16 | 2 |
| `41_coloured_headings_white_bg` | 10.0 | 15.0 | 29/36 | 0.81 | 1.38 | 16 | 0.70 | 12.19 ×5 (17%), range 4.42–14.97 | 49 | 0 |
| `321_auditors_report` | 5.9 | 13.3 | 23/34 | 0.68 | 1.59 | 23 | 0.45 | 3.37 ×1 (4%), range 3.37–13.34 | 0 | 0 |
| `annual-review-2col-uneven-columns` T | −6.8 | 13.3 | 42/44 | 0.95 | 1.90 | 31 | 0.35 | 4.33 ×6 (15%), range 4.14–13.35 | 93 | 0 |
| `313_power_of_attorney` | 5.6 | 12.8 | 19/30 | 0.63 | 1.54 | 19 | 0.50 | 3.82 ×1 (5%), range 3.82–12.82 | 0 | 0 |
| `310_court_judgment` | 4.7 | 11.6 | 16/28 | 0.57 | 1.50 | 16 | 0.50 | 3.97 ×1 (6%), range 3.97–11.56 | 0 | 0 |
| `29_dot_leaders_txtpos` | −1.2 | 9.3 | 12/52 | 0.23 | 1.86 | 7 | 0.66 | 4.56 ×4 (33%), range 3.81–9.26 | 4 | 0 |
| `61_two_col_abstract_spanning` | −4.4 | 8.6 | 26/39 | 0.67 | 1.52 | 18 | 0.35 | 4.07 ×6 (23%), range 3.29–8.56 | 62 | 0 |
| `legal-pleading-us-01` | −2.4 | 7.7 | 25/56 | 0.45 | 1.37 | 25 | 0.17 | 4.06 ×5 (20%), range 3.54–7.67 | 86 | 0 |

**The four exact ramps, and why they are exact.** `ap_cv` — the variability of the gaps between
distinct `|dy|` levels — is **0.02 for `321_auditors_report`, 0.00 for `313_power_of_attorney`, 0.07
for `310_court_judgment` and 0.02 for `legal-pleading-us-01`** (`stats.py`). Every other document in
this bucket has `ap_cv ≥ 0.19`. A near-zero `ap_cv` with `n_distinct` 16–25 means the displaced runs
sit on an **evenly spaced ladder with no repeats** — `310` is 3.97, 4.47, 4.97 … 11.56; `313` is 3.82,
4.32, 4.82 … 12.82. That is a per-line rate, measured, and it is the only unambiguous accumulation
signature the store can produce without a y coordinate.

`slack_min` corroborates it: the bottom of each of these ladders sits **just above its own tolerance**
— 0.47 pt for `310`, 0.32 for `313`, 0.05 for `321`, 0.04 for `legal-pleading` — which is what a ramp
that begins inside tolerance and grows out of it looks like.

The prior census reached the same four independently and by a different route: it measured `310` and
`313` at **exactly 0.50 pt per line** and `legal-pleading` at a slope of **−0.716 pt/100 pt with
R² = 1.0000 over 25 of 25 runs** (prior census §1, §4), which is 0.172 pt per 24 pt line. The `step`
column here gives 0.50, 0.50 and 0.17 — the same three numbers from a different store.

### (c) small tail / localised — 6 documents

| document | med | worst | out/runs | cover | S | ndist | step | modal (share of list) | tbl% | img |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| `374_org_chart` | 4.5 | 61.6 | 20/21 | 0.95 | 2.55 | 11 | 0.47 | 3.20 ×5 (25%), range 2.72–61.62 | 22 | 0 |
| `417_rotate180_and_mirrored` | 2.3 | 51.5 | 8/8 | 1.00 | 1.68 | 8 | 5.61 | 9.88 ×1 (12%), range 9.88–51.47 | 0 | 0 |
| `334_patent_document` | 1.2 | 25.9 | 2/32 | 0.06 | 1.82 | 2 | 23.30 | 2.63 ×1 (50%), range 2.63–25.93 | 0 | 0 |
| `413_tagged_pdf_actualtext` | 15.8 | 21.8 | 2/2 | 1.00 | 1.38 | 2 | 12.00 | 9.82 ×1 (50%), range 9.82–21.82 | 0 | 0 |
| `414_transparency_softmask` | 15.8 | 21.8 | 2/2 | 1.00 | 1.38 | 2 | 12.00 | 9.82 ×1 (50%), range 9.82–21.82 | 0 | 0 |
| `415_inline_images` | 15.8 | 21.8 | 2/2 | 1.00 | 1.38 | 2 | 12.00 | 9.82 ×1 (50%), range 9.82–21.82 | 0 | 1 |

This bucket is not homogeneous, and saying so matters more than forcing a label:

* `334_patent_document` is the **clean small tail**: 2 of 32 matched runs out (6%), at 25.93 and 2.63.
  The far one is 5.8× its own tolerance. It also fails *only* through the tail clause — `n_out` 2 ≤
  `budget` 2 (`displacement.pages[0]`), so the count clause passes and the verdict rests entirely on
  one run.
* `413`/`414`/`415` are the **degenerate 2-run page**: `runs` 2, `n_out` 2, `every_run_out` true. Two
  lines displaced by 9.82 and 21.82 pt — a 2.22× ratio, so the two lines did *not* move together, and
  with n = 2 the shape cannot be separated from a 2-point ladder. The prior census put these in (iv)
  for the same reason ("the page has 2 matched runs and both are out").
* `417_rotate180_and_mirrored` is a **sign-mixed** case: 4 of its 8 out-runs have positive `dy` and 4
  negative (`stats.py`), which is why `med_dy` is 2.3 while every run is 9.88–51.5 pt out. Its signed
  median is meaningless; the 180°/mirrored projection is what makes it look like a tail.
* `374_org_chart` **does not fit cleanly and is flagged as such**: its 20 out-runs are **bimodal**, ten
  at 43.76–61.62 and ten at 2.72–4.53, with a 39 pt gap between the groups and nothing in between. It
  is one region displaced (the chart nodes), not a page ramp and not a block shift.

### 3.1 Agreement with the prior census, and the eight disagreements

On the **41 documents the two populations share, 33 agree** (`classify.py`). The eight that differ were
each resolved by printing the level list:

| document | prior | here | resolution |
|---|:--:|:--:|---|
| `22_invoice_four_columns_txtpos` | iii | **iii** | Prior upheld. The list is a descending staircase in groups of four — 23.22×2, 21.85×2, 16.52×4, 15.17×4, 14.32×4, 13.22×4, 12.62×4, 11.78×4, 11.18×2 — i.e. four columns sharing one `dy` per row. My `S`-band rule misread it as (a); the four-run grouping is the discriminator. |
| `electricity-bill` | iii | **iii** | Prior upheld. Continuous fine staircase 29.87 → 21.87 in steps of ~0.5 pt with repeated levels, plus 3 outliers to 65.17. |
| `marksheet-subject-left-marks-right` | iii | **iii** | Prior upheld. Graded low end 27.43, 27.68, 27.83 … 28.83 then a modal band at 30.46 and 4 escalating outliers. |
| `table-with-merged-cells` | iii | **iii** | Prior upheld. Six evenly populated discrete levels 20.5 ×7, 20.0 ×7, 18.75 ×8, 17.25 ×8, 16.75 ×6, 15.5 ×4 — a row-quantised staircase spanning only 5.0 pt, which is why `S` is 1.09 and the band rule fails. |
| `marksheet-university-consolidated` | i | **i** | Prior upheld. 24 of 40 at 20.27 plus a 16-run escalating tail to 163.26 — a modal plateau, not a ladder. |
| `334_patent_document` | iii | **(c)** | **Genuine re-measurement.** `n_out` was 18/32 in the prior store; it is **2/32** now. With two runs out, at 2.63 and 25.93, this is a tail, not a ladder. |
| `53_single_space_body_15_headings` | iv | **(a)** | **Re-assigned.** 7 of 23 runs out, all inside 3.72–4.83 (span 1.11), no ladder, no far run — a small constant offset on a minority, not "a few runs far out". It fails on the **count** clause (7 > budget 2), not the tail clause. |
| `362_price_list_dense` | ii | **(a)** | **Boundary only.** Both are shape (a). 37 of 40 at exactly 7.67 with cover 0.99 reads as whole-page rather than starting-at-a-table-top; immaterial to the brief. |

The three documents not in the prior census were classified here for the first time:
`342_packing_list` → (a), `29_dot_leaders_txtpos` → (b), `374_org_chart` → (c).

**Counts.** (a) **18**, (b) **20**, (c) **6**; 18 + 20 + 6 = 44, and the three lists are disjoint and
cover the population exactly (`final.py`).

| bucket | n | median `tbl%` | `tbl%`=0 | `tbl%`≥0.5 | `img`>0 | median `worst` | median `cover` |
|---|---:|---:|---:|---:|---:|---:|---:|
| (a) uniform block shift | 18 | 0.54 | 1 | 10 | 0 | 41.6 | 0.93 |
| (b) accumulation | 20 | 0.59 | 3 | 12 | 1 | 19.6 | 0.80 |
| (c) small tail | 6 | **0.00** | **5** | **0** | 1 | 23.9 | 1.00 |

---

## 4. Does the bucket predict a table, an inline image, or plain flowing text?

Sources: `tbl%` and `img` per document from `tools/engine-verify/--help/<doc>.docx`
(`word/document.xml`); the "out-runs inside a table" column from matching each stored `out_run.text`
against text nodes that have a `w:tbl` ancestor (`profile2.py`). The corpus PDFs are absent (§1), so
the source-side check is **not determined**; the built `.docx` is the evidence.

### 4.1 The clean result: bucket (c) is table-free, and no table-dominant document is in (c)

| bucket | median share of out-runs sitting inside a `w:tbl` |
|---|---:|
| (a) | 0.91 |
| (b) | 0.83 |
| (c) | **0.00** |

* **All 5 of the 6 documents in (c) have `tbl% = 0`** — no table at all. The sixth, `374_org_chart`,
  is at 0.22. And **0 of the 22 table-dominant documents (`tbl% ≥ 0.5`) are in (c).** So "has a
  table" predicts **not-(c)** with no exceptions in this population, and (c) predicts "flowing text or
  shapes" 5 times out of 6.
* The **only inline image in the whole 44** is in `415_inline_images` (`img` = 1), which is in (c). One
  document is too few to make images a predictor: **images do not predict anything here.** The second
  `img` count anywhere is `303_discharge_summary` (2 blips), in (b).
* **The bucket does *not* separate (a) from (b).** Median `tbl%` is 0.54 for (a) and 0.59 for (b);
  table-dominant counts are 10/18 and 12/20. Both buckets are table documents. The displaced runs sit
  inside a table 91% of the time in (a) and 83% in (b) — indistinguishable.

So the honest answer to question 2 is a **partial yes**: the shape predicts structure only at the
(c)-versus-everything-else boundary. Between (a) and (b), structure is the same and the shape is
carried by the *distribution of `dy`*, not by what the page is made of.

### 4.2 What does separate (a) from (b): magnitude, not structure

`worst_dy` median is 41.6 pt for (a) against 19.6 pt for (b) — but that is close to circular, since
magnitude is an input to the classifier. The substantive difference is that in (a) the large `worst_dy`
is a **single far outlier on a tightly-banded body** (all 9 documents with `worst_dy ≥ 100` pt are in (a) or (b) — 6 in (a), 3 in (b) — and in
(a) the modal level typically holds 15–92% of the list), whereas in (b) the
displacement is spread across the body. Both are table documents; only the `dy` shape differs.

### 4.3 A structural signal that does *not* work, stated so it is not retried

**Face does not predict the bucket.** Dominant `w:rFonts w:ascii` per document: (a) is 10 Arial-
dominant, 5 Times New Roman, 3 DejaVuSans; (b) is 9 DejaVu-family, 6 Times New Roman, 4 Arial, 1
Courier; (c) is 4 Arial, 2 DejaVuSans. Arial-dominant documents appear in all three buckets, so the
face cannot be used to place a document in a shape.

---

## 5. Per bucket: what one engine change must do, and which refuted levers the shape rules out

The test applied throughout is **functional form**: a lever can only be the cause of a shape if the
quantity it changes has the right *form* — a constant applied once, a rate multiplied by line count,
or a term confined to one element.

### 5.1 Bucket (a) — uniform block shift, 18 documents

**What a single change must do.** Remove a **one-time vertical quantity** applied once at a block or
page boundary — the gap before a block, the top padding of a table, a page-origin difference. It must
*not* be per line: the body of these documents sits at one level (`362_price_list_dense` 37 of 40 at
exactly 7.67; `bus-timetable` 34 of 40 inside a 0.33 pt band), and a per-line term cannot produce a
constant.

**Ruled out by this shape:**

* **The LIVE lever — reading the face's own typo line box instead of `AUTO_LINE_EM = 1.15` — is ruled
  out for this bucket.** It is a *rate*: it changes the advance per line, so its error is proportional
  to the number of lines and is zero at the top of the block. These documents show no such gradient
  (their `ap_cv` is 0.62–4.55, or undefined where only two levels exist as in
  `362_price_list_dense` — in no case an arithmetic progression). Applying it would *add* a ramp where
  none exists.
* **A per-paragraph guard on that constant** — same form, same refutation.
* **The source's baseline pitch carried in `w:spacing w:before`** — a per-line quantity by
  construction; cannot produce a constant.
* **A global line-height constant** — a rate; cannot produce a constant either.
* **The `w:after` row-height arm, the foot gap, and row height as the family's cause are *not* ruled
  out by this shape** — those are one-time quantities and could in principle produce (a). They are
  excluded by **measurement**, not by shape, and the FINDINGS files that do so remain the authority
  (`THE-W-AFTER-ROW-HEIGHT-ARM-IS-SELF-DEFEATING-AND-THE-RULE-IS-CHARGED-ONCE-20DEC-subagent.md`,
  `11DEC-THE-FOOT-GAP-IS-A-ROW-HEIGHT-AND-GOOGLE-CHARGES-IT-TWICE-fixer.md`,
  `12DEC-FOUR-GOOGLE-LEVERS-DEAD-ON-TABLE-ROWS-AND-THE-ROW-PITCH-IS-THE-CAUSE-fixer.md`). The shape
  says only that the *remaining* lever for (a) must be one-time, and that the class has not yet been
  given a one-time lever that works.
* **The 0.75 pt/row charge is a per-row rate** and is therefore the wrong *form* for (a) as well —
  consistent with it having been refuted as a corpus mechanism
  (`18-DISPLACEMENT-ROW-PITCH-IS-A-0.75PT-STEP-01DEC-fixer.md`,
  `GOOGLE-CHARGES-0.75PT-PER-RULED-TABLE-ROW-AND-IGNORES-EVERY-ROW-HEIGHT-KNOB-20DEC-fixer.md`).

**Caveat that must travel with (a).** In 10 of the 18 the far tail (up to 174.9 pt) is a *second,
separate* fault — footers and page numbers that moved by a different amount, often with the opposite
sign (`eway-bill`'s two −162.07 pt runs are `"e-Way bill … generated"` and `"Page 1 of 1"`). A
one-time lever that fixes the block will leave those runs out, and several of these documents may still
fail on the tail clause afterwards.

### 5.2 Bucket (b) — monotonic accumulation, 20 documents

**What a single change must do.** Change a **rate**: the per-line (or per-row) vertical advance, so that
`dy` stops growing with position. Nothing one-time can do this — a constant cannot straighten a
gradient.

**Ruled out by this shape:**

* **Every one-time lever, as the whole answer.** A constant offset, a single row-height charge, a
  single `w:after` term, the foot gap, a spacer paragraph's height: each moves the whole block
  equally and leaves the slope untouched. This is the shape-level reason those levers were never going
  to clear (iii) even before they were measured and refuted.
* **Bucket (b) is exactly the class the LIVE lever targets — but only a quarter of it.**
  Splitting (b) by converting each ramp step to em (`step / median run size`) gives **9 documents with
  a step ≤ 0.060 em** (face-box magnitude) and **11 with a step from 0.061 em to 1.245 em**
  (row-quantised, too large for any face-box delta):

  | document | step (pt) | size (pt) | step (em) | face-box plausible |
  |---|---:|---:|---:|:--:|
  | `legal-pleading-us-01` | 0.17 | 10.0 | 0.0170 | yes |
  | `402_calendar_month_grid` | 0.22 | 11.0 | 0.0200 | yes |
  | `marksheet-subject-left-marks-right` | 0.20 | 7.4 | 0.0270 | yes |
  | `annual-review-2col-uneven-columns` | 0.35 | 9.3 | 0.0376 | yes |
  | `61_two_col_abstract_spanning` | 0.35 | 8.8 | 0.0398 | yes |
  | `316_contract_with_schedules` | 0.43 | 9.5 | 0.0453 | yes |
  | `321_auditors_report` | 0.45 | 9.5 | 0.0474 | yes |
  | `310_court_judgment` | 0.50 | 10.0 | 0.0500 | yes |
  | `313_power_of_attorney` | 0.50 | 10.0 | 0.0500 | yes |
  | `303_discharge_summary` | 0.49 | 8.0 | 0.0612 | no |
  | `29_dot_leaders_txtpos` | 0.66 | 9.5 | 0.0695 | no |
  | `41_coloured_headings_white_bg` | 0.70 | 10.0 | 0.0700 | no |
  | `22_invoice_four_columns_txtpos` | 0.81 | 9.0 | 0.0900 | no |
  | `electricity-bill` | 0.65 | 7.2 | 0.0903 | no |
  | `320_balance_sheet_statutory` | 1.00 | 7.5 | 0.1333 | no |
  | `325_demat_holdings_statement` | 1.00 | 7.2 | 0.1389 | no |
  | `25_signature_block_underscores_txtpos` | 1.48 | 9.5 | 0.1558 | no |
  | `table-with-no-header-row` | 1.25 | 7.4 | 0.1689 | no |
  | `table-with-merged-cells` | 1.25 | 7.2 | 0.1736 | no |
  | `341_shipping_manifest` | 7.72 | 6.2 | 1.2452 | no |

  The measured face-box deltas, read from the metric clones on this pod with fontTools (`OS/2` and
  `hhea` tables, `upm` 2048):

  | face (clone) | typo box | win box | hhea box | delta vs 1.15 (em) | pt/line @10 pt |
  |---|---:|---:|---:|---:|---:|
  | DejaVuSerif | **1.2002** | 1.1641 | 1.1641 | **+0.0502** | **+0.502** |
  | DejaVuSans / DejaVuSansMono | 1.2002 | 1.1641 | 1.1641 | +0.0502 | +0.502 |
  | LiberationMono (Courier New) | 1.0698 | **1.1328** | **1.1328** | **−0.0172** | **−0.172** |
  | LiberationSans (Arial) | 1.0884 | 1.1172 | 1.1499 | −0.0001 | −0.001 |
  | LiberationSerif (Times New Roman) | 1.0591 | 1.1074 | 1.1499 | −0.0001 | −0.001 |

  Only **four** documents have a ramp step that matches a measured face delta to within ~2%:
  `310_court_judgment` and `313_power_of_attorney` (0.0500 em measured, 0.0502 em predicted from the
  DejaVuSerif typo box), `321_auditors_report` (0.0474 em measured at 9.5 pt, 0.0502 predicted), and
  `legal-pleading-us-01` (0.0170 em measured, 0.0172 predicted from the Courier New win/hhea box). The
  other five "face-box plausible" documents (`402`, `marksheet-subject`, `annual-review`, `61`, `316`)
  fall in the right *magnitude band* but do not match any measured delta for their face, so their
  ramp is **not** established as a face-box effect.

  Note also that `AUTO_LINE_EM = 1.15` is almost exactly **LiberationSans's hhea box, 1.1499** — the
  flat constant is calibrated to Arial and is within 0.0001 em of a no-op for both Arial and Times New
  Roman clones. This is the arithmetic behind the LIVE lever's premise, and it is why the lever can
  only reach text in faces whose box is not ~1.15.

**What this means for the LIVE lever.** Its ceiling on this class is **4 documents** (the four exact
ramps), at most **9** if the looser magnitude band is accepted, and **not** the 20 in bucket (b) and
certainly not the 44. The other 11 documents in (b) accumulate at 0.061–1.245 em per level — a per-row
table pitch, not a per-line face box — and a change to the line box will leave them where they are.

**Also ruled out by this shape, as a *sole* fix:** the foot gap and the `w:after` row-height arm, both
one-time quantities. But note that (b) is 12/20 table-dominant, so a per-**row** lever (row pitch) is
the right *form* for the 11 row-quantised documents — and that is precisely the lever the FINDINGS have
already refuted by measurement (`12DEC-FOUR-GOOGLE-LEVERS-DEAD-ON-TABLE-ROWS-AND-THE-ROW-PITCH-IS-THE-
CAUSE-fixer.md`, `18-DISPLACEMENT-ROW-PITCH-IS-A-0.75PT-STEP-01DEC-fixer.md`). The shape says a rate is
needed; measurement says the row-pitch rate is not the one that pays.

### 5.3 Bucket (c) — small tail / localised, 6 documents

**What a single change must do.** It must be **confined to one element or region** — one table row, one
image or textbox anchor, one rotated/mirrored block. Nothing global can produce "most runs fine, a few
far out".

**Ruled out by this shape:**

* **The LIVE per-line face-box lever — ruled out entirely.** A rate is zero at the top and grows; here
  the top of the page is fine and one element is 25–62 pt out. `334_patent_document` is 2 of 32 runs;
  `417` is 8 of 8 on two mirrored pages.
* **Every one-time block lever — ruled out as well.** A page-wide constant would move all 32 runs of
  `334`, not 2.
* **The row-height family** is not ruled out *a priori* — one bad row is exactly the right form — but
  it is ruled out for `413`/`414`/`415`, which have **no table at all** (`tbl% = 0`, `ntbl = 0`) and 2
  matched runs.
* What (c) points to instead: an **element-level** fault. `415_inline_images` carries the only inline
  image in the 44 and its two out-runs are the two body lines around it; `417` is the rotation/mirror
  transform, which `18_displacement` includes because a 180° line is still upright in reading space
  (`verify_google.py`, the `flat` set and `reading_frame`); `374_org_chart` is one region of shapes.
  These are different faults wearing one label, and no single lever clears all six.

---

## 6. The headline, and the falsifiable prediction

* **(a) uniform block shift — 18.** Constant offset. Needs a one-time lever; **the LIVE face-line-box
  lever cannot move any of them**, and its far tail (footers, page numbers, up to 174.9 pt) is a second
  fault.
* **(b) monotonic accumulation — 20.** Needs a rate. This is the LIVE lever's class, but only **4
  documents** have a ramp step that matches a measured face-box delta; 11 accumulate at a per-row pitch
  the lever does not touch.
* **(c) small tail / localised — 6.** Needs an element-level fix. Neither a constant nor a rate applies;
  5 of 6 have no table and one carries the only inline image.

**Prediction, checkable on the next Google run.** If the LIVE lever (face typo box in place of the flat
`AUTO_LINE_EM = 1.15`) lands unchanged, then on these 44 it should clear at most the four exact ramps
(`310_court_judgment`, `313_power_of_attorney`, `321_auditors_report`, `legal-pleading-us-01`), should
be a **no-op** on the Arial- and Times New Roman-dominant documents in (a) and (b) (delta −0.0001 em),
and should leave all of (c) untouched. Anything better than that means a mechanism this census has not
seen; anything worse means the face-box reading is not the whole of the four ramps either.

---

## 7. Where this census could be wrong

1. **No y coordinate is stored**, so "accumulation down the page" is inferred from the shape of the
   `|dy|` distribution, not observed. The one place the store *does* prove monotonicity is the four
   documents with `ap_cv ≤ 0.10` (an evenly spaced ladder with no repeats), and the prior census's
   independent slope measurement agrees on all four.
2. **`out_runs` is truncated at 40 for 23 of the 44** (14 in (a), 9 in (b), 0 in (c)). For those, the
   modal share and `step` columns describe the worst 40 runs, not the population, and a sparse tail can
   inflate `step`. Every `T` in §3 is such a document. The (c) bucket is unaffected.
3. **`n_out` covers failing pages only**, so `cover` understates how much of a multi-page document has
   moved.
4. **The shape cut is a threshold on a continuum** (`S` runs 1.05 → 19.38 with no gap wider than
   1.64×). Borderline documents are `29_dot_leaders_txtpos` (0.0695 em), `41_coloured_headings_white_bg`
   (0.0700 em) and `303_discharge_summary` (0.0612 em) at the face-box boundary, and
   `334_patent_document` / `53_single_space_body_15_headings` at the tail-versus-block boundary.
5. **The built `.docx` is not provably the measured build** (§1): 0 of 44 reproduce their stored
   `docxml`. Structure is build-stable, so §4 stands; byte-level claims would not.
6. **The source PDFs were not available**, so whether a document *is* a table in the original is
   **not determined** from the corpus. §4 reads the built document, which is the pipeline's own
   reading of the source.
