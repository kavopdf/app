# t16: the modal-edge test assumes a column with NO first-line indent - 2 documents close

**06 Dec 2026 · fixer slot 18:00 IST · measured with ConvertAll (the gate's own instrument) ·
NOT LANDED (the txt leg could not be regenerated inside the slot) · patch: TXT-T16-MODAL-EDGE-PROSE-06DEC-agent.patch**

## What t16 still fails on, and why (debug numbers, `-Dp2w.gdbg=1`)

Five documents fail `t16_columns` ("consecutive lines alternate between two PROSE columns"). Each one
abstains at a DIFFERENT guard - they are three mechanisms, not one:

| document | first guard that refuses | the number |
|:--|:--|:--|
| 68_journal_wide_table_spanning | `if (b instanceof Table) return natural` | page holds a spanning table |
| report-2col-table-spanning-both-columns | same | page holds a spanning table |
| 65_two_col_full_width_figure_caption | absolute floor | `rightLines=4` (a full-width figure eats the column) |
| magazine-2col-pullquote-spanning | modal-edge 0.8 | `best=6 of rightParas=10` = 0.60 |
| 315_gazette_notification | modal-edge 0.8 | `best=11 of rightParas=16` = 0.69 |

journal-2col-with-footnotes now REACHES the reorder (no abort print) - the landed column fix works there.

## The mechanism this attempt fixes

Both modal-edge failures are two-column pages whose right column is JUSTIFIED PROSE with a first-line
indent. The right column's left edge therefore moves by one indent step every paragraph, so no single
edge holds 80% of it. The 0.8 threshold was calibrated on `journal-2col-with-footnotes`, whose right
column has no indents: `best=14 of 16` = 0.875.

The edge test exists to separate a column (one margin) from a table (a cell per row). Running prose is
already the opposite of a table, so when `rightIsProse()` is true the test only needs to prove that
MOST of the right side shares a margin:

    float edgeFrac = rightIsProse(paras, gutter) ? 0.5f : 0.8f;

## Measured, ConvertAll, before vs after, 17 documents

The 17 = the 2 targets + the 5 other t16 documents + the 10 documents the 05 Dec attempt regressed.

    CHANGED, t16 FAIL -> PASS    magazine-2col-pullquote-spanning
    CHANGED, t16 FAIL -> PASS    315_gazette_notification
    UNCHANGED (byte-identical)   65, 68, report-2col (different guard, as tabulated above)
    UNCHANGED (byte-identical)   journal-2col, 66_two_col, 61_two_col_abstract, annual-review-2col,
                                 48_form, 63_three_column_brochure, 17_three_column_widths,
                                 legal-pleading-us-02, newspaper-2col, 54_two_column_body,
                                 09_stamp_font_not_embedded, 361_product_catalogue_grid

better = 2   same = 15   worse = 0   (structure failures among the 17: 6 -> 4)

## Why it is not landed

`regress.py --check` refuses: a TxtWriter change moves the .txt fingerprint, so the gate wants all 244
.txt regenerated with the new engine before it will pass ("REFUSED ... an unmeasured engine"). That is
`ConvertAll` over 244 PDFs, about 8-9 minutes, and the slot had 5. The patch is 62 lines and applies to
HEAD cleanly. **Next run: apply the patch, regenerate the corpus .txt, `regress.py --check`, commit.**

## INSTRUMENT ASYMMETRY - found while measuring this, and it invalidates one-document A/Bs

`ConvertOne` does NOT do what `ConvertAll` does. ConvertAll calls, before TxtWriter:

    PdfToWord.classifyHeadings(r);
    ReadingOrder.apply(r);

ConvertOne calls neither. Measured on 09_stamp_font_not_embedded, same engine, same PDF:
ConvertAll puts `FY 2024-25` on line 28, ConvertOne puts it on line 44 - a different document.

Consequence: the brief's own "measure one document end to end" step (ConvertOne) does not measure what
the corpus and the gate measure (ConvertAll). This attempt first read as 3 documents changed; on the
correct instrument it is 2, and 09_stamp was never touched. Fix ConvertOne to call the same two methods.
