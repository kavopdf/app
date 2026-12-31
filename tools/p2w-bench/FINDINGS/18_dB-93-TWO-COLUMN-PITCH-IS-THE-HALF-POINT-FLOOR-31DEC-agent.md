# 18_displacement on the multi-column, non-ruled-table documents: mechanism, lever, blast radius

Read-only investigation. Repo `kavopdf/app` cloned `--depth 50` into `/scratch/work/repo`; the 244-document
corpus fetched whole from the repo's own release `corpus-v1`
(`p2w-all-groups`, `p2w-batch-1`, `pdf-to-word-test-corpus-v3`, `p2w-round2-additions`, `corpus-add-31`;
242 PDFs unpacked, all 7 documents studied here present). No engine file edited, nothing committed.

Every number below is from a file read or a computation run on this pod. Where a number is a model
prediction rather than a committed measurement it is marked **PREDICTED**.

---

## 0. The answer in one paragraph

The four multi-column documents that fail `18_displacement` with a **negative median dy** are written as a
**borderless 2-cell `w:tbl` — one cell per column — with one `w:p` per source line, each positioned by
`w:spacing w:before`, each declared `w:line="240" w:lineRule="auto"`**. Inside such a cell the engine takes
`w:before' = pitch − 1.15 × sizePt` where **`sizePt` is the PDF's unrounded size (8.8 pt, 9.3 pt)** while the
run it writes carries **`w:sz` floored to half-points (`halfPointsDown` → 17 = 8.5 pt, 18 = 9.0 pt)**.
Google lays an auto line at `1.1499 × (the w:sz it is given)`. So every line in the column advances
`1.15 × 8.8 − 1.1499 × 8.5 = 0.3459 pt` **less** than the page drew, and because the pitch is delivered as
`before + box` the deficit **accumulates down the cell**: line *k* sits `k × 0.346 pt` too high. That is
exactly what the committed Google records measure (fits below, R² = 1 to the second decimal). It is a
**per-column pitch error**, not a page-top offset and not a column-order error — `med_dx` is −0.1 to −0.7 pt.
The single engine lever is: **solve the auto line box against the size the run is actually written at
(`halfPointsDown(size)/2`), not against `sizePt`.**

---

## 1. The committed records (`benchmarks/gverify/<name>.json`)

Fields used: `displacement.med_dy / worst_dy / n_out / runs_matched / pages[] / out_runs[]`.
Tolerance in the check is `clamp(0.35 × size, 1.5, 4.5)` pt (`verify_google.py:39`, `:4473`); the per-page
budget is `max(2, ceil(n_judged × 5 / 100))` (`verify_google.py:2756`). Both are confirmed against the records:
`worst_over_tolerance` 2.78 on `61` = 8.56 / (0.35 × 8.8 = 3.08); budget 2 on 39 runs, 3 on 44 runs, 5 on
85–94 runs. **`out_runs` is capped at 40 entries** — `annual-review` has `n_out` 42 with 40 listed,
`balance-sheet-and-profit-loss` 168 with 40, `landscape` 92 with 40, `balance-sheet-two-columns` 90 with 40.

| document | med_dy | worst_dy | n_out | runs_matched | per-page n_out / budget |
|---|---|---|---|---|---|
| 61_two_col_abstract_spanning | −4.4 | 8.6 | 26 | 39 | p1 26 / 2 |
| 27_two_column_left_short_txtpos | −2.5 | 5.3 | 12 | 33 | p1 12 / 2 |
| annual-review-2col-uneven-columns | −6.8 | 13.3 | 42 | 44 | p1 42 / 3 |
| balance-sheet-and-profit-loss | −11.9 | 40.0 | 168 | 172 | p1 82 / 5, p2 86 / 5 |
| landscape-page-inside-portrait-document | 6.3 | 80.0 | 92 | 124 | p2 90 / 5, p3 2 / 2 |
| report-2col-table-spanning-both-columns | 1.7 | 5.1 | 19 | 90 | p1 19 / 5 |
| balance-sheet-two-columns-of-figures | 13.0 | 13.6 | 90 | 94 | p1 90 / 5 |

All seven have `failed == ["18_displacement"]` and nothing else.

**Caveat on provenance.** `docxml` (sha256 of `word/document.xml`) was compared with the built
`tools/engine-verify/--help/<name>.docx`. It matches for **5 of the 7**: 61, 27, annual-review, report-2col,
balance-sheet-two-columns. It does **not** match for `balance-sheet-and-profit-loss`
(docx 08cfa4a1…, record 71ba5b5f…) or `landscape-page-inside-portrait-document`
(docx 5be32574…, record 4b02d78b…, record `at` 2026-12-31T02:43, engine 9a9320bcf5d05b07) — those two
`--help` files are from a different build than the one their record was measured on, so the XML analysis of
those two describes a sibling build. Corpus-wide the same caveat is large: only **114 of the 244** `--help`
docx match their own record's `docxml` (mixed-build population). The three documents this report is about
(61, 27, annual-review) are in the matching set.

### 1b. `out_runs` for the three ramp documents (dy, size, text — the record's own order is by |dy|)

`61_two_col_abstract_spanning` — every run 8.8 pt; the magnitudes fall in a staircase of 0.345:

```
-8.56 "their mean return is not materially high"      -8.21 "yields enough to make commercial crops a"
-7.87 "household and argues that irrigation red"     -7.52 "sufficient condition. The second emphasi"
-7.17 "infrastructure, and treats irrigation as"     -6.82 "emphasises price signals and the availab"
-6.82 "design of irrigation subsidy in the dist"     -6.47 "Existing literature offers two explanati"
-6.47 "results, and section five concludes with"     -6.16 "market for perishable produce, which is "
... down to -3.29 "associated with a shift towards labour i"
```

`27_two_column_left_short_txtpos` — 8.8 pt: −5.30, −4.94, −4.60, −4.24, −3.89, −3.86, −3.53 (×2), −3.50,
−3.18 (×2), −3.15.

`annual-review-2col-uneven-columns` — 9.3 pt: −13.35, −13.00, −12.65, −12.29, −11.94, … −4.58 (plus
−6.91 on the 22 pt title and −4.33 on the 9.6 pt subtitle, which are flow paragraphs above the table).

**The pairing is the tell.** In 61 the value −6.82 appears twice (once per column) and −6.47 twice; in
annual-review −7.38 twice, −7.03 twice. Two runs on the *same row of two different columns* carry the *same*
dy, and dy depends only on the line's index **within its column cell** — not on its position in the document
flow.

---

## 2. What the engine wrote (parsed out of `word/document.xml`)

### 2a. The construct: a borderless 2-cell table, one paragraph per source line, `lineRule="auto"`

There is **no `w:cols`** (the only `w:cols` is the empty `<w:cols w:space="0"/>` in `sectPr`), **no
`w:txbxContent`**, **no `w:framePr`**. The two columns are a table. From
`61_two_col_abstract_spanning/word/document.xml`:

```xml
<w:tbl><w:tblPr><w:tblW w:w="10786" w:type="dxa"/><w:tblInd w:w="1120" w:type="dxa"/>
  <w:tblBorders><w:top w:val="none" .../><w:left w:val="none" .../><w:bottom w:val="none" .../>
    <w:right w:val="none" .../><w:insideH w:val="none" .../><w:insideV w:val="none" .../></w:tblBorders>
  <w:tblLayout w:type="fixed"/>
  <w:tblCellMar><w:top w:w="0"/><w:left w:w="0"/><w:bottom w:w="0"/><w:right w:w="0"/></w:tblCellMar>
</w:tblPr>
<w:tblGrid><w:gridCol w:w="5013"/><w:gridCol w:w="5773"/></w:tblGrid>
<w:tr>  <w:trHeight w:val="4722" w:hRule="exact"/>
  <w:tc><w:tcPr><w:tcW w:w="5013" w:type="dxa"/><w:vAlign w:val="top"/></w:tcPr>
    <w:p><w:pPr><w:snapToGrid w:val="0"/>
      <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="709" w:after="0"
                 w:line="240" w:lineRule="auto"/>
      <w:ind w:left="0" w:right="0" w:firstLine="0"/></w:pPr>
      <w:r><w:rPr><w:rFonts w:ascii="Times New Roman" .../><w:sz w:val="17"/><w:szCs w:val="17"/></w:rPr>
        <w:t xml:space="preserve">The crop pattern of the taluk has changed materially over the last</w:t></w:r>
    </w:p>
    <w:p> ... <w:before="14" ... w:line="240" w:lineRule="auto"/> ... <w:sz w:val="17"/> ... </w:p>
    ... (15 paragraphs in cell 0, 10 in cell 1)
```

Shape per document:

| document | table | rows × cells | `trHeight` | `w:before` per line | `w:line` / `lineRule` | run `w:sz` |
|---|---|---|---|---|---|---|
| 61_two_col_abstract_spanning | 1 | 1 × 2 | 4722 **exact** | 709 then 14 (tw) | 240 / auto | 17 = **8.5 pt** |
| 27_two_column_left_short_txtpos | 1 | 4 × 2 | 2827, 2577, 971, 955 **exact** | 274 then 17 | 240 / auto | 17 = **8.5 pt** |
| annual-review-2col-uneven-columns | 1 | 3 × 2 | 8122, 4540, 1424 **exact** | 172 then 46 | 240 / auto | 18 = **9.0 pt** |
| balance-sheet-and-profit-loss | 2 | 25×4, 22×4 | 360/375/380 **atLeast** | 66–206 | 10 and 170 **exact** | 14 = 7.0 pt |
| landscape-page-inside-portrait-document | 1 | 11 × 8 | 360/380 **atLeast** | 45–79 | 175 **exact** | 14 = 7.0 pt |
| report-2col-table-spanning-both-columns | 1 | 7 × 7 | 345/365 **atLeast** | 25 / 38 | 240 / auto, plus 34 and 16 auto | 18 = 9.0 pt |
| balance-sheet-two-columns-of-figures | 2 | 5×6, 11×6 | 232/240/320 **atLeast** | 48 / 56 | 184 **exact** | 15 = 7.5 pt |

So the corpus splits cleanly: the four documents with the negative-dy multi-column shape use the
**borderless 2-cell exact-height column table with `w:line="240" w:lineRule="auto"`**; the other three are
**ruled content tables with `trHeight … hRule="atLeast"` and `w:line=… lineRule="exact"`** — the class the
ledger has already spent 90+ attempts on.

One more construct appears in the flow of the two documents that are not pure column tables: paragraphs
whose auto line box is **not** 240 — `annual-review` has `w:line="117"` (sz 17) and `w:line="82"` (sz 15);
`report-2col` has `w:line="34"` and `w:line="16"`. Those are the floor branch, and they carry the same defect
in a second form (see §4c).

### 2b. The arithmetic the engine used

From `DocxWriter.java` at HEAD:

* `spacing(int beforeTw, int lineTw, float size, boolean auto, …)` — the auto branch:
  `int boxTw = (int) Math.round(AUTO_LINE_EM * Math.max(1f, size) * TWIPS_PER_PT);` with
  `AUTO_LINE_EM = 1.15f` (`DocxWriter.java:322`, `:740`). It then writes
  `w:before = before + line − boxTw` and `w:line="240" w:lineRule="auto"`.
* `size` at the call sites is the raw PDF size: `cellParaXml(…, float cellSz)` takes
  `float sz = cp.size > 0f ? cp.size : cellSz;` (`DocxWriter.java:12214`) and passes it straight to
  `cellSpacing` → `spacing`.
* the run itself is written with `int half = halfPointsDown(run.sizePt);` (`:8631`), and
  `halfPointsDown` is `Math.max(2, (int) Math.floor(sizePt * 2f))` (`:12335`) — a **floor**, so
  8.8 → 17 → 8.5 pt and 9.3 → 18 → 9.0 pt.

Check against the bytes: for 61 the cell paragraphs carry `w:before="14"`; `14 tw + 1.15 × 8.8 × 20 =
14 + 202.4 = 216.4 tw = 10.82 pt`, which is the source pitch (10.822). So the engine **believes** it has
delivered 10.82 pt. Google instead advances `14 + 1.1499 × 8.5 × 20 = 14 + 195.5 = 209.5 tw = 10.475 pt`.
Deficit: **0.345 pt per line**. For annual-review: `46 + 1.15 × 9.3 × 20 = 46 + 213.9 = 259.9 tw = 12.995 pt`
(source 13.000) versus Google's `46 + 1.1499 × 9.0 × 20 = 46 + 207.0 = 253.0 tw = 12.649 pt` — deficit
**0.351 pt per line**.

The law "Google lays a `lineRule="auto"` line at `(w:line/240) × r_face × size`" is not new — it is what
attempt 89 (kept, 31 Dec) measured on a live render for Arial and Times New Roman (1.1499 em) and it is
written into `HAIRLINE_EM`/`AUTO_LINE_EM`'s comments. The defect is that the writer applies that law to
`sizePt` rather than to the `w:sz` it actually emitted.

---

## 3. What the source PDF draws (PyMuPDF, `get_text("dict")` spans)

| document | page | column x-ranges | first baseline (both columns) | line pitch | type size | last baseline |
|---|---|---|---|---|---|---|
| 61_two_col_abstract_spanning | 1 (595.28 × 841.89) | L 56.00–299.85, R 306.64–536.61 | **313.84** | **10.822** (13 gaps) | 8.80 | 476.17 (L, k=14); 422.06 (R, k=9) |
| 27_two_column_left_short_txtpos | 1 | L 56.00–, R 310.00–538.08 | **127.84** | **10.979** | 8.80 | 226.65 (R, row0 k=9); 363.76 (R, row1 k=5) |
| annual-review-2col-uneven-columns | 1 | L 45.35–287.76, R 307.56–549.96 | **132.65** | **13.000** | 9.30 | 485.65 (L, k=25); 243.65 (R, k=8) |
| report-2col-table-spanning-both-columns | 1 | L 42.52–374.48, R 306.14–552.79 | **113.52** | **12.400** | 9.00 | 323.92 (R) |
| balance-sheet-and-profit-loss | 1 | 4-column ruled table from x0 42.52 | 122.92 (header) | 18.4 row pitch | 7.20 | 582.52 |
| landscape-page-inside-portrait-document | 1 portrait / 2–3 landscape | table 45.35–550.00 | 55.35 (p1) | 12.6 | 9.00 | 816.38 (folio) |
| balance-sheet-two-columns-of-figures | 1 | L 45.35–343.19, R 307.64– | 131.35 | 11.6–12.0 | 7.80 | 283.35 |

Column geometry is reproduced **correctly**: 61's `w:tblInd` 1120 tw = 56.00 pt matches source x0 56.00, and
`56.00 + 5013/20 = 306.65` matches the source's second column x0 306.64. That is why `med_dx` is −0.1 pt.
The columns are placed right; only the **vertical pitch inside them** is wrong.

Note that the source sizes 8.80 and 9.30 are **not half-point multiples**, and 8.80 × 2 = 17.6, 9.30 × 2 =
18.6 — the floor loses exactly 0.3 pt in both, which is why the observed slope is the same 0.345–0.351 in
documents set in two different sizes. `report-2col` is set at **9.00 pt** (an exact half-point, no floor
loss) and its dy does **not** ramp (slope +0.04).

---

## 4. Which mechanism it is

### 4a. Not a page-top offset, not a column-order error — a per-column pitch error

`med_dx` is −0.1 (61), +0.1 (27), −0.7 (annual-review): the columns are in the right place. dy is not
constant: within one cell it is an exact linear function of the paragraph index. Least-squares on the
record's own `out_runs`, mapped to the paragraph index `k` inside its `w:tc`:

| document | cell | k range | dy range | fit |
|---|---|---|---|---|
| 61 | r0 c0 | 0 → 14 | −3.73 → −8.56 | **dy = −3.73 − 0.3446 k** |
| 61 | r0 c1 | 0 → 9 | −3.73 → −6.82 | **dy = −3.73 − 0.3429 k** |
| 27 | r0 c1 | 3 → 9 | −3.18 → −5.30 | **dy = −2.12 − 0.3532 k** |
| 27 | r0 c0 | 3 → 4 | −3.18 → −3.53 | dy = −2.13 − 0.3500 k |
| 27 | r1 c1 | 3 → 5 | −3.15 → −3.86 | **dy = −2.08 − 0.3550 k** (the ramp **restarts** in row 1) |
| annual-review | r0 c0 | 0 → 25 | −4.58 → −13.35 | **dy = −4.58 − 0.3508 k** |
| annual-review | r0 c1 | 0 → 8 | −4.58 → −7.38 | **dy = −4.58 − 0.3500 k** |

Predicted slope `1.15 × 8.8 − 1.1499 × 8.5 = 0.3459` (61, 27) and `1.15 × 9.3 − 1.1499 × 9.0 = 0.3459`
(annual-review). Measured 0.343–0.355. The residual jitter (±0.02 per line) is the twip rounding of
`w:before` (integers of 0.05 pt).

The **intercept** is a second, smaller, non-accumulating effect: dy at k = 0 is −2.1 (27) and −3.7 (61)
= −0.233 em of the written size plus the ramp the flow above the table has already accumulated (61's
abstract is 5 lines at the same 8.8→8.5 floor, worth 5 × 0.346 = 1.73 pt; −1.98 − 1.73 = −3.71 ≈ −3.73
measured). The constant −0.233 em is always **inside** the check's 0.35 em tolerance, so on its own it never
fails the check; the ramp is what fails it, and a column of 9+ lines always exceeds 0.35 em
(3.08 pt / 0.346 = 8.9 lines). That is why `54_two_column_body_full_width_header_footer` (med_dy −2.1,
n_out 0), `62_two_col_newsletter_pull_quote` (−2.0, 0) and `315_gazette_notification` (+0.6, 0) carry the
**same construct and are clean** — their cells hold few lines.

### 4b. The construct that would have to change

Not the table, not `trHeight`, not the column geometry — the **auto line box that is taken out of
`w:before`**: `DocxWriter.spacing()`'s auto branch, `boxTw = round(AUTO_LINE_EM * size * 20)`
(`DocxWriter.java:740`), must be computed from the size the run is written at.

    boxTw = round(AUTO_LINE_EM * (halfPointsDown(size) / 2f) * TWIPS_PER_PT)

With that, `w:before' = pitch − 1.1499 × 8.5`, and Google advances `before' + 1.1499 × 8.5 = pitch`
exactly: the ramp is removed, not reduced. (`AUTO_LINE_EM` 1.15 vs Google's 1.1499 is then a 0.0001 em
residue = 0.008 pt a line — irrelevant.)

### 4c. The same defect in its second form

The floor branch (an auto line whose pitch is smaller than a full box) writes `w:line = pitchTw`, and the
reader reads it as `(w:line/240) × r × size`. Attempt 89 (kept) corrected this by writing
`lineOut = round(240 * pitchTw / (r_face * size * 20))` — again with `size` = `sizePt`. For
`annual-review`'s header, `w:line="117"` at sz 17 is charged by Google `(117/240) × 1.1499 × 8.5 = 4.76 pt`
where the page drew 5.85 pt, and `w:line="82"` at sz 15 is charged 2.95 pt against 4.16 — **2.2 pt of the
document's offset, and the reason its k = 0 intercept is −4.58 rather than −2.1**. The same substitution of
`size` → `halfPointsDown(size)/2` fixes it.

### 4d. The four documents the lever does **not** touch

* `balance-sheet-and-profit-loss` — 4-cell ruled `w:tbl`, `trHeight … atLeast`, `w:line` 10 and 170
  **exact**, one paragraph per cell (so k is always 0: **no ramp**). dy runs −40.0 to +37.2 with both signs
  on adjacent rows. That is row-placement/row-height, the ruled-table class.
* `landscape-page-inside-portrait-document` — 8-cell ruled table, `atLeast`; dy is +8.3 … +11.1 on page 2
  and climbs **+0.75 per row** from row 6 to row 10 — the documented Google `trHeight + 0.75 pt` per ruled
  row (`HYPOTHESES.md` §18_displacement, 27 Nov).
* `balance-sheet-two-columns-of-figures` — 6-cell ruled table, `atLeast`; dy is a near-constant +13.0…+13.6
  (a constant offset, no ramp).
* `report-2col-table-spanning-both-columns` — flow paragraphs in the auto construct but at **9.00 pt**, an
  exact half-point, so the floor costs nothing; dy is flat −2.7 … −5.1 (slope +0.04). Its offset is a
  placement offset around the spanning ruled table, not this lever.

---

## 5. The ledger: has this already been tried and refuted?

`tools/p2w-bench/ATTEMPTS.json`, key `18_displacement`: `attempts = 91`, `status = PARKED`,
`park_reason = "no progress in the last 12 attempts"`, `last = 31 Dec 09:33`, `last_engine = 95de26cc5`.
History has 20 entries (attempts 71–92) and `reasons[]` carries the earlier ones.

**No attempt in the ledger proposes this mechanism.** A search of every `reasons[]` and `history[].reason`
string for `half-point`, `halfPoint`, `round(ed) size`, `floored size`, `boxTw`, `AUTO_LINE_EM * size`,
`8.8`, `9.3` returns nothing. The nearest neighbours, and why each is a different thing:

* **attempt 49–52** — raised `AUTO_LINE_EM` to a per-face constant (DejaVuSerif 1.2002). Refuted: the face's
  box is 1.2002 in Google and 1.1641 in LibreOffice, and `w:before` is shared 1:1, so no single constant
  holds on both renderers (attempt 52: 310/313/321 gained in Google and lost `18_displacement` in
  LibreOffice). This is a **different axis** (which face's em), not the size the run is written at.
* **attempt 67** — the box-exact **cell** arm widened to Arial/TNR/Courier faces. Refuted on the LO leg, and
  it moved the right way where med_dy was positive and the **wrong way where med_dy was negative**
  (`balance-sheet-and-profit-loss` −11.9 → −17.5). That is the `lineRule="exact"` cell branch, not the auto
  branch, and it moves every line by a constant, not by an accumulating per-line term.
* **attempt 68** — the cell arm's gate widened to `line < box`. "Displacement moved only by 0.1–0.5 pt …
  REVERTED". Different branch, different quantity.
* **attempt 80** — the floored auto line's `w:line` written as a fraction. 78 of 244 docxml moved, 11 gained,
  9 lost, one page-count refusal; reverted for want of a predicate. It is the ancestor of attempt 89 and it
  still used `size`.
* **attempt 89 (KEPT)** — the fractional auto-floor line, `lineOut = round(240*pitchTw/(r_face*size*20))`.
  Measured 1 of 244 docxml moved, and scoped **twice on measurement**: pitch 0.90–1.15 em of the type,
  correction ≤ 20 twips a line, **type ≥ 10 pt**. Our three documents are 8.8 and 9.3 pt and are outside
  that scope — and it did not touch the 240 box in `w:before` at all.
* **attempt 83** — "the paragraph style's `w:sz` is the line box Google lays" (a `w:pStyle`/`docDefaults`
  question). Refuted on 342_packing_list; no document cleared.
* **attempt 90/91b** — the table spacer's exact line charged 1.49× by Google; the fold scoped to
  hairline-only documents with gap > 301 tw. Kept, moved 10. Unrelated (it is the `lineRule="exact"` spacer).

So the mechanism is **not** in the refuted set. The one thing the ledger does warn about, and that any
implementation must respect, is attempt 80's failure mode: changing an auto paragraph's bytes also changes
the writer's own page-height sum (`spacingTw` reads `w:line` as twips and never sees the box), so the page
model must be charged the same term or the page-fit ladder moves.

---

## 6. The named lever

> **Charge the auto line box at the half-point size the run is written at.**
> One expression, in `DocxWriter.spacing()`'s auto branch (`DocxWriter.java:740`):
> `boxTw = round(AUTO_LINE_EM * (halfPointsDown(size) / 2f) * TWIPS_PER_PT)`,
> and the same substitution in the floor branch's `lineOut = round(240 * pitchTw / (r_face * size * 20))`.
> Nothing else changes: the table, the `w:tblInd`/`gridCol` geometry, the row heights and the run sizes stay
> byte-identical.

Why it is safe on the other renderer: LibreOffice honours `lineRule="auto"` with its own box
`LO_BOX_EM = 1.1641` (`DocxWriter.java`, attempt 55's measurement). Today the LO advance is
`pitch + (1.1641·sz_w − 1.15·sizePt)` = `pitch − 0.225 pt` per line at 8.8→8.5; after the lever it is
`pitch + 0.0142·sz_w` = `pitch + 0.121 pt`. **The change shrinks the LibreOffice error too** (0.225 → 0.121
pt a line), because the box subtracted moves closer to the box LibreOffice lays. Word, whose single line
height for Times New Roman is the same 1.1499 em, becomes exact.

---

## 7. Blast radius

Measured over the 244 built `.docx` in `tools/engine-verify/--help` (parsed with ElementTree; every
paragraph scanned for `w:lineRule="auto"` + `w:line="240"`):

* **185 of 244** documents carry at least one `w:line="240" w:lineRule="auto"` paragraph (the construct
  whose box is at issue) — **3998** such paragraphs.
* **169 of 244** documents carry at least one such paragraph whose run `w:sz` is **odd** in half-points —
  i.e. the PDF size was not a half-point multiple, so the box subtracted from `w:before` is strictly larger
  than the box Google lays. **1514 of the 3998** paragraphs are in this state. An even `w:sz` can also be
  floored (from e.g. 9.1 → 9.0), so 169 is a **lower bound** on the affected document count.
* **47** documents fail `18_displacement` alone; **39** of them carry at least one odd-`w:sz` auto-240
  paragraph.
* **16** documents carry the borderless 2-cell exact-height **column table** (the multi-column shape):
  20_numbered_list_separate_column_txtpos, 27_two_column_left_short_txtpos, 315_gazette_notification,
  363_warranty_card, 39_small_caps_letter_spacing, 54_two_column_body_full_width_header_footer,
  55_sidebar_box_beside_body, 61_two_col_abstract_spanning, 62_two_col_newsletter_pull_quote,
  67_two_col_with_sidebar, annual-review-2col-uneven-columns, legal-pleading-us-01,
  newsletter-3col-header-footer, newspaper-2col-fullwidth-headline, one-page-rotated-180-degrees,
  product-catalogue-code-left-price-right. **14 of the 16** carry an odd-`w:sz` auto-240 paragraph; only
  **3** are solo-18 (`27`, `61`, `annual-review`). Four of the 16 are clean today (315, 54, 62,
  legal-pleading-us-01) with the same construct, because their column cells hold few lines — the ramp has
  not yet reached the 0.35 em tolerance.
* Worst case per line: the floor can lose up to 0.5 pt of size, so up to `1.15 × 0.5 = 0.575 pt` a line
  (11.5 twips of `w:before`) on the worst paragraph. Every affected document's `w:before` shrinks by
  0.001–0.575 pt per auto line.

---

## 8. Falsifiable prediction

A forward model of Google's layout was written and validated first: `cursor` walks the body,
`box = (w:line/240) × 1.1499 × w:sz` for auto, `w:line/20` for exact, baseline `= cursor + 0.905 × w:sz`,
`trHeight hRule="exact"` rows taken at their declared height, `pgMar top` as the page origin; dy is compared
against the source baselines with the check's own tolerance `clamp(0.35 × size, 1.5, 4.5)`.

**Validation against the committed Google records** (the model, not the lever):

| document | record med_dy | model med_dy | record worst | model worst | record n_out | model n_out |
|---|---|---|---|---|---|---|
| 61_two_col_abstract_spanning | −4.4 | −4.96 | 8.6 | 8.75 | 26 | 27 |
| 27_two_column_left_short_txtpos | −2.5 | −2.66 | 5.3 | 5.49 | 12 | 11 |
| annual-review-2col-uneven-columns | −6.8 | −7.23 | 13.3 | 13.55 | 42 | 40 |

The model reproduces Google to ≈0.3 pt on every one of these three, and reproduces the slope to 0.01 pt per
line. It is therefore a usable predictor.

**With the lever applied** (re-solve `w:before` / `w:line` against `w:sz`; everything else byte-identical):

| document | n_out today | n_out after | worst |dy| after | budget | verdict |
|---|---|---|---|---|---|
| 61_two_col_abstract_spanning | 26 | **0** | 3.03 pt (a 13 pt heading, tol 4.5) | 2 | **PASS** |
| 27_two_column_left_short_txtpos | 12 | **0** | 3.28 pt (a 14 pt heading, tol 4.5) | 2 | **PASS** |
| annual-review-2col-uneven-columns | 42 | **2** | 5.23 pt (the 22 pt title, tol 4.5) | 3 | **PASS** (2 ≤ 3) |

The 2 survivors on annual-review are the header block **above** the table — the 22 pt title
("A year of consolidation", dy −5.23) and the 7.5 pt strapline ("Annual Review 2025-26 · Letter from the
Chair", +2.80 vs tol 2.66). Neither is a column line; the second is one of the floor-branch paragraphs of
§4c. Every one of the 26 + 12 + 42 column lines comes inside tolerance.

**Corpus-wide prediction (falsifiable in one full-corpus Google pass):**

1. On the 3 solo-18 documents above, `18_displacement` flips to pass — Google clean count 41 → 44 (or 43 →
   46, whichever HEAD's count is at the time of measurement).
2. On every document that fails `18_displacement` with **`med_dy < 0` and a ramp whose slope matches
   `1.15 × sizePt − 1.1499 × w:sz/2`**, the median dy moves towards 0 and the sign of the residual ramp
   disappears. Documents whose ramp slope is **not** that number must not move: `report-2col` (9.00 pt, slope
   +0.04), and the 6 column-table documents that are already clean (315, 54, 62, legal-pleading-us-01 and the
   two others) must stay clean.
3. The ruled-table documents (balance-sheet-and-profit-loss, landscape, balance-sheet-two-columns,
   report-2col) must be **unchanged in dy** — they carry the same `w:before` bytes only in flow paragraphs at
   exact half-point sizes.
4. **Refutation condition.** If a full-corpus Google pass shows the 3 documents still failing with the same
   slope (0.345 pt/line), the mechanism is wrong. If they clear but the clean count does not rise because
   another check breaks, the lever is right and the scope is wrong — the natural scope is "the paragraph is
   in the auto construct and `halfPointsDown(size) != size*2`", which is exactly the 1514 paragraphs / 169
   documents of §7.
5. **The risk the ledger names.** `spacingTw` reads `w:line` as twips and never sees the box, so shrinking
   `w:before` also shrinks the writer's own page-height sum on all 185 auto-construct documents and can move
   page-fit decisions. Attempt 80 lost a clean document to precisely that coupling. A per-document page
   count delta of 0 on the 244 is a necessary condition before this arm is worth a Google pass.

---

## 9. What is not determined

* The two `.docx` for `balance-sheet-and-profit-loss` and `landscape-page-inside-portrait-document` in
  `tools/engine-verify/--help` are **not** the bytes their gverify records were measured on (sha256
  mismatch), so §2's construct description for those two is from a sibling build. Their mechanism diagnosis
  rests on the record's dy structure (no ramp / +0.75 per row), which is build-independent.
* Corpus-wide only 114 of 244 `--help` docx match their record, so the blast-radius counts in §7 are counts
  over the `--help` build, not over the engine that produced the committed Google verdicts.
* The exact cause of the −0.233 em first-line constant (dy at k = 0 beyond the ramp inherited from the flow
  above) was not traced into the source; it is measured, it is always inside the 0.35 em tolerance, and it
  is not what fails the check.
* The two survivors on annual-review under the lever (the 22 pt title at −5.23 and the 7.5 pt strapline at
  +2.80) are predicted, not measured; the lever would leave annual-review at 2 of budget 3, i.e. passing but
  not clean.
* No Google render was run in this investigation: all "after" numbers are model predictions validated
  against committed Google measurements.

## 10. Files

* `18DISPLACEMENT-MULTICOLUMN-MECHANISM.md` — this report.
* `18DISPLACEMENT-MULTICOLUMN-TABLE.csv` — the per-document mechanism table (med_dy, worst_dy, n_out,
  runs_matched, per-page n_out/budget, direction, first/last line dy, slope, construct, source geometry).
