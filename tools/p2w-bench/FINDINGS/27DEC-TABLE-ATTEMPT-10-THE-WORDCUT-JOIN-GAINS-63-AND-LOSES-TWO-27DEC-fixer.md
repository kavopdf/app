# 27 DEC — `defect-group-big:table` attempt 10/10: the adjacency-gated word-cut join gains
# 63_table_rows on 326 and costs 43_within_10pt_x + 47_margins — REVERTED, row SKIPPED at 10/10

**Run:** fixer, 27 Dec 13:1x-14:3x IST slot · **Row:** `defect-group-big:table` (9/10 -> 10/10,
now SKIPPED) · **Outcome: reverted** · engine back at `dc5072e4a11656a6` ·
`gverify.py --report`: google 28 of 244, libreoffice 75 of 244, refused 0 / 0 · snapshot 4 -> 3
frozen rows open.

## Where the 4x10 slab lattice was lost

FINDINGS/27DEC-TABLE-326-RULED-PASS-LOSES-THE-SLAB-LATTICE-27DEC-agent.md: the lattice IS found by
`findTables` (a complete 4-col x 10-row, 40-cell grid) and thrown away by the word-cut guard in
`tableFromCells` (`PdfToWord.java:9087`) which does `return null` for the whole table because three
label rows are one centred run straddling the rules at x=168 and x=228 ("T|ax before cess",
"Health an|d education ce|ss @ 4%", "T|otal tax payabl|e"). The two fragments TOUCH (gap 0.0 pt)
at all five pairs; every other document where the guard fires has its two cells 52.7-220 pt apart.

## The change

`PdfToWord.java` `tableFromCells`: the guard now gates on adjacency — when the two fragments
touch (`cellX[c+1] - cellR[c] <= 0.5 pt`) it JOINS them into the cell the run started in (and keeps
joining across a second rule), instead of dropping the table. A gap > 0.5 pt still `return null`.

## Measured — before and after

* Built engine `9f40c6306db5ccdb` (7 s), corpus converted 244/244 (1.8 min).
* `word/document.xml` moved on **3 of 244**: 041122-Account_Opening_Form, 326_itr_computation,
  Account_Opening_Form_Fillable_filled.
* Local `tablechecks`: 326 all five table checks pass (docx table 4x7 -> 4x10, the three rows read
  `Tax before cess | | | 1,82,100`, `Health and education cess @ 4% | | | 7,284`,
  `Total tax payable | | | 1,89,384`); 041122 and Fillable table-check sets unchanged.
* **Google** (release `p2w-tbl10-27dec`, `gcheck --suffix tbl10a`, 3 of 3 scored):

| document | HEAD | with the change | delta |
|---|---|---|---|
| 326_itr_computation | 45/47, fails 18_displacement, **63_table_rows** | 44/47, fails 18_displacement, **43_within_10pt_x**, **47_margins** | +63, -43, -47 = **-1** |
| 041122-Account_Opening_Form | 26/47 | 26/47 | identical set |
| Account_Opening_Form_Fillable_filled | 24/47 | 24/47 | identical set |

* **LibreOffice**: 326 43/47 (fails 18, 43, 47, 59_shape_anchor), 041122 29/47, Fillable 28/47 —
  same sets as HEAD.
* The three ruled rows the table gains push the sheet down: 326 gains the row check and loses two
  position checks. **No document gets worse** forbids the trade.

## Reverted

`git checkout -- PdfToWord.java` and the 6 Google/LibreOffice store records restored from HEAD,
engine rebuilt (`dc5072e4a11656a6`), corpus reconverted 244/244, `gverify.py --report` google 28 /
libreoffice 75 / refused 0 of 244.

## The row is closed

Attempt 10/10 recorded with `skip.py --attempt`: `defect-group-big:table` is **SKIPPED** (its kind's
limit). Snapshot: 68 frozen, **3 still open** — defect-group-big:column, :field, :font.

Also this run, Stage D: `gverify._record_current` now defers to the committed manifest when the
pod's build stamp does not certify the cache (commit fbf5ab041, test
`tools/p2w-bench/test_record_current_stale_build.py`).
