# ROW 1'S +10.66 PT IS NOT THE TABLE — IT ENTERS ABOVE IT, IN THREE STEPS, AND THE TABLE'S OWN PITCH IS EXACT

**Run:** fixer, 20 Dec 2026, slot 19:59 IST. **Stage B** (google refusals 0 of 244, libreoffice 0 of 244).
**Row worked:** `pending.py` row 1, `regression:06_rect_paid_stamp_red_transparent`, attempt 3 not spent —
this is a diagnosis, and it is recorded as one (see "What this is not" below).
**Engine in the tree:** `52aee07e3fb0f26f`, unchanged at the end of the run.

Every number below is a render, not an estimate: the source PDF, and a fresh Google export of the tree's
own `.docx` taken this run through `probe-docx.sh` (Drive Doc
`06_rect_paid_stamp_red_transparent__probe-b06ba4f2`, kept, nothing deleted), read span by span with
PyMuPDF on both PDFs.

---

## 1. The fresh Google render reproduces the stored verdict, so the row is not stale

    GOOGLE   37/42 FAIL
      04_chars_missing   source=0    render=4
      13_text_colours    source=4    render=3
      18_displacement    source=0    render=1
      35_rotation        source=1    render=0
      59_shape_anchor    source=91   render=0

Identical to `benchmarks/gverify/06_rect_paid_stamp_red_transparent.json` (37/42, `med_dy 10.6`,
`n_out 101` of `runs_matched 108`). 17 s, one Drive render.

**And the row description was missing one of those five.** `pending.py` printed
`failing 04_chars_missing, 13_text_colours, 18_displacement, 35_rotation` — four — because the row string
was built with `", ".join(_failed[:4])`. Measured this run: **65 of the 244 Google records fail more than
four checks**, so 65 rows were describing their defect set incompletely. Fixed in this run
(`pending.py`, commit `c06d5c08f`): the full list is printed. pending 184 → 184, no row added or dropped,
`regress.py --check` PASS.

## 2. Where the 10.66 pt actually enters

The document is one page: six paragraphs, then one 12-row table, then the totals and the footer. Baseline
by baseline, source against Google:

| paragraph | declaration (twips) | source y | Google y | gap, source | gap, Google | **gain** |
|:--|:--|--:|--:|--:|--:|--:|
| 0 title (12 pt) | `before=0`, `line=240 auto` | 60.00 | 59.94 | 14.00 | 15.80 | **+1.80** |
| 1 address (8 pt) | `before=96`, `line=240 auto` | 74.00 | 75.74 | 12.00 | 12.00 | 0 |
| 2 licence (8 pt) | `before=56`, `line=240 auto` | 86.00 | 87.74 | 26.00 | 25.66 | −0.34 |
| 3 CASH BILL (9.5 pt) | `before=301`, `line=240 auto` | 112.00 | 113.40 | 14.00 | 16.94 | **+2.94** |
| 4 Bill No (8.5 pt) | `before=85`, `line=240 auto` | 126.00 | 130.34 | 23.05 | 29.37 | **+6.32** |
| 5 spacer (0.1 pt) | `before=135`, `line=59 exact` | — | — | — | — | |
| table row 0 | `trHeight 330 atLeast` | 149.05 | 159.71 | 16.50 | **16.50** | **0** |

Three facts, each measured:

1. **The table's own row pitch is exact.** Every row is 16.50 pt apart in both renders (149.05→165.55→
   182.05 … against 159.71→176.21→192.71 …). The row rung, `trHeight` and the cell line box are **not**
   this document's defect.
2. **The whole offset is in place before the first table row**, and it is constant through the table:
   +10.66 at the header, +10.66 on every item row.
3. Below the table it stays put rather than growing — the totals read +12.57, +12.87, +12.19, +10.77,
   +11.63 and the footer +12.90 — i.e. the page carries **one** accumulated +10.7 pt from the pre-table
   paragraph chain plus a small further drift, not a per-row accumulation.

So `18_displacement`'s `med_dy +10.6`, `n_out 101` is 100 % a **pre-table paragraph gap** defect, and the
document's `share5 0.00 → 3.66` is the same 10.7 pt seen by the LibreOffice pixel metric on a page whose
body is 430 pt tall.

## 3. What this refutes, before anyone spends a build on it

* **The table-cell line-box arm** (`DocxWriter.java:10417`, `cellPlaced` → declare the box as
  `GOOGLE_LINE_EM` and lower `w:before` by the difference) cannot move this document: the row pitch is
  already exact in Google, so there is nothing for it to repair here.
* **The cell-wrap / atLeast-rung arms** likewise: pitch 16.50 in both renders.
* **`SPACER_SPEND_FRAC = 1.00`** was already measured on this exact document on 20 Dec
  (`FINDINGS/SPACER-SPEND-100-PER-DOCUMENT-20DEC-fixer.csv`): `med_dy 10.6 → 9.5`, gained 0, lost 0. The
  spacer is at most 1.1 pt of the 10.66 — it is the *largest single step* (+6.32) but most of that step is
  the over-charge on `w:line=59` that the 19 Dec finding measured at ~1.8×, not the whole step.

## 4. THE ARM: SHRINK THE THREE `w:before` VALUES BY THE MEASURED OVER-CHARGE — GOOGLE 37/42 → 39/42

One `.docx`, edited by hand (no engine build, no code changed), three `w:before` values reduced by exactly
the measured over-charge and nothing else touched:

| paragraph | `w:before` tree → arm | twips removed | gain it carried |
|:--|:--|--:|--:|
| 1 address | 96 → 60 | 36 (1.80 pt) | +1.74 |
| 4 Bill No | 85 → 26 | 59 (2.95 pt) | +2.94 |
| 5 spacer | 135 → 9 | 126 (6.30 pt) | +6.32 |
| | | **221 (11.05 pt)** | **+10.66** |

Measured through the same route, same instrument, same source (`probe-docx.sh`, Drive Doc
`06_rect_paid_stamp_red_transparent__probe-992a48b7`):

| | tree | arm |
|:--|--:|--:|
| Google checks | 37/42 | **39/42** |
| `18_displacement` | FAIL `med_dy 10.6`, `n_out 101/108` | **PASS** |
| `59_shape_anchor` | FAIL (source 91, render 0) | **PASS** |
| still failing | `04_chars_missing`, `13_text_colours`, `18_displacement`, `35_rotation`, `59_shape_anchor` | `04_chars_missing`, `13_text_colours`, `35_rotation` |

Span by span, the whole page comes back onto the source: title −0.06, address −0.06, licence −0.06,
CASH BILL −0.40, Bill No −0.41, table header −0.39, every item row −0.39, NET AMOUNT +0.58, Sub Total
+1.52, footer +1.85. From `+10.66` everywhere to **±0.4 pt** through the body of the page.

**So the diagnosis is proved, not merely argued: the 10.66 pt is the paragraph gap, and a `w:before`-only
change clears both the displacement check and the shape anchor without touching a table, a cell, a row
height or a line box.** Two of the five failures on this row are bought by 11.05 pt of declaration.

## 5. What the three steps are — and the one part of the earlier draft of this section that was WRONG

**Corrected in this run, before the finding was committed.** The first draft of this section decomposed each
gap as `box(prev) + w:before(this)` and reported that the engine had declared a **9.20 pt box for 12 pt text
(0.77 em)**. A second agent instrumented `spacing()` on its own build of this engine and printed the
engine's actual numbers. The engine's box is `AUTO_LINE_EM × size` with `AUTO_LINE_EM = 1.15` — **13.80 pt
for 12 pt text, 9.20 for 8 pt, 10.95 for 9.5 pt, 9.75 for 8.5 pt**. There is no 0.77 em box in this build,
and the 9.20 pt is paragraph 1 (8 pt), not paragraph 0:

| # | paragraph | size read | `beforeTw` | `lineTw` | box = 1.15·size | `w:before` emitted |
|:--|:--|--:|--:|--:|--:|--:|
| P0 | CHANDANA MEDICALS… | 12.0 | 1190 | 13 | 276 tw = **13.80 pt** | 927 → folded to **0** |
| P1 | No. 47, 4th Main… | 8.0 | 269 | 11 | 184 = 9.20 | 96 |
| P2 | Drug Licence… | 8.0 | 229 | 11 | 184 = 9.20 | 56 |
| P3 | CASH BILL / RETAIL INVOICE | 9.5 | 507 | 13 | 219 = 10.95 | 301 |
| P4 | Bill No. CM/25/8842… | 8.5 | 268 | 12 | 195 = 9.75 | 85 |
| P5 | spacer | 0.1 | 0 | 59 (exact) | — | 135 |

**Why the first draft's arithmetic was wrong, so nobody repeats it:** P0's `beforeTw` is 1190 twips and
`foldTopGapIntoMargin` (`DocxWriter.java:3778–3803`) moves 927 of it into `w:pgMar w:top="927"` and writes
`w:before="0"`. The gap from P0's baseline to P1's is therefore **not** `box(P0) + before(P1)` — the page's
top margin is inside it. The `9.20` was the 8 pt box of P1 leaking into a slot that belongs to P0.

**What survives, and it is the part that matters:** the measured per-gap over-charge (+1.80, +2.94, +6.32)
and the arm that clears two checks on it (section 4). What does **not** survive is the claim that the engine
declares a sub-1-em box — it does not, on this document.

**And one part of the decomposition is still not separable, stated as such:** for P4→table the two renders
give `29.37 = box(P4) + 6.75 + charge` and `23.07 = box(P4) + 0.45 + charge`. With `box(P4)` now known to be
9.75 pt, the charge on `w:line="59" exact` is **13.62 pt in the tree render and 12.87 pt in the arm** — 4.4×
and 4.6× its 2.95 pt declaration, against the 1.82× the 19 Dec finding measured on a 118-twip line on
`59_landscape_mixed_portrait`. So the drawn height of an exact `w:line` on an `sz=2` spacer is not a
multiple of its declaration, and the difference between 13.62 and 12.87 (0.75 pt) is the same staircase step
the atLeast rows show.

## 5b. The engine's box is one constant for every face — the 17 Dec measurement says it cannot be

`AUTO_LINE_EM = 1.15` (`DocxWriter.java:322`) is applied to every paragraph whatever the face. Google lays
the substituted face's own height, and `FINDINGS/17DEC-THE-CHARGE-ARM-IS-DOUBLE-COUNTED…` measured those at
**NotoSerifDevanagari 1.5550, NotoSansTelugu 1.3520, NotoSans 1.3620, NotoSansDevanagari 1.3040,
NotoSansTamil 1.2400, Arial 1.1500**. This document is Arial — 1.1500, the one face where 1.15 is exactly
right — and it still reads 1.80 pt over on one paragraph, which is the `w:before`-vs-box accounting and not
the em constant. **A face table is therefore not this row's fix** and must not be built for it.

## 5c. The candidate change the second agent found, and why it is not landed here

`DocxWriter.java:412` — when the auto remainder floors at zero, the line shrinks to the pitch the page drew:
`lineOut = (int) Math.max(1L, (long) beforeTw + lineTw);`. Paragraphs P7–P12 of this document then declare
119, 141, 140, 120, 159 and **101** twips (5.05–7.95 pt) against 7.5–8.5 pt runs — a line box **under its own
font**, which is the defect the first draft wrongly attributed to P0. The minimal general change:

    lineOut = (int) Math.max(Math.round(Math.max(1f, size) * TWIPS_PER_PT), (long) beforeTw + lineTw);

It fires only where the floor already fires; the repo's own census
(`tools/p2w-bench/floored-line-narrowing-set.csv`) lists **68 of the 244 documents**. Its recorded
counter-example is in the code's own comment at lines 404–409: `newsletter-3col-header-footer`, 25 floored
cell paragraphs × 228 tw = 285 pt, which is the whole reason the floor clause exists. So it must be measured
on those 68 in Google, and refused if any page re-splits — hard rule 4d. **This run did not measure it and
does not claim it.**

## 6. What the next attempt on this row must test, and what it must not

* **Do not rebuild** the cell-line-box arm (`DocxWriter.java:10417`), the atLeast row rung, the cell-wrap
  charge, or `SPACER_SPEND_FRAC` — sections 2 and 5 measure all four to zero or near-zero here.
* **Step 1 is done, this run** (section 5): the engine's box is `1.15 × size` for every paragraph, no
  `-Dp2w.debugFlow` prints it, and `spacing()` had to be instrumented to read it. So the next attempt starts
  from the numbers in section 5 and section 5c — it does not need to re-derive them, and it must not fit a
  ratio to five points.
* **Two general legs are already provable from the measurement, and each is a floor, not a constant:**
  1. **A line box under its own font is not a box.** Not paragraph 0 (that was the first draft's error —
     see section 5), but the floored paragraphs P7–P12, which declare 5.05–7.95 pt of line for 7.5–8.5 pt
     runs. `DocxWriter.java:412` is the line, the fix is in section 5c, and the census is 68 of 244
     documents.
  2. **The spacer's `w:line` is not a height.** Its drawn height is a line box whatever it declares
     (3.1–4.5× on this page, 1.82× on `59_landscape_mixed_portrait`), so the gap it carries must be
     computed with that height and the declaration reduced to match — the 20 Dec finding's own
     prescription ("declare a smaller gap, not the same gap in a different property"), applied to the
     total rather than to the split.
* Either leg is a corpus-wide change to every table that follows prose, and 19 Dec and 20 Dec both show
  that shape trading one document for another. It must be landed the way those were measured: build,
  convert all 244, diff the bytes, render **every** changed document in Google, and refuse it on the first
  document that gains a check (hard rule 4d). This run did not have that measurement and does not claim
  it.

## What this is not

This is **not** an attempt on the row: no engine source changed, nothing was built, and the arm is a
hand-edited `.docx` compared against HEAD's bytes. The attempt count for
`regression:06_rect_paid_stamp_red_transparent` stays at **2 of 5**. What the run bought is a measured
localisation (37/42 → 39/42 on the arm), the two mechanisms behind it with numbers, and four arms it
stops the next run from rebuilding.
