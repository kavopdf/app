# 18_displacement, attempt 84 — a BOLD run in a table cell makes Google's row 5.16 pt taller; the table spacer's Google box is 1.87 + 1.73·L, not L

**31 Dec 2026 · fixer run · engine at HEAD `49ac8ef1d5b9c21b` · 342_packing_list · ten live Google renders
(gone.py --no-collect --allow-foreign, release `p2w-att84-342-31dec`) · one LibreOffice render (local) ·
no engine change, no commit to app/ · nothing landed**

Every number below is a render, not a model. `gdisp.py --json` for the dy profile, `pymupdf` on the
render for the table rules (the row heights are measured off the drawn `insideH` rules), the source
PDF's baselines for the target.

---

## 0. The document

`342_packing_list`, solo `18_displacement` (46/47), Google `med_dy 17.4`, `worst 18.6`, `n_out 50 of 51`,
budget 3. LibreOffice is nearly clean on the same docx: `med_dy 1.2`, `n_out 4 of 52`.

HEAD's Google dy profile (gdisp, matched lines, src_y → ren_y):

| line | src | ren | dy |
|---|---:|---:|---:|
| PACKING LIST | 6.12 | 3.66 | −2.46 |
| Invoice SL/2024/00871 … | 21.30 | 22.32 | +1.02 |
| EXPORTER | 60.68 | 61.88 | +1.20 |
| SHREEJI LOGISTICS … | 69.54 | 71.45 | +1.91 |
| CONSIGNEE | 82.68 | 84.97 | +2.29 |
| MERIDIAN CONSULTING … | 91.54 | 94.54 | +3.00 |
| **Carton nos. (table header row)** | 111.18 | 120.34 | **+9.16** |
| **1-40 (first item row)** | 127.18 | 142.00 | **+14.82** |
| 41-72 | 143.18 | 158.50 | +15.32 |
| 73-96 | 159.18 | 175.00 | +15.82 |
| 97-108 | 175.18 | 191.50 | +16.32 |
| MADE IN INDIA | 264.68 | 276.22 | +11.54 |

The dy is a staircase, not a drift: **+3.00 → +9.16 at the table's first row (+6.16), +9.16 → +14.82
between the header row and the first item row (+5.66), then +0.50 per item row.**

---

## 1. THE ROW HEIGHTS, MEASURED OFF THE DRAWN RULES

The docx writes, for all five rows, `<w:trHeight w:val="320" w:hRule="atLeast"/>` (16.0 pt) and in
every cell `<w:spacing w:before="78" w:line="165" w:lineRule="exact"/>` on a 7 pt DejaVuSans run
(the header row's runs additionally carry `<w:b/>`). `w:tblBorders` insideH/top/bottom are
`w:sz="3"` (0.375 pt each).

Drawn `insideH` rule y (pymupdf `get_drawings`, height < 1.5, width > 50) and the row heights they
bound:

| build | rules | row heights |
|---|---|---|
| **Google, HEAD** | 116.5, 137.5, 154.5, 170.5, 187.5, 203.5 | **21.0**, 17.0, 16.0, 17.0, 16.0 |
| **LibreOffice, HEAD** | 107.0, 123.0, 139.0, 155.0, 171.0, 187.0 | **16.0, 16.0, 16.0, 16.0, 16.0** |
| Google, header `w:b` removed | 116.5, 132.5, 149.5, 165.5, 182.5, 198.5 | **16.0**, 17.0, 16.0, 17.0, 16.0 |
| Google, `trHeight 320 → 400` | 116.5, 137.5, 158.5, 179.5, 200.5, 221.5 | 21.0, **21.0, 21.0, 21.0, 21.0** |
| Google, `trHeight 320 → 40` | 116.5, 137.5, 150.5, 164.5, 177.5, 190.5 | 21.0, **13.0, 14.0, 13.0, 13.0** |
| Google, cell `w:before 78 → 0` | 116.5, 133.5, 150.5, 166.5, 183.5, 199.5 | **17.0**, 17.0, 16.0, 17.0, 16.0 |
| Google, `tblBorders` → none | (no rules drawn) | pitch 15.75 (gdisp: 8.16 → 7.91 → 7.66 → 7.41, −0.25 per row) |

So, in Google:

* **a plain cell row = trHeight + the two border strokes** (16 + 0.75 = 16.75, rounded on a half-point
  grid → 17/16 alternating, mean 16.5) — this is the **+0.50 per row** of the profile;
* **a row whose cell runs are BOLD is content-driven at 21.0 pt** for a 7 pt run — 5.0 pt above the
  same row written without `<w:b/>`. It is content-driven because `trHeight 400` leaves it at 21.0
  and `trHeight 40` leaves it at 21.0, while `w:before 78 → 0` takes it to 17.0 (i.e. the row is
  `before + 16.25 + 0.75`);
* **`w:line` is ignored in a cell** — `w:line 165 → 20` (still `lineRule="exact"`) leaves the header
  row at 21.0, and rewriting the header cells to `w:line="240" w:lineRule="auto"` leaves the whole
  page at **14.82, identical to HEAD**. There is no docx-visible lever on the bold box.

LibreOffice lays all five rows at exactly 16.0 with the same bytes. **Both effects are Google-only.**

---

## 2. THE SPACER

Paragraph 6 of the docx (immediately before `<w:tbl>`) is the table spacer:
`<w:spacing w:before="109" w:line="47" w:lineRule="exact"/>` with `<w:rPr><w:sz w:val="2"/></w:rPr>` —
5.45 pt of `before` and a 2.35 pt exact line, 7.80 pt intended.

**Deleting that one paragraph takes Google's median dy from 14.82 to 3.99** (−10.83 pt), the table
header from +9.16 to −1.67 and the last item row from +16.32 to +5.49. So Google lays the spacer at
10.83 pt, not 7.80 — an over-charge of **3.03 pt** on this document, and the rest of the 10.83 is the
height the engine meant it to have. This is attempt 76's finding (`1.87 + 1.73·L` for an empty
paragraph), reproduced independently on a different document.

---

## 3. THE ARMS, ALL MEASURED, NONE CLEAN

Each row is one live Google render of a byte-edited copy of the HEAD build of 342; `gdisp` median
|dy| and the runs outside the check's own tolerance `_tol(size) = min(max(0.35·size, 1.5), 4.5)`
(2.45 pt at 7 pt), budget `max(2, ceil(0.05·n))` = 3.

| arm | median | runs > tol | verdict |
|---|---:|---:|---|
| HEAD | 14.82 | 39 of 41 | FAIL |
| cell `w:before 78 → 0` | 7.64 | — | improves, still FAIL |
| `tblBorders` → none | 7.41 | — | improves, still FAIL |
| header row `w:b` removed (only the header row) | 9.66 | 42 of 44 | −5.16, still FAIL |
| header cells → `w:line 240 auto` | 14.82 | 39 of 41 | NO EFFECT |
| spacer paragraph deleted | 3.99 | 35 of 41 | −10.83, still FAIL |
| **spacer deleted + header bold removed** | **1.17** | **16 of 44** | near miss (budget 3) |
| `trHeight 320 → 400` | 24.82 | — | worse, as predicted |
| `trHeight 320 → 40` | — | — | content-driven probe (see §1) |

The best arm is `nospacer + hdrnobold`: dy is within ±1.7 pt over the whole table and the header
(−1.67, −1.17, −0.67, −0.17, +0.33), leaving only the last block at −3.7…−4.5
(`PUNE -> BENGALURU` −4.31, `MADE IN INDIA` −4.45, `For Shreeji Logistics Pvt Ltd` −3.70,
`Authorised signatory` −3.80) and 16 runs over tolerance against a budget of 3. **Not clean, so not
landed.** No engine byte was changed and the store record for 342 was never written (every render was
`--no-collect`).

---

## 4. WHAT THIS REFUTES AND WHAT IT LEAVES

**Refuted.** (a) There is no docx-visible construct that removes the bold-cell inflation: Google
ignores `w:line` in a cell under both rules, and the row is content-driven at `before + 16.25 + 0.75`
for a 7 pt bold run (attempt 83's "Google lays the style's `w:sz`" is the flow-paragraph analogue of
the same thing — the line box is taken from a size the engine does not control). (b) `trHeight` cannot
buy the border charge back: it is additive, 16 → 16.75 and 20 → 21.0, and it is Google-only, so any
`trHeight` compensation breaks LibreOffice, which lays the same rows at exactly 16.0.

**Three more levers tested against the bold row, all on the header row only, all measured off the
drawn rules** (rules 116.5 → 137.5 means the row is still 21.0):

| lever | header row height | reading |
|---|---:|---|
| header runs `rFonts` DejaVuSans → **Verdana** (the face Google substitutes anyway) | 21.0 | no effect — the inflation is not the substitution |
| header run `w:sz 14 → 12` (7 pt → 6 pt) | **16.0** | the inflation scales with the run size |
| header cell `w:pPr/w:rPr/w:sz 2` (paragraph mark 1 pt) | 21.0 | no effect — Google ignores the mark's size here too |

So the bold box is proportional to the run's own size (2.34 em at 7 pt, ≤ 2.0 em at 6 pt) and there
is no docx-visible lever on it. It is the same shape as attempt 83's flow-paragraph finding: Google
takes the line box from a size the engine does not write.

**Left for the next run.** The spacer is the largest single term and the only one with a lever that
can satisfy both renderers: deleting the spacer and moving its intended height into the first row's
cell `w:before` (Google lays `w:before` 1:1 inside a row, measured here as 4.0 pt for 78 → 0) with
`trHeight` raised to `before + line` on that row gives `before + line` to LibreOffice and
`before + box + border` to Google — the two then agree, and the 3.03 pt over-charge is gone. That is
an engine change in the spacer-writing path (DocxWriter.java, `SPACER_SPEND_FRAC`), not a byte edit,
and it needs a full-corpus conversion and a Google measurement of every moved document before it can
land. It was not attempted in this run.

The bold-cell row inflation (5.0 pt on a 7 pt run) has no engine lever found, so **any document whose
table has a bold header row and no other error larger than that will not be cleared by a spacer fix
alone** — 342 is one: 3.03 (spacer) + 5.16 (bold header) + 0.5 × 4 (border rows) is the whole 14.8.
