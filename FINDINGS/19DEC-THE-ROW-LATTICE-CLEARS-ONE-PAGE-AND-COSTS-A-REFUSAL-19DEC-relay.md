# THE ROW DECLARATION IS NOT THE LEVER: THE LATTICE ARM CLEARS ONE PAGE AND COSTS A REFUSAL

19 Dec 2026, relay slot (03:13 IST). Stage A. Google refused 3 of 244, LibreOffice 0 of 244 before
this run and after it. Two arms measured, both on the full corpus in Google, both refuted.

## What was asked of the arm

`DocxWriter:109` carries the measured law: Google lays a declared `w:trHeight` at
`laidTw(d) = (round(d/15) + 1) * 15` - one whole 15-twip pixel bucket ABOVE the declaration - and
because every row's top is the running sum of `w:trHeight`, the overrun accumulates to the foot of
the table. Measured on `041122-Account_Opening_Form`: 88 rows declare 1961.30 pt and Google lays
2024.25 pt, +62.95 pt, against 47.2 pt of room on the two segments that are 99.4% and 95.0% full.

The arm declares `15 * round(v / 15) - 8` instead, which puts `laidTw()` on the nearest 15-twip
multiple to the height the page drew - Google lays within 7.5 tw (0.375 pt) of the row's own height
instead of 15 tw over it, and nothing accumulates.

## Arm 1 - every declared row (release `arm-rowlattice-mine-0337`, suffix `rlfull`)

Full corpus in Google: **244 of 244 measured**, one fresh Drive name per document.

| document | HEAD | arm | source |
|:--|--:|--:|--:|
| 041122-Account_Opening_Form | 12 | **11** | 9 |
| Account_Opening_Form_Fillable_filled | 12 | **11** | 9 |
| Prakashan_Print_Fidelity_Handbook | 11 | 11 | 10 |
| 76_devanagari_table | 1 | **2** | 1 |
| itr-computation-with-slab-table | 1 | **2** | 1 |
| table-across-page-break-repeated-header | 3 | **4** | 3 |

Google refusals **3 -> 6**. Three documents that were not refused became refused. Refuted.

LibreOffice, same build, rendered locally on all three refused documents: **9 / 9 / 10** - unchanged,
still exactly the source. The LO leg cannot see this class, as it could not before.

## Arm 2 - only where the declaration is the page's own extent (release `arm-rowlattice-gated-0345`)

Gate: `rowHeightTw == rowTwHere`, i.e. the row was not raised by a content floor, so there is slack
to give. Two of the three regressions close and one does not:

| document | HEAD | arm 2 | source |
|:--|--:|--:|--:|
| 041122-Account_Opening_Form | 12 | **11** | 9 |
| Account_Opening_Form_Fillable_filled | 12 | **11** | 9 |
| Prakashan_Print_Fidelity_Handbook | 11 | 11 | 10 |
| 76_devanagari_table | 1 | 1 | 1 |
| itr-computation-with-slab-table | 1 | 1 | 1 |
| table-across-page-break-repeated-header | 3 | **4** | 3 |

Refuted: one document still gets worse, and no refusal clears (11 is not 9, 11 is not 10).

## Why the gate is not enough, measured rather than reasoned

On `table-across-page-break-repeated-header` 38 of its 45 rows pass the gate and are compensated
(352 -> 337 tw, 367 -> 352 tw) and the document renders FOUR sheets for a three-sheet source. The
writer raises `rowHeightTw` above `rowTwHere` only for a RE-CUT table (`paraContentTw`, DocxWriter
~9732), so on an ordinary table `rowHeightTw == rowTwHere` says nothing about whether the row's own
cell content is already taller than the band the page drew. Lowering the declaration on such a row
puts it under the content, `hRule="atLeast"` lets the content win, and the row is laid
content-driven. The writer's cell charge (`cellBeforeTw + cellBoxTw`) is computed AFTER the row's
`w:trHeight` is emitted (~10144), so a general gate on it needs the emission reordered - that is the
next arm, and it is a different arm.

## The dead run before this one

Two releases, `arm-rowlattice-19dec` and `arm-rowlattice-cellclamp-19dec`, were published at 21:38
and 21:43 UTC by a fixer run that died without a commit or a report. Measured here for the first
time: **11 / 11 / 11** - the same three page counts as arm 1 on the refused set. So the dead run's
arm is the arm this run re-derived and refuted corpus-wide; neither release had ever been measured
against the other 241 documents, which is where the three regressions are.

## What this run leaves behind

* The row declaration is bounded on both sides by measurement now: lowering it clears exactly ONE
  sheet on the two Account forms and cannot clear the refusal (11 against 9), and it makes a
  document worse in three places ungated, one place gated.
* The remaining two sheets on the two Account forms are NOT the row lattice. Measured earlier today
  (FINDINGS/THE-THREE-SURPLUS-PAGES-ARE-THE-TABLES-19DEC-agent.md and this run's own audit): at 12
  pages, sheet 10 is the tail of section 8 (143 words), sheet 11 is section 9's flow (125 words,
  142 drawings) and sheet 12 is one carrier paragraph alone (0 words, 15 images). The in-cell line
  box is the largest single charge: 681 in-cell paragraphs, `w:before` summing 92,828 tw (4,641 pt)
  against `w:trHeight` summing 39,226 tw (1,961 pt), with the line box resolving through the
  `TableText` 10 pt style rather than the 1 pt the run carries.
* The content defect underneath it is untouched and is bigger than the refusal: the two Account
  forms render 46,880 of their 50,206 characters at 1 pt against a source drawn at 6 pt, because
  `PdfToWord:2227` reads `TextPosition.getFontSize()` (the unscaled text-space size) where the
  drawn size is `Tf` x the text matrix (`/TT0 1 Tf`, `6 0 0 6 Tm`).

## What the run that closed at 21:52 UTC measured, and how it fits

`FINDINGS/THE-LAST-PAGE-IS-COLUMN-GEOMETRY-NOT-THE-ROW-STAIRCASE-19DEC-fixer.md` (same night, other
slot) measures Google's whole per-row lattice inflation on `041122` at **63.0 pt over all 88 rows**,
against a 841.9 pt sheet and 2525.7 pt of surplus: 2.5 % of the deficit. Its ink-extent census puts
1193.0 pt of dead band on the Google export against 347.0 pt on the source, and the last sheet is
blank above 636.0 pt.

That is consistent with everything measured here and it sharpens the reading: the one sheet this arm
gives back is NOT 63 pt of recovered height - it is a pagination shift, a table that no longer falls
just over a sheet boundary. Which is also why it cannot go below 11 and why three other documents
move the other way when the same nudge is applied to them. The row declaration is a 2.5 % lever on a
class whose deficit is column geometry; it is not the arm that clears the refusal.
