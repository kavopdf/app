# 18_displacement — residual census of the 46 solo-18 documents

Date: 1 Jan 2027 · read-only research on `kavopdf/app` @ clone `/scratch/work/CS`
Inputs: `benchmarks/gverify/*.json` (244 rows), `tools/p2w-bench/ATTEMPTS.json`,
`tools/p2w-bench/verify_google.py`, the 244-PDF corpus fetched by
`tools/p2w-bench/corpus-fetch.sh` (244 PDFs, 0 missing) opened with PyMuPDF.

Population: exactly **46** rows have `failed == ["18_displacement"]`.

## Method (what was measured, and how)

1. Every `out_runs` entry of all 46 was matched back to a source span in the
   corpus PDF (text prefix + size ±1.2 pt). **1585 listed out-runs, 100 % matched**
   to a source baseline `y`, so `dy` could be placed on the page.
2. `n_out` from the store's `pages[]` was divided by `runs` to get the share of
   the page that is out.
3. Robust body offset `C` = median `dy` of the listed out-runs; OLS of `dy` on
   source `y` after trimming `|dy − C| > 3 pt`; top-quintile vs bottom-quintile
   `dy`; within-row `dy` spread.
4. Boundary construct: the smallest source `y` in the out set was tested against
   `page.find_tables()` boxes and row boxes.
5. Clause attribution: per bad page, which of the three clauses fire
   (`n_out > budget`, `every_run_out`, `worst_over_tolerance > 2`).

**Coverage caveat, stated up front.** `out_runs` is capped at 40 entries sorted
by `abs_pt` descending. Only **15 of the 46** have a *complete* out-run list
(`len(out_runs) == n_out`). Where a figure below depends on a complete list it is
labelled *complete-list*; everything else is the top-40 worst and is therefore
biased high in `|dy|`. `not measured`: the dy of runs that are *inside*
tolerance (the store does not record them).

---

## (c) Which clause actually fails them — measured, all 46

| clause set (union over bad pages) | docs | documents |
|---|---|---|
| 1 + 3 | **41** | (the bulk) |
| 1 only | **2** | `annual-review-2col-uneven-columns`, `report-2col-table-spanning-both-columns` |
| 3 only | **1** | `334_patent_document` |
| 1 + 2 + 3 | **1** | `417_rotate180_and_mirrored` |
| 1+3 on p2, 3 only on p3 | **1** | `landscape-page-inside-portrait-document` |

* `every_run_out` (clause 2) is true on **1 document only** — `417_rotate180_and_mirrored`
  (both pages, 4 of 4 runs). No other document in the 46 has a page moved as a block.
* **Clause 3 is the sole failing clause on exactly one document: `334_patent_document`.**
  Its bad page carries `runs 32, n_out 2, budget 2` (clause 1 does *not* fire) and
  `worst_over_tolerance 10.58`. That is the single cheapest win in the class.
* `landscape-page-inside-portrait-document` p3 also fails clause 3 alone
  (`n_out 2 = budget 2`, `worst_over_tolerance 2.21`), but its p2 fails clause 1
  (90 of 92 out), so clearing the tail does not clear the document.
* Clause 3 fires on 44 of the 46. The two where it does **not** are
  `annual-review-2col-uneven-columns` (1.54) and `report-2col-table-spanning-both-columns`
  (1.84) — every out run is less than twice its own tolerance out. Those two are
  the mildest geometry in the class.

---

## (a) The shape of the out-run set — the answer to "block move" and "constant offset"

### a.1 The "100–566 pt block move" bucket is not a block move

10 documents have `worst_dy > 100` (range 101.9–565.9 pt). Their worst runs are
**not** a moved block. Measured attribution of every listed out-run above 50 pt
(86 such runs across 21 documents):

| what the >50 pt run is | runs |
|---|---|
| the source **page footer line** (source `y ≈ 816.4` on an 842 pt page, or the last body line) | 17 |
| a repeated **≤3-character token** (`X`, `₹`, `20'`, `40'`, `GP`, `HC`, `INNSA`, `Nos`, `—`, `Pass`, `2`, `4`, `9`) | 43 |
| other | 26 |

So 60 of 86 are furniture or tokens that recur many times on the page; the
pairing picked a different instance than the one the docx drew. The cleanest
demonstration is `341_shipping_manifest`: at one source baseline `y = 65.6` the
listed out-runs are `INNSA` +328.3, `LKCMB` +328.3, `20'` +233.8, `INNSA` +210.8,
`HC` +93.3, `Corrugated cartons` +31.3, `20'` +29.3, `20'` **−29.2** — the same
token on the same line with three different `dy`. `306_clinical_protocol_synopsis`
has eleven `X` runs all from source `y = 294.8` with `dy` 101.9, 88.9, 74.9 ×5,
45.9 ×3.

**The one real, systematic large displacement** is the source page footer. In the
built docx there is **no `word/footer*.xml`** — verified by unzipping
`mobile-bill.docx`, whose `word/` holds only `document.xml`, `styles.xml`,
`settings.xml`, `theme`: the source footer is emitted as the **last body
paragraph** (`w:before=354`, `w:line=240`). Measured bottom-of-page block
displaced 60–250 pt:

| document | runs | median dy | source y / page H |
|---|---|---|---|
| `table-with-no-header-row` | 2 | −191.5 | 816 / 842 |
| `mobile-bill` | 2 | −174.9 | 816 / 842 |
| `eway-bill` | 2 | −162.1 | 816 / 842 |
| `341_shipping_manifest` | 2 | −143.5 | 565 / 595 |
| `320_balance_sheet_statutory` | 5 | −142.3 | 752 / 842 |
| `bus-timetable-station-left-times-right` | 2 | −119.4 | 808 / 842 |
| `payslip-label-left-amount-right` | 3 | −91.4 | 596 / 842 |
| `marksheet-university-consolidated` | 2 | −82.7 | 816 / 842 |
| `landscape-page-inside-portrait-document` | 1 | −79.6 | 556 / 595 |

Sign: **negative** = drawn *higher* than source. 2 runs per document, so this
never exceeds a page budget of ≥2 on its own and is **not** the failing clause;
it only inflates `worst_dy` and `worst_over_tolerance`. `44_header_footer` passes
on all nine.

### a.2 The real shape: a contiguous suffix, a step at one table row, then a sub-pt drift

For the 15 *complete-list* documents the out set was mapped onto every source
line of the failing page. Pattern (`O` = out, `.` = in tolerance):

```
25_signature_block_underscores_txtpos   .............OOOOOOOOOOOOOO     suffix
302_radiology_report                    ...OOOOOOOOOOOOOOOOOOOOOO       suffix
303_discharge_summary                   .....OOOOOOOOOOOOOOOOOOOOO      suffix
316_contract_with_schedules             .......................OOOOOOOOO suffix
335_msds_safety_data_sheet              ...........................OOOOO suffix
370_offer_letter                        ............OOOOOOOOOOOOOOO.O   suffix
374_org_chart                           .OOOOOOOOOOO                    suffix
393_spectrum_peak_table                 .OOOOOOO                        suffix
417_rotate180_and_mirrored              OOOO                            suffix (all)
41_coloured_headings_white_bg           .....OOOOOOOOOOOOOOOOO.         suffix
report-2col-table-spanning-both-columns OOOO....OOOOOOOOOOOOO.......... middle block
365_recipe_card                         ...OO.O.........O..OOOOOOO..    scattered
402_calendar_month_grid                 ...OOO..O.O.                    scattered
table-inside-two-column-page            OOOO.OOOOOOOO.O.OO.OOOOOOOOOOOOOOO.......... scattered
334_patent_document                     .............O.............O    scattered (2 runs)
```

**10 of 15 are a contiguous suffix** of the page in reading order; 1 is a middle
block; 4 are scattered (and `334` has only 2 out-runs, 543 pt apart).

`dy` inside the suffix is a **step at the boundary plus a slow drift**, not a
page-break amount. Complete-list, per-line medians:

| document | dy first → last out line | span | pt/line |
|---|---|---|---|
| `316_contract_with_schedules` | 8.2 → 7.3 | −0.8 | −0.10 |
| `370_offer_letter` | 9.1 → 9.7 | +0.7 | +0.05 |
| `402_calendar_month_grid` | 10.1 → 10.3 | +0.2 | +0.05 |
| `report-2col-…` | −3.2 → −4.5 | −1.3 | −0.08 |
| `table-inside-two-column-page` | −3.0 → +3.6 | +6.6 | +0.23 |
| `41_coloured_headings_white_bg` | 5.8 → 12.2 | +6.4 | +0.40 |
| `302_radiology_report` | 9.1 → 21.0 | +11.9 | +0.57 |
| `335_msds_safety_data_sheet` | 11.0 → 13.3 | +2.3 | +0.59 |
| `303_discharge_summary` | 2.8 → 15.7 | +12.9 | +0.65 |
| `365_recipe_card` | 4.0 → 16.2 | +12.2 | +1.22 |
| `393_spectrum_peak_table` | 3.6 → 15.3 | +11.8 | +1.96 |
| `374_org_chart` | 3.5 → 52.2 | +48.7 | +4.87 |
| `417_rotate180_and_mirrored` | −16.3 → 20.8 | +37.0 | +12.35 |

Sign: **positive** for 42 of 46 (drawn *lower* than source); negative for 3
(`annual-review-2col-uneven-columns` −4.2, `balance-sheet-and-profit-loss` −26.6,
`report-2col-table-spanning-both-columns` −3.6) and mixed for `417`.

Whole-document body offset `C` (median of listed out-runs, outlier-trimmed):

| \|C\| band | docs |
|---|---|
| 0–5 pt | 5 |
| 5–10 pt | 7 |
| 10–20 pt | 17 |
| 20–35 pt | 14 |
| > 35 pt | **0** |

**No document in the class has a body offset above 35 pt.** The "100–566 pt"
numbers are the outliers of §a.1.

How much of the page is out (`n_out / runs` on the worst page): **0.78–1.00 for
38 of the 46**; only `334` (0.06), `report-2col` (0.21), `335` (0.36), `365`
(0.38), `316` (0.45), `table-inside-two-column-page` (0.62), `25_signature`
(0.67) and `370` (0.67) are below 0.78. This is a page-wide offset, not a
localised block.

### a.3 The construct at the boundary

For the 35 documents whose boundary source `y` falls inside a `find_tables()` box:

| rows above the boundary row | docs |
|---|---|
| 0 (the boundary is the table's **first** row) | **14** |
| 1 (the **second** row) | **13** |
| ≥2 | **9** |
| boundary not in a table (flow text) | **10** |

The vertical gap immediately above the boundary was compared with the document's
own median line gap (42 of 46 measurable; 4 have no source line above the
boundary). **Median ratio 1.115.** 30 of the 42 are at ratio ≤ 1.26 — e.g.
`insurance-policy-schedule` 18.4 pt against an 18.4 pt median gap, `301` 15.0
against 15.0 — i.e. **there is no large vertical gap at the boundary**; it is
simply the next table row. **12 of 42 exceed 1.4×** (`335` 2.72, `362` 2.62,
`annual-review-…` 2.46, `gst-invoice-3line-items` 2.36, `334` 2.12, `payslip-…`
2.09, `73` 1.68, `320` 1.56, `342` 1.54, `325` 1.54, `table-with-merged-cells`
1.53, `302` 1.50).

So the mechanism the numbers describe is: **one table row is the wrong height
by `C`, and every row after it — and all flow text below the table — inherits
`C`, constant, with a further ~0.3 pt per line on top.** The offending row is
the row *immediately above* the boundary, i.e. the first row in 14 documents and
the second row in 13.

---

## (b) The 21 table-row documents: row-level shift vs within-row variation

Grouping the listed out-runs by their source baseline (cells of one row share a
baseline), measured over **371 multi-run rows across 45 documents**:

* **261 of 371 (70.4 %) are exactly constant within the row** (max−min ≤ 0.5 pt).
  Median within-row spread is **0.00 pt** in 30 of the 46 documents.
* After trimming runs that are not on the document's own offset (`|dy − C| > 3 pt`,
  442 of 1585 runs, 27.9 %): **217 of 271 multi-run rows (80.1 %) exactly constant**,
  and **22 of the 43 documents have every multi-run row constant**.
* The rows that still vary are the mispairing artefacts of §a.1: e.g.
  `price-list-right-aligned-amounts` at source `y = 259.4` shows four runs on
  `"6"` at dy 126.6, 33.3, 32.1, 31.5; `electricity-bill` at `y = 331.3` shows
  five runs on `45.5` at dy 28.4, 28.4, 24.6, 23.4, 22.7.
* **Sign**: positive (drawn lower) for 43 of the 46; the three negative ones are
  `annual-review-2col-uneven-columns`, `balance-sheet-and-profit-loss`,
  `report-2col-table-spanning-both-columns`.
* **Accumulation**: it does **not** accumulate monotonically down the table in the
  staircase sense. OLS of `dy` on source `y` over the outlier-trimmed out-runs gives
  **|slope| < 0.04 pt per pt of y for 39 of the 43 documents that have a slope**
  (3 documents have too few runs to regress), and the top-quintile and
  bottom-quintile `dy` differ by < 3 pt in 30 of the 43 regressable documents. The exceptions with a real
  per-line slope are the four steep-drift documents of §a.2
  (`365` +1.22, `393` +1.96, `374` +4.87, `417` +12.35 pt/line).
* **Jump at one row, not drift**: in the complete-list suffix documents the first
  out line already carries the full step (e.g. `302` 9.1 pt on its first out line
  against a 2.6 pt tolerance, while the three lines above are inside tolerance),
  and the remaining lines only add 0.05–0.65 pt each. So the class is
  **one bad row + a small per-line residual**, not an accumulating pitch error.

---

## (d) What has already been tried and refuted (`ATTEMPTS.json["18_displacement"]`)

`attempts = 106`, `history` holds the last 20 entries (attempts 90–106).

| attempt | lever | outcome |
|---|---|---|
| 90 | fold the table spacer's exact line into `w:before` (Google charges the exact line 1.49×) | reverted — lost `59_shape_anchor` on `306_clinical_protocol_synopsis` |
| 91 | same, scoped to hairline-only shapes | reverted — regress refused (`eq-fraction-03`, `form16-part-b`, `table-with-no-header-row` worse) |
| 91b | same + gap > 301 tw | kept, but gains only `29_dot_leaders_txtpos`; sub-agent found **no** docx-visible predicate separates the 6 shape-anchor losers from the 73 keepers (26 numeric + 13 boolean predicates tested, 0 found) |
| 92 | DejaVu faces on the auto floor line | refuted — 3 documents gain `27_text_off_page`, `341` worse |
| 93 | auto box = written half-point size | refuted — `315`, `70`, `44_header_footer` lost |
| 94 | spacer exact line charged **2.29×** not 21.6 %; move gap to `w:after` | refuted — 18 clears on none; `342` loses `59_shape_anchor`; **heading style `w:spacing` refuted by live render** |
| 95/97/98/102/103/104 | face box (1.1499 em), widened to every paragraph, then `pitchExact`, then `tallest w:sz ≤ 18`, then the drift chain | 97/98 refuted (3–4 clean lost); **104 kept** (`61_two_col_abstract_spanning` clean) |
| 99 | spacer exact line capped at Google's 2.65 pt knee | refuted — `390`, `374` lose `59_shape_anchor` |
| 100 | Google **cell box** widened to every row | refuted — **0 became clean**, `med_dy` worse on 12 of 16 |
| 101 | `334_patent_document` | **diagnosis only, never built** |
| 105 | drop the auto-dominance clause from the face-box scope | refuted — 0 gained, `balance-sheet-and-profit-loss` and `landscape-page-…` lose `44_header_footer` |
| 106 | **staircase rung** — `w:trHeight` declared into the nearest Google 15-tw laid bucket | refuted — 0 gained, `eway-bill` loses `25_invisible_text`, `purchase-order` loses `59_shape_anchor` |

**Already tried, therefore off the table:** the table-row pitch / `w:trHeight`
staircase (106 attempts; attempt 106 is the most recent and is explicitly the
row-height rung), the table spacer's exact line (90/91/91b/94/99), the auto/face
line box (92/93/95/97/98/102/103/104/105), the Google cell box (100), heading
style spacing (94d).

**Never tried, in the 20-entry window:** anything on the **rotated/mirrored
reading frame** (`417`), and any **single-paragraph large-gap** correction
(`334`, diagnosed at attempt 101 but never built).

---

## Ranked table

| # | mechanism (measured) | docs | documents | cheapest untried lever | expected clean gain |
|---|---|---|---|---|---|
| 1 | Contiguous-suffix offset, boundary inside a table row, dy +2.8…+33.3 pt, 78–99 % of the page out, step at one row + 0.05–0.65 pt/line | 35 | 16_right_aligned_amounts_txtpos, 22_invoice_four_columns_txtpos, 25_signature_block_underscores_txtpos, 301_lab_report_panel, 306_clinical_protocol_synopsis, 316_contract_with_schedules, 320_balance_sheet_statutory, 325_demat_holdings_statement, 335_msds_safety_data_sheet, 341_shipping_manifest, 342_packing_list, 362_price_list_dense, 370_offer_letter, 381_incident_report_timeline, 402_calendar_month_grid, 41_coloured_headings_white_bg, 73_marksheet_subject_marks_grade, balance-sheet-two-columns-of-figures, bus-timetable-station-left-times-right, electricity-bill, eway-bill, gst-invoice-3line-items, insurance-policy-schedule, invoice-line-items-qty-rate-amount, landscape-page-inside-portrait-document, marksheet-subject-left-marks-right, marksheet-university-consolidated, mobile-bill, payslip-label-left-amount-right, price-list-right-aligned-amounts, purchase-order, salary-slip-corporate, table-with-merged-cells, table-with-no-header-row, two-tables-stacked-with-no-gap | none new — row height / spacer / face box / cell box all refuted | **0** |
| 2 | Same suffix shape, boundary in flow text (no table at the boundary) | 10 | 302_radiology_report, 303_discharge_summary, 334_patent_document, 374_org_chart, 393_spectrum_peak_table, 417_rotate180_and_mirrored, annual-review-2col-uneven-columns, balance-sheet-and-profit-loss, report-2col-table-spanning-both-columns, table-inside-two-column-page | see rows 3–7 | 0 |
| 3 | Steep per-line drift (> 1 pt/line) — a distinct sub-shape, 4 of 4 | 4 | 365_recipe_card (+1.22), 393_spectrum_peak_table (+1.96), 374_org_chart (+4.87), 417_rotate180_and_mirrored (+12.35) | **`417`: the rotated/mirrored reading frame — untouched by any of the 20 logged attempts** | 1 |
| 4 | Source page footer written as a flow body paragraph (`word/` has no `footer*.xml`) → −82…−192 pt on 2 runs | 9 | table-with-no-header-row, mobile-bill, eway-bill, 341_shipping_manifest, 320_balance_sheet_statutory, bus-timetable-…, payslip-…, marksheet-university-consolidated, landscape-page-… | emit a real `w:footer`; but `44_header_footer` already passes and it never fires the failing clause | 0 |
| 5 | Repeated ≤3-char token mispairing creates phantom 100–566 pt "block moves" (60 of 86 runs > 50 pt) | 15 | 301, 306, 341, bus-timetable-…, electricity-bill, eway-bill, gst-invoice-3line-items, insurance-policy-schedule, landscape-page-…, marksheet-subject-…, marksheet-university-…, payslip-…, price-list-right-aligned-amounts, purchase-order, two-tables-stacked-with-no-gap | instrument only (pair on x as well as text) — no verdict moves | 0 |
| 6 | Mild uniform negative offset, clause 1 only, `worst_over_tolerance` < 2 | 2 | annual-review-2col-uneven-columns (−4.2 pt, n_out 42/budget 3), report-2col-table-spanning-both-columns (−3.6 pt, n_out 19/budget 5) | a ~4 pt upward shift of the 2-column block; attempt 98 cleared `annual-review` but cost 3 other documents | 0–2 |
| 7 | **Clause 3 only** — one run > 2× tolerance, budget NOT exceeded | 1 | **334_patent_document** (`runs 32, n_out 2, budget 2, worst_over_tolerance 10.58`) | **correct the one gap the engine writes 25.0 pt short (docx before+line 258.9 pt vs source 283.9 pt, attempt 101, never built)** | **1** |

## Recommendation

**The single cheapest untried engine lever is the clause-3 tail on
`334_patent_document`: expected gain 1 clean document.**

It is the cheapest because it is the only one of the 46 whose failure is a single
run: `n_out = 2 = budget`, so clause 1 does not fire, no page is moved as a block,
and the whole defect is one paragraph's `w:before + w:line` written 25.0 pt short
against a 283.9 pt source gap (measured, attempt 101, diagnosis only — nothing was
built). The change touches one paragraph's spacing, no table, no `w:trHeight`, no
face box, no spacer, and therefore none of the five code paths the 106 attempts
have already refuted. A docx-visible guard exists: attempt 101 records that 11 of
the other 16 large-`before` documents are within 8 pt of their source gap, so a
`before+line > 200 pt` floor isolates the one document.

The reason it is the recommendation rather than a bigger number: **no mechanism in
this class has an expected gain above 2 documents.** The residual is not one
mechanism — 41 of 46 fail clauses 1+3 together on a page-wide offset of 4–33 pt
whose boundary is a single table row, and every lever on that shape (row height,
staircase rung, spacer exact line, face box, cell box) has been tried and
refuted, with the refutations recorded as *"no docx-visible predicate separates
the losers from the keepers"*. The next-best untried lever is `417`'s
rotated/mirrored reading frame (1 document), which is a geometry change rather
than a spacing change and is therefore not cheaper.

## Open questions

* `not measured`: the `dy` of runs that are *inside* tolerance — the store keeps
  only the out-runs, so the exact size of the step at the boundary is bounded
  (from the first out-run and the tolerance) but not read directly.
* 31 of the 46 have `n_out > 40` and so an out-run list truncated to the 40
  worst; the suffix/middle/scattered classification is *complete-list* for 15
  documents only and is an inference, not a measurement, for the other 31.
* Whether the 5 documents whose source footer is 82–192 pt out would be fixed by
  emitting a real `w:footer` was not tested; `44_header_footer` passes on all of
  them, so the check does not currently see that fault.
