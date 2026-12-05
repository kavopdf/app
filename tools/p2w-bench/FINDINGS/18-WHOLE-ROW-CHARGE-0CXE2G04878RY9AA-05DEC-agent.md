<!-- REFUTED - DO NOT RETRY THIS. Verified 05 Dec 2026 by reading the sibling finding.
     Both arms were built and measured in Google Docs. Both lost. Nothing was committed to the engine.
     See: FINDINGS/18-WHOLE-ROW-CHARGE-REFUTED-IN-GOOGLE-05DEC-fixer.md
     This file stays for the record. The measurement above is why the work below is not to be redone. -->

# 18_displacement: the whole-row charge is the 27 Nov `w:before` rule, and it fires on half the cells

05 Dec 2026 · agent `0CXE2G04878RY9AAK6YWJEPM89` · MEASURED MECHANISM, **NO AFTER-STATE** · not landed

## The brief's hypothesis was the wrong block

The lead handed to this agent was "the whole row is charged with a Y offset rather than a per-line
one, on the `cellBaseY` / `rowTopPagePt` path". That block is **correct code** and is not the
defect:

* `DocxWriter.java:6848-6857` - `rowTopPagePt` is the row's own top edge in page coordinates.
* `DocxWriter.java:7060` - `cellBaseY = yOf(t, r, c)`, the page's measured baseline for this cell.
* `DocxWriter.java:7076-7078` and `:7222-7224` - `wantPt = cellBaseY - rowTopPagePt`, and
  `cellBeforeTw = round(wantPt - LINE_BASE*box)`. **Per line, per cell, from the page.**

## The defect is the rule that overwrites it

`DocxWriter.java:7200-7205` (numbering before this run's patch), introduced 27 Nov:

```java
int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
        && !rungToPitch && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
    cellBeforeTw = rowHeightTw - cellBoxTw;   // the row's whole height, into w:before
}
```

Its own comment states the intent: Google does not honour `w:trHeight` as a floor, so the cell is
given the row's height as `w:before` to stop the table ramping. It puts the baseline at the **foot
of the row regardless of where the page drew it**, and it fires even when `cellPlaced == true` -
even when `cellBaseY - rowTopPagePt` had just measured the correct baseline two blocks earlier.

## The charge, measured

An instrumented copy of the engine printed, for every emitted cell, `cellBaseY`, `rowTopPagePt`,
`w:before`, `w:line` and which branch placed it, then computed
`err = (before + 0.8*box)/20 - (cellBaseY - rowTopPagePt)`:

| | 24-document sample |
|:--|--:|
| table cells emitted | 1,806 |
| cells placed from the page's own baseline | 1,743 |
| cells the whole-row rule fired on | **892** |
| of those, \|err\| > 1.5 pt (the check's own floor) | **882** |

Per document, median / max \|err\| in pt: `price-list-2col-dense-right-aligned` 3.17/3.18 (245
cells), `bus-timetable-station-left-times-right` 3.16/3.19 (165), `362_price_list_dense`
1.60/2.30 (255), `74_balance_sheet_indented_subitems` 2.49/3.28, `71_invoice_space_aligned_no_rules`
2.34/3.08, `363_warranty_card` 2.21/2.68, `403_crossword_puzzle` 2.10/2.70, `302_radiology_report`
2.09/2.53, `16_right_aligned_amounts_txtpos` 1.90/3.68, `eway-bill` and `gst-invoice-3line-items`
1.74/2.11, `72_bank_statement_no_rules_right_amounts` 1.70/3.48. The check's tolerance is
`clamp(0.35*size, 1.5, 4.5)` pt, so a 1.6-3.2 pt median shift is at or past tolerance on its own.
12 of the 13 documents in the sample that fail `18_displacement` carry fired cells.

## The patch - written, NOT measured

Keeps the row's laid height identical (the shortfall is still paid as cell content, so Google still
lays the row at its height) but pays it **below** the baseline instead of above it. Cells whose
baseline the page did not measure keep the old form; multi-paragraph cells keep the old form.

```diff
@@ -7061,6 +7061,19 @@
                 boolean cellPlaced = false;
                 int cellBoxTw = cell.isEmpty() ? EMPTY_CELL_LINE_TW : rowLineTw;
                 int cellBeforeTw = 0;
+                int cellTailTw = 0;
@@ -7201,7 +7214,13 @@
                 int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
                 if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
                         && !rungToPitch && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
-                    cellBeforeTw = rowHeightTw - cellBoxTw;
+                    if (cellPlaced && t.parasAt(r, c).size() < 2) {
+                        cellTailTw = deficitTw;
+                    } else {
+                        cellBeforeTw = rowHeightTw - cellBoxTw;
+                    }
                 }
@@ -7343,7 +7362,20 @@
-                inner.append("</w:p></w:tc>");
+                inner.append("</w:p>");
+                if (cellTailTw > 0) {
+                    inner.append("<w:p><w:pPr><w:pStyle w:val=\"TableText\"/>")
+                            .append("<w:snapToGrid w:val=\"0\"/>")
+                            .append(spacing(0, cellTailTw, cellSz, autoCellBoxes(), false))
+                            .append("</w:pPr></w:p>");
+                }
+                inner.append("</w:tc>");
@@ -7351,7 +7383,7 @@
                 if (r == keepRows - 1) {
                     int lines = Math.max(1, cell.split("\n", -1).length);
                     lastRowContentTw = Math.max(lastRowContentTw,
-                            cellBeforeTw + lines * cellBoxTw);
+                            cellBeforeTw + lines * cellBoxTw + cellTailTw);
                 }
```

The full commented source of the patched `DocxWriter.java` was returned by the agent and is **not
in this repo**: it was produced in a separate sandbox and only the diff above survives here. Apply
the diff, do not look for a patched file.

## What would falsify it

A 244-document convert + score on the patched engine in which ANY document newly fails
`18_displacement`, or `26_text_overlap` / `t04_structure` moves, since the change writes an empty
paragraph into every affected cell.

## Why it is not landed

**No after-measurement exists on any document in any renderer.** By the charter an unmeasured
change goes in FINDINGS/, and this one did. The measurement it needs is the same 43-minute
`score-slice.py` loop that earns the `.docx` engine stamp, so the next run should do both in one
pass: apply this diff, convert, score, and if nothing gets worse the stamp and the patch land
together.

## A caveat on the agent's own BEFORE column, worth keeping

Its LibreOffice renders contradicted the committed Google store on three documents -
`341_shipping_manifest`, `342_packing_list`, `320_balance_sheet_statutory` all read 47/47 passing
`18_displacement` in soffice while `benchmarks/gverify/*.json` records all three as failing it.
That is the known LibreOffice-vs-Google gap: the local instrument cannot see the documents where
this defect actually lives. The probe's own numbers (892 cells, 1.6-3.2 pt) come from the engine's
declarations, not from a renderer, so they are renderer-independent; the pass/fail column is not.
