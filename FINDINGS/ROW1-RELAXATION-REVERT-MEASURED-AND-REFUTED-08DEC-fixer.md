# The 4 Dec pitch-rung relaxation: measured against the full corpus, and refuted

**Run:** 08 Dec 2026, fixer slot claimed 08:09 IST.
**Pending row 1:** `regression:41_coloured_headings_white_bg`, share5 0.00 → 14.14.
**Attempt:** 4 of 5.
**Outcome:** the patch is real and it fixes what it was aimed at, but it is **not landable**. It
raised 15 documents and took 2 documents from clean to not clean. It was reverted, not committed.

---

## 1. What was changed

Commit `accfd263` ("the pitch rung is a table-level decision", 4 Dec 14:03) added a **relaxation**
to the row-height rung in `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`. The rung
subtracts `ROW_RUNG_UNDER_TW` = 10 twips (0.5 pt) from a pitch-bound row's declared `w:trHeight`.
The rung's own gate was the absolute foot-room test: take it only where the row leaves at least
`FOOT_ROOM_MIN_TW` = 5 pt of white under its lowest baseline. `accfd263` added a second way in:

```java
if (!footRoom && pitchRungRows > 1
        && rungRepairs(rowHeightTw, pitchTwHere)
        && (lowest - topPtHere) <= pitchTwHere / (float) TWIPS_PER_PT) {
    footRoom = true;
    rungToPitch = true;
}
```

plus a `pitchRungRows` pre-pass that counts the rows the new test would fire on, and a
`!rungToPitch` term that switches the deficit-fill rule off on rows the relaxation took.

This attempt removed all three halves (the pre-pass, the `rungToPitch` flag, the relaxation branch)
and restored the deficit-fill rule to unconditional. That is the behaviour of `89263eab`, the tree
before `accfd263`. `laidTw()` and `rungRepairs()` were left in place, now unused, because the
knowledge they encode is not what was refuted.

## 2. How it was measured

| step | command | result |
|---|---|---|
| build | `tools/p2w-bench/build-engine.sh` | compiled in 41 s |
| convert | `corpus-convert.py --ensure` then `corpus-slice.py` | 244 of 244, stamp `2f8aeaa4b6f83df1` |
| changed | `corpus-changed.py --list` | 129 of 244 `.docx` bytes moved |
| score | `score-slice.py` × 6 | **243 of 243** scored, `remaining 0` |
| compare | `dist2/*.json` against `benchmarks/RANKING.csv` | 243 common rows |

Every number below is share5 (share of source ink pixels more than 5 px from the nearest ink pixel
in the LibreOffice render, 150 DPI), before → after, same instrument, same corpus.

## 3. What it fixed — the target, exactly as predicted

| document | before | after | Δ |
|---|---:|---:|---:|
| 365_recipe_card | 13.84 | 1.30 | −12.54 |
| **41_coloured_headings_white_bg** | **14.14** | **2.16** | **−11.98** |
| marksheet-subject-left-marks-right | 10.71 | 2.15 | −8.56 |
| 56_table_indented_from_margin | 7.82 | 4.13 | −3.69 |
| 330_cad_drawing_sheet | 7.63 | 4.91 | −2.72 |
| 76_devanagari_table | 8.10 | 6.25 | −1.85 |
| 381_incident_report_timeline | 1.79 | 0.00 | −1.79 |
| 10_stamp_as_image | 5.90 | 4.68 | −1.22 |
| 326_itr_computation | 2.38 | 1.36 | −1.02 |
| 314_tender_rfp_boq | 2.53 | 1.59 | −0.94 |
| 325_demat_holdings_statement | 0.53 | 0.00 | −0.53 |

11 documents better. Row 1's target falls by 11.98 and pending row 2 (`365_recipe_card`) falls by
12.54 on the same change.

## 4. What it broke — 15 documents, and this is what refuses the commit

| document | before | after | Δ |
|---|---:|---:|---:|
| 71_invoice_space_aligned_no_rules | 14.32 | 26.99 | +12.67 |
| 03_stamp_vertical_90deg | 23.28 | 34.38 | +11.10 |
| **06_rect_paid_stamp_red_transparent** | **0.00** | **6.90** | **+6.90** |
| 406_passport_mrz_page | 2.03 | 6.79 | +4.76 |
| 59_landscape_mixed_portrait | 0.01 | 3.47 | +3.46 |
| **30_mixed_font_sizes_one_baseline_txtpos** | **0.00** | **1.90** | **+1.90** |
| 38_faux_bold_italic_synthesised | 0.01 | 1.86 | +1.85 |
| 22_invoice_four_columns_txtpos | 2.27 | 3.49 | +1.22 |
| 40_devanagari_shaping_font | 10.09 | 11.23 | +1.14 |
| 08_two_overlapping_stamps | 0.11 | 1.12 | +1.01 |
| 04_stamp_180deg_upside_down | 0.00 | 0.96 | +0.96 |
| 29_dot_leaders_txtpos | 0.00 | 0.89 | +0.89 |
| 14_stamp_chars_positioned_td | 5.08 | 5.45 | +0.37 |
| 300_prescription_rx | 0.35 | 0.51 | +0.16 |
| 07_stamp_over_table | 2.66 | 2.75 | +0.09 |

Two documents — `06_rect_paid_stamp_red_transparent` and
`30_mixed_font_sizes_one_baseline_txtpos` — were **clean** and stopped being clean. That is the
worst class of harm the pipeline can do, and it is why this did not go in.

## 5. The corpus as a whole

| | before | after |
|---|---:|---:|
| mean share5 over 243 documents | 5.765 | 5.772 |
| documents at share5 = 0.00 | 56 | 54 |
| documents better by more than 0.05 | — | 11 |
| documents worse by more than 0.05 | — | 15 |

The mean is flat to three decimals. The change is a **redistribution**, not an improvement: it
moves 0.5 pt of row height around inside tables and which documents benefit is decided by whether
that row was one bucket too tall in Google or exactly right in LibreOffice.

## 6. What this attempt proved, and what the next one must do

**Proved.** `accfd263`'s relaxation is load-bearing, not decorative. Removing it costs
`71_invoice_space_aligned_no_rules` 12.67 and `03_stamp_vertical_90deg` 11.10, and takes two
documents out of the clean set. The `+3 clean, 0 regressions` in its message is consistent with the
gate's own blind spot: 41 and 365 were *already* counted among the documents worse than the 15 Nov
baseline, so worsening them could not change that count.

**Proved, separately.** `ROW_RUNG_MAX_ROWS = 10` is derived from a unit error. Its docstring says
"the pixel metric scores a text pixel wrong at 5 pt, and 5 pt / 0.5 pt per row is ten rows". The
metric's tolerance is **5 px**, which at the instrument's 150 DPI is 5 × 0.48 = **2.4 pt**, so the
budget is 2.4 / 0.5 = **4 rows**, not 10. Ten runged rows accumulate 5.0 pt = 10.4 px of shortfall
at the foot of the table — which is exactly what 41 (`max_pt 4.80`) and 365 (`max_pt 5.28`) show.
Changing the constant to 4 was **not** attempted here, because it would also refuse the rung on
`71_invoice_space_aligned_no_rules`, whose 10-row table this attempt has just shown needs it.

**The next attempt must find the discriminator, and it is not a row count.** Both 41 and 71 are
ten-row tables of 18.0 pt declared rows; the rung is right on one and wrong on the other. The
instrument already records the quantity that separates them — `benchmarks/DISP-TABLE.csv` gives
`lo_per_row_growth_pt` = **1.74** for 71 and **0.13** for 41, i.e. 71's rows genuinely grow down the
table in LibreOffice and 41's do not — but the engine has no equivalent input, so the next attempt
must compute one from `rowEdge` (the page's own pitch sequence) rather than from a committed CSV.
`06_rect_paid_stamp_red_transparent` is the control that kills the obvious candidate: growth 0.12,
essentially 41's, and it is the document this change broke hardest from clean.

## 7. The patch, for the next attempt

The reverted diff is 141 lines against `DocxWriter.java`: delete the `pitchRungRows` pre-pass
(80 lines), delete `boolean rungToPitch` and its comment, delete the relaxation branch, and restore
`&& deficitTw > 0 &&` where `&& !rungToPitch && deficitTw > 0 &&` now stands. It is not committed.
