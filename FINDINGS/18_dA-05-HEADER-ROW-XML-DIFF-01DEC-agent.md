# Exhaustive XML diff: header row vs data row, and what could cost 3.75 pt

**File:** `72_bank_statement_no_rules_right_amounts.docx` (read only, unzipped to a scratch dir; the
document was never written to, re-zipped or modified). **Source of measurements:** §4 of
`18-LADDER-QUANTISATION-01DEC-fixer.md`. No Google call was made and nothing was uploaded — every
number below is either read out of `word/document.xml` or copied from the record.

The document has **one table, 18 rows** (row 0 = header, rows 1–17 = data). All 18 rows are
`<w:trHeight w:hRule="atLeast"/>` + `<w:cantSplit/>`; no `tblHeader`, no `gridSpan`, no `vMerge`,
no `tblPrEx` anywhere.

---

## 0. The short answer, stated plainly

**There is exactly one element in the header row that no data row has: `<w:b/>` (bold) on the five
runs.** Everything else that differs is an *attribute value* on an element both rows have.

**I cannot find any difference in the XML that plausibly produces exactly 75 twips (3.75 pt).** No
element and no attribute in the table carries the value 75, or 285 (360 − 75), or any pair of values
whose difference is 75 — the complete set of numeric attribute values used anywhere in the table is
`{0, 1, 12, 17, 170, 340, 348, 360, 923, 1120, 1360, 1440, 1500, 4463, 9686}`. So the 75 is not
*encoded* in the row; it would have to be *computed* by Google from one of the values, and the
arithmetic below shows that no computation over `trHeight`/`before`/`line` can single the header row
out. The one candidate that survives by elimination — bold — has no mechanism I can demonstrate for a
*flat* 3.75 pt deficit. I am not going to invent one; the probe that settles it is in §4.

### A new constraint found by this diff (it kills the obvious theory)

Both rows are **exactly saturated**: their content height equals their `trHeight` to the twip.

| row | `before` | `line` | `before + line` | `trHeight` | laid |
|:--|--:|--:|--:|--:|--:|
| header | 348 | 12 | **360 tw = 18.00 pt** | **360 tw = 18.00 pt** | 14.25 pt |
| data | 170 | 170 | **340 tw = 17.00 pt** | **340 tw = 17.00 pt** | 17.25 pt |

So the header is **not** special in being content-driven, and it is **not** special in having
`before + line` exceed or meet `trHeight` — a data row meets it exactly too. Any hypothesis of the
form *"Google uses the content height when it is ≥ trHeight, and content height is computed with a
−75 term"* is therefore **dead**: the data row would lose the same 75 and it does not.

Corollary: the −75 cannot be a function of `(trHeight, before, line)`. It must attach to a property
of the row that is not one of those three numbers. In this file the only such property in the XML is
`<w:b/>`, and the only such property outside the XML is the row's **index (0)**.

---

## 1. The fitted model, re-derived, and where it fails on data rows

The record's rule `row = quantise₀.₇₅(max(trHeight, before+line)) − 75 tw` reproduces all six header
probes exactly (arithmetic run in code, not by hand):

| probe | trHeight | before | line | max | quantise | −75 | measured | match |
|:--|--:|--:|--:|--:|--:|--:|--:|:--|
| base | 360 | 348 | 12 | 360 | 360 | **14.25 pt** | 14.25 | ✓ |
| D | 435 | 348 | 12 | 435 | 435 | **18.00 pt** | 18.00 | ✓ |
| G | 360 | 423 | 12 | 435 | 435 | **18.00 pt** | 18.00 | ✓ |
| I | 361 | 348 | 12 | 361 | 360 | **14.25 pt** | 14.25 | ✓ |
| J | 359 | 348 | 12 | 360 | 360 | **14.25 pt** | 14.25 | ✓ |
| M | 360 | 273 | 12 | 360 | 360 | **14.25 pt** | 14.25 | ✓ |
| K | 360 | 0 | 170 | 360 | 360 | **14.25 pt** | 14.25 | ✓ |
| **data row** | 340 | 170 | 170 | 340 | 345 | **13.50 pt** | **17.25** | ✗ |

Two things fall out:

1. **The `−75` is row-local.** Applied to a data row the same rule predicts 13.50 pt; the row lays
   17.25 pt. The term is present on row 0 and absent on rows 1–17.
2. **The record's "±1 twip does nothing, so +75 is a threshold not a slope" reading is slightly off,
   and the correction matters for probe design.** I (361) and J (359) both quantise to 360, so they
   do nothing for the ordinary ladder reason. D's +75 happens to land on a ladder point
   (435 = 29 × 15), so it is a **slope of 1**, not a threshold: `laid = trHeight − 75` with no
   step. Any probe that assumes a threshold at 360+75 will be mis-designed.

---

## 2. The exhaustive diff — header row 0 vs data row (representative: row 1)

Element paths use `w:` namespace prefixes as they appear in `word/document.xml`.

### 2.1 Elements present in the header and absent from **all 17** data rows

| # | element | header | data rows |
|:--|:--|:--|:--|
| A1 | `w:r/w:rPr/w:b` | `<w:b/>` in all 5 runs | absent from all 17 × 5 cells |

That is the complete list. Tag-set difference computed mechanically:
`HEADER-only tags = ['w:b']`, `DATA-only tags = []`.

### 2.2 Attribute values that differ (same element, different value)

| # | path | header (row 0) | data row (row 1) | other data rows |
|:--|:--|:--|:--|:--|
| A2 | `w:tr/w:trPr/w:trHeight/@w:val` | **360** | 340 | 340 on all 17 |
| A3 | `w:tc/w:p/w:pPr/w:spacing/@w:before` | **348** (all 5 cells) | 170 (populated cells) / 0 (empty cells) | same as row 1 |
| A4 | `w:tc/w:p/w:pPr/w:spacing/@w:line` | **12** (all 5 cells) | 170 (populated) / 1 (empty) | same as row 1 |
| A5 | `w:tc/w:p/w:pPr/w:ind/@w:left` | present on cells 2,3,4 = **420 / 345 / 326**; absent on cells 0,1 | cell 4 = 86; cells 2,3 absent (empty) | cell 2 = 129 / 215 / 344; cell 3 = 129 / 215; cell 4 = 86 |
| A6 | `w:tc/w:p/w:r/w:t` text | `Date`, `Particulars`, `Debit`, `Credit`, `Balance` — **5 of 5 cells populated** | 3 of 5 populated | 2–4 of 5 populated |

### 2.3 Identical on both sides (verified element by element — this is the exhaustiveness claim)

`w:tcPr` contains **only** `<w:tcW w:type="dxa"/>`, same widths both sides: 1440 / 4463 / 1360 /
1500 / 923. `w:tcPr` has no `w:tcBorders`, no `w:vAlign`, no `w:shd`, no `w:gridSpan`, no
`w:hMerge`. `w:pPr` is otherwise identical: `<w:pStyle w:val="TableText"/>`,
`<w:snapToGrid w:val="0"/>`, `w:beforeAutospacing="0"`, `w:afterAutospacing="0"`, `w:after="0"`,
`w:lineRule="exact"`. Every `w:p` contains exactly one `w:r` and one `w:t` (no empty second
paragraph, no `w:br`, no `w:tab`, no fields). `w:rPr` is otherwise identical:
`<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>`,
`<w:sz w:val="17"/>`, `<w:szCs w:val="17"/>`. `w:trPr` is identical apart from A2:
`<w:trHeight .../><w:cantSplit/>` in that order, no `w:tblHeader`, no `w:trHeight w:hRule="exact"`.

Table-level (`w:tblPr`, shared by every row, therefore **cannot** single out row 0):
`tblW 9686 dxa`, `tblInd 1120`, `tblStyle KavoTable`, `tblBorders` all `nil`, `tblLayout fixed`,
`tblCellMar` all **0** (`top/left/bottom/right = 0 dxa`). `w:tblGrid`: 1440, 4463, 1360, 1500, 923.

`word/styles.xml`: `TableText` (based on `Normal`) = `spacing after=0 before=0`, `rPr sz=20`;
`KavoTable` = borders nil only; `docDefaults` = Calibri 11 pt, `spacing after=120`.
`Normal` is empty. Nothing in the style layer differs between header and data cells — both reference
the same `TableText`.

`word/settings.xml`: `compatSetting w:val="15"`, `characterSpacingControl="doNotCompress"`.
**`w:sectPr` ends with `<w:docGrid w:linePitch="360"/>`** — worth noting only because 360 is also the
header's `trHeight` and its `before+line`; `snapToGrid w:val="0"` is set on every table paragraph, so
the grid is declared off (see R3).

---

## 3. Ranked by how plausibly each could account for a flat 3.75 pt (75 tw)

### R1 — `<w:b/>` on the five header runs  *(plausibility: the only survivor, mechanism unproven)*
The single element-level difference in the whole table. If Google derives any part of the row's laid
height from **run metrics** rather than from the declared `trHeight` — and it must, because the
declared line height here is `lineRule="exact" line=12` = **0.6 pt**, which no renderer can honour for
8.5 pt text — then the font used matters, and the header is the only row in the document rendered in
**bold Times New Roman at 8.5 pt**. The deficit being flat rather than proportional is the weak point
of this candidate: bold changes ascent/descent, and a metrics term would be expected to scale with
`sz`, not sit at a constant 75 tw. I cannot show a mechanism that yields exactly 75 tw, so I rank
this first on **elimination**, not on derivation. If it is refuted, the answer is not in the cell XML
at all.

### R2 — it is row 0  *(plausibility: plausible as a Google-side rule, but it has no XML carrier)*
Nothing in the file marks row 0 as a header: no `<w:tblHeader/>`, no `w:tblPrEx`, no row-level style,
no first-row banding in `tblPr` or in `KavoTable`. So the diff cannot confirm or refute this at all —
which is exactly why it must be probed rather than read. Note it is also the only candidate consistent
with the −75 being a *constant* independent of every number in the row, which is what the six probes
say.

### R3 — the specific value 360  *(plausibility: low, but it is the one coincidence worth testing)*
`trHeight = 360` is simultaneously: a multiple of 15 (on the 0.75 pt ladder), equal to
`before + line`, and equal to `sectPr/docGrid/@w:linePitch = 360`. If Google special-cases a row that
is exactly one document-grid line, or snaps a "grid-height" row by one cell inset, the header is the
only row in this table where that can fire (all data rows are 340). Against it: a grid snap would
produce 360 tw (18.00 pt), not 285, and probe D (+75 → 435, off the grid but still −75) shows the
deficit follows the declaration rather than the grid.

### R4 — `w:before` 348 / `w:line` 12  *(plausibility: very low — excluded twice over)*
Excluded by probe K (`before`→0 **and** `line`→170 leaves it at 14.25 pt), and independently by the
identity in §0: `before+line` equals `trHeight` on the data rows too, so no arithmetic over these two
fields can distinguish the rows. Residual risk: K moved two fields at once, so a strict interaction
between `before` and `line` is not formally excluded — but the §0 identity closes that gap as well.
Keep only as a control.

### R5 — `w:ind` values, cell widths, cell count, text  *(plausibility: none)*
Both rows have 5 cells; `tcW` and `tblGrid` are byte-identical per column; `tblLayout` is `fixed`.
`w:ind` can only change height by forcing a **wrap**, which would make the row **taller**, never 3.75 pt
shorter, and the header strings (`Date`, `Particulars`, `Debit`, `Credit`, `Balance`) are far short of
their 1360–4463 tw cells. Cell count and widths: identical, so nothing to explain.

---

## 4. Probes

### 4.1 Confirm-or-kill probe for the top candidate (R1) — **the one to run first**
**Single variable:** delete `<w:b/>` from the five header runs in row 0. Change nothing else — keep
`trHeight 360`, `before 348`, `line 12`, `ind`, widths and text exactly as they are.

- **Prediction if bold carries the deficit: the header row lays 18.00 pt** (the 75 tw disappear; the
  row returns to its declared height, on-ladder, 360 tw).
- **Prediction if bold does not carry it: the header row lays 14.25 pt** (unchanged).

Two outcomes three and three-quarter points apart, one field touched. Note the probe is safe from the
usual confound — `tblLayout="fixed"` plus `lineRule="exact"` means de-bolding cannot reflow the
header text, so any change in the row height is a height effect, not a wrap effect.

### 4.2 Second probe, run it in the same batch (it splits the remaining space in half)
**Single variable:** duplicate row 0 verbatim as a new row 1 (identical `trHeight 360`, `before 348`,
`line 12`, bold runs, same text). Nothing in the copy is edited; one row is added.

- **Prediction if the deficit is a property of row 0's position: the new row at index 1 lays
  18.00 pt** while the original row 0 still lays 14.25 pt.
- **Prediction if the deficit is a property of the row's content/formatting: both rows lay
  14.25 pt.**

This is the only probe that can test the candidate that has no XML carrier, and it is nearly free
once the Google loop is up. If 4.1 returns 14.25 **and** 4.2 returns 18.00/14.25, the conclusion is
firm: the 75 twips are a Google-side first-row rule, not something the engine wrote, and the fix
belongs in `trHeight` (+75 on header rows) — which probe D already shows works.

### 4.3 Probes *not* worth spending a slot on, and why
- `before` alone 348 → 170, or `line` alone 12 → 170: both are predicted to lay 14.25 pt by the
  fitted model, and probe K already covers the joint case. Control only.
- `trHeight` 360 → 375 (+15): the model predicts 15.00 pt; a "360 is a grid coincidence" model
  predicts 18.75 pt. Cheap, and the only clean test of R3 if 4.1 and 4.2 both come back negative.
- Making a **data row** content-driven (one `w:before` 170 → 340 on row 1, giving content 510 tw >
  trHeight 340): predicts **21.75 pt** if every content-driven row loses 75 tw, and **25.50 pt** if
  only the header does. This is the probe that would turn the −75 from a single-document coincidence
  into a law, and it is the one I would run *third* — it changes no header field, so it cannot be
  confounded by bold.

---

## 5. What this diff does and does not establish

**Established by reading the file:** the header row differs from a data row in exactly six ways —
one element (`w:b`), and five attribute values (`trHeight`, `before`, `line`, `ind`, text) — and in
nothing else. Both rows are exactly saturated (`before+line == trHeight`), so the header's deficit is
not a content-height effect. No value in the row equals or encodes 75 tw.

**Not established:** which of the six carries the 3.75 pt. On the evidence in the file, **none of
them has a mechanism I can derive for a flat 75 tw**, and the most likely reading is that the −75 is
not in the row's XML at all but in how Google lays the table's first row. The probes in §4 are what
separate those two readings; they cost two renders.

---

## Open questions

1. Whether the −75 is a property of **every** first row, or of this document. One document cannot
   tell a law from a coincidence, and §4.2's answer only distinguishes position from content *within
   this file*. A second document with a different header `trHeight` (e.g. 300 or 420, both on-ladder)
   and a different `before` would settle it. Not resolvable read-only.
2. Whether the laid-height measurement is row-top-to-row-top or baseline-derived. If it is
   baseline-derived, a header whose text is pushed 3.75 pt up inside a correctly-18.00 pt row would
   read as "14.25 pt" and the whole −75 framing would be a measurement artefact rather than a layout
   term. The record does not state which anchor was used; the file cannot tell.
3. Google's actual internal rule for `w:lineRule="exact"` with `w:line` below the font's line height
   (0.6 pt for 8.5 pt text) — this file's engine uses that construction on every table row, and it is
   the only reason run metrics could matter at all. Not determinable from the file.
