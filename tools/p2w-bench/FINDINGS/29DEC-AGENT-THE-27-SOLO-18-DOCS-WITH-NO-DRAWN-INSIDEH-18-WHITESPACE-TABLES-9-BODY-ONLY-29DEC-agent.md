# The 27 solo-`18_displacement` documents that carry no drawn `w:tblBorders/w:insideH`

Read-only research on `https://github.com/kavopdf/app`, shallow clone, HEAD `d496dd9ea60e`.
Nothing in the clone was modified, committed or pushed.

## 0. How the population was obtained

| step | what was done |
|---|---|
| corpus | `tools/p2w-bench/corpus-fetch.sh` -> 244 PDFs, 244 scored in `benchmarks/RANKING.csv`, 0 missing |
| engine | `tools/p2w-bench/build-engine.sh` (JDK 17 fetched, engine compiled clean) |
| .docx | `python3 tools/p2w-bench/corpus-convert.py --ensure` -> 244 `.docx` at HEAD in `/scratch/work/p2w/out`, engine stamp `d18f7d0f42813e8d` |
| solo-18 set | `benchmarks/gverify/*.json`, `failed == ["18_displacement"]` -> **53** documents |
| drawn-insideH set | every `word/document.xml` parsed for `w:tbl/w:tblPr/w:tblBorders/w:insideH` with `@w:val` not in {nil, none} -> **82** documents |
| intersection | 53 n 82 = **26** (reproduces the 28 Dec figures 82 / 26 exactly) |
| difference | 53 - 26 = **27** documents, the population below |

Two caveats carried from the 28 Dec blast-radius note and re-confirmed here: the committed Google
store is not one engine (the records sit on several engine ids), and `displacement.out_runs` is capped
at **40 runs per document** in the store (the longest list in all 244 records is 40, 111 records are at
the cap). Every shape statement below is therefore computed on the worst 40 out-runs, not on all n_out.

`18_displacement` (from `tools/p2w-bench/verify_google.py`): on every page, runs further than
`clamp(0.35*size, 1.5, 4.5)` pt from their source baseline must not exceed
`max(2, ceil(0.05*n))`; no page all-out; no single run more than twice its own tolerance out.
`budget` below is that `max(2, ceil(0.05*n))` value, summed over the pages of the document.

## 1. The 27 documents

`drawn iH/iV/top/bottom` = count of `w:tblBorders` children of that name with a drawn value
(`w:val` not nil/none). All 27 are **0/0/0/0**: not one of them draws any table border at all.
`tables` = `w:tbl` count. `shape` is the dy shape of `displacement.out_runs` (see section 2).

| document | tables | cells | drawn iH/iV/top/bottom | w:pBdr | w:trHeight | w:drawing | wp:anchor | pages | med_dy | worst_dy | n_out | budget | out-runs in a table cell | dy shape |
|---|---:|---:|:--:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:--|
| `16_right_aligned_amounts_txtpos` | 1 | 65 | 0/0/0/0 | 0 | 13 | 17 | 17 | 1 | +8.2 | 32.7 | 53 | 4 | 39/40 | scatter |
| `22_invoice_four_columns_txtpos` | 2 | 56 | 0/0/0/0 | 0 | 16 | 4 | 4 | 1 | +11.8 | 38.9 | 59 | 4 | 37/40 | scatter |
| `25_signature_block_underscores_txtpos` | 2 | 20 | 0/0/0/0 | 0 | 10 | 2 | 2 | 1 | +9.8 | 40.8 | 26 | 2 | 21/26 | scatter |
| `27_two_column_left_short_txtpos` | 1 | 8 | 0/0/0/0 | 0 | 4 | 3 | 3 | 1 | -2.5 | 5.3 | 12 | 2 | 12/12 | ramp |
| `29_dot_leaders_txtpos` | 1 | 10 | 0/0/0/0 | 0 | 5 | 3 | 3 | 1 | -1.2 | 9.3 | 12 | 3 | 10/12 | scatter |
| `302_radiology_report` | 1 | 16 | 0/0/0/0 | 0 | 4 | 2 | 2 | 1 | +20.9 | 28.5 | 30 | 2 | 12/30 | scatter |
| `310_court_judgment` | 0 | 0 | 0/0/0/0 | 0 | 0 | 0 | 0 | 1 | +4.7 | 11.6 | 16 | 2 | 0/16 | ramp |
| `313_power_of_attorney` | 0 | 0 | 0/0/0/0 | 0 | 0 | 0 | 0 | 1 | +5.6 | 12.8 | 19 | 2 | 0/19 | ramp |
| `321_auditors_report` | 0 | 0 | 0/0/0/0 | 0 | 0 | 0 | 0 | 1 | +5.9 | 13.3 | 23 | 2 | 0/23 | ramp |
| `334_patent_document` | 0 | 0 | 0/0/0/0 | 0 | 0 | 10 | 10 | 1 | +1.2 | 25.9 | 2 | 2 | 0/2 | n<3 |
| `362_price_list_dense` | 1 | 260 | 0/0/0/0 | 0 | 29 | 0 | 0 | 1 | +7.7 | 11.1 | 255 | 13 | 40/40 | constant |
| `365_recipe_card` | 2 | 24 | 0/0/0/0 | 0 | 12 | 2 | 2 | 1 | +1.2 | 17.4 | 17 | 3 | 4/17 | scatter |
| `374_org_chart` | 1 | 10 | 0/0/0/0 | 0 | 3 | 24 | 24 | 1 | +4.5 | 61.6 | 20 | 2 | 8/20 | scatter |
| `413_tagged_pdf_actualtext` | 0 | 0 | 0/0/0/0 | 0 | 0 | 0 | 0 | 1 | +15.8 | 21.8 | 2 | 2 | 0/2 | n<3 |
| `414_transparency_softmask` | 0 | 0 | 0/0/0/0 | 0 | 0 | 0 | 0 | 1 | +15.8 | 21.8 | 2 | 2 | 0/2 | n<3 |
| `415_inline_images` | 0 | 0 | 0/0/0/0 | 0 | 0 | 1 | 1 | 1 | +15.8 | 21.8 | 2 | 2 | 0/2 | n<3 |
| `417_rotate180_and_mirrored` | 0 | 0 | 0/0/0/0 | 0 | 0 | 0 | 0 | 2 | +2.3 | 51.5 | 8 | 4 | 0/8 | ramp |
| `41_coloured_headings_white_bg` | 3 | 24 | 0/0/0/0 | 0 | 12 | 2 | 2 | 1 | +10.0 | 15.0 | 29 | 2 | 24/29 | ramp |
| `53_single_space_body_15_headings` | 0 | 0 | 0/0/0/0 | 0 | 0 | 2 | 2 | 1 | -2.1 | 4.8 | 7 | 2 | 0/7 | ramp |
| `61_two_col_abstract_spanning` | 1 | 2 | 0/0/0/0 | 0 | 1 | 4 | 4 | 1 | -4.4 | 8.6 | 26 | 2 | 25/26 | ramp |
| `73_marksheet_subject_marks_grade` | 1 | 54 | 0/0/0/0 | 0 | 9 | 2 | 2 | 1 | +7.9 | 11.8 | 58 | 4 | 40/40 | ramp |
| `annual-review-2col-uneven-columns` | 1 | 6 | 0/0/0/0 | 0 | 3 | 3 | 3 | 1 | -6.8 | 13.3 | 42 | 3 | 37/40 | ramp |
| `balance-sheet-two-columns-of-figures` | 2 | 96 | 0/0/0/0 | 0 | 16 | 5 | 5 | 1 | +13.0 | 13.6 | 90 | 5 | 40/40 | ramp |
| `bus-timetable-station-left-times-right` | 1 | 165 | 0/0/0/0 | 0 | 33 | 36 | 36 | 1 | +4.8 | 119.4 | 169 | 9 | 31/40 | scatter |
| `legal-pleading-us-01` | 2 | 4 | 0/0/0/0 | 0 | 2 | 8 | 8 | 2 | -2.4 | 7.7 | 25 | 3 | 25/25 | ramp |
| `payslip-label-left-amount-right` | 3 | 84 | 0/0/0/0 | 0 | 21 | 9 | 9 | 1 | +7.3 | 91.4 | 97 | 6 | 36/40 | scatter |
| `price-list-right-aligned-amounts` | 1 | 152 | 0/0/0/0 | 0 | 38 | 42 | 42 | 1 | +15.8 | 565.9 | 162 | 11 | 40/40 | scatter |

`med_dy`, `worst_dy`, `n_out`, `pages` are read straight from `benchmarks/gverify/<doc>.json`. `budget` is the sum over pages of `max(2, ceil(0.05*n))`. The `out-runs in a table cell` column is the count of `displacement.out_runs` whose text appears inside a `w:tc` of the built `word/document.xml`.

## 2. Aggregate over the 27

| quantity | value |
|---|---:|
| documents | 27 |
| carry no `w:tbl` at all (body text only) | **9** |
| carry a table whose `w:tblBorders` are all nil/none (whitespace table, no rule drawn) | **18** |
| carry a *drawn* `insideH` / `insideV` / `top` / `bottom` border | 0 / 0 / 0 / 0 |
| carry `w:pBdr` | 0 |
| carry `w:trHeight` | 18 (all of the 18 table docs, 1-38 each; `hRule="atLeast"` in 14 of them, `hRule="exact"` in 4: `27_`, `61_`, `annual-review`, `legal-pleading`) |
| `wp:anchor` drawings | 181 total, median 2, 0 on the 9 body-only docs (max 42) |
| pages | 25 one-page, 2 two-page (`417_rotate180_and_mirrored`, `legal-pleading-us-01`) |
| `med_dy` | median 5.9 pt (range -6.8 .. +20.9) |
| `worst_dy` | median 17.4 pt (range 4.8 .. 565.9) |
| `n_out` | median 25 (range 2 .. 255) |
| budget | median 2 (sum over the 27: 100) |
| out-runs sitting inside a table cell | 481 of 638 (75.4%) |
| out-runs with no table cell (body text) | 157 of 638 (24.6%) |

### Shape of the out-run dy values

Classified from `displacement.out_runs[].dy` alone: **constant** = dy span <= 0.5 pt; **ramp** =
dy values form an arithmetic progression (>= 3 distinct levels, median step >= 0.1 pt, step spread
<= 15% of the step); **scatter** = neither; **n<3** = fewer than 3 out-runs recorded, shape not
determinable.

| shape | documents | names |
|---|---:|---|
| ramp | 12 | `27_two_column_left_short_txtpos`, `310_court_judgment`, `313_power_of_attorney`, `321_auditors_report`, `417_rotate180_and_mirrored`, `41_coloured_headings_white_bg`, `53_single_space_body_15_headings`, `61_two_col_abstract_spanning`, `73_marksheet_subject_marks_grade`, `annual-review-2col-uneven-columns`, `balance-sheet-two-columns-of-figures`, `legal-pleading-us-01` |
| scatter | 10 | `16_right_aligned_amounts_txtpos`, `22_invoice_four_columns_txtpos`, `25_signature_block_underscores_txtpos`, `29_dot_leaders_txtpos`, `302_radiology_report`, `365_recipe_card`, `374_org_chart`, `bus-timetable-station-left-times-right`, `payslip-label-left-amount-right`, `price-list-right-aligned-amounts` |
| constant | 1 | `362_price_list_dense` (93% of its 40 recorded out-runs at 7.67 pt; 3 at 11.12 pt) |
| n<3 | 4 | `334_patent_document`, `413_tagged_pdf_actualtext`, `414_transparency_softmask`, `415_inline_images` (2 out-runs each) |

**The dominant shape is a ramp** - the largest single class (12 of 27; 12 of the 23 with enough
runs to classify), with scatter close behind at 10. A ramp here means dy grows by a fixed small
step from run to run: `313_power_of_attorney` is the cleanest, 19 out-runs at
12.82, 12.32, 11.82 ... 3.82 - exactly 0.50 pt per line, no spread at all. `310_court_judgment`
(0.50 pt/line over 16 lines) and `321_auditors_report` (0.45 pt/line over 23) are the same shape.

### Ramp step against the PDF's own baseline pitch

For the ramp documents, the median dy step (pt per line) compared with the modal baseline pitch measured from the source PDF with PyMuPDF (modal difference of consecutive span origins on the page):

| document | median dy step (pt) | PDF line pitch (pt) | step as % of pitch |
|---|---:|---:|---:|
| `417_rotate180_and_mirrored` | 12.00 | 18.00 | 66.7% |
| `41_coloured_headings_white_bg` | 0.70 | 18.00 | 3.9% |
| `313_power_of_attorney` | 0.50 | 15.00 | 3.3% |
| `310_court_judgment` | 0.50 | 15.50 | 3.2% |
| `321_auditors_report` | 0.45 | 14.00 | 3.2% |
| `61_two_col_abstract_spanning` | 0.35 | 10.82 | 3.2% |
| `27_two_column_left_short_txtpos` | 0.33 | 10.98 | 3.0% |
| `annual-review-2col-uneven-columns` | 0.35 | 13.00 | 2.7% |
| `balance-sheet-two-columns-of-figures` | 0.20 | 11.20 | 1.8% |
| `53_single_space_body_15_headings` | 0.17 | 9.98 | 1.7% |
| `73_marksheet_subject_marks_grade` | 0.25 | 19.00 | 1.3% |
| `legal-pleading-us-01` | 0.17 | 24.00 | 0.7% |

Median step = **3.1% of the line pitch** across the 12 ramp documents (excluding the two rotated/exact-height outliers the spread is 0.7-3.9%). The step is small and systematic - every line on the page is a fraction of a point taller than the PDF's own pitch, and the error accumulates down the page.

### The three sub-groups inside the 27

1. **Body text only, no `w:tbl` (9).** `310_court_judgment`, `313_power_of_attorney`,
   `321_auditors_report`, `53_single_space_body_15_headings` are pure single-spaced prose: every
   paragraph carries `w:spacing w:line="240" w:lineRule="auto"` (single spacing), one paragraph per
   PDF line, and the dy ramp is 0.17-0.50 pt per paragraph = 1.7-3.3% of the PDF pitch.
   `334_patent_document` is body-only too but has 10 anchored drawings and only 2 out-runs.
   `413_tagged_pdf_actualtext`, `414_transparency_softmask`, `415_inline_images` are 2-paragraph
   documents (1-3 paragraphs total) whose only paragraphs are `w:line="13" w:lineRule="exact"`; their
   two out-runs are a block offset (dy 21.82 and 9.82), not a ramp.
   `417_rotate180_and_mirrored` is the one rotated document: 8 out-runs, dy alternating
   +51.47 / -46.93 / +39.48 ... (step 12.0 pt = 67% of its pitch), a rotated-page placement, not a
   pitch drift.
2. **Whitespace (undrawn) tables (18).** Every one of them carries a `w:tbl` whose `w:tblBorders`
   has all six sides explicitly `nil` or `none` (`KavoTable` style, or no `w:tblStyle` at all in
   `27_`, `61_`, `annual-review`, `legal-pleading`), and its rows carry `w:trHeight` (1-38 per
   document; `hRule="atLeast"` in 14, `hRule="exact"` in `27_`, `61_`, `annual-review`,
   `legal-pleading`). The rules the reader sees in the PDF are not table borders - they are drawn as
   anchored shapes (0-42 `wp:anchor` per document; `362_price_list_dense` has 0 anchors and 0
   drawings, so its table is truly invisible whitespace). 481 of the 638 out-runs sit inside a
   `w:tc`. Two of these carry the large scatter: `price-list-right-aligned-amounts` (dy 26.1 ..
   565.9) and `payslip-label-left-amount-right` (dy -91.4 .. +71.7).
3. **The `_txtpos` family (5).** `16_right_aligned_amounts_txtpos`,
   `22_invoice_four_columns_txtpos`, `25_signature_block_underscores_txtpos`,
   `27_two_column_left_short_txtpos`, `29_dot_leaders_txtpos` are the positioned-text documents:
   their paragraphs are laid out with absolute `w:spacing w:before` + `w:lineRule="exact"`
   (66, 59, 22, 4 and 11 exact-height paragraphs respectively, against 4-31 `auto`), and all five
   carry `trHeight` (atLeast 280-400 except `27_`, which is `exact`). All five are in the 27, none
   in the 26.

## 3. How the 27 compare with the 26 insideH documents

| quantity | 27 (no drawn insideH) | 26 (drawn insideH) |
|---|---:|---:|
| no `w:tbl` at all | 9 | 0 |
| whitespace table (`tblBorders` all nil/none) | 18 | 0 |
| `w:trHeight` present | 18 | 26 |
| `w:pBdr` | 0 | 0 |
| `wp:anchor` total / median | 181 / 2 | 854 / 11 |
| out-runs inside a `w:tc` | 481/638 (75.4%) | 837/988 (84.7%) |
| `med_dy` median | 5.9 pt | 13.15 pt |
| `worst_dy` median | 17.4 pt | 61.85 pt |
| `n_out` median | 25 | 85.5 |
| budget median | 2 | 5.5 |
| dy shape: ramp / scatter / constant / n<3 | 12 / 10 / 1 / 4 | 8 / 16 / 2 / 0 |
| median ramp step as % of PDF pitch | 3.1% | 1.65% |

The 26 are the ruled-table population the arm15 `insideH -> pBdr` edit was measured on: all 26 carry
at least one drawn `w:tblBorders/w:insideH`, their out-runs are almost all inside table cells, their
displacements are larger (median worst 61.9 pt against 17.4 pt) and their dy is more often scatter
(16 of 26) than ramp (8 of 26). The 27 are a different shape of population: smaller displacements,
ramp-dominant, and a third of them have no table to put a border on at all.

## 4. Answer

**What the 27 are.** Nine of them are body-text-only (no `w:tbl`); eighteen are whitespace tables -
a real `w:tbl` with `w:tblBorders` all `nil`/`none` and rows sized only by `w:trHeight
w:hRule="atLeast"`. Not one of the 27 draws any table border on any side, and none carries `w:pBdr`.
They are the small-displacement end of the solo-18 population (median `n_out` 25, `med_dy` 5.9 pt,
`worst_dy` 17.4 pt, budget 2) and the ramp end: 12 of 27 show a clean arithmetic dy ramp of
0.17-0.70 pt per line, which is a median 3.1% of the PDF's own line pitch.

**What their displacement is consistent with.** Their displacement is consistent with the engine's
**per-line vertical box** - one paragraph per PDF line carrying `w:spacing w:line="240"
w:lineRule="auto"` (or an exact `w:line`), and, in the 18 table cases, rows carrying only
`w:trHeight` - i.e. a line/row height computed from font metrics (a floor) rather than the PDF's
measured baseline pitch, so every line is a few percent taller and the excess accumulates down the
page; that is a different construct from the 26, whose displacement sits inside
a ruled table's rows and which the measured arm15 `w:tblBorders/w:insideH` -> `w:pBdr` edit moved
(`table-with-no-header-row` n_out 196 -> 4), whereas no `w:tblBorders/w:insideH` exists on any of
these 27 for that arm to change.
