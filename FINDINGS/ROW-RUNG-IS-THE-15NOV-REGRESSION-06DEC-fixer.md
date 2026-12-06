# THE 15 NOV REGRESSION IS THE ROW RUNG. Measured corpus-wide, NOT landed: 51 better, 20 worse.

06 Dec, fixer slot. Everything below is measured on this pod, on the engine in the tree.

## How the cause was found, in order

**1. The baseline was reproduced before anything was blamed on it.** `git worktree add b9919e00`
(the 16 Nov commit, the last one before the 15 Nov reference was taken) and the engine compiled
from it. Converted `table-with-no-header-row` with it and scored it with p2w.py's own
`render()` + `position()`:

    HEAD     share1 62.60  share5 46.58  median 4.80  max 16.80
    BASELINE share1 18.47  share5  0.61  median 0.96  max 11.52
    RANKING-BASELINE.csv says            0.61           0.96       11.52

The baseline engine reproduces the baseline CSV **exactly, on this pod, with today's LibreOffice**.
So the 84-document rise is a real engine regression, not a measurement artefact and not a
LibreOffice version change. That hypothesis is refuted by measurement, not by opinion.

**2. The diff of the two .docx files names the mechanism.** 26 rows of one table:

    baseline   <w:trHeight w:val="360" w:hRule="atLeast"/>      (380 on the tall rows)
    HEAD       <w:trHeight w:val="350" w:hRule="atLeast"/>      (370 on the tall rows)

Exactly 10 twips - 0.5 pt - less per row, on every row. 26 rows x 0.5 pt = 13 pt of compression
down one page. The measured displacement on that document is median 4.80 pt (half way down the
table) and max 16.80 pt at the foot. That is the accumulation, not a local error.

**3. The line that does it** is `DocxWriter.java:6750`:

    if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW) rowHeightTw -= ROW_RUNG_UNDER_TW;

with `ROW_RUNG_UNDER_TW = 10`. It was added on 27 Nov to land a pitch-bound row on Google's pixel
staircase (`laidTw(decl) = (round(decl/15)+1)*15`, i.e. Google lays every declaration one pixel
tall). **LibreOffice does not do that.** Under `hRule="atLeast"` LibreOffice lays the declaration
itself when the cell content is shorter, so the rung is a straight 0.5 pt loss on every
pitch-bound row and it accumulates down the table.

## The measurement: `ROW_RUNG_UNDER_TW = 10 -> 0`

Full corpus converted and scored on the patched engine (engine 9e0ba1d810b72de6), 239 of 243
measured, every document scored on both engines with the same instrument:

    compared 239    better = 51    same = 166    worse = 20
    mean share5   6.55  ->  4.28   (-35 %)

The eight worst regressions, each back to or below its 15 Nov value:

    table-with-no-header-row               46.58 ->  0.61   (baseline 0.61 - exact)
    boq-tender-bill-of-quantities          41.48 ->  0.63   (baseline  7.10)
    very-long-single-column-table          38.84 ->  2.36   (baseline  6.87)
    balance-sheet-and-profit-loss          36.69 ->  0.21   (baseline  6.20)
    electricity-bill                       36.78 ->  1.33   (baseline 16.24)
    salary-slip-factory-wages              35.15 ->  0.73   (baseline 18.09)
    table-across-page-break-repeated-header 33.52 -> 0.53   (baseline  9.41)
    mutual-fund-statement                  27.80 ->  0.21   (baseline 12.05)

Per-document table: `FINDINGS/ROW-RUNG-ZERO-CORPUS-DIFF-06DEC-fixer.csv` (239 rows).

## Why it is NOT landed

The rule is "no document gets worse", and 20 did. The three that matter:

    71_invoice_space_aligned_no_rules       14.32 -> 26.99
    03_stamp_vertical_90deg                 23.28 -> 34.38
    table-inside-two-column-page            30.72 -> 35.87

The rung is a GOOGLE-side correction measured against Google's staircase. share5 is a LibreOffice
number. So this change trades a large LibreOffice gain against an unknown Google effect on those
20, and neither number in this file can say which way Google goes. Landing it on the LibreOffice
evidence alone would be exactly the mistake the brief records ("a change that only improves
LibreOffice is not a fix").

## The next attempt, written down so it is not re-derived

Take the rung ONLY where the declaration is one pixel over the page's own pitch, which is the
condition it was introduced for:

    if (pitchBinds && footRoom && rowHeightTw > pitchTwHere + ROW_RUNG_UNDER_TW) ...

A row the page drew at exactly the height we declare (360 declared, 360 pitch) is the case the rung
steals from; a row we declare a bucket tall (375 declared, 360 pitch) is the case it was built for.
Splitting on that predicate is one line and should keep the 51 while releasing the 20.

Then, before landing either form, measure the three regressions in GOOGLE (gverify.py + the
Drive loop): if Google also improves on them, land; if Google moves the other way, the rung stays
and the LibreOffice regression is a proxy artefact to record, not to chase.

## Also measured this run, for the record

- The column fix in the prompt's queue is ALREADY in HEAD (`627669db`): `need = 0.10 * xs.size()`,
  the 10 % gap threshold, the modal edge, the prose test and `rightLines < 10` are all live at
  `TxtWriter.java:769-910`. `journal-2col-with-footnotes` scores share5 6.31, `66_two_col` 2.92,
  `361_product_catalogue_grid` 0.00. Nothing to land.
- The drawn-marks work is also in HEAD (`8c2eef47`).
- 4 documents cannot be scored on this engine at all: `041122-Account_Opening_Form`,
  `Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook`,
  `324_loan_amortisation_schedule`. **Not caused by this change**: the page counts are identical on
  HEAD and on the patched engine (10 vs 9, 11 vs 9, 11 vs 10, 7 vs 7). This is a pre-existing
  page-count mismatch that makes `rank.py` refuse at 239/243 - which is why the gate's third leg
  cannot be earned on HEAD either, with or without this patch.
