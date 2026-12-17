# THE 75-TWIP RESIDUE IS NOT WHAT GOOGLE SPILLS - eq-matrix-05 MEASURED AT TWO DOSES, BOTH STILL 2 PAGES

**17 Dec 2026, relay fixer slot (claimed 20:21 IST). Engine in the tree at the start and at the end:
`f1677753fed3c331`. No engine change landed. The patch was reverted and the tree re-measured: the
reverted build emits `word/document.xml` byte-identical to the HEAD control on `eq-matrix-05`.**

Stage A, so the only legal row was `00_page_count`. Google 6 refused of 244, LibreOffice 0 refused of
244 at the start and at the end. One attempt, 129, on the residue family.

## The premise, measured

`-Dp2w.debugBudget=1 -Dp2w.debugFlow=1`, tree engine, per-page ledger of the three 1-page documents:

| document | written | extra | pinned | budget | over by | what fired |
|:--|--:|--:|--:|--:|--:|:--|
| `eq-matrix-05` | 8 447 | 4 560 | 3 904 | 16 836 | **+75** | `CELLGAP grow=3904 paid=0`; `AUTOPAGE exact=8447 google=13007 auto=8324` -> **ABANDONED, the rewrite paid nothing** |
| `itr-computation-with-slab-table` | 16 773 | 866 | 1 657 | 16 836 | +2 460 | rewrite + SHAVE, lands `overTw=183`, f=0.98 |
| `script-devanagari-heavy-08` | 12 791 | 2 717 | 0 | 16 836 | -1 328 (slack) | **nothing fired** |

`eq-matrix-05` is the sharpest case in the corpus: 75 twips (3.75 pt) over its own sheet, every arm
above it blind - the even-shave arm needs the Google excess ALONE over the sheet
(8 447 + 4 560 - 16 836 = -3 829, it reads slack), and the paid-residue arm needs the page to have
been rewritten, which this one was not.

## The arm (attempt 129)

A page the rewrite did NOT rescue, whose overrun is unpaid table growth of at least
`FOOTER_SHAVE_MIN_TW` (1 500), over the sheet by a residue in `(0, FOOT_NUDGE_MAX_TW]` (400 - this
file's own measured nudge/body boundary), pays that residue evenly from its own `w:before` gaps with
`shaveEvenly`, and pays it IN FULL or is abandoned.

Blast radius, measured over the whole corpus: **1 document of 244** (`eq-matrix-05`). An unscoped
first cut reached a second, `326_itr_computation`, where the rewrite had already rescued the page
(exact 15 360 -> auto 13 103) and the arm cost it LibreOffice share@5 4.37 -> 9.36 for no page; the
`!autoRewrote` scope removes it with no threshold.

## Measured, both legs

    LibreOffice (measure1.py, same build pair):  eq-matrix-05  share5 23.87 -> 21.48   IMPROVED
    Google (Drive on the emitted bytes, gpage-all leg, release p2w-pinnudge-17dec, suffix r17p):
        eq-matrix-05  2 pages -> 2 pages   NOT CLEARED

So the 75-twip residue the model names is not what Google spills.

## The dose probe - the family is refuted, not just the arm

The arm was rebuilt with `-Dp2w.pinnedNudgeDose=<tw>` to shave a fixed dose instead of the residue,
so the Google overrun could be bracketed by measurement instead of guessed:

| dose shaved | LibreOffice share5 | Google pages (Drive, measured) |
|--:|--:|--:|
| 0 (HEAD) | 23.87 | **2** |
| 75 (the residue) | 21.48 | **2** |
| 400 | 28.78 | not measured |
| 1 200 | 45.70 | **2** |

A 1 200-twip shave (60 pt) does not return `eq-matrix-05` to one page in Google, and it costs 21.83
points of LibreOffice position. `shaveEvenly` cannot pay 2 400 twips at all (its per-gap cap returns
0), so the shave family is exhausted on this document: **the page is more than 60 pt over what the
model says, and the ink cannot pay for it.** That is the same conclusion arms 98, 99 and 100 reached
from three other directions, now measured a fourth way.

## What is left, and what is not

* `eq-matrix-05`: the rewrite is ABANDONED because it pays nothing, and every payment that does not
  re-lay the page is under 60 pt. A construct that makes Google lay FEWER lines on the page (not
  shorter ones) is the only shape left, and nothing in this engine emits it today.
* `script-devanagari-heavy-08`: the model reads 1 328 twips of SLACK and Google still spills. No arm
  can pay a debt the ledger does not record.
* `itr-computation-with-slab-table`: 183 twips over after the rewrite; not touched by this arm
  (`autoRewrote` is true), and the dose evidence above says a shave would not clear it either.
* The three multi-page documents (`041122`, `Fillable`, `Prakashan`, +3/+3/+2 sheets) were not
  touched by this attempt. Their pages are over by 1 336 / 1 053 / 544 twips, all far outside the
  400-twip nudge this arm is scoped to.

## State left behind

Engine reverted; reverted build verified byte-identical to the HEAD control on `eq-matrix-05`;
`regress.py --check` run on the clean tree; attempt 129 recorded against `00_page_count` as
`reverted`, 0 of 244 moved. Two release tags were created for the measurement and are left in place
(`p2w-pinnudge-17dec`, `p2w-nudge1200`) - nothing is deleted.
