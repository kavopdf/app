# 27 DEC — `defect-group-big:font` ATTEMPT 7/10: per-piece face and size inside borderless table cells

**Outcome: KEPT.** 7 of 244 `word/document.xml` moved; Google gained 5 check-instances on 3
documents and lost none; LibreOffice gained 3 and lost none; `53_embedded_faces` failures 5 -> 2.
Google clean 28 of 244 (unchanged), LibreOffice clean 75 of 244 (unchanged), refused 0/0.

## The defect this arm addresses

`53_embedded_faces` compares the source's families (bucketed, `face_bucket`) with the families the
`.docx` names, and fails when a family's character share falls under 25 % of the source's share.
Before this arm, 5 documents failed it:

| document | source families | docx families before |
|---|---|---|
| `salary-slip-corporate` | liberationsans 1653, **dejavusans 17** | arial 1590, dejavusans 1 |
| `payslip-label-left-amount-right` | liberationsans 1354, **dejavusans 25**, liberationmono 20 | arial 1378, dejavusans 1, couriernew 20 |
| `price-list-right-aligned-amounts` | liberationsans 321, liberationserif 1609, liberationmono 342, **dejavusans 38** | arial 321, timesnewroman 1647, couriernew 342 |
| `script-tamil-01` | notoseriftamil 856, notosans 1 | notoseriftamil 872 |
| `Prakashan_Print_Fidelity_Handbook` | 27 families incl. lohit-*, meera, padmaa | 3 lohit/meera/padmaa families absent |

The first three are one mechanism: the page draws the rupee sign `₹` as its own span in
`DejaVuSans` at 7.36 pt beside digits in `LiberationSans` at 8.0 pt, and the cell was written as ONE
run at the cell's own face (Arial) and size. The flow path has always split on the glyph's face -
`PdfToWord.runsOf` keys on `g.font` - but a table cell is one run (`DocxWriter` cell emission).

## The change

1. `PdfToWord.Table.CellSpan` gains a `face` field (the family after `DocxWriter.faceName`).
2. `sizeSpansOf` and `sizeSpansOfGlyphs` cut a piece where the glyph's FACE changes as well as where
   its size changes, and return the split when either set has more than one member.
3. The borderless column-table path (`PdfToWord.java`, `t.ruled = false`) now fills `cellSpans` at
   all. It carried none before: attempt 4 (per-span sizes) only filled the two ruled-grid paths, so
   `spansAt` returned null on every cell of a ruled=false table.
4. `DocxWriter`'s per-span cell emission writes the piece's own `rFonts` (falling back to the cell's
   face when the piece has none).

`sizeSpansOf` still refuses any split that does not reproduce the cell's own text exactly
(`logicalOrder` + the substring test), so no character moves; only the family and size of each piece.

## Measurement

Engine `a4814b5246bc0114`, corpus converted 244/244 (2.6 min), LO leg re-measured 244/244, corpus
table re-measured 243/243 (`benchmarks/gate.py`: `OK: no regressions against baseline`).

Google (`gh release p2w-cellface-27dec`, `gcheck.py --suffix cellface27c` then `27d`, 9 of 9 scored,
0 refused):

| document | Google before | Google after | gained |
|---|---:|---:|---|
| `salary-slip-corporate` | 45/47 | **46/47** | `53_embedded_faces` |
| `payslip-label-left-amount-right` | 39/42 | **41/42** | `53_embedded_faces`, `17_matched_runs` |
| `price-list-right-aligned-amounts` | 39/42 | **41/42** | `53_embedded_faces`, `17_matched_runs` |
| `price-list-2col-dense-right-aligned` | 40/42 | 40/42 | - |
| `newsletter-3col-header-footer` | 39/42 | 39/42 | - |
| `script-gujarati-04` | 37/47 | 37/47 | - |
| `Account_Opening_Form_Fillable_filled` | 24/47 | 24/47 | - |
| `eq-display-02` | 37/42 | 37/42 | - |
| `eq-matrix-05` | 32/42 | 32/42 | - |

LibreOffice (244 re-measured): payslip 40 -> 41, price-list-right 40 -> 41, salary-slip 44 -> 45;
0 lost on any of the 244.

.txt (`restamp_txt.py --run/--report/--apply`, 244 scored): 0 newly clean, 0 newly failing, 244
unchanged; txt gate PASS.

## Debt

The debt ratchet flagged 6 documents and each is justified in `DEBT-JUSTIFIED.json` in the same
commit, then frozen:

* 5 `eq-*` (eq-display-02 59.82 -> 59.97, eq-fraction-03 57.10 -> 57.24, eq-inline-01 33.01 -> 33.09,
  eq-integral-04 58.59 -> 58.73, eq-mixed-06 70.67 -> 70.74) - these are ATTEMPT 6's change (the
  Computer Modern name-code style, committed 27 Dec 19:19) whose corpus table was never re-measured;
  this run is the first measurement of those bytes. Google gained 34c on all six there, 0 lost.
* `salary-slip-corporate` 8.83 -> 8.87 (+0.04) - this arm: the rupee sign now in its source face
  (DejaVu Sans) at its source size (7.0 pt) instead of Arial at 8.0 pt.

`regress.py --check` then reads: **PASS - nothing got worse in both formats, and the table matches
this engine.**

## What remains

`53_embedded_faces` still fails on `script-tamil-01` (a 1-character `notosans` span, 0.1 % of the
characters) and `Prakashan_Print_Fidelity_Handbook` (many tiny families - lohit-*, meera,
padmaa - absent from the .docx). Row `defect-group-big:font` is now 7 of 10.
