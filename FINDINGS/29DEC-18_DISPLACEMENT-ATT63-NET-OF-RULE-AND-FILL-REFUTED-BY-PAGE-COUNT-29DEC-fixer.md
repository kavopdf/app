# 18_displacement attempt 63 — the 29 Nov "net-of-rule-and-fill" per-row border, re-derived on HEAD, REFUTED by page count

**29 Dec 2026 · fixer slot 19:00 IST · Stage C** (snapshot CLEAR; Google refused 0 of 244,
LibreOffice refused 0 of 244; Google clean 36 of 244, LibreOffice clean 77 of 244 at the start)
· engine `3fd8de454c1d069e` at the end · **no change committed**

## Why this row, and why this class

`snapshot.py` CLEAR, both refusal counts 0 → Stage C. `classpick.py` reported
"NO CLASS classpick CAN HAND OUT REACHES 243 … 200 of 244 documents fail a check that a skipped
class owns" — `18_displacement` was SKIPPED at its 10-attempt limit. `skip.py --reset
18_displacement` lifted the skip (attempt tally 61 kept); the ceiling then read 244 of 244 and the
gate was open again. The class owns 200 of 244 documents and is the sole failure of 48.

The lever named by the previous run's own finding (`29DEC-CELL-AUTO-BOX-MOVES-DISPLACEMENT-…`):
the 29 Nov construct `FINDINGS/18-DISPLACEMENT-RULED-PERROW-BORDER-29NOV.md`, the only ruled-row
arm with measured Google wins still unlanded (303 and 342 read 47/47 then). Its patch no longer
applies to HEAD (a month of engine change), so it was re-derived.

## The change (re-derived, one file)

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`:

* `ROW_RUNG_TW = 15` — the renderer's 0.75 pt row grid.
* `spacing(...)` gains an `afterTw` overload; the hairline (`!auto`) branch writes
  `w:after = max(0, afterTw)`.
* In the row loop, before `writtenRowsTw +=`: `rungPageTw` / `rungLaidTw` carried per table,
  `tableRungOk = !t.hasParas()`; for a row with `rowParts == 1`:
  `laid = 15 * round(rungPageTw/15) - rungLaidTw`, `rowHeightTw = laid - ruleTwHere`,
  `rowFillTw = laid - ruleTwHere`; `writtenRowsTw += rowLaidTw`; `lastRowHeightTw = rowLaidTw`.
* At the cell `spacing(...)` call: `cellAfterTw = max(0, rowFillTw - cellBeforeTw - cellBoxTw)`
  when `!autoCellBoxes()`.

## Measured

Engine `ba3a3aa318c69b76`; 244/244 converted in 4.2 min; **127 of 244 `word/document.xml` moved**
(`docx-moved.py`). The first 40 of the 127 measured in Google through `gcheck.py`
(release `p2w-perrowfill-29dec`, suffix `perrowfill29decA`) before the call limit:

| outcome | documents |
|---|---|
| **PAGE-COUNT REFUSED** | **5** — `041122-Account_Opening_Form` 9 → **11** pp, `301_lab_report_panel` 1 → **2**, `306_clinical_protocol_synopsis` 1 → **2**, `324_loan_amortisation_schedule` 7 → **13**, `330_cad_drawing_sheet` 1 → **2** |
| Google check lost | 3 — `16_right_aligned_amounts_txtpos`, `23_timetable_grid_txtpos`, `320_balance_sheet_statutory`, each +`23_line_pitch` |
| Google check gained | 1 — `335_msds_safety_data_sheet` −`59_shape_anchor` |
| unchanged | 31 |

LibreOffice pixel table, same 40 (`PAGE-FIT-DECISIONS.jsonl` rows written by the run): three
documents `costs: true` — `balance-sheet-and-profit-loss` 1.75 → **33.32**,
`one-page-rotated-180-degrees` 43.32 → **67.85**,
`table-across-page-break-repeated-header` 0.54 → **31.64** share@5.

**REVERTED.** Five page-count refusals where the gate stands at 0 on both renderers, and three
check losses, for one gain. OWNERSHIP 4d: Google decides, and a refusal is not a measurement
error. The engine was restored to `3fd8de454c1d069e`, the corpus reconverted 244/244 (1.8 min),
`docx-moved.py` **0 moved**, `regress.py --check` **PASS**, the `benchmarks/gverify` and
`benchmarks/gverify-lo` records restored to HEAD.

## What this attempt proves

The construct's premise (the two renderers disagree by one rule a row, and a `w:after` fill can
make both lay one number) may still be right, but **the re-derived form is not landable on this
engine**: the fill is written against the row box the 29 Nov engine declared, and the engine has
since gained `ROW_RUNG_UNDER_TW`, `rungToPitch` and the row-excess budget that also move
`rowHeightTw` — so the fill and those adjustments compound and the row is laid far too tall
(324 doubles: 7 → 13 pages). Any future attempt at this construct must first reconcile the fill
with those three adjustments, not add a fourth.
