# arm15 in the engine as `w:tcBorders` is inert in Google - 0 of 82 moved, 0 lost

**28 Dec 2026 · fixer slot 21:02 IST · 18_displacement attempt 46 · REVERTED**

## What was built

`DocxWriter.java` table writer: when the table's `w:tblBorders/w:insideH` is drawn
(`sideDrawn[4] && sideSz[4] > 0`) the `insideH` side is written `nil` and every cell in every row
but the last gets the engine's existing per-cell border path (`sepSz` → `w:tcBorders/w:bottom`,
the same element the writer already emits for a row whose rule is heavier than the table's
insideH). Flag `insideHToCells` at the `sideDrawn`/`sideSz` block, consumed by the `borders()`
call and the `sepSz` block in the row loop.

Engine built `721ed6b09eaa90ac`; corpus 244/244 reconverted; **82 of 244 `word/document.xml`
moved** - the drawn-`insideH` population the two sub-agent censuses of today name.

## Measured - Google, release `p2w-arm15cells-28dec`, suffix `arm15cells`, all 82 documents

    gcheck.py --tag p2w-arm15cells-28dec --suffix arm15cells --stems-from moved.txt --jobs 4
    (3 passes, 41 + 27 + 14 = 82 scored, 0 refused, 0 failed)

| | HEAD `d18f7d0f42813e8d` | arm `721ed6b09eaa90ac` |
|---|---:|---:|
| documents gaining a check | - | **0** |
| documents losing a check | - | **0** |
| documents identical | - | **82** |
| clean in Google | 30 of 244 | **30 of 244** |

`table-with-no-header-row` (the document the byte-level arm was measured on) reads **identical to
HEAD to the digit**: `n_out 196`, `med_dy 11.1`, `worst_dy 371.7`, `worst_over_tolerance 143.52`,
`runs_matched 215`. The byte-level arm's own effect was `n_out 196 -> 4`, `med_dy 11.1 -> -1.2`.

The .docx really did change: `table-with-no-header-row` `word/document.xml` sha256
`83fca95618dc…` -> `560330f9c419…`, `insideH w:val="nil"`, 200 `w:tcBorders`, 0 `w:pBdr`.

## What this proves

**Google lays `w:tcBorders/w:bottom` as nothing.** The arm15 effect that the 22 Dec and 28 Dec
byte-level measurements saw belongs to the **paragraph-level `w:pBdr`** on the cell's last
paragraph (which changes the paragraph's own box), not to the cell border that draws the same line
in the same place. A cell border is decoration in Google's layout; a paragraph border is geometry.

So the next attempt is the arm's OWN construct: `<w:pBdr><w:bottom w:val="single" w:sz="4"
w:color="9B9B9B"/></w:pBdr>` on the last paragraph of every cell in every row but the last, with
`insideH` written `nil`. That is a paragraph-property edit in the cell writer (the cell's `w:pPr`
is built at `DocxWriter.java:11345`), not the `sepSz` path this attempt used.

## Blast radius, from the second sub-agent (same day)

`FINDINGS/28DEC-AGENT-ARM15-BLAST-RADIUS-82-DOCS-CARRY-INSIDEH-26-FAIL-18-ALONE-28DEC-agent.md`:
82 of 244 built `.docx` carry a drawn `insideH`; **all 82 fail 18_displacement**; **26 of them fail
it ALONE** (Google clean 30 -> 56 if the arm landed on all of them). No construct separates the one
document it hurt (402_calendar_month_grid, `59_shape_anchor`) from the one it helped; 56 of the 82
pass `59_shape_anchor` and are exposed to the same loss. The five documents earlier measured as
"unchanged" (`365_recipe_card`, `29_dot_leaders_txtpos`, `73_marksheet_subject_marks_grade`,
`16_right_aligned_amounts_txtpos`, `22_invoice_four_columns_txtpos`) are **not in the 82 at all**
(their `insideH` is already `nil`), so that null result was never evidence of inertness.

The first sub-agent refuted the gate I had proposed from my own zip listing ("no word/footer1.xml
part"): six of the seven packages in question carry a footer part; the one without is
`table-with-no-header-row` itself. `FINDINGS/28DEC-AGENT-ARM15-FOOTER-PART-IS-NOT-A-GATE-6-OF-7-HAVE-A-FOOTER-28DEC-agent.md`.

## Restored

`DocxWriter.java` back at HEAD, engine rebuilt (`d18f7d0f42813e8d`), corpus 244/244 reconverted,
`benchmarks/gverify` and `benchmarks/gverify-lo` restored to HEAD (`git checkout -- benchmarks/`),
`regress.py --check` **PASS**. Recorded as attempt 46 on `18_displacement`, outcome `reverted`,
moved 0 of 82.
