# 25 DEC — the `margin` border-inset change SCOPED TO `w:sz >= 8`: Google +2 checks, −0; LibreOffice +2, −0. LANDED.

25 Dec 2026, fixer (16:23 IST slot). Stage B, frozen row `defect-group-big:margin`, **attempt 3 of 10**.

## What was attempted, and what attempt 2 (13:27 slot) had proved

Attempt 2 rebased `patches/47-margins-cell-border-inset.patch` onto HEAD: the cell's left border
width is subtracted from the emitted `w:ind`, because the renderer lays cell content inside the
border the writer itself adds. Measured on all 82 changed documents: Google gained 3 checks and
**lost 1** (`table-with-merged-cells` 46/47 -> 45/47, `23_line_pitch`), so it was reverted.
The one loss carries `w:sz=4` (0.5 pt); the gainers carry `w:sz` 8, 16 and 26. Its finding named
the next lever: **scope the subtraction by border weight (`sideSz >= 8`)**.

That is exactly what this attempt built.

## The change (one file, `DocxWriter.table()`)

1. after `insetTw = clampWrapInset(...)`:
   ```
   int lbSz = c == 0 ? (sideDrawn[1] ? sideSz[1] : 0)
                     : (sideDrawn[5] ? sideSz[5] : 0);
   int leftBorderTw = lbSz >= 8 ? lbSz * 5 / 2 : 0;
   int indTw = Math.max(0, insetTw - leftBorderTw);
   ```
   (w:sz is eighths of a point, a twip a twentieth -> twips = sz * 2.5; `>= 8` = 1 pt.)
2. the multi-paragraph path emits a new `pIndA[q]` (indTw-based) to `cellParaXml`, while
   `pInsetA[q]`, which feeds `wrapLinesOf`, stays on the page's own geometry.
3. the single-paragraph `w:ind w:left` (both the `cellRightTw` branch and the plain one) writes
   `indTw`.

## Measured — the changed set first

Engine built (8 s), corpus converted (244 in 3.2 min, engine `1d44b3a95c7de533`).
`word/document.xml` sha256 vs the Google store's `docxml`: **9 of 244 changed**, 235 byte-identical
(against 82 without the guard). The 9: 318_court_summons_form, 330_cad_drawing_sheet,
340_bill_of_lading, 343_air_waybill, 353_admit_card, 373_leave_application_form, 404_sudoku_grid,
Account_Opening_Form_Fillable_filled, Prakashan_Print_Fidelity_Handbook.

## Measured — Google (primary), all 9 changed documents, `gcheck.py`

Release `p2w-margininset-sz8-25dec`, suffix `msz8a`, jobs 4; 9 of 9 measured, 0 refused.

| document | HEAD Google | after | check |
|---|---:|---:|---|
| 330_cad_drawing_sheet | 42/47 | **43/47** | gained `47_margins` |
| Prakashan_Print_Fidelity_Handbook | 28/47 | **29/47** | gained `42_justification_edges` |
| 318_court_summons_form | 40/47 | 40/47 | unchanged |
| 340_bill_of_lading | 39/42 | 39/42 | unchanged |
| 343_air_waybill | 39/42 | 39/42 | unchanged |
| 353_admit_card | 42/47 | 42/47 | unchanged |
| 373_leave_application_form | 44/47 | 44/47 | unchanged |
| 404_sudoku_grid | 43/47 | 43/47 | unchanged (`47_margins` still fails in Google) |
| Account_Opening_Form_Fillable_filled | 24/47 | 24/47 | unchanged |

    Google  clean 28 -> 28   refused 0/244 -> 0/244   gained 2 checks, lost 0

## Measured — LibreOffice (secondary), all 244 restamped on the new engine (`--lo-stale`)

| document | HEAD LO | after | check |
|---|---:|---:|---|
| 404_sudoku_grid | 46/47 | **47/47** | gained `47_margins` (now CLEAN in LO) |
| Prakashan_Print_Fidelity_Handbook | 29/47 | **30/47** | gained `42_justification_edges` |
| the other 7 | same | same | — |

    LibreOffice  clean 74 -> 75   gained 2 checks, lost 0

## The docx table (share@5px) on the new engine, all 243 scored

`benchmarks/p2w.py --budget` 243/243, `rank.py` published. Two documents move the frozen debt level
by noise-sized amounts and both are justified in `DEBT-JUSTIFIED.json` (noise floor 6.8):

* `340_bill_of_lading` 27.66 -> 27.67 (+0.01); Google 39/42 and LO 39/42 both unchanged.
* `Prakashan_Print_Fidelity_Handbook` 68.08 -> 68.16 (+0.08); Google gained a check (28 -> 29) and
  LO gained the same check (29 -> 30).
* `404_sudoku_grid` 0.27 -> 0.00 (now clean in the pixel score too).

`regress.py --check`: PASS. `txt-gate/regress-txt-gate.sh`: PASS (1 improved, 0 worse).
`DOCX-CHANGED.json` rewritten for this build (engine `1d44b3a95c7de533`, 9 of 244 moved).

## Why this one is landed

Google (primary) +2 checks, −0; LibreOffice +2, −0; no document gets worse in either renderer's
47-check verdict or in the pixel table beyond the noise floor; the two sub-noise debt moves are
justified and frozen. `404_sudoku_grid` becomes CLEAN in LibreOffice (74 -> 75) and
`330_cad_drawing_sheet` / `Prakashan` each lose one failing check.

## What the next run should try, in order

1. `defect-group-big:margin` still has the `w:sz=4` case: `table-with-merged-cells` lost
   `23_line_pitch` when its 0.5 pt border was subtracted, so the guard is what lands the rest.
   A different lever for the sz-4 documents (e.g. subtracting only when the text is not re-wrapped
   by the 10-twip shift) is untouched.
2. The rest of the frozen list is unchanged: 14 frozen rows still open (this row is not closed - a
   class row closes only when its whole group does; the attempt is recorded at 3/10).
3. Snapshot 15 open before and after; `classpick.py` still answers PENDING FIRST.

## Artifacts

    release   p2w-margininset-sz8-25dec  (9 .docx)
    Google    gcheck --tag p2w-margininset-sz8-25dec --suffix msz8a
    LO        gverify.py --lo-stale 244 (244 of 244 on engine 1d44b3a95c7de533)
    table     benchmarks/RANKING.csv / STATE.json on engine 1d44b3a95c7de533, 243 scored
    ledger    ATTEMPTS.json defect-group-big:margin attempt 3/10, outcome kept
