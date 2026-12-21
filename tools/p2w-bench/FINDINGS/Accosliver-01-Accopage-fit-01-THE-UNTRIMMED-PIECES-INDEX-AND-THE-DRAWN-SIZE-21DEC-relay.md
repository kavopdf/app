# The untrimmed `pieces` index writes the text column into the sliver

**Run:** relay, 21 Dec 2026, 15:34 IST. **Class:** `regression:Account_Opening_Form_Fillable_filled`
(row 1 of the pending list). **Attempt:** 4 of 5. **Outcome:** KEPT, commit `ec8a8f768`.

---

## 1. What was wrong

`PdfToWord.buildTables` (the ruled-table pass) builds six per-cell structures:

| structure | trimmed with `keep`? | line |
|---|---|---|
| `cells`, `faces`, `firstX`, `firstY`, `colours` | yes | `:9643-9662` |
| `colX` | yes, via `src = keep.get(c)` | `:9678-9684` |
| **`pieces`** (the `List<List<Line>>` per cell) | **no** | built `:9600-9611` |

`keep` is the list of columns that hold any text. After it is applied `cols` becomes
`keep.size()`, so `cc` indexes the **trimmed** grid - and `pieces.get(rr).get(cc)` still indexes the
**untrimmed** one. On a table that lost a column the two are one apart, and the paragraph copy

```java
List<Table.CellPara> cp = parasOfLines(pieces.get(rr).get(cc));   // :9713, before this commit
if (cp.size() >= 2) t.paras.get(rr).get(cc).addAll(cp);
```

writes the paragraphs of the cell to the LEFT into the cell on the right.

## 2. What it did to the two Account forms

`041122-Account_Opening_Form` page 7: the page frame gives a four-column grid
`[0.125, 22.802, 40.942, 572.723, 595.526]` (page width 595.526). Column 0 holds no text, so `keep`
drops it and `cols` becomes 3. Column 2 is the **456-twip** band between the form's own right border
(572.723) and the page frame - `(595.526 - 572.723) * 20 = 456.06` twips, which is exactly the
`w:tblGrid` and `w:tblInd` the writer emits. That cell received `pieces[.][2]`, the text column.

So the row's 271-character heading was written twice: once as the wide cell's welded string from
`cells`, and again as six 1 pt paragraphs in the sliver beside it. The PDF draws `Annexure-1` once.

Measured on `word/document.xml`, before and after this commit:

| document | `Annexure-1` occurrences | text chars |
|---|---:|---:|
| `benchmarks/gv-auto/041122-Account_Opening_Form.docx` (HEAD before) | 2 | 86,997 |
| `out/041122-Account_Opening_Form.docx` (this commit) | **1** | 84,050 |
| `benchmarks/gv-auto/Account_Opening_Form_Fillable_filled.docx` (before) | 2 | 87,125 |
| `out/Account_Opening_Form_Fillable_filled.docx` (this commit) | **1** | 84,178 |

Why the existing dedupe missed it: `Table.claimed` (`:372`) and the `inkWritten` guard
(`:1546-1585`) are glyph-identity sets that compare a **body line** against what a table wrote. Here
both copies are inside the same table (`t.rows` vs `t.paras`); nothing compares a cell against
another cell, and `parasOfLines` never consults `claimed`. `buildTables` never populates `t.claimed`
at all (only the rectangle pass `:8496` and the key/value pass `:9939` do).

## 3. The fix, and why it is this fix

```java
String own = cells[rr][cc];
if (own == null || own.trim().isEmpty()) continue;
```

A cell whose own welded text is blank takes no paragraphs. The test is exact, not a threshold:

* `cells[r][c]` is welded from `pieces[r][c]` in the same loop (`:9612-9614`), so a blank `cells`
  cell means an empty `pieces` list - a blank cell could not have contributed a paragraph anyway.
* Where no column was dropped, `keep` is the identity, the index is the same one, and the refusal
  costs nothing.
* Where a column WAS dropped, the write being refused is another column's text.

**This is not the 19 Dec trim.** `pieces.get(rr).get(keep.get(cc))` is the cause fixed outright, and
it measured **15 documents worse, 0 better** over 243
(`FINDINGS/THE-DUPLICATE-CELL-IS-AN-UNTRIMMED-PARAGRAPH-MODEL-19DEC-fixer.md` §5). This refuses only
the write a blank cell could not have made; the reachable set is 3 documents of 244.

## 4. The measurement

Engine `bd92cc904b0c3beb`, full corpus, 244 converted, 243 scored.

| | before | after |
|---|---|---|
| `.docx` bytes moved | - | **3 of 244**: both Account forms + `table-across-page-break-repeated-header` |
| LibreOffice page count | 9 / 9 / 3 | **9 / 9 / 3** - no page-count change |
| Google page count | 9 / 9 | **9 / 9** - no page-count change |
| LO checks, Fillable | 27/47 | **28/47** (`25_invisible_text` now passes) |
| LO checks, 041122 | 29/47 | 29/47 |
| LO checks, table-across-page-break | 45/47 | 45/47 |
| Google checks, Fillable | 24/47 | 24/47 (equal) |
| Google checks, 041122 | 26/47 | 26/47 (equal) |
| share@5px, any document | - | **no document worse**, 243 of 243 |
| `regress.py --check` | - | **PASS** |
| txt gate | - | **PASS** (244 vs 244, 0 worse) |

The Google leg was rendered through Drive on the new bytes (`gverify.py --collect`), not inherited.

## 5. What it did NOT fix, and what is left

* `62_table_columns`, `63_table_rows`, `66_table_cell_width`, `60_text_column_right_edge` still
  fail. The duplicate is gone; the sliver column is still there. Removing it is a different change:
  the 456-twip band exists because `right` is the **page frame** (`:9539`), not the form's border, so
  the grid legitimately has a column between the border and the frame. Clamping the region to its own
  borders (40.942 / 572.723) yields a one-column grid, which `:9641 if (keep.size() < 2) continue;`
  drops entirely and turns page 7 into prose - unmeasured across the 24 documents this pass can
  reach, so not done here.
* The 1 pt / 6.5 pt size defect is untouched: these pages write `1 Tf` with `6.5 0 0 6.5 Tm`, so the
  text is drawn at 6.5 pt and reported as 1 pt. `10_font_sizes` and `34a_span_size_match` still fail.
  Taking the size from the text matrix's scaleY fixed those checks on 21 Dec and pushed LibreOffice
  from 9 to 22 pages - a page-count refusal - because `DocxWriter`'s line pitch and page fit
  (`DocxWriter:1834-1890`, `w:line` of 1-8 twips) consume the run's size. **Any future attempt on
  this class must decouple the reported size from the line pitch before it measures.** A patch that
  adds a `drawn` size beside `g.size` without touching the fitter is in
  `/scratch/input/P2W-SIZE-FROM-TEXT-MATRIX.patch` from this run's sub-agent; it is **unbuilt and
  unmeasured**.

---

## 6. Attempt 5, same run: the drawn size decoupled from the geometry - REVERTED

The 14:41 attempt took the run's size from the text matrix's scaleY and changed `g.size`, which is
the size every layout number in the engine is built from. LibreOffice went 9 -> 22 pages.

So this run tried the decoupling instead: `Glyph.drawnPt` and `Table.drawnAt` carry the scaleY, and
`w:sz` is written from `drawn`, while `sizePt` - the line box, the pitch, the row height, the page
budget, the squeeze - stays exactly what it was. Nothing but `w:sz` and `w:szCs` reads `drawn`.

**Measured, engine `fc715097bbb4c1ce`, 3 of 244 `.docx` moved** (both Account forms and
`600_reviewed_invoice_with_annotations`):

| | before | after |
|---|---|---|
| `041122` LO checks | 29/47 | **30/47** - `10_font_sizes` and `34a_span_size_match` flip to passing |
| `041122` LO page count | 9 | **11** (`01_page_count` ok=false) |

**Reverted. A page-count refusal is forbidden.** The lesson is the useful part: the geometry was held
and the page count STILL moved, so **the renderer takes the line box from `w:sz`, not from the
`w:line` the writer emits** - the pitch is not pinned. `DocxWriter.spacing()` emits `w:line` only
when the value is > 0 (and `w:lineRule` with it); where it emits nothing, the renderer derives the
line height from the font size, and 6.5 pt of type in a 1 pt line is a taller line.

The next attempt on this class must, wherever `drawn != size`, also emit an **exact** line rule
computed from `size` - and measure `01_page_count` on `041122` before anything else, because that is
the check that decides whether the attempt may exist at all.
