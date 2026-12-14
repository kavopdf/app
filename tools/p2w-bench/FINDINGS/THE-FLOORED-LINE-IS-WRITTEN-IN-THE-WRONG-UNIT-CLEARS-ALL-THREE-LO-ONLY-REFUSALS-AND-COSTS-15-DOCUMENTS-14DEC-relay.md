# The floored line is written in the wrong unit: clears all three LibreOffice-only refusals, costs 15 documents on the pixel leg

**14 Dec 2026 · relay run 16:20 IST · Stage A (Google refused 15, LibreOffice refused 6) · engine
`ee5a5b45773ee07f` at start, arm `7a91bcd9deee79de`, both reverted · nothing landed**

One engine arm, built and measured on all 244, refuted by `regress.py --check`. The patch is kept at
`PATCHES/14DEC-FLOOR-ARM-LINERULE-UNITS-3-LO-REFUSALS-CLEARED-15-PIXEL-REGRESSIONS.patch` and the
attempt is row 53 of `00_page_count` in `ATTEMPTS.json`. Read this before rebuilding it.

## 1. The defect, quoted

`DocxWriter.java:317` writes the floored line:

```java
        int lineOut = 240;
        if (b < 0) {
            lineOut = (int) Math.max(1L, (long) beforeTw + lineTw);
            b = 0;
            autoFloorHits++;
        }
        return "<w:spacing ... w:line=\"" + lineOut + "\" w:lineRule=\"auto\"/>";
```

`w:line` is **twips** under `lineRule="exact"` and **240ths of a line** under `lineRule="auto"`. The
floor computes `beforeTw + lineTw`, a twip count, and writes it under `auto` — so a 13 twip
continuation pitch asks for 13/240 of a line, not 0.65 pt.

The two renderers read that differently:

* **Google** floors 13/240 of its own line height (~0.8 pt at 11 pt) — the document reads correctly.
* **LibreOffice** clamps a proportional spacing that small up to about half the line. Measured on
  the tree engine: 13 tw → 7.50 pt at 11 pt; 240 tw → 15.00 pt; `exact` honoured to the twip.

This is the whole of the LibreOffice-only refusal set. Those three documents are the three whose
floor paragraphs are all in this unit, and each is refused by roughly half a line per floored
paragraph — the clamp, multiplied:

```
78_mixed_english_devanagari_line   10 floored paragraphs   LO 2 pages / source 1
legal-indian-court-03              24 floored paragraphs   LO 3 pages / source 2
script-tamil-01                    25 floored paragraphs   LO 2 pages / source 1
```

## 2. What the arm did

Write the floored pitch under `exact` — the field that means twips — **only when the pitch is under
half the box**, because at or above half the box LibreOffice's clamp already charges no more than
the truth and `exact` would LOOSEN the page there, which is the one direction that costs a page.
Every paragraph outside the floor keeps the construct it has today. Google is unaffected **by
construction**: it does not implement `exact` and reads `w:line` as 240ths whatever the rule says,
so the number it charges is the number it charged before.

Blast radius on the bytes, arm against a clean HEAD build of the same commit on the same pod:

```
documents compared : 244
document.xml CHANGED: 53
  differ ONLY in the lineRule token : 52
  differ in anything else           : 1   (382_architecture_diagram: before 3809/3 -> 3724/88,
                                            sum conserved, 3812 twips either way)
```

## 3. The LibreOffice result is a win, and it is real

Measured with `gverify.py --lo-stale`, all 244 re-measured on the arm engine:

```
                          HEAD   ARM
LibreOffice refused          6     3
LibreOffice clean           66    68
new refusals                 0
documents whose LO page count rose : 0
CLEARED: 78_mixed_english_devanagari_line, legal-indian-court-03, script-tamil-01
```

Stage A's LibreOffice half would be 3, not 6. That is the best LibreOffice measurement in this
corpus's history and it is thrown away by section 4.

## 4. The pixel leg refutes it: 15 documents worse

Full-corpus measurement, 243 of 243, run twice on this pod — once on the arm and once on a HEAD
control built from the reverted tree. **The HEAD control reproduces the committed `RANKING.csv` to
the digit on every `share5`**, so the two tables are the same instrument on the same pod and the
difference is the change.

```
HEAD  vs  ARM, share@5
  23 documents BETTER   12_stamp_across_page_break 62.76 -> 1.31, legal-indian-court-03 94.04 -> 0.17,
                        legal-pleading-us-02 64.03 -> 5.34, checkbox-mixed-07 50.91 -> 0.58,
                        legal-pleading-us-01 44.10 -> 0.87, table-of-contents-dot-leaders 63.93 -> 23.33,
                        28_value_overflows_cell_txtpos 37.57 -> 0.72, ...
  15 documents WORSE    46_chart_coloured_labels_body_text  7.30 -> 43.29
                        form16-part-b                     3.74 -> 25.47
                        purchase-order                   18.44 -> 36.76
                        30_mixed_font_sizes_one_baseline_txtpos 7.13 -> 20.75
                        55_sidebar_box_beside_body       27.54 -> 38.49
                        brochure-3col-with-sidebar-box   21.73 -> 31.15
                        eq-integral-04                   58.77 -> 67.06
                        marksheet-subject-left-marks-right 30.59 -> 38.60
                        406_passport_mrz_page             8.30 -> 13.09
                        77_arabic_rtl_document           73.70 -> 78.47
                        350_question_paper               58.96 -> 62.64
                        343_air_waybill                   5.95 ->  8.70
                        journal-2col-with-footnotes      45.94 -> 47.79
                        332_bom_on_drawing               10.67 -> 11.44
                        gst-invoice-with-qr-code          9.99 -> 10.54
```

`regress.py --check` on the arm: **REFUSED**, 17 documents DEEPEN the debt and are not justified in
the commit. No document may get worse, so the arm cannot land whatever its net effect.

## 5. It is not a threshold problem — do not re-cut the pitch

The obvious next move is a tighter cut: keep the 11–13 twip pitches that produce the big wins and
drop the 40–92 twip ones that produce the losses. **That cut does not exist.** The pitch of the
paragraphs that changed, per document:

```
WORSE  46_chart          [10, 36, 40, 42, 47, 66]      BETTER  12_stamp_across_page_break  [11, 81]
WORSE  form16-part-b     [40]                          BETTER  legal-indian-court-03       [13]
WORSE  purchase-order    [40]                          BETTER  legal-pleading-us-02        [13]
WORSE  55_sidebar        [53]                          BETTER  checkbox-mixed-07           [13, 25]
WORSE  brochure-3col     [12, 40, 77]                  BETTER  28_value_overflows_cell     [12]
WORSE  eq-integral-04    [13, 18, 19, 48, 60, 63]      BETTER  eq-mixed-06                 [11, 13, 19, 23, 32, 48]
WORSE  marksheet         [77]                          BETTER  delivery-challan            [52, 55, 63]
WORSE  350_question      [9, 17]                       BETTER  table-of-contents           [13]
WORSE  343_air_waybill   [8]                           BETTER  78_mixed_english_devanagari [13]
```

`46_chart` regresses on a **10 twip** pitch; `343_air_waybill` on **8**; `350_question_paper` on
**9 and 17** — the same magnitudes that carry the biggest wins. Any cut that keeps `legal-indian`
keeps `46_chart`. On those documents LibreOffice's clamp is accidentally nearer to where the source
draws the text than the true pitch is, and no predicate on the pitch can tell them apart.

**An axis other than the pitch is needed.** The candidates, none of them measured yet:

* the fragment's **relationship to the paragraph above it** — a same-baseline continuation has a
  predecessor whose baseline is the same one; a tightly-leaded line does not. That is the
  distinction the construct is really about, and the engine has the PDF line it came from.
* the **run content**: a fragment that continues a line carries text with no leading tab and no
  paragraph mark of its own.
* `43_within_10pt_x` / `18_displacement` on the 15 — if the regression is displacement of ink rather
  than a page count, it is the shave that is wrong, not the unit.

## 6. What this run did NOT change

`app/` is back on `ee5a5b45773ee07f`, the corpus is reconverted on it, `benchmarks/gverify-lo/` and
`benchmarks/RANKING.csv` are back at HEAD, and `regress.py --check` prints PASS. The only thing this
run adds to the tree is this file, the patch, the attempt row and the report.

Refusal counts are unchanged by this run: **Google 15, LibreOffice 6.**

## 7. One more instrument fact, measured twice today

`p2w.py`'s pixel measurement is **deterministic across builds of the same engine**: the HEAD control
built from a reverted tree, converted fresh, and measured into a fresh `dist2` reproduced every
`share5` in the committed table exactly (0 rows differing). So a "the table moved" claim can be
attributed to a change by re-measuring the control on the same pod, and it costs about 25 minutes —
which is the price of an honest attribution on this class and is worth paying before a report says a
change is neutral.
