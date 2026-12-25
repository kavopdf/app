# 25 DEC — the `margin` border-inset patch, rebased onto HEAD and measured on the whole corpus:
# Google +3 checks, −1 check, LibreOffice +3 / −0. NOT LANDED — one document got worse.

25 Dec 2026, fixer. Stage B, frozen row `defect-group-big:margin`, **attempt 2 of 10**.
Everything below was measured this run on the engine in the tree; nothing is carried from a note.

## What was attempted

`patches/47-margins-cell-border-inset.patch` (the measured, unlanded patch named by
`23DEC-THE-MARGIN-GROUP-CARRIES-A-MEASURED-UNLANDED-PATCH-23DEC-fixer.md`) **does not apply to
HEAD any more** — `git apply --check` fails on the second hunk: the cell emitter was refactored
since 23 Dec (the single-paragraph `cellParaXml` path is gone; there is now one call site, the
multi-paragraph loop, and the `pInsetA[]` array did not exist then).

The patch was therefore **rebased by hand** into `DocxWriter.table()`, same mechanism, three edits:

1. after `insetTw = clampWrapInset(...)`:
   `int leftBorderTw = (c == 0 ? (sideDrawn[1] ? sideSz[1] : 0)
                               : (sideDrawn[5] ? sideSz[5] : 0)) * 5 / 2;`
   `int indTw = Math.max(0, insetTw - leftBorderTw);`
2. the multi-paragraph path emits `pIndA[q] = Float.isNaN(cp.indentPt) ? indTw
   : max(0, round(cp.indentPt*TW) - leftBorderTw)` to `cellParaXml`, while `pInsetA[q]` (which
   feeds `wrapLinesOf`) stays on the page's own geometry;
3. the single-paragraph `w:ind w:left` (both the `cellRightTw` branch and the plain one) writes
   `indTw`.

Measured on the emitted XML: `404_sudoku_grid` (borders `w:sz=16`, 2 pt) cell indents moved
318 → **278 tw** (40 tw = 2 pt), which is the mechanism the 23 Dec finding describes.

## Measured — Google (primary), all 82 changed `word/document.xml`, `gcheck.py`

Release `p2w-margininset-25dec`, suffix `marg25` / `marg25b` / `marg25c`, jobs 4, engine
`67024f53f7e62911`. Every one of the 244 Google records was on this build's docxml afterwards
(checked: 244 of 244 `docxml` hashes match the files on disk).

| document | HEAD Google | after | check |
|---|---:|---:|---|
| 330_cad_drawing_sheet | 42/47 | **43/47** | 47_margins |
| Prakashan_Print_Fidelity_Handbook | 28/47 | **29/47** | 42_justification_edges |
| table-with-rotated-header | 42/47 | **43/47** | 47_margins |
| table-with-merged-cells | 46/47 | **45/47** | **lost 23_line_pitch** |
| 78 others | unchanged | unchanged | — |

    Google  clean 28 -> 28   refused 0/244 -> 0/244   gained 3 checks, lost 1 check

**`404_sudoku_grid` Google did NOT move: 43/47 before, 43/47 after, 47_margins still failing.**
The 23 Dec finding recorded 43/47 → 44/47 there with 47_margins flipping to PASS. That does not
reproduce on the engine in the tree (or with this rebase). LibreOffice does flip on it, below.

## Measured — LibreOffice (secondary), same 82 documents, `gverify-lo`

| document | HEAD LO | after | check |
|---|---:|---:|---|
| 404_sudoku_grid | 46/47 | **47/47** | 47_margins |
| 76_devanagari_table | 45/47 | **46/47** | 47_margins |
| Prakashan_Print_Fidelity_Handbook | 29/47 | **30/47** | 42_justification_edges |

    LibreOffice  gained 3, lost 0   (clean 74 -> 75 on the changed set)

## Why it is NOT landed

`table-with-merged-cells` went 46/47 → 45/47 in Google: **a document got worse**, and Google is the
renderer the user opens. The rule is not negotiable, so the engine change and the re-measured store
were both reverted (`git checkout`), the corpus is back on HEAD's engine, and the attempt is
recorded in `ATTEMPTS.json` under `defect-group-big:margin`.

The mechanism of that loss is most likely the check's own bucketing: `23_line_pitch` groups lines
into columns with `round(x/2.0)*2.0` (`verify_google.py:_columns`), so a 0.5 pt horizontal shift
(this table's border is `w:sz=4` = 0.5 pt) can move a line to another bucket and change which pairs
are counted. That is a hypothesis about WHY the number moved, not a defence: the check is the
measurement, and it said worse.

## What was tried to remove the loss, and what it proved

The first rebase also fed the border-subtracted inset into `wrapLinesOf(cp.text, …, spanTw - pInset)`
(the row-gap shaving arithmetic). That was narrowed so the wrap arithmetic keeps the page's own
inset (`pInsetA`) and only the emitted `w:ind` carries `indTw` (`pIndA`). Result: **all 244
`word/document.xml` byte-identical to the first rebase** — the narrowing changed no output, so it
did not remove the loss. Do not rebuild it as if it were a second lever.

## What the next run should try, in order

1. **Scope the subtraction by border weight.** The gainers carry `w:sz` 8, 16 and 26; the one loss
   is `w:sz=4` (0.5 pt). A guard `sideSz >= 8` would keep 330 (sz 8), Prakashan (26/8) and 404
   (16, LO) and drop table-with-rotated-header (sz 4, Google) and 76_devanagari_table (sz 4, LO).
   Measured expectation: Google **+2 / −0**, LO **+2 / −0**. Not built this run — it is a second
   attempt, and the first one already spent the slot's measurement.
2. Do not re-measure the whole 82 again to test it: with a `sz>=8` guard the changed set shrinks to
   the thick-border documents only; the sz-4 documents go back to HEAD's bytes and their committed
   records apply unchanged.
3. Any landing needs the docx table re-stamped (`benchmarks/p2w.py --budget` measured 5 documents
   per 60 s this run, so a full 243-document pass is about 45–50 minutes of budget, then
   `rank.py`, then `regress.py --stamp`).

## Artifacts

    release   p2w-margininset-25dec  (82 .docx, the first rebase's build)
    Google    gcheck --tag p2w-margininset-25dec --suffix marg25 / marg25b / marg25c
    engine    DocxWriter.table(), reverted; tree back on f909929be1cbc03c
    ledger    ATTEMPTS.json defect-group-big:margin attempt 2/10

## The bucketing hypothesis was tested and FALSIFIED (sub-agent `23_line_pitch bucketing audit`)

`verify_google.py` builds columns from the SOURCE only:

    for col in _columns(_pitch_lines(a[i])).values():        # a = source

and the render's buckets are used only for the overlap gate `bestn < 2`; the gaps come from
`bidx`, a flat text -> y map with no x in it (`ra = min(bidx[ta], key=lambda v: abs(v - ya))`).
A pure horizontal shift therefore cannot move `median(_d)` — the source is untouched and the
render's bucketing only gates. So the 0.5 pt shift did NOT flip the check through `_columns`;
the `23_line_pitch` loss is a real change in the render's y or in its text strings (most likely a
cell that re-wraps once the indent shrinks by 10 twips).

That makes the loss harder, not easier: it is not a measurement artifact to argue away.
(Also reported: a gap-based `_columns` would be translation-invariant and no weaker, but it
would not change this document's verdict, so it is not a fix for the margin group.)

## The other 13 frozen defect groups, for the next run (sub-agent `Audit 14 frozen defect groups`)

Read from the group listings only (item/patch counts and file names, no file bodies):

    A  a named, apparently untried mechanism     chars-missing (latch/cap + GAPCAP patch written-not-kept),
                                                 column, encoding, field, font, gate, table,
                                                 header-footer, image, stamp
    B  looks exhausted                           annotation, colour
    C  needs a file read before any verdict      audit, txt-structure

Suggested order next run: txt-structure (2 items, 1 patch) -> chars-missing -> stamp ->
header-footer -> image. Avoid colour and annotation. That sub-agent could not open the FINDINGS
bodies (only their names) and flagged that some filenames quoted in the group listings are absent
from the FINDINGS directory listing — verify a path exists before spending an attempt on it.
