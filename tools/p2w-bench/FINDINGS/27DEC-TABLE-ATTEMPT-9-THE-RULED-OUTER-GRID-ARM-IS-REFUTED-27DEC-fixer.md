# 27 DEC — `defect-group-big:table` attempt 9/10: the "ruled outer grid wins over its unruled subset"
# arm is refuted — the ruled slab table is never built at all

**Run:** fixer, 27 Dec 13:1x-13:5x IST slot · **Row:** `defect-group-big:table` (8/10 -> 9/10) ·
**Outcome: reverted** · engine back at `dc5072e4a11656a6` · `gverify.py --report`: google 28 of 244,
libreoffice 75 of 244, refused 0 / 0.

## What the row still owed

`63_table_rows` failed on 6 of 244 Google records. Three are TRUE failures, measured in
FINDINGS/27DEC-TABLE-NEXT-ARM-AFTER-ATTEMPT-8-27DEC-agent.md §4: the emitted table's row set stops
short of the rows the page's rules enclose.

| document | page grid | docx table |
|---|---|---|
| 326_itr_computation | 4 cols x 10 rows | 4 cols x 7 rows |
| 314_tender_rfp_boq | 6 cols x 11 rows | 6 cols x 8 rows (+ a 2-col 3-row table) |
| itr-computation-with-slab-table | 2 cols x 11 rows | 2 cols x 9 rows |

## The arm

`PdfToWord.keepTables` (PdfToWord.java ~1464) drops any table that CONTAINS a smaller table
("a form drawn round everything can swallow a real table inside it ... the outer box is dropped").
On 326 the ruled pass reads the slab grid as a ruled 4x10 table and the row pass (whitespace) reads
the same region as an unruled 4x7 table; the inner one is inside the ruled one and smaller, so the
ruled table was dropped and the whitespace table kept.

Change: when the OUTER table is `ruled` and the inner one is not, keep the ruled grid and drop the
unruled subset (a.ruled && !b.ruled). 16 added lines in PdfToWord.java.

## Measured — before and after, full corpus

* Built engine `fad5a5e57bc2d9a2` (8 s), corpus converted 244/244 (1.8 min).
* `corpus-changed.py --list`: **5 of 244** `word/document.xml` moved — 40_devanagari_shaping_font,
  76_devanagari_table, Account_Opening_Form_Fillable_filled, script-devanagari-heavy-08,
  script-gujarati-04.
* `63_table_rows` failures: **6 -> 6**. 326, 314 and itr-computation-with-slab-table are UNCHANGED
  (tablechecks.measure on the new build: still 7 / 8 / 9 docx rows against 10 / 11 / 11 page rows).
* `TableDump` on 326 page 1 after the change: the same two tables — TBL#0 ruled 9x3 and TBL#1
  ruled=false 7x4. **No ruled table exists for the slab region at all**, so `keepTables` was never
  the drop point. The hypothesis is refuted.
* The 5 moved documents gain no table check locally (Account_Opening_Form_Fillable_filled still
  fails 62/63/65/66; the other four pass 62-66 before and after) and were not measured in Google,
  so they cannot be called safe.

## Reverted

`git checkout -- PdfToWord.java`, engine rebuilt (8 s, `dc5072e4a11656a6`), corpus reconverted
244/244, the 5 docxml hashes match `benchmarks/DOCX-HASHES.json` again, `gverify.py --report`
google 28 of 244 / libreoffice 75 of 244 / refused 0 of 244.

## What this leaves for attempt 10/10

The slab lattice on 326 is lost BEFORE `keepTables`: the ruled pass (`buildTables`) does not produce
a table for the y 253->393, x 28->438 grid the page draws. The next arm must find where the ruled
pass loses it (rule collection / grouping / the `solid` filter / `cellsFilled` / `rowSane`) — not
the keep loop.
