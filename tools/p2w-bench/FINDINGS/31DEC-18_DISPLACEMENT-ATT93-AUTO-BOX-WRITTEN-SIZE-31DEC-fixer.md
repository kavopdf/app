# 18_displacement, attempt 93 (31 Dec 2026): the auto construct's box is the size the run is written at — the mechanism is real and clears two solo-18 documents, and the arm still costs two

Built, measured in Google on all 68 documents it moved, **reverted**. Tree, corpus and store are
back at HEAD `9a9320bcf5d05b07`. `regress.py --check` PASS. Google clean 44 of 244, LibreOffice 77,
refused 0 / 0.

## 0. Where the run started

Both refusal counts 0 (`gverify.py --report`: google 0 of 244, libreoffice 0 of 244), `snapshot.py`
CLEAR (68 frozen, 0 still open) → **Stage C** is open. `classpick.py` suggests `18_displacement`
(191 documents; 47 fail it alone). `selfcheck.py`: 221 tools, 5 start, 0 broken.

## 1. The mechanism (found by a sub-agent, verified in the code)

`DocxWriter.spacing()`'s auto branch (`DocxWriter.java:740`) writes

    w:before = (beforeTw + lineTw) - boxTw,  w:line="240" w:lineRule="auto"
    boxTw    = round(AUTO_LINE_EM * size * 20)        // size = the PDF's size, e.g. 8.8 pt

while the run it is written for carries `w:sz` **floored to half points**
(`halfPointsDown`, `:12335`: 8.8 → 17 = **8.5 pt**). Google lays its line box at 1.1499 em of the
`w:sz` it is given, so the advance is

    w:before + 1.1499 * writtenSize = pitch - 1.15*8.8 + 1.1499*8.5 = pitch - 0.346 pt

— short by 0.346 pt on every line, and because the pitch is delivered as `before + box`, the deficit
**accumulates** down the column.

Measured on the committed store's own `out_runs` by the sub-agent (fits over k = line index):

| document | slope (pt/line) | predicted 1.15·8.8 − 1.1499·8.5 |
|---|---:|---:|
| `61_two_col_abstract_spanning` c0 | −0.3446 | 0.3459 |
| `61_two_col_abstract_spanning` c1 | −0.3429 | 0.3459 |
| `27_two_column_left_short_txtpos` c1 | −0.3532 | 0.3459 |
| `annual-review-2col-uneven-columns` | −0.3508 | 0.3459 |

## 2. The change

```java
float writtenSize = Math.max(1f, halfPointsDown(size) / 2f);
int boxTw = (int) Math.round(AUTO_LINE_EM * writtenSize * TWIPS_PER_PT);
```

Engine `e31482fee13cbe04`, 244/244 converted, **68 of 244 `word/document.xml` moved**, all 68
rendered through Google and LibreOffice (release `p2w-att93-boxsz-31dec`, suffix `att93boxsz`).

## 3. Google, before → after (every document that changed a verdict)

| document | before | after | |
|---|---|---|---|
| `27_two_column_left_short_txtpos` | 41/42, n_out 12, worst 5.3 | **42/42 CLEAN**, n_out 0, worst 2.9 | GAIN |
| `61_two_col_abstract_spanning` | 41/42, n_out 26, worst 8.6 | **42/42 CLEAN**, n_out 0, worst 2.7 | GAIN |
| `34_monospace_document` | 40/42 | 41/42 | +`23_line_pitch` |
| `academic-paper-ieee-2col-abstract` | 39/40 | 40/40 | +`26_text_overlap` |
| `table-inside-two-column-page` | 45/46 | 46/46 | +`23_line_pitch` |
| `315_gazette_notification` | **42/42 CLEAN** | 41/42, n_out 0 → 15, med 0.6 → 2.2 | **LOST CLEAN** |
| `70_magazine_drop_cap_photo_caption` | **42/42 CLEAN** | 41/42, n_out 0 → 16, med 0.7 → 4.9 | **LOST CLEAN** |
| `balance-sheet-and-profit-loss` | 46/47 | 45/47 | −`44_header_footer` |
| `landscape-page-inside-portrait-document` | 46/47 | 45/47 | −`44_header_footer` |
| `newspaper-2col-fullwidth-headline` | 39/42 | 38/42 | −`46_text_crossing_rule` |

Clean **44 → 44** (2 gained, 2 lost). Page-count refusals **0**. `annual-review-2col-uneven-columns`
improved without clearing (med −6.8 → −4.1, worst 13.3 → 6.9, n_out 42 unchanged);
`table-of-contents-dot-leaders` got worse (worst 5.8 → 172.7, n_out 17 → 55).

## 4. Why the two clean documents were lost — the two terms that are NOT the floor

1. **`315_gazette_notification` is DejaVuSerif, not Times New Roman.** Google's box for DejaVuSerif
   is **1.2002 em** (measured attempt 50). At HEAD the writer charged `1.15 × 6.8 = 7.82 pt` while
   Google laid `1.2002 × 6.5 = 7.80 pt` — the half-point floor **accidentally cancelled the face's
   larger box**. The correction removed the cancellation: `1.15 × 6.5 = 7.475` against Google's
   7.80 → +0.326 pt a line, 15 runs out. The right box for that paragraph is `r_face × writtenSize`,
   which for DejaVuSerif at 6.5 pt is 156 tw — the exact value HEAD already wrote.
2. **`70_magazine_drop_cap_photo_caption` — one paragraph crossed into the floor branch.** The
   smaller box turned `b = beforeTw + lineTw − boxTw` from negative to positive on one paragraph:
   HEAD wrote `w:before="0" w:line="208"` (the floor branch), the arm wrote `w:before="1"
   w:line="240"` — an advance of 10.4 pt where HEAD laid 8.97. Only 3 of the 68 documents carry a
   branch flip (`70` ×1, `academic-paper-ieee-2col-abstract` ×8, `eq-mixed-06` ×1).

Neither term is a defect of the mechanism — they are two more errors the class is compensating.
This is the same shape every arm on `18_displacement` has had: fixing one term moves documents
whose other terms were cancelling it.

## 5. What a later run should know

* The written-size box is **measured correct** for Times New Roman at 8.5 pt (two documents went
  from 12 and 26 out-runs to 0). It is wrong wherever the face's Google box is not 1.1499 em
  (DejaVuSerif 1.2002, DejaVuSans 1.215, Courier New 1.1328 — all already in `boxExactExactEm`'s
  table, `:525`), and it moves the floor-branch boundary on 3 documents.
* The next form to try is therefore `boxTw = round(r_face(writtenSize) × writtenSize × 20)` with
  the floor decision kept at HEAD's box (compute `b` with the old box; if `b < 0`, write HEAD's
  floor construct unchanged). That is the only shape in which this arm does not break 315 and does
  not flip 70's branch — it was **not** built this run; `newspaper-2col-fullwidth-headline`
  (TNR 9.0, 51 auto paragraphs in one exact-height row) is the known casualty to check first.
* The face table and the floor branch are the two things that stopped this arm, not the arithmetic.

## 6. Numbers this run leaves

Google clean **44 of 244**; LibreOffice **77 of 244**; refused **0 / 0**; `.txt` 243 of 244.
Attempt 93 recorded as **reverted**, 68 of 244 moved, 2 completed, 2 Google documents moved.
