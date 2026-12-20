# ROW 1 `regression:payslip-label-left-amount-right`: THE FOOT BAND IS GREY, SO IT CONTRIBUTES 0.00 TO THE METRIC THE ROW IS SCORED BY

**20 Dec 2026, relay fixer slot (08:24 IST). Stage B: Google refusals 0 of 244, LibreOffice refusals
0 of 244, pending 193. Row 1 taken, the section-6b probe of the previous run executed on both
renderers, and the premise of the last four attempts on this row refuted by measurement.**

Every number below came out of a tool in this run. Nothing is carried from a report.

---

## 0. The headline

`payslip-label-left-amount-right` has been worked four times on its **foot band** - the paragraph
after the page's last `</w:tbl>` - because that band is the worst single displacement on the page
(84.06 pt in Google, 107.08 pt in LibreOffice). **The foot band is invisible to `position()`, the
function that produces `share5`.** It is drawn in grey `#5C5C5C` (92), and the ink mask is
`< INK` with `INK = 68`. Measured: the source PDF carries **0** ink pixels in the band's own row band
(y 758-775 pt) at that threshold.

Consequence: no charge, no anchor and no `w:before` on that paragraph can move `share5`, `median_pt`
or `max_pt` by one digit. Measured across five values of the band's gap, `position()` returned the
**identical** dict every time:

| foot band `w:before` | band y in LibreOffice | band y in Google | `share5` | `median_pt` | `max_pt` |
|---:|---:|---:|---:|---:|---:|
| 0 (tree) | 652.30 | 674.23 | **9.27** | 1.44 | 4.32 |
| 1681 (82 pt) | 736.40 | 758.28 | **9.27** | 1.44 | 4.32 |
| 2000 | 752.30 | not read | **9.27** | 1.44 | 4.32 |
| 2211 | 762.90 (= source 762.91) | not read | **9.27** | 1.44 | 4.32 |
| 2314 | 768.00 | not read | **9.27** | 1.44 | 4.32 |

`position()` called directly on the rendered pixels, at `before` = 0 / 1681 / 2211 / 2314:

    shares {1: 37.56, 2: 23.74, 3: 17.5, 5: 9.27, 10: 0.0}   median_pt 1.44   max_pt 4.32

identical at all four. The band moves 110.6 pt across that range and the metric does not see it.

**So the four attempts on this row were measured against a number the defect cannot enter.** That is
the defect in this row's history, and it is not in the engine.

---

## 1. What the 9.27 actually is: the EARNINGS table sits 2 to 4 pt high

Every source line matched to its nearest render line by its own text. Source vs LibreOffice render:

| element | source y | render y | dy |
|---|---:|---:|---:|
| EARNINGS / AMOUNT (RS) / DEDUCTIONS (header row) | 160.92 | 158.90 | **-2.02** |
| Basic salary (row 1) | 176.15 | 172.10 | **-4.05** |
| House rent allowance | 189.55 | 185.50 | -4.05 |
| ... rows 2-8, all | | | -4.05 |
| Attendance incentive (row 8) | 269.95 | 269.10 | -0.85 |
| Gross earnings / Total deductions | 287.19 | 287.50 | +0.31 |
| YEAR TO DATE band | 576.33 | 573.70 | -2.63 |
| YTD rows | 589.87-647.87 | 589.20-647.20 | -0.67 |
| foot band | 762.91 | 652.30 | -110.61 (not ink) |

The **row pitch is identical** - source 13.40 pt, render 13.40 pt - so this is not a pitch defect.
It is two rigid offsets: the header row's text lands 2.02 pt high, and everything under it another
2.03 pt lower still, i.e. the header row is laid 2.03 pt SHORT of the 15.23 pt the page drew it at.

`-4.05 pt` is 8.4 px at 150 DPI against a 5 px tolerance, which is exactly why a 37 % share@1px
becomes a 9.27 % share@5px. The 15 Nov baseline of 5.59 pt sits on the other side of that boundary.

---

## 2. The section-6b probe, executed: the renderer split is real and it is decomposed

The previous run left one probe to decide whether the foot band could be placed by any charge
function. It was run: the tree's `.docx` with the band's `w:before` at 1681 tw (the value
`sourceY - flowY` computes), rendered in **both** renderers.

| quantity | LibreOffice | Google | spread |
|---|---:|---:|---:|
| rendered table bottom (last YTD row) | 647.20 | 663.48 | **16.28 pt** |
| same, against source 647.87 | -0.67 | +15.61 | |
| band residual at `before` = 1681 | -26.51 | -4.63 | **21.88 pt** |
| the renderers' own line gap at `before` = 0 | 5.10 | 10.75 | 5.65 pt |

The 21.88 pt residual spread **is** 16.28 pt of renderer table height **plus** 5.65 pt of renderer
line gap. Both terms are the renderer's, neither is the engine's placement. The band's own response
to the declaration is 1:1 in both renderers (84.05 pt declared: 84.10 pt moved in LibreOffice, 84.05 pt
in Google - a slope of 1.0006, not exactly 1, and that 0.05 pt is the whole of the 0.05 pt that
separates 21.93 from 21.88), so the placement path is unbiased and the disagreement is not in it.

The single value each renderer wants, from the same two lines: **LibreOffice 2212 twips**
(= 762.91 - 647.20 - 5.10, and 2211 measured to land the band at 762.90 against a source 762.91),
**Google 1774 twips**. They differ by 439 twips = 21.93 pt. No single `w:before` serves both.

**Section 6b's question is answered: yes, the disagreement is renderer table height.** No charge
function can close it, and the SOURCE ANCHOR must not be built as an engine rule. Page count stayed
1 of 1 in both renderers at every value probed, including the exact-source value 2211.

---

## 3. Two byte arms on the table, and the exact ceiling they reach

The table's header row declares `w:trHeight w:val="320" w:hRule="atLeast"` (16 pt); the page drew the
row 15.23 pt. Three byte arms, LibreOffice `share5` from `benchmarks/p2w.py::measure_doc`:

| arm | `share5` | `median_pt` | `max_pt` | problem |
|---|---:|---:|---:|---|
| HEAD | 9.27 | 1.44 | 4.32 | content-present-partly-displaced |
| header row `trHeight` 320 -> 360 (+40 tw) | **0.30** | 0.96 | 4.32 | **none** |
| header cells' `w:before` 124 -> 164 (+40 tw) | 6.85 | 1.44 | 4.80 | partly-displaced |
| both | **0.30** | 0.96 | 4.32 | **none** |
| every row's `trHeight` +10 tw | **15.11** | 1.92 | 8.16 | wholly-displaced |
| every row's `trHeight` +40 tw | **36.32** | 3.36 | 34.08 | wholly-displaced |

**The +40 tw on the header row alone closes the row's own metric**: 9.27 -> 0.30 against a 5.59
baseline, and the document's problem name goes to `none`. Geometry of why: raising the header row
leaves the header text where it is and pushes everything below it down 2.0 pt, so the -4.05 rows
become -2.05 (4.3 px, inside the 5 px tolerance) and the header stays at -2.02.

**Google does not move.** The same bytes probed through Drive (`probe-docx.sh`): **38/42, page count
1 of 1, the same four failures** - `17_matched_runs 117/87`, `18_displacement 0/1`, `47_margins
0.4/7`, `53_embedded_faces 3/2`. So this arm is a LibreOffice-proxy win, exactly like `autoEm`.

**And it is not general.** Adding the same 10 twips to every row of the document takes `share5` from
9.27 to 15.11, and 40 twips to 36.32: the effect is not a uniform rung, it is specific to the one row
whose declared height is below what the renderer lays. There is no measured general rule behind it,
so nothing was landed - a constant fitted to this row is the per-document rule `OWNERSHIP.md` §5
forbids.

---

## 4. An arithmetic error in the engine's own rung rationale - recorded, NOT landed

`ROW_RUNG_MAX_ROWS` is 10, and its javadoc derives that from the tolerance:

    "The pixel metric scores a text pixel wrong at 5 pt, and 5 pt / 0.5 pt per row is ten rows."

**The threshold is 5 PIXELS, not 5 pt.** `position()` compares `d > t` for `t` in
`SWEEP = [1,2,3,5,10]` where `d` is an `edt` distance in pixels at `DPI = 150`, and `PT = 0.48` is
the pixels-to-points factor (`max_pt` = `dv.max() * PT` = 9 px * 0.48 = 4.32). So `share5`'s
tolerance is **2.40 pt**, not 5 pt, and 2.40 / 0.50 is **4.8 rows**, not ten.

This document is the demonstration: its EARNINGS table carries 8 runged rows and accumulates
**4.05 pt**, which is 1.7x the real tolerance - and it fails at exactly 9.27.

It is recorded here and **not landed**, because the one measurement that would license it refutes the
naive form: undoing the rung on every row of this document makes it **worse** (9.27 -> 15.11). The
constant is wrong on its arithmetic and the arm that follows from it is not yet measured safe. The
next run that takes this lead must first measure a corpus sample with the rung withheld on tables of
5-10 rows, on **both** renderers, before touching the constant.

---

## 5. What this changes for the next run

* **Do not build the source anchor.** Section 6b is answered (section 2 above): the residual spread
  is renderer table height, 16.28 pt of it, plus 5.65 pt of renderer line gap. `mutual-fund-statement`
  already measured the anchor at 3 pages.
* **Do not spend another attempt on the foot band.** It is grey, it is outside the ink mask, and its
  contribution to `share5` is 0.00 at every value measured.
* **Row 1's remaining defect is the table's top and its header row's height**, and the only arm that
  reaches the metric is a +40 twip header-row declaration that Google does not see and that is not
  general. Attempts are at 4 of 5.
* The instrument question worth opening next is section 4: whether `ROW_RUNG_MAX_ROWS` should be
  derived from 2.40 pt rather than 5 pt. It is arithmetic, not a fit, and it is worth a corpus sample.

---

## 6. What would prove this run wrong

* A `share5` that moves when the foot band's `w:before` moves. It did not move at 0, 1681, 2000, 2211
  or 2314 - five values, 110.6 pt of travel, identical dict from `position()` each time.
* An ink pixel in the source PDF's band row at `INK = 68`. `sm[758..775 pt, :].sum()` is **0**.
* A renderer table bottom that does not differ. LibreOffice 647.20, Google 663.48, source 647.87.
