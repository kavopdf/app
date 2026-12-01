# 18_displacement: a single-line cell that fills its row is written with a HAIRLINE box, and Google draws that box at the foot of the row

**02 Dec 2026, relay/fixer slot 00:14 IST. Engine HEAD `2d7332b40254490c`; patched `1c719f9d53b235ee` (then
the final build). One document measured in Google on both sides, six in LibreOffice, zero worse.**

## 1. What was measured, and on what

`74_balance_sheet_indented_subitems` — one page, TWO tables of identical geometry: 17.00 pt rows
(`w:trHeight w:val="340" w:hRule="atLeast"`), 8.5 pt text, no rules drawn. It fails `18_displacement`
alone (41/42) and the two tables disagree with each other.

Reading the emitted `word/document.xml` by row:

| table | rows | cell `w:before` / `w:line` | `rowParts` | Google dy (HEAD) |
|:--|--:|:--|--:|:--|
| A (indented sub-items) | 4 | **170 / 170** | 2 (multi-line) | **+0.20 … +0.95** — inside a 3.05 pt tolerance |
| B (current liabilities) | 6 | **328 / 12** | 1 (single-line) | **+3.64 … +4.64** — over it, every row |

Same page, same pitch, same face. The only difference is the box: table A carries half the row as its line
box, table B carries 0.6 pt.

## 2. The mechanism (one line of the writer)

`DocxWriter.java:7010` is the DEFICIT RAISE: a cell whose content is shorter than its row is filled to the
row by `cellBeforeTw = rowHeightTw - cellBoxTw`. For a **single-line** cell `cellBoxTw` is the hairline
(`0.069 em`), so the raise writes the WHOLE row into `w:before` and 0.6 pt into `w:line`:

    before=328  line=12     (of a 340 twip row)

LibreOffice charges `before` and draws the baseline the page drew, so the construct looks faithful in the
proxy. **Google floors a line box at 0.069 em and places the baseline FROM THE BOX**, so the same bytes land
the text at the foot of the row — 3.4 pt low, one row's worth of `before` spent where Google does not spend
it. Table A is untouched because its `rowParts > 1` path already uses the row's own line as the box.

## 3. The change

At the raise, a single-line cell whose box is less than half its row takes **half the row** as its box:

```java
if (rowParts <= 1 && rowTwHere > 1 && cellBoxTw * 2 < rowTwHere) {
    cellBoxTw = Math.max(1, Math.min((int) Math.round(rowTwHere / 2.0), rowHeightTw - 1));
}
cellBeforeTw = rowHeightTw - cellBoxTw;
```

This is not a new construct: it is exactly what table A of the same page already writes, and what every
multi-line cell in the corpus writes.

## 4. Measured, both sides

| document | renderer | HEAD | patched |
|:--|:--|:--|:--|
| 74_balance_sheet_indented_subitems | **Google** (upload → Doc → export PDF → `verify_google.py`) | 41/42, med_dy 1.5 worst 4.6, 1 bad page | **42/42, med_dy 1.0 worst 2.5, 0 bad pages** |
| 74_balance_sheet_indented_subitems | LibreOffice | 41/42, 18:1 m1.7 w3.3 | **42/42, 18:0 m1.7 w1.7** |
| 16_right_aligned_amounts_txtpos | LibreOffice | 41/42, 18:1 m1.9 w3.7 | **42/42, 18:0 m1.9 w1.9** |
| 362_price_list_dense | LibreOffice | 41/42, 18:1 m1.6 w5.2 | **42/42, 18:0 m0.9 w4.1** |
| 402_calendar_month_grid | LibreOffice | 47/47 PASS | 47/47 PASS — unchanged |
| 64_newspaper_uneven_columns_ad_boxes | LibreOffice | 42/42 PASS | 42/42 PASS — unchanged |
| 75_merged_header_cell_three_columns | LibreOffice | 43/47, 18:1 m6.4 w11.4 | 43/47, 18:1 m5.3 w11.4 — 18 still fails, med improved |

**3 documents FAIL → PASS, 0 PASS → FAIL, on the six documents measured.**

The Google row is not an inference. The probe that produced it was `74_balance_sheet_indented_subitems`
with **all ten cells hand-rewritten to `170/170`** and nothing else changed; the engine's own output for
that document after this patch is **byte-identical in `word/document.xml`** to that probe (`diff` of the two
`document.xml` payloads: equal).

Also measured and REFUTED on the way, in Google, same document:

| probe | bytes | Google 18_displacement | verdict |
|:--|:--|:--|:--|
| vB: whole row as the box | before=0 line=340 | med −4.2, worst 6.0 | **refuted** — Google places the baseline from the box, so a full-row box puts the text 4 pt HIGH |
| vD: quarter row / three quarters | before=85 line=255 | LO dy 0.91 | not pursued |

So the box is a real lever with a measured optimum at half the row, not a monotone one.

## 5. What is NOT claimed

* **No corpus-wide measurement.** Six documents were A/B'd in LibreOffice and one in Google. The change
  touches every single-line raised cell in the corpus, and `regress.py --check` cannot be satisfied inside
  this slot (it needs the 214-document conversion and the ~43-minute score). **The next run must run
  `score-slice.py` to DONE and then `regress.py --check` before this lands.** The patch is in
  `patches/18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC.patch`.
* `75_merged_header_cell_three_columns` still fails 18 (merged cells are excluded by `vspan <= 1`), so this
  is not the whole class. It is one construct inside it.
* The other half of the class — the 0.75 pt row-pitch step and the ~4 pt constant offset of
  `18-DISPLACEMENT-ROW-PITCH-IS-A-0.75PT-STEP-01DEC-fixer.md` — is untouched by this change.

## 6. The falsifier for the next run

Re-measure the 20 documents whose only stored failure is `18_displacement` in Google, both sides, and require
**no document worse**. The three that moved in LibreOffice here (`74`, `16_right_aligned_amounts_txtpos`,
`362_price_list_dense`) are the ones to check first, and `table-with-no-header-row` — the class's worst
document (156 of 215 runs out) — is the one most likely to move either way.
