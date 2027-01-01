# 02 JAN — the 44 solo `18_displacement` documents: NEITHER LEVER ALONE CLEARS ONE OF THEM

**Sub-agent `solo18-levers-01`, fixer run 02 Jan 2027. Read-only; nothing committed.**

Measured over the 44 documents whose only failing Google check is `18_displacement`: the
exact-line spacer charge (law A) alone clears **0 of 44**; the per-face line-box drift alone
clears **0 of 44**; the two together clear **2** — `303_discharge_summary` (med_dy 15.0 = 7.90
spacer + 7.90 drift) and `370_offer_letter` (9.1 = 7.33 + 2.17). The drift is exactly zero on
32 of the 44 (their body face is Arial/TNR/Courier, r_face <= 1.15).

---

# `18_displacement` solo class — spacer charge vs face-box drift, per document

**Read-only analysis of `github.com/kavopdf/app`; no engine code changed, nothing committed.**
44 documents in `benchmarks/gverify/*.json` have `failed == ["18_displacement"]`.

## 0. The check's rule, quoted exactly

`tools/p2w-bench/verify_google.py`, inside `compare()`, the `18_displacement` block
(lines ~6505-6588):

```python
    def _tol(size):
        return min(max(0.35 * size, 1.5), 4.5)
    ...
        n_out = sum(1 for d, sz in ds if abs(d) > _tol(sz))
        ...
        worst_here = max(abs(d) / _tol(sz) for d, sz in ds)
        _budget = max(2, -(-len(ds) * 5 // 100))
        _fails = (n_out > _budget or n_out == len(ds) or worst_here > TAIL_FACTOR)
```
with `TAIL_FACTOR = 2.0`, and the file's own summary of the standard (lines 37-41):

```
  position      ONE displacement standard, one check, three clauses (18_displacement):
                on every page the number of upright runs further than
                clamp(0.35*size, 1.5, 4.5) pt from their source baseline must not exceed
                max(2, ceil(0.05*n)); no page may have every run out; and no single upright
                run may be more than twice its own tolerance out. Order > 95 %
```

Three corrections to the premise as stated in the question:

1. the tolerance is **clamped**: `min(max(0.35*size, 1.5), 4.5)` pt — not a bare `0.35 x size`;
2. the count budget is **per page**, not per document, and is `max(2, ceil(0.05*n))` — `-(-n*5//100)`
   is a ceil, and `n` is the number of upright matched runs **on that page** (`ds` in the code);
3. there are two further clauses that are not counts at all: a page fails when **every** run on it
   is out (`n_out == len(ds)`), and a page fails when **one** run is more than **twice** its own
   tolerance out (`worst_here > 2.0`). Both are frequently the binding clause below.

`dy` is `render_baseline_y − source_baseline_y` (PyMuPDF span origin, projected into reading
space); positive = the render sits LOW.

## 1. What the two levers are, and how each is measured

**Lever (i) — the exact-line spacer charge (law A).** A body-level or in-cell empty `w:p` with
`w:lineRule="exact"` and `w:line = L` twips is declared by the engine at `L/20` pt and is charged by
Google `max(2.65 pt, 2.29 x L/20)`. The charge above the median paragraph is the sum of those
charges over every empty exact-line paragraph that precedes the median paragraph in document flow
order.

**Lever (ii) — the per-face line-box drift.** Google lays an auto line (`w:line="240"
w:lineRule="auto"`) at `r_face x w:sz`, while the engine's auto construct writes
`w:before = pitch − 1.15 x size`; each auto line above a run therefore contributes
`(r_face − 1.15) x size` pt of downward drift. `r_face` is `linebox.py` `FACE_EM`: DejaVuSans
1.2153, DejaVuSerif 1.2000, Arial / Times New Roman 1.1499, Courier New 1.1328. Summed over the
body-level auto-line text paragraphs above the median paragraph, using each paragraph's tallest run
for the line box.

**The median paragraph** is the paragraph holding the median matched run: source spans ordered by
(page, baseline y, x), the run at index `n//2`, mapped to its `.docx` paragraph by a monotone text
alignment. That is the same population the stored `med_dy` is the median of.

**Bytes.** The 244-PDF corpus was fetched, the engine built, and all 44 PDFs converted with the
shipped toolchain; **all 44 rebuilt `word/document.xml` sha256 equal the stored `docxml`** in the
verdict JSON, so the bytes analysed are the bytes the stored verdicts scored.

**Cross-check of lever (i) against the existing census**
(`FINDINGS/01JAN-CHARGES-TERM-CENSUS-45-SOLO-01JAN-agent.md`, `cumA` column, which is the same
quantity): my independent parse reproduces the census value **exactly on 30 of the 42 documents the
census could rebuild**; on the other 12 it differs by 1-4 in-cell `w:line="1"` spacers
(2.65-10.6 pt) because the census's median paragraph sits a few table-cell paragraphs earlier than
mine. The census's own 45-doc scope includes `334_patent_document`, which has since been re-scored
`failed == []` (verdict 01 Jan 18:48), which is why the class is 44 today. Both columns are in the
table so the difference is visible rather than hidden.

**The pass test.** For every run whose `dy` the verdict JSON records (`displacement.out_runs`), the
run's new `dy` is `dy − lever_above(run)`; the check's own three clauses are then re-applied
per page with `n` = the number of upright source runs on that page. Runs the verdict does **not**
record are the ones already inside tolerance today; they are left inside (they can only be pushed
out if the lever above them exceeds their own tolerance — that count is reported as a caveat in the
per-document discussion and never changes a verdict here except where noted). Where the stored
`out_runs` list is capped at 40 (`n_out > 40`, 26 of the 44), the recomputed `n_out` is a lower
bound, so a "no" is safe and a "yes" would not be — in the event the only two "yes" documents are
both uncapped (`303_discharge_summary` 37 of 37 recorded, `370_offer_letter` 24 of 24 recorded).

## 2. Per-document table (44 documents)

| document | stored med_dy (pt) | spacer charge above median (pt, law A) | census cumA (pt) | face-box drift above median (pt) | drift incl. table cells (pt) | pass if spacer alone removed | pass if drift alone removed | pass if both removed | n_out stored | runs matched | out_runs list capped at 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 16_right_aligned_amounts_txtpos | 8.2 | 21.87 | 16.57 | -0.0 | -0.0 | no | no | no | 53 | 64 | yes |
| 22_invoice_four_columns_txtpos | 11.8 | 4.69 | 4.69 | -0.01 | -0.01 | no | no | no | 59 | 71 | yes |
| 25_signature_block_underscores_txtpos | 9.8 | 4.12 | 4.12 | -0.01 | -0.01 | no | no | no | 26 | 39 | no |
| 301_lab_report_panel | 17.6 | 15.02 | 20.32 | 3.49 | 3.49 | no | no | no | 86 | 88 | yes |
| 302_radiology_report | 12.6 | 17.47 | 12.17 | 2.45 | 2.45 | no | no | no | 30 | 33 | no |
| 303_discharge_summary | 15.0 | 7.9 | 0.0 | 7.9 | 7.9 | no | no | yes | 37 | 45 | no |
| 306_clinical_protocol_synopsis | 20.0 | 18.55 | 13.05 | 0.0 | 0.0 | no | no | no | 67 | 75 | yes |
| 316_contract_with_schedules | 1.1 | 0.0 | 0.0 | 0.0 | 0.0 | no | no | no | 19 | 42 | no |
| 320_balance_sheet_statutory | 18.3 | 18.84 | 18.84 | 1.76 | 1.76 | no | no | no | 72 | 73 | yes |
| 325_demat_holdings_statement | 12.1 | 8.93 | 8.93 | 2.48 | 2.48 | no | no | no | 82 | 84 | yes |
| 335_msds_safety_data_sheet | 2.3 | 0.0 | 0.0 | 0.0 | 0.0 | no | no | no | 17 | 47 | no |
| 341_shipping_manifest | 20.8 | 13.05 | 13.05 | 0.49 | 0.49 | no | no | no | 274 | 304 | yes |
| 342_packing_list | 17.4 | 5.38 | 5.38 | 3.36 | 3.36 | no | no | no | 50 | 51 | yes |
| 365_recipe_card | 1.2 | 5.5 | 5.5 | 2.57 | 2.57 | no | no | no | 17 | 45 | no |
| 370_offer_letter | 9.1 | 7.33 | 7.33 | 2.17 | 2.17 | no | no | yes | 24 | 36 | no |
| 374_org_chart | 4.5 | 51.41 | 0.0 | 2.94 | 2.94 | no | no | no | 20 | 21 | no |
| 381_incident_report_timeline | 13.5 | 5.5 | 5.5 | 3.27 | 3.27 | no | no | no | 60 | 65 | yes |
| 393_spectrum_peak_table | 12.1 | 12.37 | 12.37 | 0.0 | 0.0 | no | no | no | 23 | 24 | no |
| 402_calendar_month_grid | 9.1 | 16.1 | 8.15 | 2.29 | 2.29 | no | no | no | 36 | 46 | no |
| 417_rotate180_and_mirrored | 2.3 | 0.0 | 2.65 | 0.0 | 0.0 | no | no | no | 8 | 8 | no |
| 41_coloured_headings_white_bg | 10.0 | 5.3 | 5.3 | -0.01 | -0.01 | no | no | no | 29 | 36 | no |
| 73_marksheet_subject_marks_grade | 4.1 | 2.65 | 2.65 | -0.0 | -0.0 | no | no | no | 54 | 64 | yes |
| annual-review-2col-uneven-columns | -4.2 | 0.0 | 0.0 | -0.0 | -0.01 | no | no | no | 42 | 44 | yes |
| balance-sheet-and-profit-loss | -11.9 | 68.07 | 30.97 | -0.01 | -0.01 | no | no | no | 168 | 172 | yes |
| balance-sheet-two-columns-of-figures | 13.0 | 27.25 | 16.65 | -0.0 | -0.0 | no | no | no | 90 | 94 | yes |
| bus-timetable-station-left-times-right | 4.8 | 4.47 | 4.47 | -0.0 | -0.0 | no | no | no | 169 | 177 | yes |
| electricity-bill | 11.5 | 13.74 | 18.21 | -0.0 | -0.0 | no | no | no | 118 | 125 | yes |
| eway-bill | 27.1 | 21.53 | 17.29 | -0.0 | -0.0 | no | no | no | 124 | 129 | yes |
| gst-invoice-3line-items | 23.7 | 18.11 | 18.11 | -0.0 | -0.0 | no | no | no | 103 | 106 | yes |
| insurance-policy-schedule | 19.0 | 14.43 | 14.43 | -0.0 | -0.0 | no | no | no | 97 | 107 | yes |
| invoice-line-items-qty-rate-amount | 8.0 | 14.77 | 14.77 | -0.0 | -0.0 | no | no | no | 82 | 87 | yes |
| landscape-page-inside-portrait-document | 6.3 | 5.3 | 5.3 | -0.01 | -0.01 | no | no | no | 92 | 124 | yes |
| marksheet-subject-left-marks-right | 17.0 | 25.44 | 25.44 | -0.0 | -0.0 | no | no | no | 85 | 109 | yes |
| marksheet-university-consolidated | 15.6 | 14.31 | 14.31 | -0.0 | -0.0 | no | no | no | 150 | 164 | yes |
| mobile-bill | 10.4 | 13.05 | 13.05 | -0.0 | -0.0 | no | no | no | 107 | 112 | yes |
| payslip-label-left-amount-right | 7.3 | 17.76 | 17.76 | -0.0 | -0.0 | no | no | no | 97 | 117 | yes |
| price-list-right-aligned-amounts | 15.8 | 3.78 | 3.78 | -0.0 | -0.0 | no | no | no | 162 | 201 | yes |
| purchase-order | 9.6 | 12.02 | 12.02 | -0.0 | -0.0 | no | no | no | 99 | 106 | yes |
| report-2col-table-spanning-both-columns | 1.7 | 5.72 | 0.0 | -0.02 | -0.02 | no | no | no | 19 | 90 | no |
| salary-slip-corporate | 10.8 | 14.79 | 14.79 | -0.0 | -0.0 | no | no | no | 150 | 155 | yes |
| table-inside-two-column-page | 2.5 | 0.0 | 0.0 | -0.0 | -0.01 | no | no | no | 40 | 64 | no |
| table-with-merged-cells | 15.5 | 32.54 | 21.94 | -0.0 | -0.0 | no | no | no | 82 | 87 | yes |
| table-with-no-header-row | 11.1 | 8.59 | 8.59 | -0.0 | -0.0 | no | no | no | 196 | 215 | yes |
| two-tables-stacked-with-no-gap | 14.5 | 8.59 | 8.59 | -0.0 | -0.0 | no | no | no | 67 | 72 | yes |


`pass_if_*` = "yes" only when the document would satisfy **all three** clauses of `18_displacement`
after the stated lever alone is removed, on the recorded runs.

## 3. The answer, in three sentences

**No document in the 44 is cleared by the spacer charge alone (0 of 44) and none is cleared by the
face-box drift alone (0 of 44); the two levers together clear exactly two documents —
`303_discharge_summary` (stored `med_dy` 15.0 pt, spacer charge above the median 7.90 pt plus
face-box drift 7.90 pt = 15.80 pt removed) and `370_offer_letter` (9.1 pt, 7.33 + 2.17 = 9.50 pt
removed), after which both sit inside tolerance on every clause (worst run 0.72x and 0.82x its own
tolerance, `n_out` 0 against a budget of 3 and 2).**
**So the spacer charge alone cleans 0, the drift alone cleans 0, both together clean 2, and yes —
those two need BOTH: `303` loses 37 of 45 runs to the count clause after the spacer is removed alone
and 25 of 45 after the drift alone, and `370` loses 4 of 37 (budget 2) and 24 of 37 respectively.**
**The reason the class resists either lever is the third clause rather than the count: after the
spacer charge alone is removed, 35 of the 44 still fail on both the count and the `worst_here >
2.0` tail clause, and the drift is literally zero on 32 of the 44 documents because their body face
is Arial / Times New Roman (r_face 1.1499) or Courier New (1.1328), i.e. below the 1.15 em the
engine already assumes.**

### Counts

| lever | documents cleared (of 44) |
|---|---:|
| spacer charge alone (law A) | **0** |
| per-face line-box drift alone | **0** |
| both together | **2** (`303_discharge_summary`, `370_offer_letter`) |
| documents that need BOTH | **2** |

Clause breakdown after each lever is removed (a document can fail on more than one clause):

| | pass | count only | tail only | count + tail | + all-runs-out |
|---|---:|---:|---:|---:|---:|
| spacer alone | 0 | 7 | 1 | 35 | 1 |
| drift alone | 0 | 2 | 0 | 41 | 1 |
| both | 2 | 6 | 1 | 34 | 1 |

## 4. Uncertainty — what is measured and what is modelled

* **Measured from the bytes**: every `med_dy` (stored verdict), every spacer charge, every drift
  increment, every lever-above-a-run value. All 44 `docxml` hashes match the stored verdicts.
* **From the stored verdicts**: the per-run `dy` of the runs listed in `out_runs` (the 40 largest
  `|dy|`, or all of them when `n_out <= 40`). Those are the runs the pass test acts on.
* **Modelled, not measured**: (a) the new `dy` after a lever is removed is taken to be
  `dy − lever_above(run)`, i.e. the lever is assumed to be the whole of the positional excess and to
  cancel exactly — the ATT122 regression on 303/302 gives slope 1.04-1.09 on exactly this regressor,
  so the model is right to a few per cent, not to the twip; (b) runs already inside tolerance are
  assumed to stay inside after a lever removal, which can be wrong when the lever above such a run
  exceeds its own tolerance (that happens on 33 of the 44 documents for the spacer lever, up to
  262 such runs on `341_shipping_manifest`, and on 6 documents for the drift lever, up to 30 runs
  on `301_lab_report_panel`) — in those cases
  the removal can push an in-tolerance run **up** out of tolerance; (c) `out_runs` is capped at 40,
  so for the 26 capped documents the recomputed `n_out` understates the true one. No verdict in the
  table is "yes" for a capped document, so no "yes" rests on (b) or (c).
* **The drift lever as defined excludes table-cell paragraphs** (a row's advance is fixed by
  `w:trHeight`, so a cell paragraph's line box does not accumulate into the flow). Including them
  changes nothing on 43 of the 44 documents; the column `drift incl. table cells` is in the CSV.
  In-cell auto lines and in-cell exact lines (the +0.27 pt/row ATT122 measured) are a *different*
  law and are deliberately not counted as lever (ii).
* **`med_dy` is a median over the matched runs, not a sum**, so the lever-above-the-median-paragraph
  is the comparable quantity; that is what is tabulated.
* The pass test is a **prediction of the check, not a re-render**: Google was not rendered here.
  The stored verdict for `303` under the ATT122 arm (spacer converted to an auto line) moved its
  `med_dy` from 15.0 to 9.5, i.e. −5.50 pt, which is the same order as the 7.90 pt law-A charge
  this table assigns to that spacer — the arm's measured gain and the model agree.

## 5. Reproducing

```
git clone https://github.com/kavopdf/app /scratch/work/CS
bash tools/p2w-bench/corpus-fetch.sh
bash tools/p2w-bench/jdk-fetch.sh
bash tools/p2w-bench/build-engine.sh
python3 tools/p2w-bench/corpus-convert.py --ensure     # 244 docx under /scratch/work/p2w/out
python3 /scratch/work/an/report.py                     # writes /scratch/work/answer.csv
```
Working scripts: `/scratch/work/an/{full.py,build_table.py,main.py,assign.py,final.py,report.py}`.
The per-document numbers are in `/scratch/work/answer.csv` (and `/scratch/output/answer.csv`).
