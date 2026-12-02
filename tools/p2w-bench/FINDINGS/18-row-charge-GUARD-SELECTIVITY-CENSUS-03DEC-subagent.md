# Selectivity census for the 18-row-charge NARROW GUARD

Independent, source-PDF-only structural census of all 214 PDFs in `/scratch/work/p2w/corpus`,
built with PyMuPDF 2.1 (MuPDF 1.28.6) alone: `page.get_drawings()` for the page's horizontal and
vertical rules, `page.get_text("dict")` span baselines for the row grid. No engine run, no
`.docx` read, nothing from the repo's own table model or its `benchmarks/census.py`.

Scope of the measurement: **214 PDFs opened, 0 read errors; 117 equal-pitch row runs of >= 8 rows
found in 80 documents; 17 documents satisfy the four conditions as worded.**

---

## 1. The four conditions as I actually measured them

I approximate the engine's table model as: **a table = a run of consecutive text baselines
(rows) at one pitch, carrying 2..24 columns of aligned starts.** Everything below is measured on
that model, from the page, not from the engine.

| Condition | What I measured | Numeric tolerance |
|---|---|---|
| row grid | span baselines clustered into rows when \|dy\| <= **1.0 pt**; consecutive rows joined into a block when gap <= **max(2.4 x median gap, median + 2.0 pt)** and the two rows' ink extents overlap by >= **45 %** of the narrower one; block needs >= 3 rows | 1.0 pt / 2.4x / 45 % |
| table-like | columns = span start-x values clustered within **14 pt** (the engine's own `alignedStart` tolerance), each column present in >= **50 %** of the run's rows; column count **2..24**; block ink width >= **40 pt** | 14 pt / 50 % / 2..24 |
| (a) ruleless | a horizontal rule = a horizontal segment from a stroked line, a stroked rect/quad edge, or a filled band <= **1.2 pt** tall, of weight >= **0.1 pt**, length >= 20 pt, lying within **+/- 2.5 pt** of the block band and covering >= **50 %** of the block's ink width. **ruleless = zero such rules in the band, top and bottom edges included** | 2.5 pt / 50 % / 0.1 pt |
| (b) separator-free | interior rule = a rule whose y is more than **3 pt** inside the band (so top/bottom edges are excluded, as the patch's `rowStroke[1..n-1]` does). The rule's `sz` is `round(8 x weight)` clamped to **2..96** (the engine's `szOf`). **separator-free = no interior rule whose sz differs from the table's inside rule**, where the inside rule is **0** for any table that is not a drawn grid — the engine writes no `insideH` on a non-ruled table, so `szRuleInside == 0` there | 3 pt / sz 2..96 |
| (c) even pitch | every consecutive baseline difference in the run, rounded to the nearest twip (**1 tw = 0.05 pt**), is identical; **and** the measured spread max-min <= **0.05 pt** | 1 tw / 0.05 pt |
| (d) tall | **>= 8 rows** in the run | 8 rows |

Secondary reading used for the sensitivity check, and closer to the engine's actual `ruledTable`
flag: **"gridless"** = fewer than **2** vertical rules, where a vertical rule is present in
>= 50 % of the run's rows at that x. Under that reading (a) becomes "the page draws no column
grid" instead of "the page draws no rule". Both readings are reported below; they agree on every
verdict in this report except where flagged.

### Where the approximation is weak (stated, not hidden)

1. **Condition (a) is not a property of the page.** In the source, `szRuleTop/Inside/Bottom` are
   `ruledTable ? sideSz[...] : 0`, and `ruledTable = t.ruled`, which is `false` only in
   `buildRowTable` — i.e. (a) is literally "the engine's whitespace/row pass built this table, not
   its grid pass". That flag is not visible on the page. `bus-timetable` proves the gap: the page
   draws **32 horizontal rules at 0.30 pt**, one on every interior row edge, and the engine still
   reports 0/0/0 because it built the table from text. A PDF-only census must therefore either
   read (a) as "no rules" (and then refuse `bus-timetable`) or reproduce the engine's grid
   detection (which is the thing this task forbids). I report the page reading as primary and the
   gridless proxy as secondary, and both are given for the target document.
2. **Multi-line rows and merged cells** become extra rows or merged rows in my model, which
   changes the pitch series. `68_journal_wide_table_spanning` is where this bites: its rows are
   not one baseline per row, so my model finds no >= 8-row even-pitch run there at all.
3. **Two- and three-column body text at even leading is indistinguishable from a rule-free table**
   in this model. 3 of the 17 flags below are exactly that (evidenced by their text: a gazette
   body, a journal abstract column, a newspaper column).
4. **Table boundaries are not observable.** I take maximal equal-pitch runs; a header at a
   different pitch splits a table, and a section of body text at the same pitch is glued on. The
   engine's own table extent may differ by a row or two at each end.
5. **Rules drawn as images, or as page-background fills taller than 1.2 pt, are not seen** — only
   vector paths are counted.
6. **"Fires" here means "the four conditions are satisfied by a table-like block", not "the charge
   applies".** The charge also requires `rowCapTw < 0 && ctx.squeeze == 1f && !t.recut &&
   rowTwHere > 0 && rowHeightTw == rowTwHere` — engine state I do not measure.
7. **Not measured:** whether the engine actually builds a table on any given block; the
   displacement check's pass threshold (the gverify JSONs carry `med_dy`/`worst_dy`/`bad_pages`
   but not the tolerance), so I cannot say how much drift a clean document can absorb.

---

## 2. Census result — the documents that satisfy all four conditions

17 documents. `rows` = rows in the qualifying run, `pitch` = twips, `rules` = horizontal rules in
the band / of them interior (with their weights in pt), `nv` = vertical rules, `cols` = columns,
`spread` = max-min pitch in pt.

| document | rows | pitch tw | rules (h/int, wt pt) | nv | cols | spread | census verdict |
|---|---|---|---|---|---|---|---|
| 17_three_column_widths_txtpos | 8 | 440 | 0 / 0 | 0 | 3 | 0.00 | **fires** |
| 22_invoice_four_columns_txtpos | 12 | 380 | 0 / 0 | 0 | 4 | 0.00 | **fires** |
| 27_two_column_left_short_txtpos | 10 | 220 | 0 / 0 | 1 | 2 | 0.00 | **fires** |
| 29_dot_leaders_txtpos | 11 | 440 | 0 / 0 | 0 | 3 | 0.00 | **fires** |
| 315_gazette_notification | 14 | 168 | 0 / 0 | 1 | 2 | 0.00 | **fires** |
| 351_omr_answer_sheet | 15 | 280 | 0 / 0 | 0 | 4 | 0.00 | **fires** |
| 362_price_list_dense | 28 | 168 | 0 / 0 | 0 | 9 | 0.00 | **fires** |
| 61_two_col_abstract_spanning | 16 | 216 | 0 / 0 | 1 | 2 | 0.00 | **fires** |
| 71_invoice_space_aligned_no_rules | 10 | 360 | 0 / 0 | 0 | 5 | 0.00 | **fires** |
| 72_bank_statement_no_rules_right_amounts | 17 | 340 | 0 / 0 | 0 | 3 | 0.00 | **fires** |
| 73_marksheet_subject_marks_grade | 8 | 380 | 0 / 0 | 0 | 6 | 0.00 | **fires** |
| 74_balance_sheet_indented_subitems | 16 | 340 | 0 / 0 | 0 | 3 | 0.00 | **fires** |
| brochure-3col-with-sidebar-box | 9 | 244 | 0 / 0 | 0 | 2 | 0.00 | **fires** |
| newsletter-3col-header-footer | 8 | 240 | 0 / 0 | 0 | 3 | 0.00 | **fires** |
| payslip-label-left-amount-right | 8 | 268 | 0 / 0 | 0 | 4 | 0.00 | **fires** |
| policy-2col-spanning-section-heading | 8 | 258 | 0 / 0 | 0 | 2 | 0.00 | **fires** |
| price-list-2col-dense-right-aligned | 40 | 328 | 0 / 0 | 0 | 6 | 0.00 | **fires** |

Every one of them is **rule-free**: zero horizontal rules anywhere in the band. Not one document
in the corpus has a table that is simultaneously gridless, rule-free at the interior and evenly
pitched *and* carries a rule — the "ruleless" family and the "horizontal-rules-only" family are
disjoint, and the guard as worded can only ever select the former.

Reference documents (the ones the question turns on):

| document | rows | pitch tw | rules (h/int, wt pt) | nv | spread | census verdict |
|---|---|---|---|---|---|---|
| bus-timetable-station-left-times-right | 33 | 328 | 32 / 32, all 0.30 | 0 | 0.00 | **no — fails (a) and (b)** |
| 341_shipping_manifest | 25 | 260 | 25 / 24, all 0.40 | 11 | 0.00 | no — ruled grid |
| 324_loan_amortisation_schedule | 41 | 260 | 41 / 40, all 0.40 | 5 | 0.00 | no — ruled grid |
| 330_cad_drawing_sheet | 6 | 300 | 6 / 5, all 0.40 | 2 | 0.00 | no — 6 rows < 8 |
| 68_journal_wide_table_spanning | — | — | 0 / 0 | 1 | — | no — no >= 8-row even-pitch run (mixed pitch) |
| salary-slip-corporate | — | — | 15 / 15, 0.45 + 0.90 + 1.00 | 0 | — | no — pitch mixed, three rule weights |

---

## 3. Q1 — Which corpus documents contain at least one table that satisfies all four conditions?

**17 documents**, listed in the table above.

**`bus-timetable-station-left-times-right` is not one of them.** Its 33-row 328-tw table is
gridless (nv = 0) and evenly pitched (spread 0.00), but the page draws **32 horizontal rules at
0.30 pt, one on every interior row edge**, so (a) "no top, inside or bottom horizontal rules
(weight 0)" is false and (b) "no interior row stroke of a weight different from the table's inside
rule" is false (sz 2 vs inside rule 0).

This is the central finding and it has two independent legs:

* **From the page:** the document the charge exists for draws 32 rules. Condition (a) as worded
  describes a table with no ink rules; `bus-timetable` has 32 of them.
* **From the patch's own code:** `sepFreeTable` is set false by any non-null `rowStroke[i]` whose
  `szOf` differs from `szRuleInside`. The patch's own measured note says `bus-timetable` "carries
  32 rowStroke entries"; `szOf(0.30) = round(0.30 x 8) = 2`, and `szRuleInside = 0` because
  `hRuleInside = ruledTable && (...)` is false for this table. `2 != 0` => `sepFreeTable = false`
  => `rowChargeTable = false`. **The predicate as written cannot fire on its own target**, and the
  patch's "fires YES" row contradicts its own condition (b).

So: the guard's (a) is the engine's `ruledTable` flag, not a fact about the page, and its (b)
tests separators against an `insideH` that the same flag has already zeroed. The two conditions
disagree on exactly the one document they were derived from — the rules sit **5.4 pt above every
baseline**, which is outside the engine's 2.5 pt side tolerance (so "ruleless") but inside its
24 pt separator tolerance (so "not separator-free"). The straddle is the bug.

---

## 4. Q2 — Of those, which are currently CLEAN? (clean = empty `failed` list in gverify)

52 of the 214 documents are clean. **7 of the 17 flags are clean documents.** A guard that fires
on them changes a passing document.

| clean document | rows | pitch tw | current worst_dy (pt) | drift the charge would add | what it actually is |
|---|---|---|---|---|---|
| 17_three_column_widths_txtpos | 8 | 440 | 2.7 | 0.1 x 8 = 0.8 pt | **YES** — a real rule-free table (KSRTC daily trip sheet: trip / route / revenue, 3 columns) |
| 29_dot_leaders_txtpos | 11 | 440 | 2.2 | 1.1 pt | **YES** — a real rule-free table (hotel bill, dot-leader items and amounts) |
| 362_price_list_dense | 28 | 168 | 2.8 | 2.8 pt | **YES** — a real rule-free table (28-line price list, 9 columns) |
| 73_marksheet_subject_marks_grade | 8 | 380 | 3.2 | 0.8 pt | **YES** — a real rule-free table (marksheet: code / subject / max / secured / grade / result) |
| 27_two_column_left_short_txtpos | 10 | 220 | 0.7 | 1.0 pt | no — two-column newspaper body text, not a table (model false positive) |
| 61_two_col_abstract_spanning | 16 | 216 | 1.0 | 1.6 pt | no — journal abstract in two columns, not a table (model false positive) |
| 315_gazette_notification | 14 | 168 | 1.3 | 1.4 pt | no — gazette body text in a two-column layout, not a table (model false positive) |

**Answer: YES — 7 clean documents are flagged, 4 of them unambiguous rule-free tables.**
The 3 column-layout flags are a weakness of my model (weakness 3), not of the guard; the 4 table
flags are the guard's own doing. On those 4 the charge removes 2 tw per row, i.e. 0.1 pt per row,
cumulating down the table: 0.8 pt on 17 and 73, 1.1 pt on 29, **2.8 pt on 362_price_list_dense** —
which is exactly the size of that document's current worst_dy (2.8 pt). Whether that crosses the
check's threshold is not measured (the threshold is not in the gverify JSON); what is measured is
that the charge moves a clean document by the same magnitude as its existing error.

---

## 5. Q3 — Do 341_shipping_manifest, 324_loan_amortisation_schedule, 330_cad_drawing_sheet satisfy (a)-(d)?

**No. All three are correctly excluded.** Measurements:

| document | verdict | measurement |
|---|---|---|
| 341_shipping_manifest | **NO** | 25 rows at 260 tw, even (spread 0.00), >= 8 rows — but the page draws **25 horizontal rules at 0.40 pt (24 of them interior) and 11 vertical rules** present in >= 50 % of rows: a closed 12-column grid. Fails (a) and (b). |
| 324_loan_amortisation_schedule | **NO** | 41 rows at 260 tw, even (0.00), >= 8 rows — but **41 horizontal rules at 0.40 pt (40 interior) and 5 vertical rules**, a 6-column grid. Fails (a) and (b). |
| 330_cad_drawing_sheet | **NO** | Longest equal-pitch run is **6 rows at 300 tw** (y = 495.28 .. 570.28, 5 pitches of exactly 15.00 pt), not 8. Fails (d). It also carries 6 horizontal rules at 0.40 pt and 2 vertical rules, so it fails (a) as well. |

The census agrees with the broad patch's breakage list on all three, and by a wide margin: the
margin is not a threshold call, it is "11 vertical rules vs 0".

*One discrepancy worth recording:* the patch's measured table reports 330_cad_drawing_sheet as
having tables of "4, 8" rows; my census finds a 6-row run at 300 tw and no 8-row run. The
difference is in which baselines count as table rows (the sheet is a drawing with dimension labels
between the rows). Both readings give NO, so the verdict is not sensitive to it.

---

## 6. Q4 — The 18_displacement-only class

The command returns **20 documents, not 19** (`341_shipping_manifest` is in both this list and the
broad patch's breakage list):

303_discharge_summary, 306_clinical_protocol_synopsis, 320_balance_sheet_statutory,
325_demat_holdings_statement, 341_shipping_manifest, 342_packing_list, 403_crossword_puzzle,
70_magazine_drop_cap_photo_caption, 71_invoice_space_aligned_no_rules,
72_bank_statement_no_rules_right_amounts, 74_balance_sheet_indented_subitems,
bus-timetable-station-left-times-right, eway-bill, gst-invoice-3line-items,
landscape-page-inside-portrait-document, marksheet-university-consolidated,
price-list-2col-dense-right-aligned, table-inside-two-column-page, table-with-no-header-row,
two-tables-stacked-with-no-gap.

| document | census says (a)-(d)? | measurement |
|---|---|---|
| 71_invoice_space_aligned_no_rules | **YES** | 10 rows, 360 tw, 0 rules, spread 0.00 |
| 72_bank_statement_no_rules_right_amounts | **YES** | 17 rows, 340 tw, 0 rules, spread 0.00 |
| 74_balance_sheet_indented_subitems | **YES** | 16 rows, 340 tw, 0 rules, spread 0.00 |
| price-list-2col-dense-right-aligned | **YES** | 40 rows, 328 tw, 0 rules, spread 0.00 |
| bus-timetable-station-left-times-right | no | 33 rows, 328 tw, **32 interior rules at 0.30 pt** (fails a and b) |
| 306_clinical_protocol_synopsis | no | 11 rows, 340 tw, 10 interior rules at 0.40 pt, nv = 1 |
| 320_balance_sheet_statutory | no | 16 rows, 280 tw, 15 interior rules at 0.40 pt, nv = 3 (grid) |
| 325_demat_holdings_statement | no | 8 rows, 300 tw, 7 interior rules, nv = 5 (grid) |
| 341_shipping_manifest | no | 25 rows, 260 tw, 24 interior rules at 0.40 pt, nv = 11 (grid) |
| eway-bill | no | 11 rows, 368 tw, 10 interior rules, nv = 3 |
| landscape-page-inside-portrait-document | no | 11 rows, 368 tw, 10 interior rules, nv = 7 |
| marksheet-university-consolidated | no | 10 rows, 368 tw, 9 interior rules, nv = 7 |
| table-with-no-header-row | no | 26 rows, 368 tw, 25 interior rules, nv = 7 |
| two-tables-stacked-with-no-gap | no | 9 rows, 368 tw, 8 interior rules, nv = 4 |
| 303_discharge_summary | no | no >= 8-row even-pitch run |
| 342_packing_list | no | no >= 8-row even-pitch run |
| 403_crossword_puzzle | no | no >= 8-row even-pitch run |
| 70_magazine_drop_cap_photo_caption | no | no >= 8-row even-pitch run |
| gst-invoice-3line-items | no | no >= 8-row even-pitch run |
| table-inside-two-column-page | no | no >= 8-row even-pitch run |

**4 of 20 would fire; 16 would not.** For those 16 the guard cannot help at all — 10 of them are
drawn with interior rules (8 of those a full column grid: nv = 3..11), and 6 have no evenly
pitched >= 8-row run to charge in the first place. That is the evidence that the class needs a second construct: the
horizontal-rules-only family (`bus-timetable`, `bank-statement-horizontal-rules-only`,
`boq-horizontal-rules-only`, `gst-invoice-horizontal-rules-only`, `price-list-right-aligned-amounts`,
`16_right_aligned_amounts`, `306`, `42`, `56`, `21`) fails (b) by construction under the predicate
as coded, and the grid family fails (a). Only the genuinely rule-free tables — the 4 above — are
reachable, and those are the 4 whose displacement is already smallest.

---

## 7. Verdict

**Not selective enough to land, and as written it does not fire on the document it was built for.**
The predicate selects exactly one family in the corpus — rule-free, evenly pitched, >= 8-row text
tables, 17 documents — and none of the documents it was derived from: `bus-timetable` draws 32
rules at 0.30 pt, so it fails (a) as worded and fails (b) as coded (`szOf(0.30) = 2` against
`szRuleInside = 0`), and the patch's "fires YES" is inconsistent with its own condition (b). Of the
17 it does select, **7 are clean**, 4 of them unambiguous tables (`17_three_column_widths_txtpos`,
`29_dot_leaders_txtpos`, `362_price_list_dense`, `73_marksheet_subject_marks_grade`), and on
`362_price_list_dense` the charge's cumulative 2.8 pt equals that document's entire existing
worst_dy of 2.8 pt. Meanwhile it reaches only 4 of the 20 documents that fail 18_displacement and
nothing else.

**The narrowest condition I would add — and it replaces (a) and (b) rather than adding to them:**
require that the table's interior rules be *congruent with its own row grid*: **a horizontal rule
at every interior row edge (count == rows - 1), all of exactly one weight, and no vertical rule
present in >= 50 % of rows.** Measured effect on this corpus, with (c) and (d) unchanged:

* at rows >= 8: **11 documents** — 02_stamp_rotated, 03_stamp_vertical, 06_rect_paid_stamp,
  16_right_aligned_amounts (**clean**), 21_form_labels, 306_clinical, 42_table_coloured,
  48_form_coloured (**clean**), 56_table_indented, bus-timetable, price-list-right-aligned-amounts.
* at rows >= 20: **2 documents** — `bus-timetable-station-left-times-right` (33 rows, 328 tw,
  32/32 interior edges at 0.30 pt) and `price-list-right-aligned-amounts` (38 rows, 312 tw,
  37/37 at 0.30 pt). **Zero clean documents, and it admits the target.**

The row floor has a principled form rather than being a magic number: the charge is 2 tw = 0.1 pt
per row, so it can only move a check whose tolerance is T once `rows > T / 0.1 pt`; for a 2 pt
tolerance that is 20 rows, and every clean document in the congruent-rule family sits at 8–18
rows. If a lower floor is preferred, the 2 clean documents it admits
(`16_right_aligned_amounts_txtpos`, `48_form_coloured_border_coloured_values`) need one more
separator, and the only one my census can offer is a per-document measurement I cannot make from
the PDF: whether the engine's rowEdge and the page's rule grid share a pitch (on
`16_right_aligned_amounts` the source's own comment says the rules run at 19 pt against 17.5 pt
rows — if that holds, a "rule pitch == row pitch within 1 twip" test excludes it and keeps
`bus-timetable`, whose rules are 32/32 at exactly the 328-tw row pitch). That is a check worth
adding, and it is cheap: it is one comparison of two measured pitches, not another tolerance.

---

### Not measured (stated rather than guessed)

* Whether the engine actually builds a table on any of these blocks — depends on its whitespace
  and column passes, which I did not run.
* The `18_displacement` pass threshold (absent from the gverify JSONs), hence how much of the
  headroom each clean document has left.
* Whether `t.rowStroke` is non-null on `bus-timetable` in a real engine run. The patch asserts 32
  entries; I report the code-level consequence of that assertion, not a run.
* Rules drawn as images or as fills taller than 1.2 pt.
