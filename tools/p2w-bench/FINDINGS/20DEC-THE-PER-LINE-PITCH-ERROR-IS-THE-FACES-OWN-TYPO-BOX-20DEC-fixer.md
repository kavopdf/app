# The per-line pitch error is the face's own typo line box, and the engine's flat 1.15 em is the wrong number for every face but Arial

**Run:** fixer, 20 Dec 2026, slot 21:53 IST. **Stage B** (Google refused 0 of 244, LibreOffice
refused 0 of 244, pending 185). Engine in the tree `52aee07e3fb0f26f`, **unchanged by this run** -
this is a reading, not an arm, and it is recorded as one.

This is the cost-0 measurement that
`FINDINGS/18-DISPLACEMENT-RESIDUAL-CLASSES-22-OF-47-ARE-A-PER-LINE-PITCH-SHORTFALL-20DEC-agent.md`
§6.4 asks for, done on the tree's own `.docx`, and it answers §6.5's first refutation **in the
direction that finding did not expect**: the `.docx` already declares the source's exact pitch, the
shortfall is Google's own line box, **and the line box is a per-face constant the engine is not
reading.**

---

## 1. The reading, in one table

`legal-pleading-us-01`, the numbered lines of the pleading. Read out of
`/scratch/work/p2w/out/legal-pleading-us-01.docx`, `word/document.xml`, paragraph by paragraph:

| | declaration on each numbered line | value |
|:--|:--|--:|
| face | `w:rFonts w:ascii` | **Courier New** |
| size | `w:sz w:val` | 20 half-points = **10.00 pt** |
| space before | `w:spacing w:before` | **250 tw = 12.50 pt** |
| line | `w:spacing w:line` / `w:lineRule` | `240` / **`auto`** (single) |
| what the engine assumes the box is | `AUTO_LINE_EM` = 1.15 | 1.15 x 10 = **11.50 pt** |
| **total advance the declaration predicts** | 12.50 + 11.50 | **24.00 pt** |
| what the source draws | measured ladder | **24.00 pt** |

So the `.docx` declares the source's pitch **exactly** - 24.00 pt on every numbered line - and
`18-DISPLACEMENT-RESIDUAL-CLASSES` measured the render laying **23.83 pt** (0.172 pt/line, slope
-0.716 pt per 100 pt, R2 = 1.0000, 25 of 25 runs matched). The engine is not under-declaring the
pitch. Google is laying a **line box 0.172 pt smaller than 1.15 em** and the declaration rides on it.

    1.15 em - 0.172 pt / 10 pt = 1.1328 em

**Courier New's line box is 1.1328 em.** Courier New is not installed on this pod, so the value was
read from its metric clone, `LiberationMono-Regular.ttf`, with fontTools:

    LiberationMono-Regular   upm 2048   typo 1.0698   win 1.1328   hhea 1.1328

and 1.1328 is the measured number to five significant figures. Courier New's own published `OS/2`
(1705 / -615 / 0) also gives 1.1328, so both routes agree - but the verified reading here is the
clone's.

## 2. The second face confirms it, with the opposite sign

`310_court_judgment` and `313_power_of_attorney` are the documents whose out-run dy is an exact
arithmetic progression - `18-DISPLACEMENT-RESIDUAL-CLASSES` §6.1.2 measured **0.50 pt per line,
exactly**, on both. Their `.docx` paragraphs:

| document | face | size | `w:line` | dominant paragraph count |
|:--|:--|--:|:--|--:|
| `310_court_judgment` | **DejaVuSerif** | 20 (10 pt) | 240 auto | 20 of 28 |
| `313_power_of_attorney` | **DejaVuSerif** | 20 (10 pt) | 240 auto | 29 of 30 |
| `321_auditors_report` | **DejaVuSerif** | 19 (9.5 pt) | 240 auto | 33 of 35 |

DejaVu Serif **is** installed on this pod. Read with fontTools from
`/usr/share/fonts/.../DejaVuSerif.ttf`:

    upm 2048   typo (1556 / -492 / 410) = 1.2002   win (1901 / 483) = 1.1641   hhea (1901 / -483 / 0) = 1.1641

so the typo box is **1.2002 em** and the win/hhea box is 1.1641 - two different numbers, and the
measurement picks one of them.

    1.2002 - 1.15 = 0.0502 em  ->  **0.502 pt per line at 10 pt**

Measured: **0.50 pt per line, exactly**, on `310` and `313`. `321` is 9.5 pt text and its measured
step is ~0.45 pt, against 0.0502 x 9.5 = **0.477** - the same constant at a smaller size, inside the
~0.05 pt the finding's own step estimates carry.

**And the sign flips with the face, which is what a box mismatch does and what a bias cannot do.**
Courier New's box is *smaller* than 1.15 em, so each line advances less than the source and dy grows
**negative** down the page - `legal-pleading-us-01` measured -3.54 at the top and **-7.67** at the
foot. DejaVu Serif's box is *larger* than 1.15 em, so each line advances more and dy grows **positive** -
`310` measured 4.0, 4.5, 5.0 ... 11.6. `18-DISPLACEMENT-RESIDUAL-CLASSES` §6.1.6 recorded that 18 of
the 22 class-(iii) documents drift LOW and 4 drift HIGH and could not say why. **This is why: the
sign is the sign of (face box - 1.15 em).**

## 3. What this refutes, and what it replaces

* **Refuted: "carry the source's measured baseline pitch in `w:before` on every flow paragraph."**
  The tree already emits `w:before` = pitch - 1.15 x size, and on this document that is exactly the
  source's 24.00 pt. Adding more to `w:before` would have to be a *fudge factor* (+0.72 % here,
  -4.3 % on DejaVu Serif), i.e. a different number per face - which is the same as not having a rule.
* **Refuted: a single per-line constant.** `18-DISPLACEMENT-RESIDUAL-CLASSES` §6.1.4 measured the
  increment at 0.017-0.070 em and concluded it must be "read off the document". It is read off the
  document - **off the document's font**, not off its geometry, and that is why it looked like a
  spread of 4x instead of one number per face.
* **Replaced by: the box the engine should assume is the face's own typo box, not a constant.**
  And the constant turns out to be **Arial's own typo box**: Arial's published `OS/2`
  (1854 / -434 / 67 over 2048) is **1.1499**, which is the tree's 1.15 to three decimals. That is why
  every measurement that tuned the constant on an Arial or Times page agreed with it, and why the
  faces that disagree are the ones whose typo box is not 1.15. Every other face is off by
  (facebox - 1.15) x size **per line**, charged once per line, which is precisely the class-(iii)
  signature.

  **The metric is typo, not win/hhea, and DejaVu Serif is the document that decides it**: its typo box
  is 1.2002 and its win/hhea box 1.1641, and the measured step is 0.50 pt per line at 10 pt, i.e.
  1.2002 - 1.15 = 0.0502. The win/hhea box would predict 0.14 pt per line, 3.6x too small.

  **And a clone is not a witness.** `LiberationSans-Regular` (Arial's metric clone) has typo 1.0884
  and hhea 1.1499 - the clone keeps the original's hhea and changes its typo. So a box read off an
  installed look-alike is wrong for the original, and the value has to come from the font program the
  document actually embeds or names.

## 4. The dose, stated so the next run does not fit a ratio to five points

For a flow paragraph of size `S` on face `F`, the per-line error in points is

    error = (box(F) - 1.15) x S        box(F) = (sTypoAscender - sTypoDescender + sTypoLineGap) / unitsPerEm

and it is applied to the **line box the engine assumes**, i.e. `AUTO_LINE_EM` becomes `box(F)`. On the
three faces measured here that is 1.1328 (Courier New), 1.2002 (DejaVu Serif) and 1.1500 (Arial, the
tree's current constant - unchanged, which is why the documents that are already clean do not move).
The correction is **signed**, so an arm that only ever shrinks the box is wrong for half the class.

## 5. What this run did NOT do, and why

It did not build the arm. Three reasons, all of them the same reason:

1. `AUTO_LINE_EM` is read in the writer at `DocxWriter.java:254` and consumed by `googleLineExcessTw`
   at `:6645-6648` and by every site that charges a line box (`:6010`, `:6975` and the `-Dp2w.debugFlow`
   ledger). A face-dependent value has to reach all of them, and this engine's own history says what
   happens when a line-box charge is added at one site and not the others: attempt 119 charged a box
   at a third site and double-counted every paragraph, measuring `2717` tw where the arm emitted
   `5434` (FIXER-BRIEF, 17 Dec relay).
2. The face box has to be read from the **font actually used**, and the corpus embeds subsets
   (`36_embedded_subset_font`) and falls back to base-14 names that Google substitutes
   (`NotoSerif` -> ArialMT 1.200, `CMR10` -> OldStandardTT 1.236, measured 17 Dec). A table keyed on
   the written name would be wrong for exactly the faces that matter, so the value must come from the
   font program's own `OS/2`/`hhea` table.
3. It touches every paragraph on every page, so it needs the full-corpus Google leg - build, convert
   all 244, `corpus-changed.py --record`, then `gcheck.py` on every changed document - and the hard
   rule of 19 Dec admits no trade. One run cannot build it and measure it in the same slot honestly.

## 6. What would overturn this finding

* **A `legal-pleading-us-01` render whose numbered lines are 24.00 pt apart**, i.e. the 23.83 pt
  measurement is itself wrong. Then there is no shortfall and this is a story about nothing. Cheap to
  test: one Drive render, read the ladder.
* **A class-(iii) document whose face box matches its measured step under a different metric** - e.g.
  `61_two_col_abstract_spanning` (Times New Roman, measured step ~0.36 pt at 8.5 pt = 0.042 em, which
  implies a box of 1.192 em; Times New Roman's typo box is 1.059 and its win box 1.107, so **this
  document does not fit**). It is the one member of the class checked here that the mechanism does not
  explain, it is a two-column page, and a two-column layout can accumulate column-level error that
  looks per-line. It is named here so the next run does not read the fit as 3 of 3.
* **An arm that sets `AUTO_LINE_EM` per face and moves nothing in Google.** Then the box is not what
  Google lays and `w:lineRule="auto"` means Google ignores the declared box entirely.
