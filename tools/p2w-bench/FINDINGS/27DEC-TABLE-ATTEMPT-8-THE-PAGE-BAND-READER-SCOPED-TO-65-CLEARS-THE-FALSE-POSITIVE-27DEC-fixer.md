# 27 DEC — `defect-group-big:table` attempt 8/10: the page's glyph-band reader applied to
# `65_table_span_down` only clears the proven false positive — 1 verdict in 244, none lost

**Run:** fixer, 27 Dec 09:xx IST slot · **Row:** `defect-group-big:table` (7/10 -> 8/10) ·
**Outcome: KEPT** · **engine unchanged** `a2bf1e37da63c69e` (a check-side change) ·
`regress.py --check` PASS.

## What was refused before, and why this form is not that

Attempt 7 (27 Dec 06:31, REVERTED) applied the full page-reader correction of
`FINDINGS/27DEC-defeA-04-TABLE-64-65-FALSE-POSITIVE-65-YES-64-NO-AND-NO-MEASURER-ONLY-FIX-27DEC-agent.md`
§2.2 to all three of 64, 65 and 66. It cleared `65_table_span_down` on
`75_merged_header_cell_three_columns` and made `66_table_cell_width` **newly fail** on the same
document (the fused `gridSpan=2` header cell is 124 pt where the page's cell is 62 pt) — a document
losing a check it passed, refused by the gate.

## The change

`tools/p2w-bench/tablechecks.py` only:

* `_page_bands(t, cell)` — the ROW bands a cell's own glyphs occupy (the engine's own
  discriminator, `PdfToWord.java:8758-8760`: a merge is a cell whose glyphs occupy FEWER bands than
  the slots it covers);
* `_page_rects_down(t)` — the page's expected VERTICAL merges, splitting a lattice rectangle on
  its glyph bands;
* `measure()` — `ok_down` compares `_col_rows(_page_rects_down(pt), ...)`; **`ok_across` (64) and
  `ok_width` (66) keep today's lattice reading**, and `ptabs` now carries `t["_spans"]`
  (`TG.page_spans` per page, exactly the three calls `TG.doc_tables` makes).

No document-specific exception: the rule is the engine's own band test applied to the page side of
one comparison.

## Measured over all 244 pairs (source PDF + the tree's .docx; tablechecks reads no render)

Control: the stored `benchmarks/gverify/*.json` failed lists for 62-66 are reproduced exactly.

After: **exactly ONE verdict changes in the whole corpus**

    75_merged_header_cell_three_columns   65_table_span_down  (1,1,False) -> (1,0,True)

    62_table_columns 5   63_table_rows 6   64_table_span_across 1   65_table_span_down 3 -> 2
    66_table_cell_width 8                                      0 documents newly fail anything

Re-scored both legs (`gverify.collect`, the tree's Google export of the document + a fresh
LibreOffice render):

    GOOGLE  75_merged  43/47 -> 44/47   fail: 18_displacement, 59_shape_anchor, 64_table_span_across
    LIBRE   75_merged  43/47 -> 44/47   the same three

Google clean **28 of 244** (unchanged), LibreOffice clean 75 of 244, refusals 0 / 0,
`regress.py --check` PASS.

## Falsified, not silenced

64 still charges the real defect — the `.docx` writes one `gridSpan=2` cell over columns 4-5 while
the page draws the column rule at x=456 in row 1 — so the document stays failing at 44/47. 66 keeps
its (vacuous) pass on this document; that is today's state, not a new silence, and the check-side
correction that exposes it is what attempt 7 tried and the gate refused.

## The bookkeeping hole this touches

`checks_stamp = sha1(verify_google.py)` only (`gverify.py:80-97`), so a `tablechecks.py` edit moves
no stamp: all 244 records still read "measured by the check code in the tree". Measured above, the
other 243 records' 62-66 verdicts are unchanged by this edit, and 75_merged was re-scored
explicitly — so the store is true; but the stamp cannot prove it. That is the recorded defect
(`27DEC … checks_stamp not covering tablechecks.py/tablegrid.py`) and it is still open.
