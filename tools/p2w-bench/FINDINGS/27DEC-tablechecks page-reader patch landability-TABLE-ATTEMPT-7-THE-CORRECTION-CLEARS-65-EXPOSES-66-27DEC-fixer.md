# 27 DEC — `defect-group-big:table` attempt 7/10: the page-reader correction clears 65 and
# exposes 66, and the gate could not see the swap

**Run:** fixer, 27 Dec 06:17 IST slot · **Row:** `defect-group-big:table` (6/10 -> 7/10) ·
**Outcome: REVERTED** · engine unchanged `a2bf1e37da63c69e` (a check-side change, no .docx byte
moved).

## What was tried

The correction proposed in
`FINDINGS/27DEC-defeA-04-TABLE-64-65-FALSE-POSITIVE-65-YES-64-NO-AND-NO-MEASURER-ONLY-FIX-27DEC-agent.md`
§2.2, applied to `tools/p2w-bench/tablechecks.py`: `_walls` / `_cut` / `_page_bands` / a rewritten
`_page_rects`, and `measure()` reading `page_spans` per page so a lattice rectangle's bounding box
is cut on any rule the page draws inside it. (Its hunk-2 header in the md reads
`@@ -158,7 +255,14 @@`; the body is 6 old / 13 new lines, so the hunk applies as `@@ -158,6 +255,13 @@`.)

## The measurement (mine, 244 pairs, source PDF + the tree's .docx)

`tablechecks.checks_for` reads no render — only the source PDF and the .docx — so all 244 pairs
were re-scored locally, `/scratch/work/p2w/corpus` against `/scratch/work/p2w/out`.

**Control, before the patch:** the stored `benchmarks/gverify/*.json` failed lists for 62-66 are
reproduced exactly on all 244 documents, **0 mismatches**:

    62_table_columns 5   63_table_rows 6   64_table_span_across 1   65_table_span_down 3   66_table_cell_width 8

**After the patch:** exactly **2 verdicts change, on 1 document**, and nothing else in the corpus
moves:

    ('75_merged_header_cell_three_columns', '65_table_span_down', [1,1,False], [1,0,True])
    ('75_merged_header_cell_three_columns', '66_table_cell_width', [1,0,True], [1,1,False])

    62:5  63:6  64:1  65:2  66:9        failed set 64,65 -> 64,66 at the same 43/47

## Why it was reverted

The patch clears a proven false positive (65) only by making a check that PASSED (66) newly fail
on the same document. The ink says 66 is right to fail: the .docx writes one `gridSpan=2` cell
over columns 4-5 while the page draws the column rule at x=456 across row 1, so today's 66 pass is
a vacuous pass over the fused bounding box `(0,4)-(2,5)`. The document's count is 43/47 before and
after; the swap is a name change, not a gain, and no document becomes clean from it (all 15
documents that fail 62-66 also fail `18_displacement`). `regress.py --check`'s rule is that a
document does not newly fail a check it passed.

## The two holes this measured, and the one fixed this run

1. **FIXED — the lost-check-name clause was scoped to `HEAD_STALE`.** `regress.py` line 1827 read
   `for _d in sorted(HEAD_STALE):`, and a document whose `word/document.xml` did not move is not in
   `HEAD_STALE` — so the 65 -> 66 swap on an unmoved document would have passed the gate
   (count clause 43 -> 43 is silent, name clause never visited the row). The loop is now every
   document present on both sides; the `checks_stamp` guard inside it still keeps a re-score under
   a different check code from reading as a loss. Measured: with the swap written into the working
   tree, `regress.py --check` now prints REFUSED ("1 document(s) newly fail Google check(s) the
   committed verdict passed"); with the tree clean it prints PASS.
2. **RECORDED, NOT FIXED — `checks_stamp` does not cover the check modules.** `gverify._checks_now()`
   is `sha1(verify_google.py)` only, while `verify_google.py:5202` imports `tablechecks` (which
   imports `tablegrid`) for checks 62-66. A change to `tablechecks.py` therefore leaves all 244
   records reading "current" against a check code that produced different verdicts. Fixing it
   changes the stamp for all 244 and needs a full Google re-measure; it is left for a run that can
   take that re-measure.

**Row state:** `defect-group-big:table` 7/10, 3 attempts left. Attempts 1-7 have not moved the
row's own checks on any document.
