# 24 DEC — `defect-group:colour` attempt 2 of 6: the flow-text arm with the shape kept — refuted on LibreOffice

**Stage B, frozen row `defect-group:colour` (1 -> 2 of 6).** Engine in the tree before and after:
`f909929be1cbc03c`. Reverted; `regress.py --check` PASS.

## What attempt 1 left, and what this attempt changed

Attempt 1 (24 Dec 09:38, `FINDINGS/defect-group-colour-24DEC-FLOWBOX-ARM-CLEARS-ONE-DOCUMENT-AND-LOSES-ONE-LO-CHECK-24DEC-fixer.md`)
gated `anchorBox()` to `flowFromBox()` under `-Dp2w.flowBox`: Google gained one clean document
(`20_numbered_list_separate_column_txtpos` 36/42 -> 42/42), no Google regression, and it was refused
on ONE LibreOffice check — `admit-card` 46/47 -> 45/47, `59_shape_anchor` newly failing, because 4 of
its 14 anchored boxes stopped being shapes.

This attempt kept the shape: under `-Dp2w.flowBoxShape` the arm ALSO writes an empty anchored box
(`inner = "<w:p/>"`) at the same geometry, so a renderer that counts anchored shapes still sees one.
Both properties are gates; no property = no byte.

```java
if (System.getProperty("p2w.flowBox") != null && !b.text().trim().isEmpty()
        && !Boolean.TRUE.equals(FLOWBOX_IN.get())) {
    FLOWBOX_IN.set(Boolean.TRUE);
    try { flowFromBox(sb, p, b, ctx); } finally { FLOWBOX_IN.remove(); }
    if (System.getProperty("p2w.flowBoxShape") != null)
        anchor(sb, ctx, b.x, b.y - ASCENT * b.size, wPt, hPt, "<w:p/>", 0f, -1, 0.6f);
    return;
}
```

## The recursion the property gate hides — measured

`flowFromBox()` calls `anchorBox()` in three places, so a naive gate recurses:
with the gate alone, **23 of 244 documents die with `StackOverflowError`** (e.g. `353_admit_card`,
`041122-Account_Opening_Form`, `eq-inline-01`). The `ThreadLocal<Boolean> FLOWBOX_IN` guard is what
makes the arm convertible at all. That is a fact about the construct, not about this document.

## Measured

* Built (javac, 8 s). Corpus converted 244/244 with `P2W_PROPS='-Dp2w.flowBox=1 -Dp2w.flowBoxShape=1'`
  (`variant-convert.py`, 3.5 min, 0 failed).
* `word/document.xml` sha256 against HEAD: **44 of 244 moved**, 200 byte-identical. Attempt 1 reported
  **5**. Same construct, 9x the blast radius — so what attempt 1's gate actually fired on is not what
  its finding describes; the finding's "5 of 244" must not be quoted again without re-measuring it.
* LibreOffice measured on **all 44** (soffice render of the arm .docx, `verify_google.py --docx` the
  arm build, failed list compared with `benchmarks/gverify-lo`):

| | count | documents |
|---|---:|---|
| gained a check | 10 | 322_mutual_fund_factsheet, 323_credit_card_statement, 600_reviewed_invoice_with_annotations, 65_two_col_full_width_figure_caption, 66_two_col_footnotes_bottom, 69_two_col_legal_numbered_clauses, academic-paper-ieee-2col-abstract, gst-invoice-horizontal-rules-only, legal-lineno-table-04, script-mixed-indian-07 |
| **lost a check** | **12** | see below |

The 12 that got worse:

    311_fir_police_form                        18_displacement
    330_cad_drawing_sheet                      59_shape_anchor
    400_comic_page_speech_bubbles              18_displacement
    66_two_col_footnotes_bottom                23_line_pitch
    80_gstin_pan_cin_ifsc_table                17_matched_runs, 23_line_pitch, 59_shape_anchor
    admit-card                                 59_shape_anchor  (45/47 - the empty anchor did NOT restore it)
    gst-invoice-horizontal-rules-only          23_line_pitch
    legal-lineno-table-04                      18_displacement, 26_text_overlap, 59_shape_anchor
    magazine-2col-pullquote-spanning           01_page_count + 17_matched_runs, 39_image_position,
                                               44_header_footer, 55_orientation_mix
    policy-2col-spanning-section-heading       26_text_overlap
    script-kannada-05                          26_text_overlap
    script-mixed-indian-07                     26_text_overlap

`magazine-2col-pullquote-spanning` losing `01_page_count` in LibreOffice is a page-count move on the
secondary gate — a document that was not refused becomes refused. Google was not measured: the arm is
already refused on the LO leg and a change that makes 12 documents worse cannot land.

## What this settles about the row

* **The shape-keeping idea is dead.** An empty anchored box at the same geometry does not restore
  `59_shape_anchor` on `admit-card` (still 45/47), and it is not even the only loss: 12 documents move
  wrong. The arm is refuted for a second and independent reason.
* **The flow-text construct is wider than attempt 1 measured.** 44 documents, not 5. Anything built on
  it must be measured on 44, not on 5.
* **The recursion is part of the construct.** Any future `anchorBox -> flowFromBox` gate needs the
  `FLOWBOX_IN` guard or it is not a candidate at all (23 documents will not convert).
* The row's own mechanism is still `anchorAt()`/`frameOf()` (attempt 1's finding): 1 of the 34
  Google-only `13_text_colours` failures goes through `anchorBox`. 4 of 6 attempts remain.
