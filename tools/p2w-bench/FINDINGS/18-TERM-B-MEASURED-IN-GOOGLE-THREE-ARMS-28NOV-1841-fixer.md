# Term B, measured in Google: 2.8 pt of the 4.2 pt uniform displacement is the row's fill rule

**28 Nov 18:30–18:41 IST, fixer slot 18:18. Three arms, all rendered in Google, one control.**
Documents: `bus-timetable-station-left-times-right` (33 rows, unruled table, med_dy +4.2 pt in the
committed store at engine `a05b20eb05fe0fc8`). Source PDF: `/scratch/work/p2w/corpus/`.
Engine unchanged: every arm is a hand edit of the emitted `.docx`, so no compile and no gate debt.

## What was changed, and what each arm was for

The emitted table gives every row `<w:trHeight w:val="328" hRule="atLeast">` (16.40 pt) and every cell
`w:before="317"` (15.85 pt) + `w:line="11"` exact, i.e. **the row's content is placed at the row's foot**,
not at the page's baseline 13.10 pt below the row top. That is the fill rule at `DocxWriter.java:7010-7013`
(`deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw; if (deficitTw*4 <= rowHeightTw) cellBeforeTw =
rowHeightTw - cellBoxTw;`) firing on a row whose baseline the page drew high — Term B of
`FINDINGS/18-displacement-uniform-two-term-28NOV-1831-a7f3.md`.

| arm | change to the emitted `.docx` | predicted med_dy | **measured med_dy** | worst_dy | 46_text_crossing_rule |
|:--|:--|--:|--:|--:|--:|
| **control** | none (a fresh render of the shipped bytes) | +4.2 (the store) | **+4.2** | 5.9 | 0 |
| **arm 1** | `w:before` 317→251, 316→250 (text lifted 55 tw = 2.75 pt inside a row kept 328) | ≈ +1.4 | **+1.4** | 5.9 | **17** |
| **arm 2** | `w:before` 317→251/316→250 **and** `w:trHeight` 328→262 (row and text shrink together, 66 tw) | ≈ +0.9 | **−1.1** | 2.7 | **1** |
| **arm 3** | half of arm 2: `w:before` 317→265/316→264, `w:trHeight` 328→276 (52 tw) | ≈ 0 | **−0.3** | 2.7 | **51** |

Scored with `verify_google.py <source.pdf> <google-export.pdf> --json …`; each render came from
`GOOGLEDRIVE_CREATE_FILE` (a real `.docx` upload, `mimeType=google-apps.document`) →
`GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE`, in the p2w probe folder; all four probe Docs deleted after
scoring.

## What the four numbers say

1. **The control reproduces the committed store to the digit (+4.2, worst 5.9, med_dx +0.2).** A fresh
   render of the shipped bytes is the same measurement, so every delta below is the edit and not the
   renderer.
2. **Term B is real and it is worth 2.8 pt of the 4.2 pt.** Arm 1 moves only the baseline inside the row,
   2.75 pt of declaration, and buys 2.8 pt of displacement: **1:1, as predicted.**
3. **Moving the text without moving the row is not free.** Arm 1 buys its 2.8 pt and pays 17 new
   `46_text_crossing_rule` crossings: the text rises inside a row whose rule stays where it was. The fix
   has to move the row with the text — arm 2 does, and crossings fall from 17 to 1.
4. **Arm 2 overshoots the displacement by 5.3 pt for 3.3 pt of shrink (1.6:1) and arm 3, half of it, lands
   at −0.3.** So the shrink is a ~1.6× lever and the right amount is between 52 and 66 tw — but
   `46_text_crossing_rule` is **not monotonic** in that amount (17 → 51 → 1 across 0 → 52 → 66 tw). That
   is a second quantity, not noise: it moves with the row height against the rule, and no single constant
   will set both. This is the same shape as the rung refutation of 17:41, and it is why the engine change
   must compute the baseline from the page (Term B's own fix: `PdfToWord.java:9502` uses `0.8 * lastPitch`
   as the ascent on the unruled path) rather than trim a constant.

## Result on the document

No arm moves `bus-timetable-station-left-times-right` from 41/42 to 42/42. Arm 2 is the best measured
state: med_dy −1.1, worst 2.7, one bad page, one crossing. It is recorded as a **lead**, not a kept
change, because the document is still open and nothing was committed to the engine.

## The next test, stated so it can fail

Change `PdfToWord.java:9502` from `t.rowTopPt = rowEdge[0] - 0.8f * lastPitch;` to the face's ascent
(`LINE_BASE * size`), convert `bus-timetable-station-left-times-right`, and render it in Google.
**Prediction:** med_dy +4.2 → within ±1.0 and `46_text_crossing_rule` stays 0, because the row height is
then derived from the page rather than from a guess about the ascent. **Refutation:** `eway-bill`, which
takes the ruled path at `PdfToWord.java:7961`, moves at all — if it does, the change is not confined to
the unruled path and is wrong.
