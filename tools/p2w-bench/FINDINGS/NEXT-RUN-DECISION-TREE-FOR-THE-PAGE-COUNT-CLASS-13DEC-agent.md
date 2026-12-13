# NEXT RUN: the decision tree for the page-count class, after six measured variants

**13 Dec 2026, relay slot, written by a sub-agent from
`THE-ONE-SHEET-AUTO-CELL-BOX-CLEARS-8-AND-COSTS-300-AND-NO-SCOPE-SEPARATES-THEM-13DEC-relay.md` and
`ROW-HEIGHT-SPEC-...-13DEC-agent.md`. Nothing here is new measurement; it is the order to measure in.**

## 1. Two facts no further measurement can overturn

**The eight Google wins and the LibreOffice cost are the same population.** B2 (cells only where the
auto box does not exceed the drawn pitch - cells that cannot grow a row) keeps LO at 7 and clears
**1** document, not 8. B1 (flow only) leaves 19 of 20 refused. The wins live entirely in cells drawn
tighter than a line: the hairline box LO honours and Google ignores.

**Paying the writer the renderer's truth after the row is written is fatal on ink.** B3 buys Google
20 -> 18 and LO 7 -> 6 and pays `363_warranty_card` 7.63 -> 11.31, `320` 0.00 -> 3.28,
`script-devanagari-heavy-08` **1.69 -> 93.31**. Arm A's price is also ink: 320 0.00 -> 5.04,
341 4.35 -> 5.80, 360 38.79 -> 52.24, 375 2.03 -> 2.40.

## 2. The one question to answer before any engine edit

**Does the multi-paragraph cell path (`cellParasTw`) consume `rowLineTw`?** If it does, row height is
an input to cell content and a measure-cells-first pass is circular - the buffer-one-row plan is dead
before a line is written. Cost: `rg` over `DocxWriter.java` plus a count over the 20 refused
documents, **no render, no upload, about 15 minutes**.

## 3. Stop/go

| cheap measurement | revert now, do not pay the 43 min | pay the full score |
|:--|:--|:--|
| `cellParasTw` reads `rowLineTw` | yes - the two-pass plan is circular | no - proceed |
| count of cells where `1.18 * size > drawn pitch`, 20 refused docs | fewer than 8 of the 20 have one - cannot clear the class | 8 or more, wins concentrated in the hairline cells |
| 20-doc Google trip, `gpage.py` (~3 min) | Google stays 20, or any page count rises | Google below 20, no page-count regression |
| LO share@5 on 363 / script-devanagari / 320 / 300 / newsletter | any rise above 7.63 / 1.69 / 0.00 / 4.76 / 90.37 | all five at or below HEAD |
| the four non-refused controls | anything other than 1, 1, 3, 2 | exactly 1, 1, 3, 2 |

## 4. Do not re-measure

HEAD 20 Google / 7 LO on engine `30b5fab92ee3657c` with `regress.py --check` PASS; B2 clears 1 not 8;
the late charge gives 1.69 -> 93.31; the band-gap shave breaks LO ink; unscoped B costs 300 its LO
page; the controls are 1, 1, 3, 2; and `refresh-google.py` is broken - use `gpage.py`. All of it is in
the finding named above, with the two patches in `PATCHES/`.

## 5. One sentence

Every variant that buys Google refusals pays for them in LibreOffice ink or in a page count, and no
cell-level scope separates the two populations - so measure circularity and the affected-cell count
before editing, and do not pay 43 minutes for a gap or a charge that is already refuted.
