# 26 DEC — `defect-group-big:margin` attempt 7/10: a run that opens with spaces is placed by a **tab stop** — LANDED

**Run:** fixer, 26 Dec 17:0x IST slot · **Row:** `defect-group-big:margin` (6/10 → 7/10, **kept**) ·
**Engine:** `86cd59adce42ed88` → **`658d89848a3cca19`**

## The change (two files, 110 lines)

A run that opens with a space is placed by `pen + the space's advance`, and the substituted face's
space is not the page's: on `365_recipe_card` the five METHOD steps are drawn at ink x **54.00** and
the render puts them at **51.99** — 2.01 pt left, five runs against a budget of max(2, 5 % of the
page's pairs) = 3, and `47_margins` fails on exactly those five. A tab stop is a *position*, not an
advance: Google Docs honours `w:tab w:pos` exactly (FINDINGS/47_margins-GOOGLE-HONOURS-TABSTOPS-1815-f1x.md)
and the engine's `w:pgMar` is zero, so the page's own x can be written verbatim.

* `PdfToWord.Run` gains `public float x = -1f;` — the page x of the run's first visible glyph,
  carried in `runsOf(Line)` (`runInkX`) and kept by `coalesceRuns` (`joined.x = p.x`).
* `DocxWriter.flowFromBox()`: pick the first run that opens with whitespace and has visible text
  after it, require `!ctx.inColumn && p.align == 0 && tickStopTw < 0 && r.x > 0`, and a stop
  **ahead of the pen** by `max(before * 0.5f, 1.0f) * maxSize` (a stop behind the pen is skipped for
  the next default stop 0.5 in away — measured on `eq-integral-04`, unregistered 20 → 24 with
  nothing gained). Emit `<w:tabs><w:tab w:val="left" w:pos="…"/></w:tabs>` and the run through a new
  `runXmlTabbed()` beside `runXml()` (`<w:t xml:space="preserve"> </w:t><w:tab/>` + the run with
  its leading spaces stripped).

## Measured

Engine built (8 s), corpus converted 244/244 (4.0 min, engine `658d89848a3cca19`),
`corpus-changed.py --record`: **16 of 244 `word/document.xml` moved**.

Google (`gcheck`, release `p2w-leadtab-26dec`, suffixes `lt26a/lt26b/lt26c`, 16 of 16 scored,
0 refused at collect) and LibreOffice (`gverify.py --lo`, all 16):

| document | Google HEAD → arm | LO HEAD → arm |
|---|---|---|
| `365_recipe_card` | 39/42 → **40/42** (+`47_margins`) | 39/42 → **41/42** (+`47_margins`, +`60_text_column_right_edge`) |
| the other 15 | unchanged | unchanged |

**0 checks lost in either renderer, 0 page counts moved, Google refused 0 → 0, LO refused 0 → 0.**
Google clean 28 → 28, LO clean 75 → 75 (the row's own check is 1 of 43; a document clean is not what
this attempt bought — a check and a landed lever is).

Afterwards: `restamp_txt.py --run` (244 scored, 0 newly clean, 0 newly failing, 244 unchanged) and
`--apply`; `txt-gate/regress-txt-gate.sh` PASS; `gverify.py --lo` re-measured the whole LO store
(244 of 244 on the tree engine); `regress.py --stamp`; `regress.py --check` **PASS**.

## Falsifier for the next run

`47_margins` still fails on 42 other documents. The lever's own guard is the thing to attack next:
it fires only on a run that **opens** with whitespace (`i > 0`, `lead > 0`). A document whose
displacement comes from a space *between* two runs, or from a mid-line space, is untouched — the
43-failure census in the 26 Dec agent read (`26DEC-margin-next-lever-agent`) names the remaining
families: `table-of-contents-dot-leaders` 10.8 pt, `product-catalogue-code-left-price-right` 13.8 pt
(the `₹` glyph), the script/eq families 26–48 pt, and `eq-inline-01` / `69_two_col_legal_numbered_clauses`
/ `Prakashan` 264–508 pt.
