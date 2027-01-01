# 18_displacement — what in the DOCX accounts for the 13–18 pt Google Docs offset

Read-only inspection of the three .docx and the three verdict JSONs.
All numbers below are either read from word/document.xml / word/styles.xml or
computed from font metrics (fontTools on the installed DejaVu / Liberation faces).
No source PDF was available.

## Headline

**No construct in these three files adds a single constant 13–18 pt once.**
The measured dy is not constant; it is a running sum of a small per-line error that
starts near 0 at the top of the page and reaches 13–18 pt by the bottom.

The per-line construct is `w:spacing w:line="240" w:lineRule="auto"` on **every body
paragraph**. Only the two table-spacer paragraphs and the table-cell paragraphs use
`w:lineRule="exact"`. So the engine's contract ("before + line = the source baseline
pitch") is implemented only for spacers and cells; for body text the pitch is not
written into the file at all and both Word and Google lay the font's natural line box.

## Evidence that dy accumulates (from the verdict JSONs, re-sorted into body order)

### 303_discharge_summary — monotone, 2.75 -> 15.65 pt
runs_matched 45, n_out 37, out_runs list is NOT truncated (37 == n_out).
The 8 within-tolerance runs are exactly the 8 runs of body[0..3] (the header block).

| body | text (7 pt DejaVuSans label unless noted) | dy |
|---|---|---|
| 4 | DIAGNOSIS | 2.75 |
| 5 | Acute exacerbation ... (8.5 pt DejaVuSerif) | 3.07 |
| 6 | PRESENTING COMPLAINTS | 3.84 |
| 7 | Breathlessness ... (8.5 pt serif) | 3.77 |
| 8 | COURSE IN HOSPITAL | 4.78 |
| 9 | Treated with nebulised ... (8.5 pt serif) | 4.71 |
| 10 | for the first 24 hours ... (8.5 pt serif) | 5.18 |
| 11 | INVESTIGATIONS | 6.18 |
| 12 | Chest X-ray ... (8.5 pt serif) | 6.11 |
| 13 | CONDITION AT DISCHARGE | 7.11 |
| 14 | Afebrile ... (8.5 pt serif) | 7.04 |
| 15 | MEDICATION ON DISCHARGE | 8.05 |
| 16 | *spacer paragraph* | — |
| 17 | table, 5 rows x 4 cells (all 20 runs identical) | 14.96 |
| 18 | FOLLOW UP | 14.05 |
| 19 | Review in chest medicine OPD ... | 14.37 |
| 20 | WARNING SIGNS ... | 14.99 |
| 21 | Resident Medical Officer / Dr. Meera Krishnan | 15.65 |

Per-paragraph error e = dy(i+1) - dy(i), i.e. how much taller Google's line box is
than the pitch the engine assumed:

* 8.5 pt DejaVuSerif body paragraphs: **+0.62 to +1.01 pt each** (natural box of the
  installed DejaVuSerif is 8.5 x 1.1641 = 9.89 pt; the engine's implied box is ~8.9 pt)
* 7 pt DejaVuSans label paragraphs: **-0.07 pt each** (natural 8.15 pt; implied ~8.22)
* spacer + table: **+6.98 pt once**, and *zero* drift across the 5 table rows
  (all 20 cell runs read exactly 14.96).

### 342_packing_list — table rows step by exactly +0.5 pt
All 7 cells of a row read the same dy, and the rows step by a constant 0.5 pt:
row1 16.94, row2 17.44, row3 17.94, row4 18.44. That is +0.5 pt per row, not a
constant page offset. ('Carton nos.' at 11.28 is the one inconsistent run — most
likely a mis-paired line; the source row pitch is 16.00 pt, see below.)
The 6 header-block runs (body[0..5]) are outside the stored 40 (the JSON keeps only
the 40 worst of 50), so their dy is < 11.28 but they are still out of tolerance
(50 of 51 out) — i.e. dy grows from the top of the page.

### balance-sheet-two-columns-of-figures — apparent plateau is a truncated tail
n_out 90, only 40 runs stored, all 40 from table1 and below, at 13.04–13.64.
med_dy over all 90 is 13.0, i.e. the runs above (table0, body[0..3]) sit lower.
4 runs are within tolerance (94 matched - 90 out) — consistent with the 4
header-block paragraphs. So this is not evidence of a one-time offset.

## The construct: body paragraphs use lineRule="auto", not "exact"

`word/document.xml`, 342 body[0] (first text paragraph; identical shape in all three):

```xml
<w:p><w:pPr><w:pStyle w:val="Heading1"/><w:snapToGrid w:val="0"/>
  <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="0" w:after="0"
             w:line="240" w:lineRule="auto"/>
  <w:ind w:left="560" w:right="0" w:firstLine="0"/></w:pPr>
  <w:r><w:rPr><w:rFonts w:ascii="DejaVuSans" .../><w:b/><w:color w:val="FFFFFF"/>
       <w:sz w:val="26"/></w:rPr><w:t>PACKING LIST</w:t></w:r>
  ... 37 anchored drawings (see below) ...</w:p>
```

Line-rule counts in word/document.xml:

| doc | lineRule="auto" | lineRule="exact" |
|---|---|---|
| 342 | 16 | 36 |
| 303 | 20 | 22 |
| balance sheet | 8 | 98 |

Every `auto` one is `w:line="240"` (i.e. "single", a font-dependent natural box);
every `exact` one is a spacer or a table cell.

## Second construct: table borders inflate row height by ~0.5 pt per row (342 only)

Independent check from the anchored drawing geometry (the background rules were
placed at the source PDF's own y positions, EMU/12700 = pt):

* 342 full-width row rules: 105.98, 121.80, 137.80, 153.80, 169.80 pt
  -> source row pitch **16.00 pt** = `w:trHeight w:val="320"`. Google's rows are
  16.5 pt apart (dy steps +0.5/row).
* 303 row rules: 273.37, 288.17, 303.17, 318.17, 333.17 pt
  -> source pitch **15.00 pt** while `w:trHeight w:val="290"` = 14.50 pt;
  Google's row is 15.00, i.e. trHeight + 0.5, which cancels -> zero drift in 303.
* balance sheet: `w:tblBorders` are all `w:val="nil"` and every row's
  `before + line` equals its `trHeight` exactly (48+184 = 232, 116+175 vs 320) ->
  no drift.

The one differing declaration is the border: 342 and 303 carry
`<w:tblBorders><w:top w:val="single" w:sz="3" .../>` (0.375 pt) on all six edges;
the balance sheet has nil. 0.5 pt per row is larger than 0.375 pt, so Google is
rounding/enforcing its own minimum border width — worth measuring, not proven here.

## Ruled out (with the XML read)

| candidate | what the file says | why not |
|---|---|---|
| `w:pgMar/@w:top` | 342 `w:top="24"` (1.2 pt); 303 `"144"` (7.2 pt); bsl `"794"` (39.7 pt) | inverse to dy: largest margin, smallest offset |
| header / footer | no header part anywhere; only the balance sheet has a footer (`footerReference rIdFtr1`, `w:pgMar w:footer="792"`), and it has the smallest dy | not correlated |
| `w:docGrid` | `<w:docGrid w:linePitch="360"/>` — no `w:type` (default = no grid), and every paragraph carries `<w:snapToGrid w:val="0"/>` (52/42/106 of them, one per pPr) | grid inactive; also the page still fits on one page |
| docDefaults spacing | `<w:pPrDefault><w:pPr><w:spacing w:after="120"/></w:pPr></w:pPrDefault>` | every paragraph, cell and spacer sets `w:after="0"` explicitly |
| default paragraph style / styles.xml | styles.xml is 2267 bytes and byte-identical in all three docs | cannot produce three different offsets |
| cell margins | `<w:tblCellMar><w:top w:w="0"/>…<w:right w:w="0"/>` on every table | zero |
| table position | no `w:tblpPr` anywhere; only `w:tblInd`, `w:tblW`, `w:tblLayout fixed` | horizontal only |
| row height | 5 / 5 / 16 `w:trHeight`, all `w:hRule="atLeast"`, plus `<w:cantSplit/>` | per-row, not one-time |
| anchored drawings | body[0] of 342 holds 37 anchors, 303 holds 23 (21 in body[0], 2 in body[22]), balance sheet holds 5; all `<wp:anchor … behindDoc="1">` with `<wp:wrapNone/>` and `<wp:positionV relativeFrom="page">` | the balance sheet's 5 anchors sit in body[0] and its 4 header paragraphs are within tolerance -> anchors do not shift the text flow |

## The one-time candidate at the table boundary: the spacer paragraph

342 body[6], 303 body[16], balance sheet body[4] (and body[6] between its two tables):

```xml
<w:p><w:pPr><w:snapToGrid w:val="0"/>
  <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
             w:before="109" w:after="0" w:line="47" w:lineRule="exact"/>
  <w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>          <!-- 342: 5.45 + 2.35 = 7.80 pt -->
```
303: `w:before="158" w:line="69"` = 7.90 + 3.45 = 11.35 pt.
balance sheet body[4]: `w:before="176" w:line="76"` = 8.80 + 3.80 = 12.60 pt;
balance sheet body[6]: `w:before="0" w:line="1"` = 0.05 pt.

If Google laid this empty paragraph with the docDefaults mark box (Calibri 11 pt,
`w:sz="22"`, natural 13.43 pt per hhea 1.2207) instead of the declared `w:line`, the
one-time delta would be +11.08 (342) / +9.98 (303) / +9.63 (balance sheet).
That is the right order of magnitude for the jump, but it does not close:

* 303's measured jump across spacer + table is +6.98 pt, ~3 pt short of 9.98.
* the balance sheet's *second* spacer has the same 1 pt mark and would add another
  ~13 pt between table0 and table1; the runs show no such step (13.04 in table0,
  13.24–13.44 in table1).

So the spacer is a candidate, not the answer. Confidence: low.

## What the header block alone contributes

Natural line boxes of the paragraphs above the first table (hhea factor from the
installed fonts: DejaVu* 1.1641, Liberation Serif/Sans 1.1499):

* 342, 6 paragraphs at 13 / 7.5 / 7 / 8.5 / 8.5 / 7 pt DejaVuSans -> 59.95 pt
* 303, 4 paragraphs at 13 / 7.5 / 8 / 9.5 pt DejaVuSans -> 44.24 pt
* balance sheet, 4 paragraphs at 12 pt TNR / 6.5 pt Arial / 13 pt TNR / 7 pt TNR -> 44.30 pt

The balance sheet's first anchored rule sits at 100.85 pt and its header-block
`before` gaps sum to 8.70 pt with a 12.60 pt spacer and a 39.70 pt top margin, so the
model's four boxes sum to ~39.9 pt against 44.30 pt natural — only ~+4.4 pt, not 13.
The remaining ~9 pt therefore happens between body[3] and the first table row and I
cannot attribute it from these files alone.

## What to measure instead

1. Full (untruncated) dy per run in body order for 342 and the balance sheet — the
   JSON keeps only the 40 worst. Specifically: the 6 header runs of 342, and the 4
   header runs + table0's first row of the balance sheet.
2. Probe: delete the spacer paragraph and re-render. If the whole table moves up by
   ~7–13 pt the spacer is the one-time term; if it moves by 0 it is not.
3. Probe: change every body `w:line="240" w:lineRule="auto"` to `w:line="<pitch>"
   w:lineRule="exact"` with the source pitch. If the drift collapses to a constant,
   the auto/exact mismatch is confirmed as the whole of the accumulation.
4. Probe: set 342's `w:tblBorders` to `w:val="nil"` and re-render. The +0.5 pt/row
   step should disappear if borders are the cause.
5. Source PDFs (not supplied): the true first baseline, to separate "engine model
   wrong" from "Google renders lower".
6. Whether Google substitutes a face for `DejaVuSans`/`DejaVuSerif` (they are not in
   Google Docs' font list) — the substitution changes the natural box by ~0.1 pt per
   line (1.164 vs 1.150), which cannot explain 13–18 pt but should be confirmed.
