# The auto line box clears Google refusals and the LibreOffice pixel measure forbids every version of it

**13 Dec 2026, fixer slot (12:57 IST). STAGE A. Attempts on `page-count:script-devanagari-heavy-08`
and `page-count:300_prescription_rx`.**

Read live at the start of the run, on the engine in the tree `a8562a56bb5e7cb3`:

    python3 tools/p2w-bench/pagecount.py
      Google refused 16, LibreOffice refused 7, refused by both 4, Google-only 12

## The shape of the 16, measured in Google, per document

Four of the one-page-to-two refusals were rendered through Drive and their line pitches compared with
the source's. **Every one of them draws the SAME number of lines and lays them 2.9 to 6.0 pt further
apart.** None of them splits a line:

| document | source lines / pitch | Google lines / pitch | delta |
|:--|--:|--:|--:|
| `300_prescription_rx` | 22 / 14.38 pt | 23 / 17.23 pt | **+2.85** |
| `363_warranty_card` | 22 / 14.12 pt | 22 / 18.56 pt | **+4.43** |
| `330_cad_drawing_sheet` | 18 / 14.24 pt | 18 / 18.55 pt | **+4.31** |
| `bus-timetable-station-left-times-right` | 40 / 16.40 pt | 43 / 22.42 pt | **+6.02** |

So this class is a PITCH overrun, not a line split. That is the construct the engine already models:
Google advances by `w:before + max((w:line/240) * lineHeight(face,size), 0.069*size)` while Word
advances by `w:before + w:line/20`. The engine's lever for it is the automatic line box, which moves
the pitch out of `w:before` and into `w:line` so that Google lays its own box and not its own box
**plus** the whole pitch.

## Three versions of that lever, each measured

**1. `-Dp2w.lineRule=auto` (flow lines AND cells, the existing flag).** Converted and rendered
through Drive on five refusals:

| document | HEAD | auto (flow+cells) |
|:--|--:|--:|
| `363_warranty_card` | 2 pages | **1 - CLEARED** |
| `bus-timetable-station-left-times-right` | 2 pages | **1 - CLEARED** |
| `300_prescription_rx` | 2 pages | 2 |
| `330_cad_drawing_sheet` | 2 pages | 2 |
| `eq-matrix-05` | 2 pages | 2 |

Two of five cleared. It cannot land: the same construct is measured to take `300_prescription_rx`
from 1 page to 2 on the LibreOffice render - a NEW LO refusal, which `regress.py` refuses outright
(`29179b1d2`).

**2. The one-sheet scope, flow lines only** (`ONE_SHEET_AUTO` from
`PATCHES/12DEC-ONE-SHEET-AUTO-CLEARS-10-GOOGLE-REFUSALS-COSTS-300-IN-LO.patch`, with the
`|| ONE_SHEET_AUTO` removed from `autoCellBoxes()`). All 19 refused documents converted, rendered in
LibreOffice, and 12 of them rendered through Drive:

* **LibreOffice page counts: identical to HEAD on all 19.** The flow construct is page-count free.
* **Google: 1 of 12 cleared** - `script-devanagari-heavy-08`, 2 -> 1.
* **The LibreOffice pixel measure: 3 of 19 WORSE.**

| document | HEAD share@5px | flow-only auto |
|:--|--:|--:|
| `script-devanagari-heavy-08` | 0.90 | **87.53** |
| `eq-matrix-05` | 25.48 | **37.90** |
| `Prakashan_Print_Fidelity_Handbook` | 28.88 | **30.04** |
| `itr-computation-with-slab-table` | 79.88 | 53.74 (better) |

`script-devanagari-heavy-08` is the one document the arm clears in Google, and it is the document the
arm destroys: 0.90 -> 87.53. On a Devanagari page the auto box is not the substitute face's line
height, so moving the pitch into `w:line` moves every glyph.

**3. The one-sheet scope with the cell box, guarded so the leading has room for it.** The 12 Dec
finding said the cell box is what costs `300`. The guard tried here applies the cell box only where
the paragraph's own advance is at least one box (`advanceTw >= 1.15 em`), which is the arithmetic
`spacing()` floors at zero. It does not work: it made 47 of `300`'s 56 paragraphs auto where the
unscoped build made 13, and `300_prescription_rx` still went 1 -> 2 pages on the LibreOffice render.
The growth is not the floored remainder - a cell whose content box becomes 1.15 em is taller than the
row the page declared, whether or not the pitch had room for it.

## Why none of it can land

`regress.py --check` compares share@5px and refuses any rise, and it refuses a document that becomes
refused where it was not. Version 1 adds an LO refusal. Versions 2 and 3 raise share@5px. Every
version of this lever trades the Google page count for the LibreOffice page or the pixel measure, and
Google being primary does not license a document getting worse - the rule is both.

The engine is back at HEAD. `regress.py --check` on the full corpus PASSES.

## What this closes

* **The auto line box, in all three scopings, is not a way to clear this refusal class.** It is
  measured on 5 documents in Google and 19 in LibreOffice, with the pixel measure computed for every
  one of the 19.
* The class is a pitch overrun of 2.9-6.0 pt a line, with the SAME line count. Any arm that tries to
  fix it by merging or removing lines is aimed at the wrong mechanism - which is why the fragment
  merge (this run's first attempt) reached exactly one document.

## What is open, and named

* `AUTO_LINE_EM` is 1.15 em and `GOOGLE_LINE_EM` is 1.18 em. The measured deltas above imply Google's
  real box on these documents is much larger than either - +2.85 pt on a 14.38 pt pitch is 1.35 em at
  10.5 pt type. **A run should measure Google's actual box for the substituted face on one of these
  documents directly** (a two-line document at a known size, exported and measured) before touching
  either constant: both are corpus-wide.
* `script-devanagari-heavy-08` says the box is NOT a constant across scripts. Whatever is done with
  `AUTO_LINE_EM` must be measured on the Devanagari and Tamil documents before it is believed.

---

## Addendum, same run: the measured `em` does not rescue it either

The subagent's measurement (`13DEC-GOOGLE-DISCARDS-W-LINE-ON-EXACT-AND-R-IS-1.55-ON-DEVANAGARI-agent.md`)
says Google **discards `w:line` on `lineRule="exact"`** and lays the face's natural line height, so the
advance is `w:before + r*size` with `r` per face: 1.149 Times, 1.150 Arial, 1.200 substituted Latin,
**1.555 Noto Serif Devanagari**. The engine charges 1.15 em (`AUTO_LINE_EM`). So the construct was run
again with the MEASURED number instead of the constant - `-Dp2w.lineRule=auto -Dp2w.autoEm=<r>`:

| document | HEAD share@5px | 1.15 em | measured em |
|:--|--:|--:|--:|
| `script-devanagari-heavy-08` (r = 1.555) | 0.90 | 87.53 | **6.85** |
| `eq-matrix-05` (r = 1.20) | 25.48 | 37.90 | **39.65** |

The measured `em` takes the Devanagari document from catastrophic (87.53) to merely worse (6.85), and it
does not help the Latin one at all (39.65 against 37.90). Both are still a rise, so neither can land.

The reason is now clear and it is not the constant: **the auto construct changes the line box for every
paragraph on the page, and the page's own leading is not the same for every line.** Lines whose drawn
pitch is narrower than one box have their `w:before` floored at zero and grow; the box is a per-page
constant applied to a page whose leading is not constant. No value of `em` fixes that, because a value
that is right for the median line is wrong for the narrow ones - and `script-devanagari-heavy-08`'s
median pitch is 30.60 pt at 11 pt type (2.78 em), so the narrow lines are far from the median.

Attempts recorded: `eq-matrix-05` 4/5, `script-devanagari-heavy-08` 3/5.
