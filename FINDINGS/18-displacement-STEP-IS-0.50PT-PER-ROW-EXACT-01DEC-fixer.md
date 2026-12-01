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

---

# THREE PROBES IN GOOGLE, 01 Dec 2026 14:50-15:15 — the step is NOT w:trHeight and NOT the cell's w:before/w:line

All three were measured with `probe-docx.sh`, i.e. published to the `probe-docx` branch, fetched by
Drive, converted on arrival, exported to PDF, and scored by `verify_google.py` and `dy.py`. Base is
HEAD's own build of `341_shipping_manifest`. Nothing here is a LibreOffice number.

| probe | what changed | span | med_dy | min | max | fit | verdict |
|:--|:--|--:|--:|--:|--:|:--|:--|
| **base** | nothing (HEAD) | 26.50 | +1.03 | -6.47 | **+20.03** | `+4.38 + 0.0360*y` | fails 46/47 |
| **A** | engine: `FOOT_ROOM_MIN_TW` 100 -> 60, so the rung applies | 26.50 | +1.03 | -6.47 | **+20.03** | `+4.40 + 0.0361*y` | fails 46/47 — **no change** |
| **B** | docx: cell `w:before` 165 -> 0, `w:line` 9 -> 252 exact | 27.74 | -1.55 | **-20.05** | +7.69 | `+1.86 + 0.0362*y` | fails 46/47 — moved, not better |
| **C** | docx: every `tblBorders` entry `single sz=3` -> `nil` | 298.25 | -7.72 | -279.47 | +18.78 | `-13.26 - 0.0492*y` | fails 45/47, and `59_shape_anchor` 302 -> 50: the table's geometry collapses |

## Probe A is the one that matters, and it refutes the rung

`341`'s rows are `pitchBinds == true`, `footRoom == false` by **0.6 pt** — instrumented, per row:

```
P2WTBL r=0 pitchBinds=true footRoom=false rowH=260 rowTw=260 rowLine=252 exact=true
P2WFOOT r=0 drop=8.599976 room=8.0
```

`drop` is the distance from the row's top to its lowest baseline; `room` is what the guard demands.
The table misses by 0.6 pt, so no row ever receives `ROW_RUNG_UNDER_TW`. Lowering `FOOT_ROOM_MIN_TW`
to 60 admits all 25 rows — **and the emitted `w:trHeight` goes 260 -> 250 for all 25** — and Google
lays the page **identically**: same span (26.50), same median (+1.03), same worst run (+20.03), and
the fit is the same line to within 0.02 pt. The bottom-of-page dy moves +7.69 -> +8.19, i.e. 0.5 pt
*worse*, not better.

**A 10-twip reduction in `w:trHeight` across every row of the table changed nothing in the render.**
The rung is aimed at a number that is not binding.

## Why: `hRule="atLeast"`

The declaration is `<w:trHeight w:val="260" w:hRule="atLeast"/>` — a **floor**, not a height. Google
lays the row at `max(declared, its own content height)`, and for this table Google's content height is
13.5 pt against a 13.0 pt floor. Lowering the floor to 12.5 cannot lower a row that is already taller
than either number.

This is the mechanism behind the engine's own 27 Nov note ("a row whose height is set by w:trHeight
renders at that height with or without its borders — trHeight=260 -> 13.0 pt either way"). That
measurement is true of a row whose content is *under* the declaration. `341`'s rows are not.

**The consequence for the class is large.** Every `pitchBinds` row that Google lays from its content
rather than from the floor is unreachable by the rung, and the rung is the only row-height lever the
engine has. That is not one document's problem.

## Probe B: the content height is not `w:before` + `w:line` either

Setting `w:before` to 0 and `w:line` to 252 twips (12.6 pt) exact — a cell whose declared content is
12.6 pt, under the 13.0 pt floor — should have let the floor bind and closed the step. It did not:
the slope is unchanged at `+0.0362*y`. The whole distribution shifted (median +1.03 -> -1.55, the
`+20.03` cluster became `-20.05`), so the edit reached the render — it simply did not change the row
pitch.

**So the row pitch Google uses is set by neither the floor nor the paragraph's declared before+line.**
The remaining candidates, in the order a next run should take them:

1. **The row's own rule.** `tblBorders` is `sz="3"` = 0.375 pt on all six sides, `insideH` included.
   Probe C removed them and the table's geometry collapsed (`59_shape_anchor` 302 -> 50), so it is
   not a clean test of the border — the border carries layout here. The clean test is to keep the
   strokes and change only their **width** (`sz="3"` -> `sz="1"`, or `sz="3"` -> `sz="6"`): if the
   step scales with `sz`, the rule is the term and the correction belongs in the row's declaration,
   not in `w:trHeight`.
2. **A Google table row's own minimum.** If a row's pitch is invariant to every number the `.docx`
   states, the next question is whether it moves at all — `sz` is the cheapest thing left that can
   move it.

## What this slot leaves behind

- The `0.8f` lead is **refuted byte-identically** (see above). Do not reopen it.
- The rung is **refuted on this document by measurement in Google**, with the instrument that
  produced the 27 Nov ruling, on the one row shape that ruling did not cover.
- `probe-docx.sh` scores a locally built `.docx` in Google in **25-36 s**. A row-height hypothesis
  is now cheaper to test than to write down. Three were tested here in under 25 minutes.
- The engine tree is **clean**: the `FOOT_ROOM_MIN_TW` change was reverted before this file was
  written, so nothing in `app/` is uncommitted and no document is at risk.
