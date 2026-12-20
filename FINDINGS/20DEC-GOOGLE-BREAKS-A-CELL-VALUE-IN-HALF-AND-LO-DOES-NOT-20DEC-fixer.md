# GOOGLE BREAKS A CELL VALUE IN HALF AND LIBREOFFICE DOES NOT - MEASURED, LANDED

**20 Dec 2026, fixer, engine `a252139c6eb989ca` (from HEAD `76ea28c21e01ef34`).**
One engine change landed. It is the first arm in this family that is a DOSE-RESPONSE with a
control rather than a constant fitted to a corpus number, and it is the first one that could be
landed without a debt row being raised for anything it touched.

---

## 1. Stage, and the numbers that decided it

    gverify.py --report   refused (page count), both gates: google 0 of 244, libreoffice 0 of 244
    pending.py            PENDING (193), 168 closeable by a patch
    classpick.py          "PENDING FIRST: 45 item(s) you can close"

Both refusal counts are zero, so Stage A is closed and the pending list is the work - Stage B.
`18_displacement` is what 217 of the 231 failing documents fail, and 49 of them fail **only** it.
The 20 Dec relay run left the class with one named, unmeasured mechanism: *"a ~13 pt page-level
offset survives after the spacer is accounted for. Find that before fitting another constant."*

This run found a different, larger part of it, and it is not a page-level offset at all.

## 2. What the row actually is - a cell broken in half

`362_price_list_dense`, one page, 41/42 in Google, `med_dy` **16.18 pt**, `n_out` 254 of 258,
`worst_dy` 16.18 - a rigid offset over the whole table. LibreOffice scores the same document
`share5` **0.07**: clean. So the whole page moves in one renderer and not the other.

The Google export says why in one line. The header cell's value is drawn by the page as

    HANDLING        one line, DejaVu Sans Bold 7.0 pt, 41.61 pt of text

in a cell declared `w:tcW 840` = **42.00 pt**. The page leaves it **0.39 pt** to spare, and Google
renders it as

    HANDLIN
    G

one character wrapped onto a second line. The row is `w:trHeight 240 hRule="atLeast"` and
`w:cantSplit`, so the second line makes the row taller and **every row under it moves down**. That
is the rigid 16.18 pt, and it is not a spacer, not a page top and not a global offset.

## 3. The law, as a dose-response (one Drive render per arm)

A negative right indent buys the text room **without moving where the text starts, without changing
the cell, the column or the font** - so the arm moves one thing and nothing else. Instrument
`verify_google.py` through `probe-docx.sh`, `362_price_list_dense`, all arms on the same source PDF:

| arm | `med_dy` | "HANDLING" |
|---|---:|---|
| HEAD (no indent) | 16.18 | "HANDLIN" / "G" |
| `w:ind w:right="-10"` | 16.18 | still broken |
| `w:ind w:right="-20"` | 16.18 | still broken |
| `w:ind w:right="-30"` | **7.67** | one line |
| `w:ind w:right="-60"` | **7.67** | one line |

So Google leaves a cell's text about **1.0-1.5 pt** less room than the cell declares, on a cell with
0.39 pt to spare. `w:tblCellMar` is zero on every side in every one of these documents and Google
does not read it that way.

**`w:noWrap` does not do this job.** All 260 cells of the same document carrying `w:noWrap` still
render "HANDLIN" / "G" and `med_dy` stays 16.18. Google ignores it. The engine already emits
`w:noWrap` for a cell whose text overruns its column edge; this defect is the cell whose text
*just fits*, so that path never fires on it.

## 4. The change

`DocxWriter.GOOGLE_CELL_SLACK_TW = 40` (two points), emitted beside the cell's `w:ind`:

* only where the page drew the cell's text on **ONE** line (`rowParts <= 1 && wrapParts <= 1`),
* only where the text **already fits** its cell (`slack >= 0`),
* only where it fits by **less than 40 twips**.

It widens the MEASURE and moves nothing else. **56 documents, 497 cells** take it, and **not one of
the 56 is clean today** (`gverify` clean set and the affected set do not intersect) - so no clean
document can be lost by construction.

## 5. Measured before and after, and the control that mattered

Seven documents through Drive, before and after. The six controls are what makes it usable: each was
probed **twice on the same pod**, once with the change and once with it stashed and the engine
rebuilt from HEAD.

| document | with change | HEAD control | verdict |
|---|---:|---:|---|
| `362_price_list_dense` | `med_dy` **7.67** | 16.18 | **better, 8.51 pt** |
| `41_coloured_headings_white_bg` | 10.0 | 10.0 | identical |
| `16_right_aligned_amounts_txtpos` | 12.1 | 12.1 | identical |
| `22_invoice_four_columns_txtpos` | 15.4 | 15.4 | identical |
| `bus-timetable-station-left-times-right` | 10.1 | 10.1 | identical |
| `71_invoice_space_aligned_no_rules` | 4.2 | 4.2 | identical |
| `74_balance_sheet_indented_subitems` | 18.0 | 18.0 | identical |

**The control nearly cost this change its life.** The first comparison was against the *stored*
`benchmarks/gverify/*.json` verdicts, and it read as five documents worse by ~3.2 pt each. That
reading was wrong: the store's `med_dy` for those documents was taken on an older build, and HEAD
itself measures 4.2 and 10.0 where the store says 0.9 and 7.8. **A stored verdict is not a control.**
Re-measuring HEAD on the same pod turned five apparent regressions into five identities.

## 6. The LibreOffice leg, full corpus

    corpus-convert.py --force   244 converted on a252139c6eb989ca
    score-slice.py              DONE - 243/243 scored
    rank.py                     243 rows, 82 clean
    regress.py --stamp --only docx   stamped, 1 debt movement JUSTIFIED
    regress.py --check          PASS - nothing got worse in both formats

## 7. The one debt row, and why it is not this change's

`table-across-page-break-repeated-header` moved `2.01 -> 32.40` in the published table and the gate
refused on it. It is not this change:

* its `.docx` is **byte-identical** between the two engines - content hash `c8cb9c093833fe0c`,
  measured both ways - and **0 of its 450 cells** take the new indent;
* built from HEAD with this change stashed, then post-passed, it measures `share5` **32.40** and
  `max_pt` 10.08 - exactly what this commit measures;
* the engine's own build **without** the corpus post-pass measures **2.01**, and **with** it
  (the `.docx` `corpus-convert` actually writes, `fit=328tw` on this document) **32.40**.

So the frozen 2.01 is a measurement of a `.docx` this pipeline does not ship, and 32.40 is HEAD's
own level. Recorded in `DEBT-JUSTIFIED.json` with that proof, frozen at the tree's own level, and
written up below as the measurement-path defect it is.

## 8. What the next run should do

1. **`18_displacement` is still parked (`SKIPPED`, 44 rows behind it) and this arm proves the class
   is not one defect.** The cell-wrap mechanism is now cured; the next mechanism on the same
   documents is the **spacer's `w:line` over-charge** (Google charges `before + 1.76 * line`; the
   engine spends 70 % in `before`) plus, on `362`, a residual **7.67 pt** of table-top offset that
   survives the wrap being cured. `362` is now a clean dose-response bed for that: one page, one
   table, a known 7.67 pt.
2. **THE POST-PASS MOVES A DOCUMENT 30 POINTS AND NOTHING PUBLISHED THAT.** `p2w.py measure_doc`
   on the engine's own build: 2.01. On the same build after `postpass.py`: 32.40. Every table in
   `benchmarks/` is measured on the post-passed `.docx`; `measure1.py`, the tool a fixer reaches for
   first, measures the un-post-passed one. That is a number that does not describe the thing it is
   printed against, and it is the reason the gate read a regression that did not exist.
3. **The 56 affected documents should be re-measured in Google.** Only 7 were, in this slot. The
   change cannot lose a clean document (none is in the set) but 49 documents should be re-read.

**Numbers in this file came from:** `probe-docx.sh` (11 Drive renders, 5 of them arms of one
document and 6 of them HEAD controls), `verify_google.py`, `probe-lo.py`, `p2w.py measure_doc`,
`postpass.py`, `corpus-convert.py`, `score-slice.py`, `rank.py`, `regress.py`, `gverify.py --report`,
`pending.py`, `classpick.py`.
