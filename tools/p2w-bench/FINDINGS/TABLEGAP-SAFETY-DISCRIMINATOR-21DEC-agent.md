# THE PROPERTY THAT SEPARATES WHAT `tablegap` CLEANS FROM WHAT IT BREAKS

**Run:** 21 Dec 2026, agent slot. **Engine in the tree:** `52aee07e3fb0f26f` (`pod-prep` printed
`DONE - 244 documents converted, stamp written for engine 52aee07e3fb0f26f`).
**Population:** the 131 documents in `tools/p2w-bench/21DEC-TABLEGAP-LO-SAFETY-131.csv`, and the
22 of them this task names — the 6 `better` and the 16 `clean-before-not-clean-after`.
**Renderer measured: LibreOffice only.** Google was NOT measured this run (see §7).
**Read-only:** no tracked file was modified, nothing committed. `git checkout -- tools/p2w-bench/`
run at the end.

Every number below was printed by a tool in this run; the line is quoted where it matters.

---

## 1. Setup, and the reproduction that had to come first

    bash tools/p2w-bench/corpus-fetch.sh   -> corpus: 244 PDFs, 244 scored in RANKING.csv, 0 missing
    bash tools/p2w-bench/jdk-fetch.sh      -> java at /scratch/work/.p2w-jdk/jdk/bin/java
    bash tools/p2w-bench/pod-prep.sh       -> DONE - 244 documents converted

The 22 were re-built from the corpus, transformed with the tool's own default
(`tablegap.py --apply IN OUT`, no `--delta`), rendered with
`soffice --headless --convert-to pdf`, and scored with
`python3 tools/p2w-bench/verify_google.py <source.pdf> <render.pdf> --docx <docx>` **run from
`tools/p2w-bench/`** — the `import tablechecks` defect recorded in the finding's §9 is real: run
from any other directory the *count* is unchanged but the *identity* of the failing checks moves
(measured: `390_wide_data_appendix` A reads `45/47 failed 59_shape_anchor` from `/scratch/work` and
`45/47 failed 18_displacement 66_table_cell_width` from `tools/p2w-bench`).

**All 44 verdicts (22 documents × before/after) reproduce the stored CSV exactly**, e.g.

    35_four_typefaces_one_page.pdf         40/42 FAIL      (CSV: 40, 42)
    35_four_typefaces_one_page.pdf         42/42 PASS      (CSV: 42, 42)
    324_loan_amortisation_schedule.pdf     47/47 PASS  ->  46/47 FAIL
    table-with-rotated-header.pdf          47/47 PASS  ->  44/47 FAIL

so the 6/16 split is the instrument's, not a coincidence of my re-render.

---

## 2. (a) THE DISCRIMINATOR, with its counts

**The separating property is not in the .docx. It is the tree render's own displacement.**

Measured on every one of the 22 by rendering the *untransformed* .docx in LibreOffice and reading
the per-run displacement with `dy.py` (the same matcher `18_displacement` uses):

| group | |median per-run dy| of the tree render | runs out of tolerance |
|---|---|---|
| **6 better** | **2.08 – 7.20 pt** | 4 – 401 of 24–403 |
| **16 broken** | **0.03 – 1.22 pt** | 0 – 4 of 24–249 |

    better  |med dy|: 2.08  3.29  3.63  4.23  4.53  7.20
    broken  |med dy|: 0.03  0.05  0.22  0.28  0.32  0.37  0.44  0.47  0.56  0.56
                     0.63  0.72  0.79  1.08  1.09  1.22

**6 of 6 better are already ≥ 2.08 pt out; 0 of 16 broken are more than 1.22 pt out.** The two
sets do not overlap, and the gap between them (1.22 → 2.08) is empty.

The same split in the instrument's own words: **`59_shape_anchor` fails in the tree render for all 6
better and passes in the tree render for all 16 broken.** `59_shape_anchor`'s tolerance is
`ANCHOR_TOL_PT = 3.0` pt (`verify_google.py:2444`), so 5 of the 6 better were already past it.

The reason is mechanical, and it is why the split is so clean. The transform changes **two**
independent things, and neither is neutral:

1. it **deletes** the spacer, taking `gap = before + line` out of the flow, and
2. it **adds `delta` to the `w:before` of every paragraph in row 0**, which pushes row 0's text
   down inside its own cell and grows the row by
   `growth = max(trH, content+delta) − max(trH, content)`.

So the flow below row 0 moves by `growth − gap` (negative = up) and row 0's text moves by
`delta` inside its box. Across the 131, `net = growth − gap` sums to **109 negative, 20 zero,
2 positive** — the transform is a net *upward* move on 109 of 131 documents. A document the tree
already places correctly has nothing to gain from that move and pays for it; a document the tree
already displaces can, by luck of sign and magnitude, be moved towards the source. Every one of
the 6 gains is a `59_shape_anchor` gain (and `18_displacement` too on `35`); every one of the 16
losses is `18_displacement` (16/16) plus `59_shape_anchor` (12/16).

### The properties that do NOT separate (all measured, all rejected)

| property | 6 better | 16 broken | verdict |
|---|---|---|---|
| a drawn top border on a spacer-table (`--only-unruled`'s test) | 4/6 | 13/16 | rejected — 2 of the 3 unruled broken docs break anyway |
| row-0 smallest declared `w:line` ≥ 127 tw | 6/6 | 4/16 | rejected (318=177, 370=204, 74=170, merged-cells=180) |
| row-0 headroom `trH − content` ≤ 34 tw | 4/6 | 2/16 | rejected (74=0, merged-cells=−58) |
| every table's row 0 content-driven (`net = 0`, the "height-neutral" case) | 1/6 | 2/16 | rejected |
| last-page slack ≤ 34.27 pt | 6/6 | 6/16 | rejected |
| single page | 6/6 | 15/16 | rejected (324 has 7) |
| number of spacers above a table | 1,1,1,1,3,3 | 1,2,3,1,6,1,1,1,2,1,1,2,1,1,1,1 | rejected |
| `|net|` per document (the transform's own shift) | 0.00–17.95 pt | 0.00–34.35 pt | rejected — overlapping |

A single-feature sweep over 17 docx/PDF features on all 131 found no split better than
`last-page slack ≤ 34.27 pt`, which still admits **68 of the 125** non-better documents.

---

## 3. (b) THE PREDICATE, one line

> **`tablegap` is safe only where the tree's own render of the same document already displaces the
> page — i.e. only where the untransformed .docx scores `59_shape_anchor` FAIL (equivalently,
> |median per-run dy| ≥ 2 pt) — which holds for 6 of the 6 documents it cleans and 0 of the 16 it
> breaks; on a document the tree already places to within 1.2 pt the transform's row-0 `before`
> move always breaks `18_displacement`.**

Stated as the mechanical form an emitter can act on, since the above needs a render:

> **Do not move row 0's text at all.** The transform is height-neutral only when
> `delta = gap + (trH − content)` **and** every table's row 0 is clamped by `trHeight`
> (`content < trH`); with the honest `delta = gap` the flow moves by `content − trH` tw, and with
> any `delta > 0` row 0's text moves inside its cell — which is the half of the change that
> produced all 6 gains and 12 of the 16 losses.

The honest caveat on precision is in §5: the predicate is **necessary, not sufficient**.

---

## 4. (c) VERIFICATION, per document, on the LibreOffice leg

### 4.1 The plain transform (default `delta = gap`) — the 22, before → after

| document | spacers | gap tw | trH₀ | row-0 content | headroom | net pt | tree \|dy\| | before | after | checks moved |
|---|---|---|---|---|---|---|---|---|---|---|
| 35_four_typefaces_one_page | 1 | 229 | 380 | 346 | 34 | −1.70 | 4.53 | 40/42 | **42/42** | −18_displacement −59_shape_anchor |
| 390_wide_data_appendix | 1 | 294 | 260 | 233 | 27 | −1.35 | 3.29 | 44/47 | **45/47** | −59_shape_anchor |
| 40_devanagari_shaping_font | 1 | 335 | 290 | 260 | 30 | −1.50 | 7.20 | 42/47 | **43/47** | −59_shape_anchor |
| 75_merged_header_cell_three_columns | 1 | 397 | 340 | 463 | −123 | 0.00 | 2.08 | 43/47 | **44/47** | −59_shape_anchor |
| electricity-bill | 3 | 268,128,128 | 350,350,360 | 237,232,200 | 113,118,160 | −17.95 | 3.63 | 45/47 | **46/47** | −59_shape_anchor |
| mobile-bill | 3 | 248,128,124 | 350,350,360 | 237,232,241 | 113,118,119 | −17.50 | 4.23 | 45/47 | **46/47** | −59_shape_anchor |
| 23_timetable_grid_txtpos | 1 | 477 | 510 | 378 | 132 | −6.60 | 0.72 | 47/47 | 45/47 | +18_displacement +59_shape_anchor |
| 306_clinical_protocol_synopsis | 2 | 378,158 | 340,280 | 227,197 | 113,83 | −9.80 | 0.44 | 47/47 | 45/47 | +18_displacement +59_shape_anchor |
| 311_fir_police_form | 3 | 397,198,198 | 350,320,320 | 237,217,217 | 113,103,103 | −15.95 | 0.79 | 47/47 | 45/47 | +18_displacement +59_shape_anchor |
| 318_court_summons_form | 1 | 318 | 350 | 270 | 80 | −4.00 | 0.22 | 47/47 | 45/47 | +18_displacement +59_shape_anchor |
| 324_loan_amortisation_schedule | 6 | 618,458×5 | 260×6 | 180×6 | 80×6 | −24.00 | 0.37 | 47/47 | 46/47 | +18_displacement |
| 335_msds_safety_data_sheet | 1 | 418 | 260 | 180 | 80 | −4.00 | 0.28 | 47/47 | 45/47 | +18_displacement +59_shape_anchor |
| 370_offer_letter | 1 | 211 | 610 | 527 | 83 | −4.15 | 1.22 | 47/47 | 46/47 | +18_displacement |
| 372_timesheet_grid | 1 | 378 | 400 | 262 | 138 | −6.90 | 0.03 | 47/47 | 45/47 | +18_displacement +59_shape_anchor |
| 373_leave_application_form | 2 | 557,318 | 520,510 | 421,421 | 99,89 | +34.35 | 1.08 | 47/47 | 46/47 | +18_displacement |
| 393_spectrum_peak_table | 1 | 357 | 280 | 197 | 83 | −4.15 | 0.05 | 47/47 | 45/47 | +18_displacement +59_shape_anchor |
| 402_calendar_month_grid | 1 | 157 | 1240 | 283 | 957 | −7.85 | 0.56 | 47/47 | 46/47 | +18_displacement |
| 74_balance_sheet_indented_subitems | 2 | 65,66 | 340,340 | 340,313 | 0,27 | −1.35 | 0.56 | 42/42 | 41/42 | +18_displacement |
| 79_inr_indian_digit_grouping_table | 1 | 258 | 400 | 340 | 60 | −3.00 | 1.09 | 42/42 | 41/42 | +18_displacement |
| table-with-merged-cells | 1 | 327 | 360 | 418 | −58 | 0.00 | 0.47 | 47/47 | 46/47 | +18_displacement |
| table-with-rotated-header | 1 | 247 | 1480 | 1 | 1479 | −12.35 | 0.32 | 47/47 | 44/47 | +18_displacement +26_text_overlap +46_text_crossing_rule |
| two-tables-stacked-with-no-gap | 1 | 247 | 360 | 220 | 140 | −7.00 | 0.63 | 47/47 | 46/47 | +18_displacement |

(`gap` and the row-0 `w:before` count are `tablegap.py --report`; `trH₀`, row-0 content
(`Σ before+line` of the tallest cell), `headroom` and `net` are from my parse of the same
`word/document.xml`; `|dy|` is `dy.py` on the untransformed render. `−` = check gained,
`+` = check lost.)

### 4.2 `--only-unruled` (the tool's own scoping)

    23_timetable_grid_txtpos       0 spacer(s) folded into row 0, 0 tw carried  -> 47/47  (unchanged)
    318_court_summons_form         0 spacer(s) folded into row 0, 0 tw carried  -> 47/47  (unchanged)
    335_msds_safety_data_sheet     0 spacer(s) folded into row 0, 0 tw carried  -> 47/47  (unchanged)
    372_timesheet_grid             0 spacer(s) folded into row 0, 0 tw carried  -> 47/47  (unchanged)
    35_four_typefaces_one_page     1 spacer(s) folded into row 0, 229 tw carried -> 42/42  (gain kept)
    390_wide_data_appendix         1 spacer(s) folded into row 0, 294 tw carried -> 45/47  (gain kept)
    40_devanagari_shaping_font     0 spacer(s) folded into row 0, 0 tw carried  -> 42/47  (gain lost)
    75_merged_header_cell_three_columns 0 folded, 0 tw carried                 -> 43/47  (gain lost)
    74_balance_sheet_indented_subitems  2 folded, 131 tw carried              -> 41/42  (still breaks)
    79_inr_indian_digit_grouping_table  1 folded, 258 tw carried              -> 41/42  (still breaks)

**On these 22: 14 of the 16 breakages prevented, 2 of the 6 gains kept.** The scoping is not the
discriminator — it is a coincidence that 13 of 16 broken documents are ruled while 2 of the 6 that
gain are too.

### 4.3 A trimmed `--delta` — the height-neutral value `gap + headroom`

If the breakage were the flow shift, `delta = gap + (trH − content)` (growth exactly `gap`,
`net = 0`) would restore the broken documents. It does not:

    23_timetable_grid_txtpos       609 tw -> 45/47  failed 18_displacement, 59_shape_anchor   (was 45/47)
    318_court_summons_form         398 tw -> 45/47  failed 18_displacement, 59_shape_anchor   (was 45/47)
    335_msds_safety_data_sheet     498 tw -> 45/47  failed 18_displacement, 59_shape_anchor   (was 45/47)
    372_timesheet_grid             516 tw -> 45/47  failed 18_displacement, 59_shape_anchor   (was 45/47)
    35_four_typefaces_one_page     263 tw -> 40/42  failed 18_displacement, 59_shape_anchor   (gain gone)
    390_wide_data_appendix         321 tw -> 44/47  failed 18_displacement, 59, 66_table_cell_width (gain gone)
    40_devanagari_shaping_font     365 tw -> 43/47  failed 17, 18, 38, 47                      (gain kept)

So the loss is **not** the flow shift and cannot be trimmed away by correcting it: it is the
row-0 text moving inside its cell, which any `delta > 0` does. This is the single most useful
negative result of the run — it kills the "just measure the right delta per document" arm, which
is where the finding's §3 correction (294 instead of 304 on `362`) was pointing.

---

## 5. (d) Documents that fit neither group

1. **6 of the 39 `worse` documents satisfy the predicate and got worse anyway** — the predicate is
   necessary, not sufficient:

       330_cad_drawing_sheet                med dy −118.28   46/47 -> 43/47
       Account_Opening_Form_Fillable_filled med dy  −51.64   27/47 -> 26/47
       gst-invoice-3line-items              med dy   −2.82   46/47 -> 45/47
       mutual-fund-statement                med dy   −3.66   43/47 -> 42/47
       salary-slip-corporate                med dy   −4.16   44/47 -> 42/47
       salary-slip-factory-wages            med dy   −3.97   46/47 -> 45/47

2. **45 of the 86 `same` documents satisfy it and were untouched** (|med dy| ≥ 2, no check moved),
   so the predicate admits 51 of the 125 non-better documents in all.

3. **19 documents have `net = 0` on every table** (row 0 content-driven, the height-neutral case):
   17 unchanged, 1 better (`75_merged_header_cell_three_columns` 43→44), 1 worse
   (`table-with-merged-cells` 47→46). The height-neutral subset is nearly inert — safe, and worth
   nothing.

4. `401_trifold_brochure` is in the CSV (41→41, `same`) but has a table **nested inside a cell**;
   `tablegap.py --report` sees its spacer (`gap 149 tw (7.45 pt) -> 2 w:before in row 0`) while my
   body-level parse of the same file does not. My row-0 model is a body-children walk, so it covers
   top-level tables only — it covered all 22, but a document like this one would be missed by the
   model (not by the tool).

5. Nothing in the 22 sits outside the two groups; the 6/16 partition is exact.

---

## 6. What the numbers say the transform IS

* It is not a placement fix. It is a **page-flow shift plus a row-0 text shift**, and the sign of
  the flow shift is up on 109 of 131 documents (`net` sums: 109 negative, 20 zero, 2 positive).
* Its 6 gains are all `59_shape_anchor` gains on documents the tree already fails `59_shape_anchor`.
  `59_shape_anchor` is the check that asks whether text still sits where it did *inside its
  enclosing box* — the transform moves text inside its box, so it can only ever "fix" that check
  where it is already broken, and it breaks it where it is not (12 of the 16).
* Its 16 losses are all `18_displacement`, on documents the tree already places to within 1.22 pt.
* The only subset where it is provably inert is the 19 documents whose row 0 is content-driven
  (`net = 0`) — and there it changes nothing (17 of 19 unchanged).

---

## 7. (e) What I could NOT verify

1. **Google was not measured at all.** The platform `upload` tool is not in my tool list, so the
   Google leg (`gmeasure.py --drive` → Drive → export → `verify_google.py`) could not be run. Every
   number in this report is LibreOffice. The finding's Google result on `362` (41/42 → 42/42 at
   `--delta 294`) is quoted from the finding, not re-measured. **Do not read these numbers as
   Google's.**
2. **`362_price_list_dense` itself did not move in LibreOffice** — the CSV has it `same`, 42→42, and
   my re-render agrees. So the document the mechanism was proved on is not evidence for the
   LibreOffice leg at all; the whole 6/16 split is other documents.
3. **The 39 `worse` and 86 `same` documents were not individually re-scored**; only their tree
   `dy` was measured (all 131) and 14 of them were re-rendered to read `59_shape_anchor`. So the
   predicate's precision on the full population is stated as a sample (3 of 14 already fail
   `59_shape_anchor` in the tree), not as a census.
4. **The row-0 height model is a model**, fitted on `trHeight`/`content` from the .docx and checked
   against `dy.py`'s measured shift on 6 documents (35: predicted −1.70, measured −1.70; 390:
   −1.35 vs −1.30; 23: −6.60 vs −5.50; 306: −9.80 vs −5.70; 311: −15.95 vs −10.20; electricity
   −17.95 vs −10.70 as a whole-page median). Direction and order of magnitude hold; the per-document
   magnitude is approximate because the median is over text runs, not over the whole flow.
5. **No ruled-table case was measured for `32_stroke_lines` / `46_text_crossing_rule`** except
   `table-with-rotated-header`, which lost both. That is one document, not a measurement of the
   ruled arm.
