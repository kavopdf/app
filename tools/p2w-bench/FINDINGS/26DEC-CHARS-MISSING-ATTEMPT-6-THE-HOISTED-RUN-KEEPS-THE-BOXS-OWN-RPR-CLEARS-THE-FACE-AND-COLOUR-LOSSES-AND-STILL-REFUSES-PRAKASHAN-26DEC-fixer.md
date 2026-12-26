# 26 DEC — `defect-group-big:chars-missing` attempt 6/10: the hoisted run keeps the box's own run properties (rPr), on top of attempt 5's variant A

26 Dec 2026, fixer (08:23 IST slot, second attempt of the run). Stage B, frozen row
`defect-group-big:chars-missing` (5/10 -> 6/10). Engine at HEAD `108b18688a15b3fc`; the arm's engine
`736f9da051a34265`.

## The arm

Attempt 5 (this slot, variant A, run 1's `4f82ace98bf65da7`) left one Google page-count refusal
(`Prakashan_Print_Fidelity_Handbook` 11 pages for 10) and FIVE documents losing a check. The agent
read `FINDINGS/26DEC-hoist-inplace-losses-agent.md` named the loss mechanism: `hoistTxbx()` built
the hoisted line with `new PdfToWord.Run(text, false, false, size)`, whose four-argument constructor
leaves `font=""` and `color=-1`, so `runXml()` wrote the hoisted run with `w:sz` and nothing else -
where the anchored box had written `w:rFonts`, `w:color`, `w:b`, `w:i`. That is `53_embedded_faces`
and `34b_span_colour_match` / `13_text_colours`.

This arm carries attempt 5's variant A unchanged (the 07 Dec ported hoist, `Ctx.inStamp`, the
in-place flush with `hoistTopY`/`flowTopPt`/`blockTop`, `&& !ctx.inHoist` on the four gap-cap anchor
branches) and adds **`hoistRuns(inner, size, b)`**: the box's own `<w:r>` elements are parsed back
out of `inner` (face from `w:rFonts/@w:ascii`, `w:b`, `w:i`, `w:color/@w:val`, `w:sz/@w:val`) and one
`PdfToWord.Run` is built per box run; the single synthetic run is kept as the fallback when the box
carries no parseable run.

Built (`build-engine.sh`, engine `736f9da051a34265`), corpus converted 244/244 (3.9 min),
`corpus-changed.py --record`: **32 of 244** `word/document.xml` moved - the same 32 as attempts 4
and 5.

## Measured, Google (primary), all 32 moved documents

release `p2w-hoist-rpr-26dec` (32 `.docx`), `gcheck.py --suffix hr26a` (12), `hr26b` (12), `hr26c`
(8) - **32 of 32 scored, 0 refused at collect**:

    20_numbered_list_separate_column_txtpos   36 -> 42/42  CLEAN  +04,17,18,23,44,45
    323_credit_card_statement                 36 -> 42     +13,23,25,43,47,60
    322_mutual_fund_factsheet                 35 -> 40     +23,25,43,47,60
    66_two_col_footnotes_bottom               35 -> 40     +04,13,17,44,45,60   -23
    gst-invoice-horizontal-rules-only         32 -> 38     +04,13,17,43,44,47,60 -26
    magazine-2col-pullquote-spanning          33 -> 38     +04,10,13,17,44,45    -47
    69_two_col_legal_numbered_clauses         31 -> 36     +10,13,43,44,47,60    -26
    330_cad_drawing_sheet                     43 -> 45     +04,45
    65_two_col_full_width_figure_caption      34 -> 36     +13,17,44,60          -23,-26
    311_fir_police_form                       42 -> 44     +23,45
    policy-2col-spanning-section-heading      32 -> 34     +10,44
    80_gstin_pan_cin_ifsc_table               35 -> 37     +44,45
    400_comic_page_speech_bubbles             35 -> 36     +10,13,17            -26,-47
    331_pid_diagram                           33 -> 34     +10
    eq-matrix-05                              31 -> 30                           -26
    legal-lineno-table-04                     39 -> 39     (loss gone: was -53 under attempt 5)
    Account_Opening_Form_Fillable_filled      24 -> 24     (loss gone: was -13,-34b under attempt 5)
    Prakashan_Print_Fidelity_Handbook         29 -> REFUSED  11 pages for 10
    (12 further documents unchanged: 041122 26, 05_round 37, 305 39, 312 37, 318 40, 352 37,
     353 42, 371 36, 60 39, academic-paper 38, admit-card 42, eq-inline-01 32, legal-pleading 39,
     newspaper 39)

**The rPr fix does what the agent read predicted:** `53_embedded_faces` is lost on 0 documents
(attempt 5 lost it on 4), `34b_span_colour_match` on 0 (attempt 5 lost it on 3),
`13_text_colours` is GAINED on 6 documents and lost on 0, and the clean count on the arm is
28 -> 29. `legal-lineno-table-04` and `Account_Opening_Form_Fillable_filled` no longer lose.

**And the arm still cannot land:** Google refused 0 -> 1 (`Prakashan_Print_Fidelity_Handbook`,
11 pages for 10 - the refusal attempt 5 variant A already had and that the rPr change does not
touch), and **seven documents still lose a check** - 400, 65, 66, 69, eq-matrix-05, gst-invoice,
magazine - every one of them on `26_text_overlap` or `23_line_pitch` (or both). That is the second
half of the agent read's verdict: a hoisted line now occupies flow height and nothing checks it
against the line above; the only collision test that exists re-anchors the line back into a
`wps:txbx`, which is the construct the hoist removes.

`regress.py --check` would refuse on the first of those losses. **Reverted.**

## What it leaves for the next attempt

The two remaining blockers are now separated and each has a named owner:

1. **the refusal** - the agent read `FINDINGS/26DEC-hoist-inplace-refusal-discriminator-agent.md`
   measured the separator: `Prakashan` ends **+975 tw (+48.8 pt) over its sheet on page 10**, the
   next worst of the other 31 is **+6 tw**, and every gainer finishes at or under its budget. So a
   page-slack guard on the hoist is the arm that can clear it.
2. **the 7 overlap/pitch losses** - a collision guard at the in-place flush in `pageBody`
   (`DocxWriter.java`, before `emitBlock`), the one place the hoisted line is written with a
   positive pitch.

Neither is a dose and neither is the arm this run has already spent.

## State after the revert

`DocxWriter.java` back to HEAD, engine rebuilt at `108b18688a15b3fc`, corpus reconverted 244/244,
`corpus-changed.py --record`: 0 changed; the 32 Google records restored from HEAD
(`git checkout -- benchmarks/`); `regress.py --check` PASS. Row
`defect-group-big:chars-missing`, **attempt 6/10**, outcome `reverted`.
