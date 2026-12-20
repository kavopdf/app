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

## 5. What the three steps are, and what is still not separable

**The paragraph box (1.80 pt and 2.94 pt).** Solving `gap(prev -> this) = box(prev) + w:before(this)` on
both renders — the arm's gaps are correct, so the boxes it implies are Google's own:

| paragraph | size | box the engine declared | box Google laid | error |
|:--|--:|--:|--:|--:|
| 0 title | 12 pt | 9.20 (0.77 em) | 11.00 (0.92 em) | **−1.80** |
| 1 address | 8 pt | 9.20 (1.15 em) | 9.20 (1.15 em) | 0 |
| 2 licence | 8 pt | 10.95 (1.37 em) | 10.61 (1.33 em) | +0.34 |
| 3 CASH BILL | 9.5 pt | 9.75 (1.03 em) | 12.69 (1.34 em) | **−2.94** |
| 4 Bill No | 8.5 pt | — | — | see below |

The engine's own numbers are **not monotonic in size and not a constant multiple of it**: 9.20 pt at 8 pt
(1.15 em), 10.95 at 8 pt again (1.37 em, same size, different paragraph), 9.75 at 9.5 pt, 9.20 at 12 pt
(0.77 em — a line box shorter than the font it holds). So this is **not** one wrong constant and it is not
the `GOOGLE_LINE_EM` family either: the engine is producing a box per paragraph that does not follow from
the size at all, and on two of five it lands under what Google draws. Any fix has to read the engine's own
computation, which is what the next attempt must instrument (`-Dp2w.debugFlow` prints the fitted per-page
numbers), not fit a ratio to these five points.

**The spacer (6.32 pt), which is not separable from paragraph 4's box by these two renders.** The gap from
paragraph 4's baseline to the table's first row is `box(p4) + w:before + charge(w:line=59 exact)`:

    tree : 29.37 = box(p4) + 6.75 + charge
    arm  : 23.07 = box(p4) + 0.45 + charge

Two equations, two unknowns, and the charge is the same in both — so the arm proves the **step** is 6.30 pt
and proves it is inside the spacer's declaration, but it does not separate `box(p4)` from the charge. The
two consistent readings are `box(p4)=13.35, charge=9.27` (3.14× the 2.95 pt declared) or `box(p4)=9.20,
charge=13.42` (4.5×). **Both are far from the 1.82× the 19 Dec finding measured on a 118-twip line on
`59_landscape_mixed_portrait`**, so the drawn height of an exact `w:line` on an `sz=2` spacer is not a
multiple of its declaration — which is exactly why no fraction (`SPACER_SPEND_FRAC` 0.70, 1.00) and no
dose-response curve can fix it, and why the 20 Dec 1.00 arm bought 1.1 pt here and lost `25_invisible_text`
on four documents. **The arm that would separate them: change only the spacer's `w:before`, one render.**

## 6. What the next attempt on this row must test, and what it must not

* **Do not rebuild** the cell-line-box arm (`DocxWriter.java:10417`), the atLeast row rung, the cell-wrap
  charge, or `SPACER_SPEND_FRAC` — sections 2 and 5 measure all four to zero or near-zero here.
* **Step 1 of the next attempt: instrument, do not fit.** Run this document with `-Dp2w.debugFlow` and
  print the engine's own box for each of the five paragraphs above the table, then compare with the five
  measured in section 5 (`9.20 / 9.20 / 10.61→10.95 / 9.75 / —`). The engine's boxes are not a function of
  the size (1.15 em, 1.37 em, 1.03 em, 0.77 em at four sizes, two of them the same 8 pt), so the defect is
  inside that computation and a ratio fitted to five points would be a rule for one document.
* **Two general legs are already provable from the measurement, and each is a floor, not a constant:**
  1. **A box under 1 em is not a box.** Paragraph 0 is declared 9.20 pt for 12 pt text (0.77 em) and Google
     lays 11.00. No renderer draws a line shorter than its font, so `box < 1.0 × size` is a defect that
     needs no Google render to detect — it would have caught 1.80 of the 10.66 pt on inspection.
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
