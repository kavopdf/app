# 27 DEC — `defect-group-big:font` attempt 4/10: a single-paragraph table cell written
# ONE RUN PER SIZE clears `10_font_sizes` on script-devanagari-heavy-08 and gains two more checks

**Run:** fixer, 27 Dec 09:xx IST slot · **Row:** `defect-group-big:font` (3/10 -> 4/10) ·
**Outcome: KEPT** · engine `a2bf1e37da63c69e` -> `dc5072e4a11656a6` ·
`regress.py --check` PASS · txt gate PASS.

## What was wrong

A table cell's string is written as ONE `<w:r>` at the cell's own size (`cellSz` = the largest
glyph in the cell, `PdfToWord.sizeOf`). A cell the page drew in more than one size therefore lost
every size but the largest.

The measured instance is `script-devanagari-heavy-08`: its conjunct table (7x3, ruled) draws the
six `" + "` separators at **10.5 pt** inside 11 pt cells, and the heading line draws one bold
`", "` at **19.0 pt** inside an 11 pt line. The source size set is
`{9.0, 10.5, 11.0, 11.5, 19.0}`; the `.docx` carried `w:sz` 22 only, so the Google export saw
`{9.0, 11.0, 11.5}` = 3 of 5 against the check's `max(1, int(5*0.8)) = 4` floor.

`FINDINGS/defe10_font_sizes-01-27DEC-...-agent.md` (the 27 Dec sub-agent read) named the
single-paragraph cell path as the one untried size lever and measured the renderer-owned seven as
out of reach. Its blast-radius estimate (111 of 242 documents) was a baseline-row census, not the
cell path: measured here, the change touches **5 of 244** documents.

## The change (engine, 2 files)

* `PdfToWord.java`
  * `Table.CellSpan` — a piece of one cell's text with its own size; `Table.cellSpans` — the
    per-cell size-runs, empty for every cell the page drew in one size (the model stays out of
    the way of the rest of the corpus, as `paras` does).
  * `sizeSpansOf(List<Glyph>, String)` (single-line cells of the ruled-grid path) and
    `sizeSpansOfGlyphs(List<Glyph>, String)` (the `glyphText` walk of the intersection path):
    both walk the glyphs with the SAME gap/word-boundary rules the existing text builders use,
    cut a piece where `g.size` changes, and **return null unless the pieces join to the cell's
    own text exactly and `logicalOrder` leaves that text alone**. A split that could reorder or
    lose a character is refused: a missing size is a defect, a missing character is the product.
  * filled in the intersection/lattice table path and the ruled-grid path.
* `DocxWriter.java` — the single-paragraph cell emits one `<w:r>` per span when `spansAt(r, c)`
  has more than one size, each with the cell's own rFonts/b/i/colour and its own `w:sz`. A cell
  the tick pass altered (`cell != row.get(c)`) keeps the single run.

## Measured, before and after

Control: the tree's `.docx` at HEAD reproduced the stored `docxml` hashes of all 244 documents.
After the build: **5 of 244** `word/document.xml` moved —
`Account_Opening_Form_Fillable_filled`, `40_devanagari_shaping_font`, `76_devanagari_table`,
`script-gujarati-04`, `script-devanagari-heavy-08`.

Google (release `p2w-fontspan-dc5072-27dec`, suffix `fontspan27`, `gcheck.py`, 5 of 5 measured) and
LibreOffice (`gverify.py --lo-stale`, 244 of 244 re-measured on the new engine):

| document | GOOGLE before -> after | gained | LIBRE before -> after | gained |
|---|---|---|---|---|
| script-devanagari-heavy-08 | 40/47 -> **41/47** | 10_font_sizes | 44/47 -> **45/47** | 10_font_sizes |
| 40_devanagari_shaping_font | 43/47 -> **45/47** | 17_matched_runs, 38_list_markers | 42/47 -> **45/47** | 17_matched_runs, 38_list_markers, 59_shape_anchor |
| 76_devanagari_table | 44/47 -> **45/47** | 17_matched_runs | 44/47 -> **46/47** | 34a_span_size_match, 47_margins |
| script-gujarati-04 | 37/47 -> 37/47 | — | 45/47 -> **46/47** | 47_margins |
| Account_Opening_Form_Fillable_filled | 24/47 -> 24/47 | — | 28/47 -> 28/47 | — |

* **0 documents lost a check** in either renderer (name-set diff on all 5).
* `10_font_sizes` failures in Google **10 -> 9** of 244.
* Google clean **28 of 244** (unchanged), LibreOffice clean **75 of 244** (unchanged),
  refusals **0 / 0**.
* `regress.py --check` PASS; txt gate PASS (244 documents, 0 worse, 2 improved).

## Falsified, not silenced

The heading line's 19.0 pt `", "` is still flattened (a flow line whose `runsOf` rebuild does not
reproduce `line.text` falls back to one run at `line.size`); this attempt does not touch it, and
`script-devanagari-heavy-08` still fails 6 checks (04_chars_missing, 17_matched_runs,
18_displacement, 23_line_pitch, 47_margins, 59_shape_anchor) — no document becomes clean.

## Bookkeeping

* `corpus-changed.py --record` wrote the 5-document changed list; `regress.py --stamp` stamped the
  table on `dc5072e4a11656a6`; the LibreOffice store was re-measured 244 of 244 on that engine
  (`gverify.py --lo-stale`), so `lo-leg` is no longer stale.
* `defect-group-big:font` is still open: 4 of 10 attempts.
