# No `w:spacing` construct can carry the engine's hairline in BOTH renderers

Written 18 Dec 2026 by the `:50` fixer run. Two arms built, converted and measured; one probe
rendered through LibreOffice. The family this closes is the one 143 recorded `00_page_count`
attempts have been circling: "change the line rule and Google will stop over-charging a flow line."

## The two charges, and why they cannot be made equal

The engine writes each flowed line as its own paragraph: the pitch in `w:before`, a hairline box in
`w:line`, and `w:lineRule="exact"`. Measured this run on `eq-matrix-05` (`word/document.xml`):

    <w:spacing w:before="91" w:after="0" w:line="13" w:lineRule="exact"/>   <- 4.55 pt + 0.65 pt

* **LibreOffice** honours `exact` to the twip. Probe below: `w:line="12"` advances 0.60 pt.
* **Google Docs** does not implement `exact`. It lays a full line and charges `w:before` on top, so
  that paragraph costs `4.55 + ~12.1 = 16.6 pt` where the page drew 5.2 pt. Accumulated down a page
  that is the whole page-count refusal.

## Probe: LibreOffice's floor on `w:lineRule="auto"`

One paragraph per value, 10 pt Liberation Sans, `w:before="0"`, spacing read off the rendered PDF
(`advance` = the distance to the next paragraph's line top):

    w:lineRule="auto"        w:line=1  advance 6.70 pt
                             w:line=6  advance 5.80 pt
                             w:line=12 advance 5.70 pt
                             w:line=24 advance 5.80 pt
                             w:line=48 advance 5.70 pt
                             w:line=120 advance 5.70 pt
                             w:line=240 advance 10.60 pt   <- 100 percent, the natural line

    w:lineRule="exact"       w:line=12 advance 0.60 pt    (= 12/20, exactly as written)

**LibreOffice will not lay a proportional line below half its natural height.** Every `w:line` from
6 to 120 twips advances the same ~5.7 pt; only 240 (100 %) advances the natural height. Google's
floor, by contrast, is 0.069 em - a hairline. The two floors are not the same number and neither can
be moved, so there is no `w:line` value at which both renderers advance a hairline.

## Attempt 144 - the hairline under `auto`

Change: keep `w:line` the hairline and `w:before` where it was, and write `lineRule="auto"` instead
of `"exact"`. Built, corpus engine recompiled, all four Google refusals converted.

    LibreOffice pages   041122  9 -> 14      Fillable  9 -> 14
                        Prakashan 10 -> 12   eq-matrix-05  1 -> 1

Refuted by the floor above: the 598 paragraphs carrying `w:line="1"` in `041122` each jump from
0.05 pt to the 5.7 pt floor.

## Attempt 145 - the auto box gated on its own remainder

Change: write `w:line="240"` `lineRule="auto"` ONLY where `before + line >= 1.15 em`, so the
remainder never floors; every tighter paragraph keeps its exact construct. Built and converted.

    LibreOffice pages   9 / 9 / 10 / 1  -  UNCHANGED. The gate works.
    Pixel leg (share@5) eq-matrix-05 23.67 -> 32.39    Prakashan 68.53 -> 68.95
                        041122 99.02 -> 99.02          Fillable  99.02 -> 99.02

Refuted on the pixel leg. **The reason is structural, not a bad constant.** A line box has two
properties and one attribute to set them with:

    exact:  advance = before + line       baseline = before + 0.8 * line      (LINE_BASE, measured)
    auto :  advance = before' + natural   baseline = before' + ascent

Setting `before'` to match the advance leaves `ascent - 0.8 * box` of vertical shift on every
converted paragraph. At 10.5 pt that is ~0.22 em ~ 2.3 pt - the same -2.27 pt the 17 Dec arm
recorded. It does not shrink for any choice of box, because `ascent` is the reader's and `LINE_BASE`
is the box's.

## What this means for the 4 Google refusals

The page-count class cannot be closed by a `w:spacing` construct. Google charges a full line for
every text-bearing flowed paragraph and will not lay less under `exact`; the only construct it lays
tight is `auto`, which LibreOffice floors at half a line and which moves the baseline in both. The
remaining mechanisms are the ones already in the tree and unchanged by this finding:

* `ctx.autoPage` - rewrite ONLY the page that overruns, accepting the ~2.3 pt shift on that page
  because the alternative is a refused page. This is the right shape: the ink cost is paid where a
  page would otherwise be lost, not across the document.
* `googleExtraTw` accounting - the budget test at `DocxWriter.java:2631`. On `eq-matrix-05`
  `-Dp2w.debugBudget=1` reads `written=8447 flow=8425 extra=4560 pinned=3904 cellGrow=3904
  budget=16836`, so `written + extra = 13007` clears the 16836 budget and the rewrite does not fire -
  while the live Google render puts content at 841.58 pt of a 759.45 pt body. **The predicted excess
  is ~190 pt short of the real one on this document.** That gap, not the line rule, is the open
  question, and it is the next arm.

## What would overturn this

A construct whose baseline does not depend on the box - i.e. absolute positioning (an anchored
text box) rather than a flowed paragraph. The engine already emits anchored text for some content;
the cost of doing it for flowed body text is the measurement this finding does not make.
