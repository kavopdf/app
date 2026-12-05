# `46_text_crossing_rule` on bus-timetable: the 13 crossings are NOT a rule-position defect

**05 Dec 2026, measurement only. Nothing under `app/` was read for modification, nothing under `app/` changed.**

Question asked: with the cell text placed at the page's own baseline (the 04DEC arm-1 state), the render
shows 13 runs crossing a rule the source does not cross. Which rule, and where is it drawn in the render
versus in the source?

**Answer, in one line:** the rule is not one rule — it is the four row-top rules of the table's **first four
rows** (source y = 117.52, 133.92, 150.32, 166.72), and in the render each of them sits **0.65 pt higher at
its ink top / 0.43 pt higher at its ink centre**, which is inside the 0.5 pt "same y" falsifier. **The rules
are in the right place. The crossing is created by the two numbers check 46 compares being re-derived by the
renderer — the rule's band top and the span's bbox top — and both move up by a sub-point amount that the
source's 0.34 pt of headroom cannot absorb.**

---

## 1. What was run, and the two renders

| step | what | result |
|:--|:--|:--|
| clone | `git clone https://github.com/kavopdf/app /scratch/work/CS` | `f7ba2a96` |
| engine | `bash tools/p2w-bench/build-engine.sh` | "engine unchanged - skipping compile", `tools/engine-verify/out/ConvertOne.class` present |
| committed .docx | `ConvertOne corpus/bus-timetable-station-left-times-right.pdf` | `run1/bus-timetable-station-left-times-right.docx`, 7476 B, 1 page, 165 table cells |
| **arm-1 .docx** | the committed .docx with **only** the table-cell `w:before`/`w:after` re-split | see below |
| Google render A | `probe-docx.sh bus-timetable-committed --docx run1/…docx` | **41/42, fails 18_displacement** (source 0, render 1). Drive Doc `1__QLpA2LMxWiU3-S6t3kf36e1Ee9pxTndFVRAtURsso` |
| Google render B | `probe-docx.sh bus-timetable-arm1 --docx arm1/…docx` | **41/42, fails 46_text_crossing_rule** (source 0, **render 13**). Drive Doc `1Rd2Jc_UDbiC7BEe0y2ykmiE_-M6fJ2m9Pby9ynWx4po` |
| exports | `…/probe-docx/bus-timetable-committed.google.pdf`, `…/probe-docx/bus-timetable-arm1.google.pdf` | 158212 / 158155 B |

**Both recorded states reproduce exactly** — the 04DEC finding's `18 passes / 46 fails (0 vs 13)` for the
arm, and the committed tree's `18 fails` (stored `benchmarks/gverify` record: 41/42, `18_displacement`,
med_dy 4.2).

**How the arm-1 .docx was made (no engine code touched).** The 04DEC arm is `cellBeforeTw = rowHeightTw -
cellBoxTw`, i.e. the page's own baseline in `w:before` and the shortfall in `w:after`. In the committed
XML every one of the 165 cells has `before + line = 328` tw exactly (`316+12` ×99, `317+11` ×33, `319+9`
×33) against `w:trHeight 328`, so the shortfall is 63 tw in every cell. The variant moves 63 tw from
`w:before` into `w:after`, leaving `before+after+line` at 328 in every cell. Resulting XML matches the
04DEC table's recorded row exactly: **`254 + 63`, content 328** (was `317 + 0`, content 328).

**Measured effect of that edit, Google render, baselines (`origin[1]`, 74 spans matched by text+column):**
committed render is **+2.70 … +3.20 pt below** the source (median +4.05 over the whole page); arm-1 render
is **−0.45 … +0.05 pt** of the source. That is the "text moved up 3.15 pt" of the 04DEC note, confirmed
independently (3.17 pt recorded, 3.15 pt measured here).

---

## 2. Every horizontal rule, both sides

Source: 36 rules, x0 = 42.52, x1 = 552.76 on all of them, page 595.28 × 841.89 pt.
Render: 36 anchored shapes exported as **36 raster images**; 35 of them are thin enough to be read as rules
(the 1.20 pt masthead rule comes out as a **2.25 pt** band, over `_stroke_pictures`' 1.5 pt cut, so the
render counts 35).

`y` is the rule's **ink top** — for the source that is the path y (a 0.30 pt stroke centred on it, so ink
runs y±0.15); for the render it is the top of the image band. The render's band is **0.75 pt** tall on every
row rule.

| # | source y (path) | source stroke | render y0 | render y1 | render band | Δ ink top | Δ ink centre |
|--:|--:|--:|--:|--:|--:|--:|--:|
| masthead | 72.52 | 1.20 | 71.54 | 73.79 | 2.25 | −0.38 | −0.83 |
| header rule | 91.52 | 0.80 | 90.62 | 91.37 | 0.75 | −0.90 | −0.93 |
| row 1 | 117.52 | 0.30 | **116.87** | 117.62 | 0.75 | **−0.65** | **−0.43** |
| row 2 | 133.92 | 0.30 | **133.27** | 134.02 | 0.75 | **−0.65** | **−0.43** |
| row 3 | 150.32 | 0.30 | **149.67** | 150.42 | 0.75 | **−0.65** | **−0.43** |
| row 4 | 166.72 | 0.30 | **166.07** | 166.82 | 0.75 | **−0.65** | **−0.43** |
| row 5 | 183.12 | 0.30 | 182.47 | 183.22 | 0.75 | −0.65 | −0.43 |
| … rows 6-32 | 199.52 … 642.32 (pitch 16.40) | 0.30 | −0.65 on **all 32 rows**, no drift | | 0.75 | −0.65 | −0.43 |
| foot rule | 649.72 | 0.80 | 648.82 | 649.57 | 0.75 | −0.90 | −0.92 |

**The offset is a constant, not a drift: every one of the 32 row rules is at −0.65 pt on its top edge and
−0.43 pt on its centre, from the first row to the last.** The rules do not move between the two renders
either — committed and arm-1 exports give the identical 35 rule positions, so the cell placement does not
touch the rules at all.

**Decomposition of the −0.65 against what the .docx actually asks for** (all 32 anchors read out of
`word/document.xml`, EMU ÷ 12700):

| | value |
|:--|--:|
| writer's declared rule y (`<wp:positionV posOffset>`) | 117.37 |
| declared height (`<wp:extent cy>`) | 0.30 → ink 117.37 … 117.67, centre 117.52 |
| source rule path y | 117.52 (**writer is 0.15 pt high**) |
| Google's exported band | 116.87 … 117.62, centre 117.245 (**0.50 pt above the declared top, 0.05 above the declared bottom, 0.45 pt thicker**) |

So: 0.15 pt of writer offset + 0.50 pt of Google growing the band upward = the −0.65 pt top edge.
**Centre to centre the rule is 0.43 pt out, which is inside the 0.5 pt falsifier in the brief.**

---

## 3. The 13 crossing runs, each matched to its rule

Matching rule of the check (`verify_google.py:4520-4535`): a render rule crosses a span when
`r.y0 > bbox.y0 + 1.5` **and** `r.y0 < bbox.y1 − 1.5` and the x ranges overlap. `gap` below is
`r.y0 − bbox.y0`, the number that must exceed 1.5.

| run text | bbox top | baseline | rule (render y0) | same rule (source y) | Δ | gap | crosses? |
|:--|--:|--:|--:|--:|--:|--:|:--|
| `Shivshahi  ·  AC seater` | 115.35 | 122.59 | 116.87 | 117.52 | −0.65 | **1.52** | yes (by 0.02) |
| `06:30` | 114.99 | 122.57 | 116.87 | 117.52 | −0.65 | **1.88** | yes |
| `11:00` | 114.99 | 122.57 | 116.87 | 117.52 | −0.65 | **1.88** | yes |
| `4` | 114.99 | 122.57 | 116.87 | 117.52 | −0.65 | **1.88** | yes |
| `07:15` | 131.49 | 139.07 | 133.27 | 133.92 | −0.65 | 1.78 | yes |
| `12:30` | 131.49 | 139.07 | 133.27 | 133.92 | −0.65 | 1.78 | yes |
| `7` | 131.49 | 139.07 | 133.27 | 133.92 | −0.65 | 1.78 | yes |
| `08:00` | 147.99 | 155.57 | 149.67 | 150.32 | −0.65 | 1.68 | yes |
| `12:45` | 147.99 | 155.57 | 149.67 | 150.32 | −0.65 | 1.68 | yes |
| `4` | 147.99 | 155.57 | 149.67 | 150.32 | −0.65 | 1.68 | yes |
| `08:45` | 164.49 | 172.07 | 166.07 | 166.72 | −0.65 | 1.58 | yes |
| `14:00` | 164.49 | 172.07 | 166.07 | 166.72 | −0.65 | 1.58 | yes |
| `7` | 164.49 | 172.07 | 166.07 | 166.72 | −0.65 | 1.58 | yes |

**13 of 13 crossing runs matched to a rule; 0 unmatched.** They resolve to **4 distinct rules**, each with
**Δ = −0.65 pt** on its top edge and −0.43 pt on its centre.

`MSRTC` (5th column, 6.4 pt) does **not** cross on any row — its bbox top sits only 0.43 pt below the rule in
the source and 0.28 pt in the render, nowhere near the 1.5 pt margin. That is why row 1 contributes 4 runs
and rows 2-4 contribute 3 each: 4 + 3 + 3 + 3 = 13.

---

## 4. Why rows 1-4 and not rows 5-32: a 0.10 pt/row drift crossing a 1.5 pt threshold

The rules are pinned (Δ = −0.65 on all 32 rows). The **text** is not: the arm-1 render's baselines sit
−0.45 pt (row 1) rising by **+0.10 pt per row** to +0.05 (row 4), +0.15 (row 5) … So the gap falls
0.10 pt a row and drops back under 1.5 at row 5.

| row | source rule | render rule | Δ rule | source bbox top | render bbox top | **source gap** | **render gap** | crossing |
|--:|--:|--:|--:|--:|--:|--:|--:|:--|
| 1 | 117.52 | 116.87 | −0.65 | 116.36 | 114.99 | 1.16 | **1.88** | CROSS |
| 2 | 133.92 | 133.27 | −0.65 | 132.76 | 131.49 | 1.16 | **1.78** | CROSS |
| 3 | 150.32 | 149.67 | −0.65 | 149.16 | 147.99 | 1.16 | **1.68** | CROSS |
| 4 | 166.72 | 166.07 | −0.65 | 165.56 | 164.49 | 1.16 | **1.58** | CROSS |
| 5 | 183.12 | 182.47 | −0.65 | 181.96 | 180.99 | 1.16 | 1.48 | — |
| 6 | 199.52 | 198.87 | −0.65 | 198.36 | 197.49 | 1.16 | 1.38 | — |
| 8 | 232.32 | 231.67 | −0.65 | 231.16 | 230.49 | 1.16 | 1.18 | — |
| 12 | 297.92 | 297.27 | −0.65 | 296.76 | 296.49 | 1.16 | 0.78 | — |
| 16 | 363.52 | 362.87 | −0.65 | 362.36 | 362.49 | 1.16 | 0.38 | — |
| 20 | 429.12 | 428.47 | −0.65 | 427.96 | 428.49 | 1.16 | −0.02 | — |
| 24 | 494.72 | 494.07 | −0.65 | 493.56 | 494.49 | 1.16 | −0.42 | — |
| 28 | 560.32 | 559.67 | −0.65 | 559.16 | 560.49 | 1.16 | −0.82 | — |
| 32 | 625.92 | 625.27 | −0.65 | 624.76 | 626.49 | 1.16 | −1.22 | — |

(the full 32-row table is a straight line between these points: source gap constant 1.16, render gap falling
0.10 a row; rows 33-34 of the run carry no time-column span and are not tabulated.)

Two facts do the work here:

- **The source's gap is 1.16 pt on every row, uniformly.** The check's margin is 1.5 pt. The source
  therefore has **0.34 pt of headroom** on this document — it is not "a rule far from the text", it is a
  rule sitting inside the top of the glyph box.
- **The render's gap is 0.72 pt larger** than the source's on row 1 (1.88 vs 1.16).

Where the 0.72 pt comes from, measured separately:

| component | pt | how measured |
|:--|--:|:--|
| render **rule ink top** rises vs the source's path y | **0.65** | 117.52 → 116.87 (band top). Declared 117.37, so 0.50 of it is Google growing the band upward off a 0.30 pt declaration |
| render **text bbox top** rises vs the source's bbox top | **1.37** | 116.36 → 114.99 |
| — of which: the baseline itself rose (the arm's placement correction) | 0.35 | baseline 122.92 → 122.57 |
| — of which: the bbox top sits higher **for the same baseline** | **1.02** | source ascent 6.56 pt at 8.6 pt (0.763 em) vs render ascent 7.57 pt at 8.5 pt (**0.891 em**) |
| net gap change = 1.37 − 0.65 | **+0.72** | |

The 1.02 pt is a **font-substitution metric**: the source embeds LiberationSerif / LiberationSans; Google
lays the same text in TimesNewRomanPSMT / ArialMT, whose ascent box is 0.13 em taller. Constant 1.02 pt on
every row (source `bboxTop − baseline` = −6.56, render = −7.58, on all 32 rows).

---

## 5. The mechanism, in one sentence

> **Check 46 compares two numbers the renderer re-derives rather than carries from the source — a rule's ink
> top and a span's bbox top — and Google moves both of them up by less than a point on any ruled table:
> it exports each page-anchored rule shape as a raster band ~0.45 pt thicker than declared that grows
> *upward* (top edge 0.50 pt above the declared ink top, 0.65 pt above the source's rule y), and it lays the
> cell text in a substituted font whose ascent is 0.13 em taller (0.89 vs 0.76 em, +1.02 pt at 8.6 pt), so a
> row whose source text top sits more than ~0.8 pt below its rule is scored as a crossing the moment the
> cell's baseline is placed where the page drew it — and the count is however many rows the writer's
> residual row-to-row sag has not yet pulled back under the 1.5 pt margin.**

Prediction it makes for other documents, and the two numbers to check on them:

1. **Any ruled table** where the source's `text top − rule y` gap is **> ~0.78 pt** (1.5 − 0.72) will fail 46
   in Google with the text correctly placed, regardless of whether the rule is placed correctly. A document
   whose text sits **< ~0.8 pt** from the rule, or whose text sits **> ~2 pt** below it, is safe. On this
   document every row is at 1.16 pt — inside the failing window with 0.34 pt to spare on the source side.
2. **The count is set by the residual sag, not by the number of rules.** Here 13 = 4 rows × 3-4 columns, and
   it stops at row 5 because the writer's residual +0.10 pt/row drift subtracts 0.10 a row until the gap
   drops below 1.5. A document with zero residual sag would report **all** its ruled rows (32 here, ~96
   runs), not 13 — i.e. 13 is a partial, not a full, expression of the defect.

Corollary for anyone tempted to "fix the rule position": **moving the rules up another 0.65 pt would not
help** — it makes the top edge cross more text, not less. Moving them **down** 0.5 pt (declaring the rule
0.65 pt low) would clear this document by luck and is exactly the kind of constant that breaks the next one.

---

## 6. What would prove this wrong, and what this is NOT

- **The falsifier in the brief is met: the rules DO sit at the same y as the source's within 0.5 pt**
  (ink centre −0.43 pt on all 32 rows; declared position −0.15 pt; ink top −0.65 pt, which is the raster
  band's growth, not a placement error — the band's *bottom* edge is only −0.05 pt off). **So the crossing
  is not a rule-position defect.** It is check 46's margin being 0.34 pt wider than the source's own
  headroom, and two sub-point renderer re-derivations (band thickness; substituted-font ascent) spending
  0.72 pt of it.
- **Not** an `18_displacement` artefact: in the same render the baselines are within 0.5 pt of the source
  (arm-1), which is why 18 passes there.
- **Not** the row rung: the rules are page-anchored shapes and show **zero** drift across 32 rows
  (−0.65 flat, 117.52 → 642.32). The only drift on this page is in the **text**, +0.10 pt a row, and it is
  the arm's residual, not the rule grid's.
- **Not** a document-specific accident of this PDF: the two ingredients (Google's raster band for a thin
  rule; the substituted-font ascent box) are properties of the exporter and of the font pair, not of this
  timetable. The *number* 13 is document-specific; the *class* is not.
- **A second, separate observation, not claimed as part of the mechanism:** the 1.20 pt masthead rule comes
  out of Google as a **2.25 pt** band, above `_stroke_pictures`' 1.5 pt cut, so the render counts 35 rules
  where the source has 36. That is a `32_stroke_lines`-side blind spot on thick rules, independent of 46.

## 7. What was NOT measured

- **LibreOffice was not used at all** in this note — every number above is from the source PDF or from a
  Google export. No LO number is quoted, so none needs the LO caveat.
- The arm-1 .docx here is the **XML equivalent** of the 04DEC arm (63 tw moved from `before` to `after` in
  all 165 cells, content height unchanged at 328), not a build of the arm's Java. The engine was not touched.
  It reproduced the recorded Google result exactly (41/42, `46` source 0 / render 13, `18` passing), which
  is the check that the equivalence holds.
- Only `bus-timetable-station-left-times-right` was probed. The two prediction numbers in §5 (the ~0.78 pt
  failing window, and the ascent-box delta per font pair) are derived from this one document plus the
  font-metric reading; they are **not** a corpus census and should be measured on
  `price-list-2col-dense-right-aligned`, `362_price_list_dense` and `16_right_aligned_amounts_txtpos` before
  anyone builds a predicate on them.
- `verify_google.py` was read, not modified. Its 1.5 pt margin (`r.y0 > y0 + 1.5`) and its use of `r.y0`
  (band top) rather than band centre are the two lines this whole note turns on.

## 8. Artifacts

- `/scratch/work/run1/bus-timetable-station-left-times-right.docx` (committed engine, content hash bef69082)
- `/scratch/work/arm1/bus-timetable-station-left-times-right.docx` (arm-1 XML, content hash d062b5dd)
- `/scratch/work/p2w/probe-docx/bus-timetable-committed.google.pdf`, `bus-timetable-arm1.google.pdf`
- `/scratch/work/run1/probe.json`, `/scratch/work/arm1/probe.json` (full per-check records)
- Drive Docs kept (nothing deleted): `1__QLpA2LMxWiU3-S6t3kf36e1Ee9pxTndFVRAtURsso`,
  `1Rd2Jc_UDbiC7BEe0y2ykmiE_-M6fJ2m9Pby9ynWx4po`
