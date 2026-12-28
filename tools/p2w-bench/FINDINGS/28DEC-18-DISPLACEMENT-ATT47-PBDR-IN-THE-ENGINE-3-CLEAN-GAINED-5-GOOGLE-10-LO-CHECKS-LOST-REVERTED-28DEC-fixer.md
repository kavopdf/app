# 18_displacement attempt 47 — arm15 as paragraph-level `w:pBdr` in the engine: 3 documents became clean in Google, 5 lost a Google check, 10 lost an LO check. REVERTED.

**28 Dec 2026 · fixer slot `:50` · Stage C (snapshot CLEAR, Google refused 0 of 244, LO refused 0 of 244;
Google clean 30 of 244, LibreOffice clean 77 of 244 at the start of the run) · engine in the tree at the
start `d18f7d0f42813e8d`, the arm built `db44bafbbeaece29` · REVERTED**

## What was built

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, the table writer:

* `boolean insideHPBdr = sideDrawn[4] && sideSz[4] > 0;` (the table's `insideH` is DRAWN).
* every cell's **last** paragraph in every row but the last gets
  `<w:pBdr><w:bottom w:val="single" w:sz="4" w:space="0" w:color="9B9B9B"/></w:pBdr>`
  — written right after `<w:pStyle w:val="TableText"/>` in the cell's `w:pPr` (the single-paragraph
  path at the cell writer, and the `cellParaXml` path for a cell with several paragraphs).
* **`insideH` is LEFT DRAWN.** Attempt 46 (`28DEC-ARM15-IN-THE-ENGINE-AS-TC-BORDERS-IS-INERT-ON-ALL-82`)
  measured the `w:tcBorders` form inert on all 82; a sub-agent this run
  (`SHAPE-ANCHOR-ARM15-28DEC-agent.md`) measured that the `59_shape_anchor` loss on
  `402_calendar_month_grid` comes from DELETING `insideH` (the six per-row rule faces merge into one
  and the anchor box then coincides with the source band). So the arm kept the table rule.

Built `db44bafbbeaece29`; corpus 244/244 reconverted (`corpus-convert.py --ensure`, 1.0 min);
**88 of 244 `word/document.xml` moved** (`docx-moved.py`) — the 82 drawn-`insideH` documents plus 6
ruled-table documents whose `insideH` the writer also draws.

## Measured — Google, release `p2w-att47-28dec`, suffix `att47p`, all 88 moved documents

`gcheck.py --tag p2w-att47-28dec --suffix att47p --stems-from <chunk> --jobs 4`, 8 chunks,
88 of 88 scored, 0 refused.

| | HEAD `d18f7d0f42813e8d` | arm `db44bafbbeaece29` |
|---|---:|---:|
| clean in Google, the 88 moved documents | 0 | **3** |
| documents gaining a check | - | 4 |
| documents losing a check | - | **5** |
| `18_displacement` cleared | - | 3 of 88 |
| Google clean, whole corpus | 30 of 244 | **33 of 244** |

Gains (Google):

    324_loan_amortisation_schedule   cleared 18_displacement, 23_line_pitch, 25_invisible_text, 44_header_footer -> CLEAN
    76_devanagari_table              cleared 18_displacement, 23_line_pitch -> CLEAN
    script-devanagari-heavy-08       cleared 04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch, 47_margins, 59_shape_anchor -> CLEAN
    script-gujarati-04               cleared 25_invisible_text

Losses (Google) — every one a NEW failing check on a document that was not clean:

    402_calendar_month_grid          newly fails 59_shape_anchor
    purchase-order                   newly fails 59_shape_anchor
    40_devanagari_shaping_font       newly fails 23_line_pitch
    boq-tender-bill-of-quantities    newly fails 23_line_pitch
    table-with-merged-cells          newly fails 23_line_pitch

## Measured — LibreOffice, same 88 (gcheck's own LO leg)

2 gains (`electricity-bill`, `mobile-bill`: 59_shape_anchor cleared) and **10 losses**:
59_shape_anchor lost on `316_contract_with_schedules`, `341_shipping_manifest`,
`381_incident_report_timeline`, `balance-sheet-and-profit-loss`, `form16-part-b`,
`table-with-merged-cells`; 46_text_crossing_rule lost on `402_calendar_month_grid`,
`404_sudoku_grid`, `legal-lineno-table-04`, `script-gujarati-04`.

## The gate

`python3 tools/p2w-bench/regress.py --check` -> **REFUSED**: "5 document(s) newly fail Google check(s)
the committed verdict passed" (the five above). No document may get worse; the arm was reverted.

## Why it cannot be narrowed

No construct separates the 4 gain documents from the 5 loss documents in the `.docx` bytes:
anchors 0..1483 on both sides (gain 1483 / 0 / 8 / 14, loss 48 / 1 / 3 / 5 / 3), tables 1..6 both sides,
rows 6..246 both sides, footer part present on both sides, `pBdr` count after the arm 12..1440 both
sides. The earlier sub-agent also found no predicate isolating `402_calendar_month_grid` (it predicted
12 of the 56 exposed documents would lose `59_shape_anchor`; 2 of them did here).

## What this attempt proved

1. The arm15 effect IS the paragraph-level `w:pBdr/w:bottom` — in the engine it cleared
   `18_displacement` on 3 documents and made them fully clean in Google, and moved nothing else on 79.
2. It is not the `insideH` deletion: with `insideH` kept drawn the arm still clears 3 and still loses
   `59_shape_anchor` on two documents. So the shape-anchor loss belongs to the pBdr's own height change,
   not to the table rule.
3. The arm is a global construct and costs more than it pays (Google 4 gain / 5 loss, LO 2 gain / 10 loss).

## Restored

Engine reverted to HEAD (`DocxWriter.java`), `benchmarks/gverify/` and `benchmarks/gverify-lo/` restored
to HEAD, corpus rebuilt on the HEAD engine by the next run's `corpus-convert.py --ensure`.
