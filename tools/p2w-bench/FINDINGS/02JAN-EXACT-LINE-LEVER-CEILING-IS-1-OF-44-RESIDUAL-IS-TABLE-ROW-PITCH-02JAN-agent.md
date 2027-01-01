# FINDINGS — the ceiling of the exact-line over-charge lever family on the 44 documents whose only failing Google check is `18_displacement`

**Answer: 1 of the 44 would be cleared — `303_discharge_summary`, and by 5 % of a tolerance.**

Remove all three exact-line over-charges (empty exact-line spacers, exact-line paragraphs that carry
runs, and the auto-line face-box term) and 43 of the 44 still fail `18_displacement`. The corpus
total of the three terms is **636.6 pt** — term a 328.9, term b 240.6, term c 67.2 — and **term a
(the empty exact-line spacer) is the one that dominates the corpus total** (52 % of it, the largest
term in 32 of the 44 documents). It clears nothing: the spacer charge is spread thin across the
document while the displacement that convicts a page is concentrated.

---

## 1. What is measured and what is modelled

**Measured, read off the stored Google verdicts (`benchmarks/gverify/<name>.json`) — not re-measured:**

* `displacement.med_dy`, `worst_dy`, `n_out`, `runs_matched`, `pages[].budget`, and `out_runs`
  (`dy`, `size`, `text` per out run, capped at 40 entries).
* the 44-document set: `failed == ["18_displacement"]`, `status == "ok"`.
* the docx bytes: `sha256(word/document.xml)` of each rebuilt `/scratch/work/p2w/out/<name>.docx`
  equals `docxml` in the verdict for **all 44** (0 mismatches), so the file I read is the file
  Google rendered.
* the source baselines: `page.get_text("dict")` on `/scratch/work/p2w/corpus/<name>.pdf`.

**Measured laws, taken as given (not re-measured here):** r_face per face; a `lineRule="auto"` line is
laid at `(w:line/240) x r_face x w:sz`; Google ignores `lineRule="exact"`; an empty exact-line
spacer is charged `max(2.65 pt, 2.29 x declared)`; a paragraph carrying runs and declaring a hairline
exact line is laid at `r_face x w:sz`; `w:before` is honoured 1:1.

**Modelled by me (this run):**

* **the three terms, per paragraph**, from `word/document.xml`:
  * **a** = `max(2.65, 2.29 L) - L` for a paragraph with no runs and `lineRule="exact"`;
  * **b** = `r_face x w:sz/2 - L`, **signed**, for a paragraph that carries runs and declares
    `lineRule="exact"` (it is negative wherever the declared line is larger than the natural box —
    the engine often declares 175 tw = 8.75 pt at 7 pt Arial, whose natural box is 8.05 pt);
  * **c** = `(r_face - 1.15) x w:sz/2` per laid line for `lineRule="auto"` (240 tw on all but 24
    paragraphs, which are scaled by `w:line/240`). Zero for Arial / Times New Roman / Courier New
    (r_face 1.1499 / 1.1328 <= 1.15); it only bites on DejaVu faces.
* **accumulation**: a paragraph's charge moves everything after it in body flow. Inside a table a
  row's over-advance is `max(trHeight, tallest-cell content in Google) - max(trHeight, tallest-cell
  content as declared)`, attributed to a/b/c by the composition of the tallest cell; a row whose
  content stays under `w:trHeight hRule="atLeast"` therefore carries **no** charge. That absorption
  is the one modelling choice with real leverage, and it is the one the stored dy supports: on
  `table-with-merged-cells` the residual spread is 25.2 pt with absorption against 32.7 pt without,
  on `two-tables-stacked-with-no-gap` 36.0 against 77.7, on `402_calendar_month_grid` 6.3 against
  20.4. It changes no verdict (see §6).
* **attribution of a stored `out_run` to a paragraph**: text prefix match (the stored text is cut at
  40 characters), then a monotone DP assignment inside each group of runs that share a candidate set
  — the charge is monotone in flow position, so the assignment is forced by `dy` order. 1536 of the
  1545 out runs across the 44 match a paragraph; 9 do not.
* **the ceiling scenario**: Google lays every declared exact line (and every auto line at
  1.15 x size). Each run's `predicted dy = stored dy - charge above it`.
* **the verdict**: `predicted n_out` = stored out runs whose `|predicted dy|` still exceeds
  `tol(size) = clamp(0.35 size, 1.5, 4.5)`; `predicted worst_here/tol` = the largest of
  `|predicted dy| / tol`; **PASS = predicted n_out == 0 and predicted worst_here/tol <= 2.0**.
  Zero out runs on the document is stricter than the page budget and implies every page passes.

---

## 2. The per-document table (all 44)

`term a / b / c` are the document totals of each term in points (the full charge the document
carries). `predicted n_out` counts only the stored out runs (max 40); `†` marks the 30 documents
whose `n_out` exceeds the 40 entries stored, so their prediction is a **lower bound** — the
unlisted tail of the out list is unknown.

| document | stored med_dy | worst_dy | n_out | runs | term a | term b | term c | predicted n_out | predicted worst_here/tol | PASS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|:--:|
| 303_discharge_summary | 15.0 | 15.6 | 37 | 45 | 4.45 | 0.00 | 9.90 | 0 | 0.83 | YES |
| 41_coloured_headings_white_bg | 10.0 | 15.0 | 29 | 36 | 4.75 | 11.99 | -0.01 | 3 | 1.44 | no |
| annual-review-2col-uneven-columns † | -4.2 | 6.9 | 42 | 44 | 0.00 | 0.00 | -0.03 | 40 | 1.53 | no |
| 73_marksheet_subject_marks_grade † | 4.1 | 8.0 | 54 | 64 | 2.60 | 0.35 | -0.01 | 6 | 1.62 | no |
| 370_offer_letter | 9.1 | 10.7 | 24 | 36 | 4.13 | -2.22 | 2.68 | 20 | 1.77 | no |
| report-2col-table-spanning-both-columns | 1.7 | 5.1 | 19 | 90 | 3.22 | 0.00 | -0.03 | 19 | 1.83 | no |
| 335_msds_safety_data_sheet | 2.3 | 13.3 | 17 | 47 | 8.13 | 0.08 | 0.00 | 17 | 2.26 | no |
| 302_radiology_report | 12.6 | 21.0 | 30 | 33 | 3.87 | 1.12 | 10.43 | 30 | 2.44 | no |
| balance-sheet-two-columns-of-figures † | 13.0 | 13.6 | 90 | 94 | 7.50 | 0.00 | -0.01 | 40 | 2.46 | no |
| 402_calendar_month_grid | 9.1 | 18.6 | 36 | 46 | 5.70 | 0.00 | 2.29 | 19 | 2.62 | no |
| table-inside-two-column-page | 2.5 | 10.7 | 40 | 64 | 5.16 | 0.00 | -0.02 | 21 | 3.18 | no |
| 365_recipe_card | 1.2 | 17.4 | 17 | 45 | 3.10 | 0.00 | 8.00 | 7 | 3.31 | no |
| 316_contract_with_schedules | 1.1 | 9.8 | 19 | 42 | 3.29 | -3.85 | 0.38 | 19 | 3.43 | no |
| 393_spectrum_peak_table | 12.1 | 15.3 | 23 | 24 | 6.97 | 0.01 | 0.00 | 23 | 3.67 | no |
| 342_packing_list † | 17.4 | 18.6 | 50 | 51 | 3.03 | 0.00 | 7.00 | 40 | 4.81 | no |
| 374_org_chart | 4.5 | 52.2 | 20 | 21 | 28.96 | 4.59 | 4.07 | 11 | 5.57 | no |
| 22_invoice_four_columns_txtpos † | 11.8 | 38.9 | 59 | 71 | 9.44 | 9.74 | -0.01 | 35 | 6.19 | no |
| 16_right_aligned_amounts_txtpos † | 8.2 | 32.7 | 53 | 64 | 1.87 | 7.64 | -0.01 | 34 | 7.35 | no |
| invoice-line-items-qty-rate-amount † | 8.0 | 30.9 | 82 | 87 | 8.32 | 0.00 | -0.01 | 25 | 8.60 | no |
| table-with-merged-cells † | 15.5 | 20.5 | 82 | 87 | 6.39 | 29.25 | -0.01 | 36 | 9.00 | no |
| 325_demat_holdings_statement † | 12.1 | 48.6 | 82 | 84 | 8.13 | 0.01 | 3.59 | 40 | 14.62 | no |
| two-tables-stacked-with-no-gap † | 14.5 | 50.5 | 67 | 72 | 4.84 | 0.00 | -0.00 | 40 | 15.09 | no |
| salary-slip-corporate † | 10.8 | 49.6 | 150 | 155 | 12.53 | 0.00 | -0.01 | 31 | 15.60 | no |
| balance-sheet-and-profit-loss † | -11.9 | 40.0 | 168 | 172 | 7.63 | 0.00 | -0.01 | 40 | 17.11 | no |
| 381_incident_report_timeline † | 13.5 | 58.5 | 60 | 65 | 6.19 | 0.26 | 6.04 | 40 | 17.54 | no |
| electricity-bill † | 11.5 | 65.2 | 118 | 125 | 10.26 | 0.00 | -0.00 | 40 | 18.80 | no |
| 301_lab_report_panel † | 17.6 | 68.6 | 86 | 88 | 6.97 | 0.00 | 7.22 | 40 | 20.66 | no |
| 25_signature_block_underscores_txtpos | 9.8 | 47.4 | 26 | 39 | 4.92 | 12.12 | -0.02 | 2 | 22.99 | no |
| marksheet-subject-left-marks-right † | 17.0 | 90.6 | 85 | 109 | 24.87 | 4.70 | -0.00 | 18 | 26.66 | no |
| insurance-policy-schedule † | 19.0 | 93.8 | 97 | 107 | 10.51 | 0.00 | -0.01 | 40 | 31.90 | no |
| gst-invoice-3line-items † | 23.7 | 98.3 | 103 | 106 | 11.31 | 6.90 | -0.01 | 6 | 33.31 | no |
| 417_rotate180_and_mirrored | 2.3 | 51.5 | 8 | 8 | 0.00 | 119.39 | 0.00 | 5 | 33.58 | no |
| landscape-page-inside-portrait-document † | 6.3 | 80.0 | 92 | 124 | 7.80 | 0.00 | -0.03 | 40 | 34.59 | no |
| 306_clinical_protocol_synopsis † | 20.0 | 101.9 | 67 | 75 | 15.61 | 0.04 | 0.00 | 40 | 34.82 | no |
| purchase-order † | 9.6 | 105.4 | 99 | 106 | 6.77 | 0.00 | -0.01 | 20 | 37.17 | no |
| payslip-label-left-amount-right † | 7.3 | 91.4 | 97 | 117 | 12.98 | 0.00 | -0.12 | 3 | 43.81 | no |
| bus-timetable-station-left-times-right † | 4.8 | 119.4 | 169 | 177 | 2.52 | 0.00 | -0.01 | 40 | 52.77 | no |
| marksheet-university-consolidated † | 15.6 | 163.3 | 150 | 164 | 10.19 | 0.00 | -0.01 | 40 | 61.77 | no |
| 320_balance_sheet_statutory † | 18.3 | 143.0 | 72 | 73 | 7.74 | 0.00 | 3.61 | 40 | 62.49 | no |
| eway-bill † | 27.1 | 162.1 | 124 | 129 | 12.13 | 6.90 | -0.01 | 40 | 80.84 | no |
| mobile-bill † | 10.4 | 174.9 | 107 | 112 | 9.80 | 0.00 | -0.01 | 40 | 82.44 | no |
| table-with-no-header-row † | 11.1 | 371.7 | 196 | 215 | 4.84 | 0.00 | -0.00 | 40 | 141.92 | no |
| 341_shipping_manifest † | 20.8 | 328.3 | 274 | 304 | 7.35 | 0.00 | 2.34 | 40 | 147.20 | no |
| price-list-right-aligned-amounts † | 15.8 | 565.9 | 162 | 201 | 2.13 | 31.59 | -0.00 | 13 | 187.73 | no |

---

## 3. The one document that clears — and how thin the margin is

`303_discharge_summary` (45 runs, 1 page, budget 3, n_out 37, worst_dy 15.6).

| out run | stored dy | charge above it (a/b/c) | predicted dy | tol |
|---|---:|---|---:|---:|
| Resident Medical Officer | 15.65 | 4.45 / 0.27 / 7.91 = 12.64 | **1.30** | 2.45 |
| WARNING SIGNS: return immediately if ... | 14.99 | 4.45 / 0.00 / 9.45 = 13.90 | **1.09** | 2.80 |
| Medicine (and 10 other table-cell runs) | 14.96 | 4.45 / 0.27 / 7.91 = 12.64 | **2.32** | 2.80 |

Over its 37 out runs the residual `dy - charge` runs from **-0.61 to +2.32 pt** (median +2.32) — the
tightest fit in the set — so after the charge is removed every one of them sits inside tolerance.
The worst is 2.32 pt against a tolerance of 2.80: **83 % of tolerance, 0.48 pt of margin**. Term c
carries 9.90 of the 14.35 pt charge (the document's body is DejaVuSans `lineRule="auto"`), term a
4.45, term b 0.27. A 15 % error in the charge would flip it.

---

## 4. The near misses — where the remaining displacement actually comes from

| document | predicted n_out | predicted worst_here/tol | why it still fails |
|---|---:|---:|---|
| `41_coloured_headings_white_bg` | 3 | 1.44 | 3 runs left out against a page budget of 2 (36 runs). The charge (a 4.75 + b 11.99) slightly **over**-corrects: three runs at the bottom of the page are pushed from +12.2 to -4.5 pt, past their 3.15 pt tolerance |
| `73_marksheet_subject_marks_grade` | 6 | 1.62 | 6 of 64 runs still out against a budget of 4; the charge is only 2.95 pt against a median dy of 4.1 |
| `370_offer_letter` | 20 | 1.77 | residual +4.41 pt; the charge (5.40 pt) is less than half the median dy (9.1) |
| `402_calendar_month_grid` | 19 | 2.62 | residual +2.71 and the tail still 2.6x tolerance |
| `335_msds_safety_data_sheet` | 17 | 2.26 | residual +3.78, above the 2.6-3.0 pt tolerances |

`25_signature_block_underscores_txtpos` and `payslip-label-left-amount-right` drop to 2 and 3 out
runs respectively but keep a tail 23x and 44x tolerance — the tail clause, not the count, is what
convicts them.

**The residual is the finding.** The median residual `dy - charge` over the 44 is far above
tolerance for 32 of them: the exact-line family explains only a part of the displacement.
`306_clinical_protocol_synopsis` (term a 15.61, dy to 101.9), `320_balance_sheet_statutory` (a 7.74,
dy to 143.0), `table-with-no-header-row` (all three terms 4.84, dy to 371.7) and
`341_shipping_manifest` (dy to 328.3) carry 10-25 pt of charge against 100-370 pt of displacement.
On those the dominant mechanism is not one of these three terms — on the table documents the
measured Google row pitch (e.g. 38.3 pt against a source 36.8 pt on `table-with-no-header-row`,
where `trHeight` is 18 pt and the content 11.9 pt) is a different, still-unexplained term.

---

## 5. What the ceiling is made of

* **Corpus totals over the 44 documents:** a 328.9 pt, b 240.6 pt, c 67.2 pt — 636.6 pt in all.
  **Term a dominates** (52 %), is the largest term in 32 of the 44 documents, and clears none of
  them: a spacer is charged 2.6 pt (hairline) to 7.4 pt (L = 114 tw), spread across a document
  whose displacement is 10-100 pt. `374_org_chart` (28.96) and `marksheet-subject-left-marks-right`
  (24.87) carry the largest spacer totals; neither is near passing.
* **Term b** is the largest single charge where it exists (119.4 on `417_rotate180_and_mirrored`,
  31.6 on `price-list-right-aligned-amounts`, 29.3 on `table-with-merged-cells`), but it is
  **signed**: 2 of the 44 carry a net negative term b (`316_contract_with_schedules` -3.85,
  `370_offer_letter` -2.22) and many more have individually negative paragraphs, because the engine
  declared an exact line larger than the natural box (175 tw = 8.75 pt at 7 pt Arial, natural
  8.05). Removing those makes the render *higher*, not lower.
* **Term c** is 67.2 pt over 12 documents and only ever exists on DejaVu faces. It is the term that
  carries the one document that clears.
* **The merged-cells anchor reproduces exactly and then overshoots.** One hairline row
  (`w:line="10"` at 7 pt Arial, `w:before` 10.3-28.7) is charged `1.1499 x 7 - 0.5 = 7.55 pt`,
  matching the +7.56 pt the prompt's decomposition put into term b. That document has **six** such
  rows, so the model accumulates 36.8 pt of term b at its worst run against a 15.50 pt median
  displacement: the declaration is *under*-declared (source row pitch 36.8 pt, declared
  28.7 + 0.5 = 29.2 pt) and Google's laid advance, 38.05 pt measured between rows, already sits at
  the source pitch. So "remove the over-charge" here moves the render up by ~29 pt past the source
  and 36 runs stay out the other way. This is why the ceiling is small: on the hairline documents
  the over-charge is not the displacement, it is a wrong declaration cancelling out.

---

## 6. Sensitivity of the answer

| variant | documents cleared |
|---|---|
| **primary** (charge includes the run's own paragraph; `trHeight atLeast` absorbs the row) | **1** — `303_discharge_summary` |
| own-paragraph charge excluded (a run inherits only what is above its paragraph) | 1 — same document |
| `trHeight` absorption off (row advance = tallest cell's Google content minus declared) | 1 — same document; term b rises 240.6 -> 801.0 pt, term a unchanged |
| term b clamped at 0 (over-charge only, negative declarations ignored) | 1 — same document |

The verdict is not an artefact of any of the modelling choices. It is a statement about the size of
the prize: **the exact-line family is worth one document of the 44.**

---

## 7. Method and reproduction

```
git clone https://github.com/kavopdf/app /scratch/work/CS
bash tools/p2w-bench/corpus-fetch.sh   # 244 PDFs, 0 missing
bash tools/p2w-bench/jdk-fetch.sh ; bash tools/p2w-bench/build-engine.sh
python3 tools/p2w-bench/corpus-convert.py --ensure -j 2    # 244 docx in /scratch/work/p2w/out
```
Model: `/scratch/work/model.py` (docx flow walk, the three terms, table row absorption),
`/scratch/work/predict2.py` (matching, prediction, verdict), `/scratch/work/advance.py` (source vs
Google advance probe used for the spot checks). No engine source was changed, nothing was committed
or pushed, nothing was rendered in Google.

**Limitations.** (1) 30 of the 44 store only the 40 worst out runs, so their `predicted n_out` is a
lower bound on the true count — but every one of those 30 has a predicted worst_here/tol above 2.4,
so none is near passing. (2) `predicted worst_here/tol` is computed over the stored out runs only; a
run that is *inside* tolerance today and is over-corrected by the charge is not in the data. On the
one document that clears, the residual is a tight +2.32 pt at the bottom of the page, so an
in-tolerance run near the top (where the charge is smallest) stays inside. (3) On
`365_recipe_card` two consecutive `lineRule="auto"` paragraphs advance 1.19 pt in Google where the
model's term c charges 0.43 pt, so part of the auto-line displacement is outside the stated term-c
formula; it is left in the residual. (4) DejaVuSansMono is not in the
r_face list given; I used 1.215 (the engine's own `autoBoxFaceEm` value) for the 4 runs that use it
— worth 0.0 pt of difference on any verdict.

---

## 8. Supplementary per-document table

`charge@worst` = the a/b/c charge attributed to the worst out run; `resid` = median of
`stored dy - charge` over that document's out runs; `matched/listed` = out runs matched to a
paragraph over out runs stored; `ambig` = out runs whose text had more than one candidate
paragraph.

| document | charge@worst a/b/c | charge@worst total | resid | matched/listed | ambig |
|---|---:|---:|---:|---:|---:|
| 303_discharge_summary | 4.45/0.27/7.91 | 12.64 | +2.32 | 37/37 | 1 |
| 41_coloured_headings_white_bg | 4.75/11.99/-0.01 | 16.73 | -0.63 | 29/29 | 0 |
| annual-review-2col-uneven-columns | 0.00/0.00/-0.00 | -0.00 | -4.22 | 40/40 | 0 |
| 73_marksheet_subject_marks_grade | 2.60/0.35/-0.00 | 2.95 | +1.90 | 40/40 | 15 |
| 370_offer_letter | 4.13/-0.90/2.18 | 5.40 | +4.41 | 24/24 | 0 |
| report-2col-table-spanning-both-columns | 0.00/0.00/-0.02 | -0.02 | -3.64 | 19/19 | 0 |
| 335_msds_safety_data_sheet | 8.13/0.08/0.00 | 8.21 | +4.03 | 17/17 | 1 |
| 302_radiology_report | 3.87/1.12/10.43 | 15.42 | +4.63 | 30/30 | 0 |
| balance-sheet-two-columns-of-figures | 7.50/-0.58/-0.00 | 6.92 | +6.52 | 40/40 | 5 |
| 402_calendar_month_grid | 3.10/-0.54/2.29 | 4.84 | +3.32 | 36/36 | 3 |
| table-inside-two-column-page | 0.00/0.00/-0.01 | -0.01 | -2.99 | 31/40 | 0 |
| 365_recipe_card | 3.10/0.00/3.09 | 6.19 | -0.07 | 17/17 | 1 |
| 316_contract_with_schedules | 3.29/-3.13/0.00 | 0.16 | +8.39 | 19/19 | 2 |
| 393_spectrum_peak_table | 6.97/0.01/0.00 | 6.98 | +5.15 | 23/23 | 2 |
| 342_packing_list | 3.03/0.26/3.36 | 6.65 | +10.79 | 40/40 | 4 |
| 374_org_chart | 28.96/4.59/3.58 | 37.13 | +4.66 | 20/20 | 0 |
| 22_invoice_four_columns_txtpos | 9.44/8.84/-0.01 | 18.27 | +4.89 | 40/40 | 2 |
| 16_right_aligned_amounts_txtpos | 1.87/7.64/-0.00 | 9.51 | +4.39 | 40/40 | 1 |
| invoice-line-items-qty-rate-amount | 8.32/-0.33/-0.01 | 7.99 | +2.73 | 40/40 | 8 |
| table-with-merged-cells | 6.39/36.80/-0.00 | 43.18 | -9.33 | 40/40 | 14 |
| 325_demat_holdings_statement | 8.13/0.01/3.59 | 11.73 | +5.84 | 40/40 | 11 |
| two-tables-stacked-with-no-gap | 4.84/6.55/-0.00 | 11.38 | +5.58 | 40/40 | 11 |
| salary-slip-corporate | 9.44/-0.25/-0.00 | 9.18 | +3.15 | 40/40 | 28 |
| balance-sheet-and-profit-loss | 2.52/0.00/-0.01 | 2.51 | -34.43 | 40/40 | 14 |
| 381_incident_report_timeline | 6.19/0.26/6.04 | 12.49 | +5.91 | 40/40 | 7 |
| electricity-bill | 10.26/7.55/-0.00 | 17.80 | +9.44 | 40/40 | 13 |
| 301_lab_report_panel | 6.97/0.27/3.49 | 10.73 | +11.73 | 40/40 | 6 |
| 25_signature_block_underscores_txtpos | 4.92/12.12/-0.02 | 17.03 | -0.76 | 26/26 | 7 |
| marksheet-subject-left-marks-right | 15.44/1.92/-0.00 | 17.36 | +1.61 | 40/40 | 11 |
| insurance-policy-schedule | 8.13/7.55/-0.00 | 15.67 | +10.22 | 40/40 | 9 |
| gst-invoice-3line-items | 11.31/6.90/-0.01 | 18.20 | -1.05 | 40/40 | 18 |
| 417_rotate180_and_mirrored | 0.00/119.39/0.00 | 119.39 | -71.72 | 8/8 | 0 |
| landscape-page-inside-portrait-document | 5.20/0.00/-0.02 | 5.18 | +5.09 | 40/40 | 11 |
| 306_clinical_protocol_synopsis | 10.45/0.05/0.00 | 10.50 | +15.39 | 40/40 | 14 |
| purchase-order | 6.77/7.55/-0.01 | 14.32 | -1.20 | 40/40 | 8 |
| payslip-label-left-amount-right | 12.98/0.00/-0.12 | 12.86 | +0.05 | 40/40 | 14 |
| bus-timetable-station-left-times-right | 2.52/0.00/-0.01 | 2.51 | +4.10 | 40/40 | 30 |
| marksheet-university-consolidated | 8.06/-0.45/-0.00 | 7.61 | +10.87 | 40/40 | 19 |
| 320_balance_sheet_statutory | 7.74/0.00/3.61 | 11.35 | +17.09 | 40/40 | 8 |
| eway-bill | 12.13/6.90/-0.01 | 19.02 | +7.26 | 40/40 | 17 |
| mobile-bill | 9.80/0.00/-0.01 | 9.80 | +9.91 | 40/40 | 18 |
| table-with-no-header-row | 4.84/-0.70/-0.00 | 4.13 | +26.13 | 40/40 | 29 |
| 341_shipping_manifest | 7.35/-0.01/1.49 | 8.84 | +20.42 | 40/40 | 26 |
| price-list-right-aligned-amounts | 2.13/31.59/-0.00 | 33.71 | +2.52 | 40/40 | 13 |
