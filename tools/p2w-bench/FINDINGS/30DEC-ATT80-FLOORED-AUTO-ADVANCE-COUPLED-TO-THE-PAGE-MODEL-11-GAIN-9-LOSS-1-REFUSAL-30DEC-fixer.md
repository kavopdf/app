# ATTEMPT 80 — the floored auto line's advance, coupled to the page model: 11 gained, 9 lost, 1 page-count refusal. REVERTED.

**Run:** fixer, 30 Dec 2026 (slot claimed 15:28). **Row worked:** `18_displacement`.
**Engine at start and at end:** `617f6a1e08ffe11c`. **Engine of the arm:** `345d3b6b9574bce3`.
**Nothing landed.**

---

## 1. What was changed

Two edits, coupled. The write and the model.

1. `DocxWriter.spacing()`, the floored branch (`if (b < 0)`):

       long pitchTw = (long) beforeTw + lineTw;
       lineOut = (int) Math.max(1L, Math.round(pitchTw * 240.0 / Math.max(1.0, (double) boxTw)));

   instead of `lineOut = (int) Math.max(1L, (long) beforeTw + lineTw)`. Under `lineRule="auto"`
   a reader advances `line/240` of its own line box, so the old value - the pitch in twips -
   only lays the pitch when the reader's box is exactly 240 tw. Measured on
   `53_single_space_body_15_headings`: 10 pt body, pitch 9.98 pt, `w:line="200"` -> the reader
   lays 200/240 x 11.5 = 9.58 pt, 0.40 pt a line, 4.8 pt by the foot of the page, which is the
   whole of its `18_displacement` tail (worst 4.83, n_out 7, budget 2).

2. `pageSpacingTw(xml) = spacingTw(xml) + autoFloorAdvanceTw(xml)` at the ten `spacingTw(pg)`
   call sites. `autoFloorAdvanceTw` sums `round(line*boxTw/240) - line` over top-level
   paragraphs that are `lineRule="auto"`, `w:line` < 240, single size, and not the widget
   construct. It charges what the reader lays, so the model and the reader agree to a twip and
   the correction does not move `writtenTw` - the 20 Dec attempt
   (`20DEC-FLOORSOLVE-...`) failed on exactly that cascade.

Both halves are needed: the write alone changes the page sum and re-picks the squeeze factor
(that is the 20 Dec 51-better / 14-worse result), the model alone would charge a line nobody
writes.

## 2. What it measured

Engine `345d3b6b9574bce3`, 244/244 converted (4.3 min), **78 of 244 `word/document.xml` moved**,
**all 78 measured in Google** (release `p2w-att80-flooradv-30dec`, suffix `att80flooradv30decA`,
three `gcheck` calls plus two re-measured).

    Google, 78 moved documents, old record vs new:
      same        57
      gained      11
      LOST         9
      REFUSED      1   Prakashan_Print_Fidelity_Handbook  10 -> 11 pages

GAINS: `53_single_space_body_15_headings` became CLEAN (+1 clean), `26_text_overlap` x6
(406_passport_mrz_page, 67_two_col_with_sidebar, 71_invoice_space_aligned_no_rules,
academic-paper-ieee-2col-abstract, delivery-challan, gst-invoice-with-qr-code),
`59_shape_anchor` x3 (361_product_catalogue_grid, form16-part-b), `17_matched_runs`
(46_chart_coloured_labels_body_text).

LOSSES: `70_magazine_drop_cap_photo_caption` LOST its clean status (`18_displacement`);
`59_shape_anchor` x3 (312_affidavit_stamp_paper, 374_org_chart, 390_wide_data_appendix);
`61_blank_not_filled` (Account_Opening_Form_Fillable_filled); `46_text_crossing_rule`
(eq-mixed-06); `26_text_overlap` (newspaper-2col-fullwidth-headline); `47_margins`
(payslip-label-left-amount-right); `25_invisible_text` (script-tamil-01).

**Clean count unchanged at 40** - one document gained, one lost.

## 3. Why it could not be narrowed

The losers and the winners do not separate on any feature read off the document
(floored-paragraph count, total delta in twips, sizes):

    LOST  delta  -483 (41 paras), -124 (54), -90 (1), -88 (2), +7 (3), +24 (25), +48 (1), +211 (1), +827 (3)
    GAIN  delta  -655 (9), -320 (8), -285 (9), -280 (6), -99 (2), -96 (2), -81 (9), -56 (1), -55 (1), 0 (0)

Both signs in both sets; both many-paragraph and one-paragraph documents in both sets.
`67_two_col_with_sidebar` and `315_gazette_notification` gained/moved with **zero** floored
paragraphs - the change reaches them through the page sum and the squeeze decision, not through
a line it solved.

## 4. What was done

Reverted in the same run: `DocxWriter.java` restored, engine `617f6a1e08ffe11c` rebuilt,
244/244 reconverted, `docx-moved.py` 0 of 244 differ from HEAD, `benchmarks/gverify` and
`benchmarks/gverify-lo` restored from git, `regress.py --check` PASS.
Google clean 40 of 244, LO 76 of 244, refused 0/0.

## 5. What would overturn this

The construct is right about the mechanism and wrong about the blast radius: it solves the
advance for 67 documents and buys 11 checks for 9. A form that confines it to a page whose
floored lines are a MAJORITY of the page's height (53: 9 of 14 lines; the losers with a
positive delta are single-line pages) is the untested narrowing - not measured this run, so it
is a hypothesis, not a result.
