# The hairline line box is the page-count regression on 41 — measured, and blocked on two documents

**08 Dec 2026 · fixer run 12:55 · attempt 5 of 5 on `regression:41_coloured_headings_white_bg`**

Row 1 of `pending.py`. `share5` 0.00 → 14.14 against the 15 Nov baseline. The prior attribution
(`FINDINGS/regrA-01-REGRESSION-CAUSE-ANALYSIS-07DEC.md`) put it on cell fill (`33863086`) and then the
widened pitch rung (`accfd263`). Both are real, and neither is what decides this document in Google.

## What the user actually sees

Measured this run, `bash tools/p2w-bench/probe-docx.sh 41_coloured_headings_white_bg` on HEAD `9b20f68`:

```
GOOGLE   36/42 FAIL
    01_page_count      source=1        render=2
    18_displacement    source=0        render=1
    23_line_pitch      source=18.0     render=23.7
    32_stroke_lines    source=2        render=2
    44_header_footer   source=4        render=2
    55_orientation_mix source=[0, 1]   render=[0, 2]
```

The source is one A4 sheet whose body runs to y=807.6 of 841.9. The Google render puts the running
footer — `Prakriti Organic Farms • Price list 2025-26 • Kunigal, Tumakuru` — alone on page 2 at y=0.7.

## The construct

`DocxWriter` declares every flowed line as a **hairline** box:

```java
// DocxWriter.java:4232 hairlinePt()
return Math.min(HAIRLINE_EM * Math.max(1f, size), 0.6485f);   // HAIRLINE_EM = 0.069
```

so a 13 pt run is declared `w:line="13"` (0.65 pt). Google does **not** lay that. It lays the run's
own line box — measured on this document's first line: glyph box 61.9..77.2, i.e. **15.3 pt for a
13 pt run**, ≈1.18 em.

The pitch is then solved in the hairline:

```java
// DocxWriter.java:3759 and :4671, flowRow and flowFromBox
float extra = pitch - (1f - LINE_BASE) * ctx.lastLinePt - LINE_BASE * linePt;
```

`LINE_BASE = 0.8`. With `linePt` a hairline, `extra ≈ pitch`, and the renderer then advances
`before + realBox` instead of `before + hairline`. **`LINE_BASE * (realBox − hairline)` of every
advance is unpaid, and it is unpaid again on the next line: the error accumulates down the sheet.**

Measured drift on this document, Google glyph tops against the source:

| element | source top | Google top | drift |
|:--|--:|--:|--:|
| `PRAKRITI ORGANIC FARMS` | 50.2 | 61.9 | +11.7 |
| address line | 68.8 | 89.2 | +20.4 |
| `PRODUCT CATALOGUE AND PRICE LIST` | 102.9 | 141.2 | +38.3 |
| `Cold pressed oils` | 160.9 | 223.6 | +62.7 |
| last body line | 535.9 | 684.3 | +148.4 |
| running footer | 798.8 | page 2, y=0.7 | off the sheet |

148.4 pt of accumulated drift is the second page.

## Variant A — the declared line is the box the renderer lays

`hairlinePt()` returns `Math.max(4f, size * LINE_FACTOR)` (1.15 em). Built, converted, measured in
Google on the same document:

```
GOOGLE   41/42 FAIL
    18_displacement    source=0        render=1
```

**36/42 → 41/42. `01_page_count` 2 → 1. `23_line_pitch` 18.0 vs 23.7 → pass. `44_header_footer`,
`55_orientation_mix` and `32_stroke_lines` all pass.** One check left.

## Why it did not land

`python3 tools/p2w-bench/regress.py --check`, full corpus, with variant A built:

```
ENGINE CHANGED (docx): table measured on b9590f6595cb44ad, the tree is 580137bbfa41e080
docx: no document got worse, and no new one joined the debt
  marksheet-subject-left-marks-right: w:drawing 9 now, the mark has 5 for this document
  marksheet-subject-left-marks-right: wp:anchor 9 now, the mark has 5 for this document
  marksheet-subject-left-marks-right: w:before-any 97 now, the mark has 95 for this document
  report-2col-table-spanning-both-columns: w:drawing 35 now, the mark has 2 for this document
  report-2col-table-spanning-both-columns: wp:anchor 35 now, the mark has 2 for this document
  report-2col-table-spanning-both-columns: w:before-any 93 now, the mark has 88 for this document
REFUSED. This commit would land a regression or an unmeasured engine.
```

The LibreOffice leg is clean — **no document got worse on `share5`**. The refusal is `google-safe`:
a taller declared line makes those two documents overrun their page budget, and the overflow is
discharged as `anchorBox` text boxes instead of text. That is a construct Google does not honour and
it is the right thing to refuse.

## Variant B — hairline declared, natural box only in the arithmetic

Keep `w:line` the hairline, add

```java
float geomPt = Math.max(linePt, Math.max(4f, size * LINE_FACTOR));
float prevGeomPt = ctx.lastSize > 0f
        ? Math.max(ctx.lastLinePt, Math.max(4f, ctx.lastSize * LINE_FACTOR))
        : ctx.lastLinePt;
```

and use those two in the `− LINE_BASE * linePt` placement terms and in `extra`, in both `flowRow` and
`flowFromBox`. Measured in Google: **37/42**, `23_line_pitch` passes, `01_page_count` still 2.

The pitch is fixed because the arithmetic is now solved in the right box; the page is not, because the
declared height the renderer lays is still the hairline, so the sheet is still over-full. **The page
count needs the declaration, not only the arithmetic.**

## What the next attempt should do — this is the open question, and it is narrow

Variant A is the lever; the guard is the work. The two refusals both come from a page that overruns
its budget *after* the lines are honestly tall, so the engine's own `fitPage` squeeze and
`BREAK_WHEN_UNFITTABLE` need to take the overflow before `anchorBox` does. The concrete question:

> With variant A built, does `fitPage` see the overrun on `report-2col-table-spanning-both-columns`
> at all, and if it does, is the 35 drawings path `anchorBox` from `flowFromBox`'s `afterTablePt`
> branch (a gap over `gapCapTw`) or from the `pitch` branch?

`-Dp2w.debugFlow` prints `flowTw` / `budgetTw` per page and will answer it in one run. Do not repeat
the unguarded variant: it is measured, it is refused, and its two victims are named above.

## Honest limits

* Variant A was measured on **one** document in Google and on **zero** documents in Google for the
  other 243. The LibreOffice leg covered all 244 and moved nothing.
* The 1.15 em in variant A is `LINE_FACTOR`, the engine's own constant, not a measured value of
  Google's box. Google's box on this document is 1.18 em, so 1.15 is 0.4 pt short on a 13 pt run and
  the drift it leaves is small but not zero.
* `44_header_footer` (source 4, render 2) and `55_orientation_mix` pass under variant A on this
  document, but they are not understood — they may be passing for a reason unrelated to the box.
