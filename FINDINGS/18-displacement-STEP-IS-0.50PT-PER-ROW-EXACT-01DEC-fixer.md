# 18_displacement: the drift is 0.50 pt PER TABLE ROW, exactly, and the engine places these documents correctly

**Measured 01 Dec 2026, 15:00-15:10 IST · fixer slot 14:03 · document `341_shipping_manifest` · Google Docs export**

## Why this file exists

`18_displacement` is worth **48.3 CLEAN documents** (`classpick.py --leverage`) and 20 documents fail
it and nothing else. Every lever tried on it so far has been aimed at the whole class as if it were
one engine placement error. This file splits the class in two by measurement, and pins the drift term
to a single number that is identical in every row.

## The split: the engine is already right on 11 of the 20

`18disp_rank1.py` compares the engine's own `.docx` cell positions against the **source PDF**
(PyMuPDF, not LibreOffice, not Google). `med|dy|` is the median displacement:

| document | med\|dy\| engine vs source PDF | Google verdict |
|:--|--:|:--|
| `303_discharge_summary` | **0.02** | fails 18_displacement |
| `306_clinical_protocol_synopsis` | **0.00** | fails 18_displacement |
| `320_balance_sheet_statutory` | **0.00** | fails 18_displacement |
| `325_demat_holdings_statement` | **0.00** | fails 18_displacement |
| `341_shipping_manifest` | **0.01** | fails 18_displacement |
| `342_packing_list` | **0.00** | fails 18_displacement |
| `landscape-page-inside-portrait-document` | **0.00** | fails 18_displacement |
| `marksheet-university-consolidated` | **0.01** | fails 18_displacement |
| `table-inside-two-column-page` | **0.00** | fails 18_displacement |
| `table-with-no-header-row` | **0.02** | fails 18_displacement |
| `two-tables-stacked-with-no-gap` | **0.02** | fails 18_displacement |
| `403_crossword_puzzle` | 2.10 | fails |
| `71_invoice_space_aligned_no_rules` | 1.80 | fails |
| `72_bank_statement_no_rules_right_amounts` | 1.70 | fails |
| `74_balance_sheet_indented_subitems` | 2.49 | fails |
| `bus-timetable-station-left-times-right` | 3.16 | fails |
| `price-list-2col-dense-right-aligned` | 3.17 | fails |
| `eway-bill` | 0.02 (worst 2.11) | fails |
| `gst-invoice-3line-items` | 0.02 (worst 2.11) | fails |
| `70_magazine_drop_cap_photo_caption` | n/a (0 cells) | fails |

**Eleven documents have an engine that reproduces the page to a fiftieth of a point and still fail
`18_displacement` in Google.** For those eleven, no engine placement change can help: the engine
already agrees with the page. What moves them is what Google does with the construct. The six with
`med|dy|` of 1.7-3.2 pt are a genuine engine placement error and are a different population.

**Before this file, the class was one number.** Two levers with different targets were tried on it in
the same order and both were reported as failures of "18_displacement".

## The drift, measured per row on the real Google export

`dy.py` reports a fit `dy = +4.38 + 0.03597*y`, rms 2.00, and `18disp_rank1.py` reports the engine at
0.01 pt — the two cannot both be describing the same thing, so the per-run dy was bucketed by source
`y` (script: `/scratch/work/stepscan.py`, reuses `verify_google.py`'s own matcher so it cannot
disagree with the instrument):

```
 srcY  n    med_dy
   40  12   -4.61      <- table row 1
   60  12   -4.11
   70  12   -3.61
   80  12   -3.11
   90  12   -2.61
  110  12   -2.11
  120  12   -1.61
  130  12   -1.11
  150  12   -0.61
  160  12   -0.11
  170  12   +0.39
  190  12   +0.89
  200  12   +1.39
  210  12   +1.89
  220  12   +2.39
  240  12   +2.89
  250  12   +3.39
  260  12   +3.89
  280  12   +4.39
  290  12   +4.89
  300  12   +5.39
  320  12   +5.89
  330  12   +6.39
  340  12   +6.89
  350  12   +7.39
```

Three facts, and none of them is in a previous finding:

1. **`min == max` in every row.** All twelve runs of a row carry the *same* dy to two decimals. The
   displacement is a property of the ROW, not of the text, not of the run's size, not of the font.
   A text-metric or a per-run hypothesis is refuted by that alone.
2. **The step between consecutive rows is exactly `+0.50 pt`**, in every one of the 25 rows, with no
   exception and no noise. Not a trend, not a fit: a constant.
3. **The constant term is `-4.61 pt` at the table's first row**, so the fit's `+4.38` intercept is an
   artefact of a slope crossing zero mid-page. The two terms have different sizes and different
   signs, and a lever aimed at one cannot touch the other — which is the mechanism behind the
   dither's "moved 0 of 13".

## What the .docx asks for

`341`'s one table: **25 rows, every `w:trHeight w:val="260"` (13.0 pt)**, every cell paragraph
`<w:spacing w:before="165" w:line="9" w:lineRule="exact"/>` (8.25 pt before, 0.45 pt exact line),
300 of them, identical.

So the row height is a single uniform declaration, and Google lays each of them **0.50 pt taller**.
0.50 pt is **10 twips**. The engine already documents a 1.5x gain on this declaration
(`DocxWriter.java:6559`: "ten twips off the declaration is 0.75 pt off the laid row", from the
`mobile-bill` 360/350/340/380 sweep of 27 Nov) — a different gain from a different document, which is
why the -10-twip pitch-bound correction was fitted there and does not reach here.

**341's rows are `pitchBinds == true`** (`rowLineTw` is floored by type size at 6.2 pt x 1.25 = 7.75 pt
= 155 twips, well under the 260-twip row) and yet **the pitch-bound -10 twips is not in the output**:
the emitted `trHeight` is 260, not 250. Either the exclusion ("a row whose text sits at its foot has no
spare height to give") is catching this table, or `rowCapTw` is 0 on this path. That is the question
the next attempt answers, and it is a one-line read.

## What would overturn this

- A second document whose per-row step is not 0.50 pt. The step must be a function of the row
  declaration, so a table declared at a different `w:trHeight` must show a different step; if every
  table steps 0.50 whatever it declares, the cause is a fixed padding, not a gain, and the
  `-10 twips` correction is the wrong instrument.
- `regress.py --check` finding a document that gets worse under a uniform -10 twips. The blanket form
  is already on record as refused: `price-list-2col-dense-right-aligned` went 41/42 -> 40/42 by
  turning `46_text_crossing_rule` 0 -> 2. **So the lever must be gated on `pitchBinds`, and this
  document is `pitchBinds` true** — which is exactly the gate that already exists and that this
  document is falling outside of.

## What was refuted in the same slot (do not spend another run on it)

`PdfToWord.java:9533`, `t.rowTopPt = rowEdge[0] - 0.8f * lastPitch`, was the previous run's named next
attempt. Instrumented on a scratch copy with a `P2WTRACE` line at all three `rowTopPt` assignments:

```
P2WTRACE pass=WHITESPACE   rows=25 k=0.8 lastPitch=13.0 edge0=52.60 rowTopPt=42.20 cols=11
P2WTRACE pass=RULED-CELLS  rows=25 cols=12 edge0=44.0 rowTopPt=44.0 top=44.0 bottom=369.0
```

Both passes build a candidate. The one that ships is **RULED-CELLS** — the emitted `word/document.xml`
holds exactly one `<w:tbl>` with **12** `<w:gridCol>`, matching RULED-CELLS and not the whitespace
candidate's 11. The whitespace candidate is discarded by the overlap dedup near `PdfToWord.java:1320`
(`inter/smaller >= 0.5f`), so its `rowTopPt` never reaches `DocxWriter`.

**The emitted `.docx` is byte-identical under `0.8f` and `1.0f` — every part of the zip compares
equal, 0 bytes differ.** The arithmetic does not hold either: `0.2 x 13.0 = 2.6 pt`, not 3.28, and the
sign is backwards (1.0f moves a whitespace table 2.6 pt *up*; 341's render is already 3.28 pt too high
at the top of the page). `0.8f` is not a table constant at all — it is `DocxWriter.LINE_BASE`
(`DocxWriter.java:220`), the ascent fraction of a line box, and `DocxWriter.java:6668` inverts it to
recover a row edge, so changing it on one side of the boundary alone desynchronises every whitespace
table by `0.2 x pitch`.

Reach, for the record: **87** corpus documents build a whitespace-pass table, **63** actually write
one. That is the blast radius if anyone tries this again.
