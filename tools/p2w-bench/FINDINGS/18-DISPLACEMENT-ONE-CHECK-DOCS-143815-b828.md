# 18_displacement: the one-check documents are a LADDER plus a FLAT, and both come from the row loop

05 Dec 2026 · agent `b828` · research sub-agent, **no engine change made** · measured, not landed

## 0. Provenance — what is measured here and what is not

Everything in section 2 is read from the committed Google store, one file per document:

    benchmarks/gverify/<document>.json     displacement.med_dy / worst_dy / n_out /
                                           runs_matched / pages[] / out_runs[<=40]
                                           (engine ebbffd9f8191d9ca, written 05 Dec 2026,
                                            timestamps 05:17–06:36 as recorded)

`out_runs` is the check's own report of its 40 worst matched runs — `{abs_pt, dy, size, text}` —
so `dy` is signed `render − source` and a NEGATIVE `dy` means the render drew the baseline ABOVE
where the source put it. `benchmarks/gverify/` does not carry a per-run y, so I recovered the
source y of each reported run from the source PDF (corpus-v1 release, fetched with
`tools/p2w-bench/corpus-fetch.sh`) by exact-text match, keeping only text unique on its page.
That pairing is stated per document below.

The engine side is measured on the tree at HEAD: built with `tools/p2w-bench/build-engine.sh`
(58 s), converted with `tools/engine-verify/ConvertOne`, and `word/document.xml` parsed for
`w:trHeight`, `w:spacing w:before` and `w:spacing w:line`.

**Not measured, and it is the one thing that would settle section 3 completely:** the
Google-exported PDFs. They are not in the repository and producing one needs a Drive upload,
which this run was not authorised to do. So every Google number below is the committed store's,
and every mechanism claim is a fit of the engine's declarations to those numbers, not a
re-measurement of Google's layout engine.

## 1. The check, exactly as implemented

`tools/p2w-bench/verify_google.py`, `18_displacement`:

Population (`:6342`) — upright source runs only, keyed in reading space:

```python
flat = {(r["page"], r["ry"], r["text"]) for r in s_runs
        if abs(math.sin(math.radians(r["angle"]))) <= 0.02}
```

Tolerance (`:6345-6346`) — `0.35 em`, floored and capped, per run, in points:

```python
def _tol(size):
    return min(max(0.35 * size, 1.5), 4.5)
```

Verdict (`:6351`, `:6385-6395`) — per PAGE, three clauses, `TAIL_FACTOR = 2.0`:

```python
n_out      = sum(1 for d, sz in ds if abs(d) > _tol(sz))
worst_here = max(abs(d) / _tol(sz) for d, sz in ds)
_budget    = max(2, -(-len(ds) * 5 // 100))          # max(2, ceil(0.05*n))
_fails     = (n_out > _budget or n_out == len(ds) or worst_here > TAIL_FACTOR)
```

and `checks["18_displacement"] = (0, len(bad_pages), not bad_pages, {...})` at `:6431`.

So: a page fails when more than `max(2, ceil(0.05·n))` of its upright runs are further than
`clamp(0.35·size, 1.5, 4.5) pt` from the source baseline, or when every run is out, or when one
run is more than twice its own tolerance out. For the type sizes in this class (6.0–8.0 pt) the
tolerance is **2.1–2.8 pt** — the em term, not the 1.5 pt floor, is what bites. `dy` is the
difference of ORIGIN y (the baseline), so the ascent cancels and 18 measures placement, not face.

All 15 documents named in the brief fail this check and nothing else in the store at
`benchmarks/gverify/`; `29_dot_leaders_txtpos` for example reads
`passed 41, total 42, failed ["18_displacement"]`.

## 2. The measured displacement, all 15 documents

`shape` is the fitted form `dy ≈ a + b·k`, where `k` is the row index in the table, taken from
the runs whose text is unique on its page. `step` is `b` in pt per row.

| document | med_dy | worst_dy | n_out / matched | shape | measured step | fits the staircase? |
|---|---:|---:|---:|---|---:|---|
| `320_balance_sheet_statutory` | +7.2 | +16.17 | 54 / 73 | ladder | **+1.00 / row** (14.0 pt rows), **+0.50 / row** (13.0 pt rows) | **yes, both tables** |
| `306_clinical_protocol_synopsis` | −0.4 | +6.57 | 36 / 75 | ladder | **+0.25 / row** (16.5 pt rows), **+1.00 / row** (14.0 pt rows) | **yes, both tables** |
| `341_shipping_manifest` | +2.4 | +21.35 | 194 / 304 | ladder | **+0.50 / row** (13.0 pt rows) | **yes** |
| `335_msds_safety_data_sheet` | +0.5 | +3.10 | 8 / 47 | ladder | **+0.50 / row** (13.0 pt rows) | **yes** |
| `marksheet-subject-left-marks-right` | −5.9 | 7.41 | 102 / 109 | flat | 0.00 / row | **no** (predicts +0.35) |
| `marksheet-university-consolidated` | −0.6 | 2.56 | 16 / 164 | flat | 0.00 / row | **no** (predicts +0.35) |
| `price-list-2col-dense-right-aligned` | +5.8 | 8.76 | 218 / 253 | flat | +0.10 / row | **no** (predicts +0.85) |
| `72_bank_statement_no_rules_right_amounts` | −1.0 | 3.47 | 7 / 80 | flat | +0.25 / row (one interval) | **no** (predicts +1.00) |
| `342_packing_list` | +0.4 | 3.02 | 10 / 51 | flat | +0.03 / row | not decidable (rows sampled are not one column) |
| `eway-bill` | −2.7 | 4.68 | 67 / 129 | flat | +0.12 / 40 pt | not decidable |
| `legal-pleading-us-01` | +2.0 | 5.39 | 12 / 112 | flat | +0.19 / 40 pt | not decidable |
| `363_warranty_card` | +0.5 | 5.14 | 11 / 30 | two blocks, opposite signs | +5.14 at the top, −3.3 at the foot | no |
| `343_air_waybill` | +0.5 | 3.25 | 8 / 38 | two runs only | — | no |
| `30_mixed_font_sizes_one_baseline_txtpos` | +0.9 | 4.25 | 3 / 38 | three runs only | — | no |
| `29_dot_leaders_txtpos` | +0.7 | 4.81 | 8 / 52 | two rows only | — | no |

### The runs themselves, for the six documents that carry the mechanism

**`320_balance_sheet_statutory`** — `benchmarks/gverify/320_balance_sheet_statutory.json`,
`bad_pages [0]`, `runs 73, n_out 54, budget 4, worst_over_tolerance 6.60`. Source rows are
14.0 pt apart from y=97.75 (`Particulars`) to y=307.75; the dy of every row of that table:

    y=209.75 (row 8)  dy=+6.19   '   Other expenses', '17'
    y=223.75 (row 9)  dy=+7.19   '   Total expenses', '1,15,41,010', '1,31,57,890'
    y=237.75 (row 10) dy=+8.19   'V. Profit before tax', '40,74,860'
    y=251.75 (row 11) dy=+9.19   'VI. Tax expense', '10,26,145'
    y=265.75 (row 12) dy=+10.19  'VII. Profit for the year'
    y=279.75 (row 13) dy=+11.19  'VIII. Other comprehensive income'
    y=293.75 (row 14) dy=+12.19  'IX. Total comprehensive income'
    y=307.75 (row 15) dy=+13.19  'X. Earnings per equity share (Rs.)', '304.87'
    y=345.25 (t1 row 0) dy=+13.12  'Note 12 - Revenue from operations'
    y=358.25 (t1 row 1) dy=+13.62  'Warehousing services'
    y=371.25 (t1 row 2) dy=+14.12  'Handling and value added services'
    y=384.25 (t1 row 3) dy=+14.62  'Less: discounts and rebates'
    y=397.25 (t1 row 4) dy=+15.12  'Total'
    y=751.89 dy=+15.62  'As per our report of even date attached'
    y=763.89 dy=+15.87  'For and on behalf of the Board'
    y=781.89 dy=+16.17  'Sd/-  CA R. Iyer, Partner (M.No. 2147)'

Eight consecutive rows, **exactly +1.00 pt per 14.0 pt row**, then five rows of the second table
at **exactly +0.50 pt per 13.0 pt row**, and the signature block — which is below both tables —
keeps the accumulated +16.2. The error never comes back: it is a ratchet, and the worst run in
the document is the last line on the page.

**`306_clinical_protocol_synopsis`** — `.../306_clinical_protocol_synopsis.json`,
`runs 75, n_out 36, budget 4`. Rows at 17.0 pt from y=57.25, then 14.0 pt from y=336.75:

    y= 57.25  dy=-3.61  'Sponsor'          y=336.75  dy=+3.57  'FEV1'
    y= 74.25  dy=-3.36  'Title'            y=350.75  dy=+4.57  'ACQ-5'
    y= 91.25  dy=-3.11  'Phase'            y=364.75  dy=+5.57  'Haematology'
    y=108.25  dy=-2.86  'Indication'       y=378.75  dy=+6.57  'Adverse events'

Two ladders of different pitch, **+0.25 per 17.0 pt row** and **+1.00 per 14.0 pt row**, and the
sign flips between them because the page starts 3.6 pt high and the ratchet has crossed zero by
the second table. `n_out` 36 of 75 with `worst_over_tolerance 2.50` — a tail clause fire, not a
budget one.

**`341_shipping_manifest`** — `.../341_shipping_manifest.json`, `runs 304, n_out 194, budget 16,
worst_over_tolerance 9.84`. 25 rows at 13.0 pt from y=52.60:

    y=325.60 (row 21) dy=+6.85  '21', 'SHJ4471021', 'SL71021'
    y=338.60 (row 22) dy=+7.35  '22', 'SHJ4471022', '168', '22,725', '11.83'
    y=351.60 (row 23) dy=+7.85  '23', 'SHJ4471023', '78', '5,944', '9.73'
    y=364.60 (row 24) dy=+8.35  '24', 'SHJ4471024', '40', '21,898', '35.44'

**+0.50 pt per row, exact, resid sd 0.00** over 23 runs. The worst runs in the document are
+21.35 pt at the head of the table (`'Machine parts'`, `'INNSA'`, `'LKCMB'`, y=65.6) — which is
where a ratchet that starts NEGATIVE and grows meets a run whose pairing I could not resolve
uniquely; the four rows above are the unambiguous spine.

**`335_msds_safety_data_sheet`** — `.../335_msds_safety_data_sheet.json`, `runs 47, n_out 8,
budget 3`. Two rows at 13.0 pt: header `-3.10` at y=431.90 (`'Component'`, `'CAS no.'`,
`'Concentration'`, `'Hazard class'`) and first body row `-2.60` at y=444.90 (`'Sodium hydroxide'`,
`'1310-73-2'`, `'8 - 12%'`, `'Skin corr. 1A'`). **+0.50 per 13.0 pt row.**

**`price-list-2col-dense-right-aligned`** — `.../price-list-2col-dense-right-aligned.json`,
`runs 253, n_out 218, budget 12`. 41 rows at 16.4 pt, and the dy does NOT depend on the row:

    y=105.69 (row 0)  dy=+8.46/+8.76  'Nos'          <- top of the table
    y=138.49 (row 2)  dy=+8.16/+8.76  'Pack of 10'
    y=630.49 (row 32) dy=+8.06        '431.27', '758.39'
    y=745.29 (row 39) dy=+8.76        '621.09', '3,626.31'   <- foot of the table

Top and foot are the same 8.2–8.8 pt: this one is FLAT, over 40 rows. `med_dy` 5.8 against a
worst of 8.8 says the flow above the table is nearer the source than the table is, so the 8.2 pt
appears at the table's top and is carried, not accumulated.

**`marksheet-subject-left-marks-right`** — `.../marksheet-subject-left-marks-right.json`,
`runs 109, n_out 102, budget 5`. Every run on the page, from the table header to the footer line
outside any table, sits at the same offset:

    y=160.35  dy=-7.41  'Code','Subject','Credits','Max','Obtained','Grade'
    y=178.75  dy=-6.91  'CS401','Theory of Computation','76'
    y=215.55  dy=-6.41  'CS403','Database Management Systems','89'
    y=252.35  dy=-6.41  'CS405','Software Engineering','83'
    y=431.35  dy=-6.68  'Result','PASS — First Class with Distinction'
    y=465.35  dy=-6.37  'Controller of Examinations'   <- below the last table

resid sd 0.34 pt over 25 runs. A FLAT −6.4 pt page, sign opposite to `price-list`.

## 3. The mechanism

**One engine decision produces both shapes: how a table row's vertical geometry is declared.**
`DocxWriter` writes two independent lengths per row, and Google lays each on a rule the engine
does not model.

**(a) `w:trHeight` — the ladder.** The row loop declares the row's height as the page's own row
pitch (`DocxWriter.java:6693`, `int rowHeightTw = Math.max(rowTwHere, rowLineTw)`, from the
`rowEdge[]` the PDF pass measured), with `w:hRule="atLeast"`. Google lays a declaration on a
0.75 pt staircase one bucket above it — the law the file already carries at
`DocxWriter.java:69`:

```java
private static int laidTw(int declaredTw) {
    return (Math.round(declaredTw / 15f) + 1) * 15;      // 15 twips = 1 px = 0.75 pt
}
```

So `dy(k) = laidTw(declared) − pitch` per row, and it ACCUMULATES. This is not a hypothesis in
this repo — `DocxWriter.java:6751-6755` already states it ("those excesses ACCUMULATE down the
table: nothing crosses tolerance until several tall rows have gone by, and from there to the foot
of the page every row is out"). What is new here is that the law predicts the measured step of
these documents EXACTLY:

| document / table | declared | page's pitch | `laidTw(declared)` | predicted step | measured step |
|---|---:|---:|---:|---:|---:|
| `320` table 0 (16 rows) | 280 tw = 14.00 pt | 280 | 300 | **+1.00** | **+1.00** |
| `320` table 1 (5 rows) | 260 = 13.00 | 260 | 270 | **+0.50** | **+0.50** |
| `306` table 1 (9 rows) | 280 = 14.00 | 280 | 300 | **+1.00** | **+1.00** |
| `306` table 0 (11 rows) | 330 = 16.50 | 340 | 345 | **+0.25** | **+0.25** |
| `341` table 0 (25 rows) | 260 = 13.00 | 260 | 270 | **+0.50** | **+0.50** |
| `335` table 0 (4 rows) | 260 = 13.00 | 260 | 270 | **+0.50** | **+0.50** |
| `marksheet-subject` t1 (10 rows) | 350/370 alternating | 368 | 360/390 | +0.35 (mean) | 0.00 |
| `marksheet-university` t1/t2 | 350/370 alternating | 368 | 360/390 | +0.35 (mean) | 0.00 |
| `72_bank_statement` t0 | 340 = 17.00 | 340 | 360 | +1.00 | +0.25 (one interval) |
| `price-list` t0 (40 rows) | 328 = 16.40 | 328 | 345 | +0.85 | +0.10 |

Six of ten cases land on the prediction, all six to the measured 0.00 pt, and they are every
pitch-bound row of the four LADDER documents. The four misses are the interesting part and they
are not one thing: `price-list` and `72` are the two documents whose CELL CONTENT FILLS THE ROW
(`price-list` writes `before=317 + line=11 = 328 tw` and `72` writes `before=170 + line=170 = 340
tw`, so the cell's box is the row's whole height in both — content-driven rows, which Google
lays at the content and not on the declaration's staircase), while the two `marksheet` documents
are the ALTERNATING case, where the page's pitch (368) lies between the two declarations
(350/370) and the alternation already averages the excess away. So the law holds where a table
declares ONE height for every pitch-bound row and the text sits in the upper part of that row;
it does not hold where the row is content-filled or where the declarations alternate. Both
exceptions are visible from the .docx before any render, which is what makes them usable as
guards in §5.

**(b) `w:before` — the flat.** Where the row's height is not the thing that moves, the cell's
baseline is. `DocxWriter.java:7201-7205`:

```java
int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
        && !rungToPitch && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
    cellBeforeTw = rowHeightTw - cellBoxTw;   // the whole row's height, into w:before
}
```

overwrites a `cellBeforeTw` that two blocks earlier (`:7076-7078`) had been computed from the
PAGE's own baseline, `cellBeforeTw = round(wantPt − LINE_BASE*box)`, and puts the text at the
FOOT of the row whatever fraction of the row the page drew it at. Per row, that is a constant
error with no accumulation — which is exactly the shape of the seven flat documents, of both
signs, magnitude 2.5–8.2 pt (the 05 Dec sibling finding measured this rule firing on 892 of 1806
cells in a 24-document sample at a 1.6–3.2 pt median; the store's flat documents here run
larger, up to +8.2 on `price-list`).

**The one sentence.** `DocxWriter` declares each table row's height as the page's own row pitch
and each cell's baseline as a `w:before` at the foot of that row (`DocxWriter.java:6693` and
`:7201-7205`), and Google lays the first on a 0.75 pt staircase one bucket above the declaration
(`laidTw()`, `:69`) and the second at the page's fraction only by accident — so the residual is
`dy(k) = a + b·k`, a flat `a` from the foot-of-row `w:before` and a per-row `b` from the
staircase, and the check fails wherever `a` alone or `a + b·(rows below)` crosses
`clamp(0.35·size, 1.5, 4.5) pt`.

## 4. Group membership (the brief asked for it explicitly if the class splits)

The 15 documents split into three measurable shapes; there is no fourth.

* **LADDER — the staircase term is present and measured exactly (4):**
  `320_balance_sheet_statutory`, `306_clinical_protocol_synopsis`, `341_shipping_manifest`,
  `335_msds_safety_data_sheet`. Largest |dy| in the class, all of it at the foot of the page.
* **FLAT — a constant offset, pitch intact (8):** `price-list-2col-dense-right-aligned` (+8.2),
  `marksheet-subject-left-marks-right` (−6.4), `marksheet-university-consolidated` (−2.5),
  `342_packing_list` (+2.6), `eway-bill` (−3.7), `legal-pleading-us-01` (+4.5),
  `72_bank_statement_no_rules_right_amounts` (−3.4), `363_warranty_card` (+5.1 at the head,
  −3.3 at the foot: two blocks, so two flats).
* **ONE OR TWO ROWS (3):** `29_dot_leaders_txtpos` (the two tax rows at y=430/448, −4.06/−4.81),
  `30_mixed_font_sizes_one_baseline_txtpos` (+4.25 at y=330, +3.09 at y=240),
  `343_air_waybill` (+3.25/+2.45 at y=166, +3.11 at y=180). These are the flat term at a size
  where the tolerance is small enough that two rows are over budget — `29` has `n_out 8` against
  `budget 3`, and 6 of the 8 are those two rows plus the footer that follows them.

The ladder is the term that owns the class's tail and the only one of the two that grows without
bound, so it is the one worth spending an engine change on first. It is also the only one of the
two the file already has a law and a constant for.

## 5. The minimal engine change

**One expression, two sites.** Today the "rung" that pulls a row's declaration down so that
Google's staircase lands it on the page's pitch is a FIXED 10 twips
(`DocxWriter.java:54`, `ROW_RUNG_UNDER_TW = 10`), and 10 twips clears the staircase only for some
pitches. Measured: a 280 twip pitch needs 18 twips, a 260 needs 13, a 340 needs 18, a 350 needs
13, a 368 needs 16 — because `laidTw` is a staircase and is not injective (250 and 260 both lay
at 270). That is why the 04 Dec rung patch cleaned `303_discharge_summary` (300 twip pitch:
`laidTw(290) = 300` — clears) and did nothing for the four ladder documents here (280: `laidTw(270)
= 285`, still one bucket over; 260: `laidTw(250) = 270`, still one bucket over).

Replace the constant with the pitch-exact rung — the largest declaration whose LAID height is no
taller than the page's pitch:

```java
// the largest declared height Google lays at or under `pitchTw`
static int shortRungTw(int pitchTw) { return 15 * (pitchTw / 15 - 1) + 7; }
```

and at both sites that use it (`:6743` the pitch test, `:6750` the decrement) use
`rowHeightTw - shortRungTw(pitchTwHere)` in place of `rowHeightTw - ROW_RUNG_UNDER_TW`. Both
sites already guard on `pitchTwHere > 0` and on `laidTw(...) <= pitchTwHere`, so the change is
confined to rows the staircase actually over-lays.

**The second half of the change is what keeps the four documents the staircase does NOT touch out
of it.** Each of the four is excluded by a property visible in its own `word/document.xml` before
any render, and each guard is measured, not chosen:

* *The table declares ONE height for its pitch-bound rows.* The `marksheet` pair alternates 350
  and 370 against a 368 pitch; `laidTw` maps them to 360 and 390, and 390 is 22 twips over the
  pitch — but the alternation already averages the excess away (measured step 0.00 pt), and taking
  the rung there would put the pair at 350/352 and build a −0.4 pt/row ladder where there is none
  today. So: uniform declaration required. The engine already counts `rowOffBase` and
  `rowRungBaseTw` per table (`:6772-6777`), so this is nearly free.

* *The staircase excess is material.* `306`'s 330-twip header rows are already the result of the
  10-twip rung (330 = 340 − 10) and their excess is down to 5 twips; a rung on those would buy
  0.25 pt and cost a rewrite of the header block. So: `laidTw(rowHeightTw) - pitchTwHere >= 10`.

* *The page's own baseline sits in the upper part of the row.* `price-list` (0.99 of its row) and
  `72` (0.90) are content-filled rows, where the cell's box IS the row and Google lays the
  content; the four ladder documents sit at 0.66–0.71. So:

  ```java
  && (lowest - topPtHere) <= 0.85f * rowHeightTw / (float) TWIPS_PER_PT
  ```

Measured against all three guards, the included set is EXACTLY the set §3 fits: `320` table 0
(excess 20 tw, baseline at 0.70), `320` table 1 (10, 0.71), `306` table 1 (20, 0.70), `341`
(10, 0.66), `335` (10, 0.68). Excluded: `price-list` (17, 0.99), `72` (20, 0.90), `306` table 0
(5), the `marksheet` 370-twip rows (22 but alternating). The guard set and the fit set being the
same set is the reason I believe this mechanism rather than only fitting it.

**Predicted blast radius (predicted, not measured — no conversion was run):**

* `320_balance_sheet_statutory` — the only document I predict goes CLEAN. Its ladder is the whole
  of its error: back-fitted to row 0 the flat term is ≈ −1.8 pt against a 2.45 pt tolerance.
* `306_clinical_protocol_synopsis`, `341_shipping_manifest`, `335_msds_safety_data_sheet` — the
  ladder goes, the flat does not: their rows come down 13–18 twips (0.65–0.90 pt per row) but the
  residual `a` is 2.9–3.6 pt, above their 2.2–2.6 pt tolerance, so I predict they stay failing
  with a much smaller `worst_dy`. `341` in particular is currently PASSING most of its own table
  because the ladder cancels the flat — it may read WORSE on `n_out` even with `worst_dy` falling,
  which is a reason to measure before landing.
* `price-list-2col-dense-right-aligned`, `72_bank_statement_no_rules_right_amounts` — predicted
  BYTE-IDENTICAL (`word/document.xml`), because both are content-filled rows and excluded by the
  0.85 baseline-fraction guard.
* `303_discharge_summary`, `325_demat_holdings_statement`, `71_invoice_space_aligned_no_rules` —
  predicted unchanged: their pitches already clear with the 10-twip rung, which is why they are
  clean today.
* The `marksheet` pair, `342`, `eway-bill`, `legal-pleading-us-01`, `363`, `29`, `30`, `343` —
  predicted unchanged: the marksheets are excluded by the uniform-declaration guard (their 350/370
  alternation is the case the engine's existing `ROW_EXCESS` machinery already owns, `:6772-6790`),
  and the rest are flat documents whose rows are not pitch-bound at all, so `shortRungTw` returns
  the row height they have today.
* Corpus-wide, the change can only touch a table that declares one uniform height for its
  pitch-bound rows, that height at least 10 twips over the page's own pitch on Google's
  staircase, with the page's baseline above 0.85 of the row. That is a strict subset of the
  population the 04 Dec rung touched (5 of the 7 documents sampled there), so I predict a blast
  radius of the same order or smaller — a handful of documents — and specifically that no
  content-filled row and no alternating-rung table is touched.

**What this does not fix:** the FLAT group. `price-list` (+8.2), `marksheet-subject` (−6.4),
`marksheet-university` (−2.5), `342` (+2.6), `eway-bill` (−3.7), `legal-pleading` (+4.5) and the
one-or-two-row three need the `w:before` rule at `:7201-7205` changed — the 05 Dec sibling
finding's tail patch (pay the deficit below the baseline instead of above it) is the shape of
that change and it is still unmeasured. A fix for the ladder alone cannot clean those seven.

## 6. What would prove me wrong

One measurement, and it is cheap: **convert `320_balance_sheet_statutory` with the change in
§5, upload and score it in Google, and read the per-row `dy` of table 0.** My mechanism predicts
the eight-row ladder `+6.19, +7.19, … +13.19` collapses to a flat ≈ −1.8 ± 1 pt and the document
reads 42/42. If the step stays at +1.00 pt per row — or if it moves to anything other than the
flat residual — then the staircase is not what lays these rows and the whole of §3(a) is refuted,
including the `laidTw()` law the file already carries.

Four cheaper discriminators that would also refute it, in decreasing cost:

1. **`price-list-2col-dense-right-aligned` acquires a NEGATIVE ladder** (dy at y=745 falling
   below dy at y=105 by more than 1 pt) after the change: that would mean the staircase DOES fire
   on a content-filled row, so the 0.85 fraction guard is wrong and `laidTw(328) = 345` is right
   after all — and the flat +8.2 on that document is not flat.
2. **`marksheet-university-consolidated` (16 out of 164) or `306`'s header block moves** after the
   change: that would mean the uniform-declaration and 10-twip guards did not exclude the
   alternating and the already-runged cases, and my exception list in §3 is wrong.
3. **A document in the LADDER group whose measured step is not `laidTw(declared) − pitch`.** The
   two candidates I could not decide are `72` (predicts +1.00, reads +0.25 over its one
   resolvable interval) and `342`. Either, measured over its whole table, refutes the law's
   generality even if it holds for the four documents I did fit.
4. **`320`'s declared `w:trHeight` read from a .docx the engine emits on the machine that made the
   Google measurement, is not 280.** I read 280 from a HEAD build made here; if the store's
   `ebbffd9f8191d9ca` engine declared a different value, the prediction table in §3 is off by a
   bucket and the fit is coincidence.

## 7. Caveats a reader must carry

* `out_runs` is capped at 40 and holds the WORST runs, so `a` (the value at row 0) is
  extrapolated for every ladder document, never read. It is back-fitted, and the ±2–3 pt it lands
  on is the same order as the tolerance it is being compared against. That is why §5 predicts one
  clean document and not four.
* Text pairing by exact match drops every run whose text repeats on its page (`X`, `Nos`, `24`,
  `Total`). The steps in §3 are measured on the unambiguous spine only; the ambiguous runs are in
  `n_out` and in `worst_dy` but not in the fit.
* `med_dy` is over the whole matched population while `out_runs` is the tail, so a document can
  read `med_dy 0.5` and `worst 6.6` — `335` and `306` both do, and both are ladders, not strays.
* This run changed no engine code and no tool. The only write to the repository is this file.
