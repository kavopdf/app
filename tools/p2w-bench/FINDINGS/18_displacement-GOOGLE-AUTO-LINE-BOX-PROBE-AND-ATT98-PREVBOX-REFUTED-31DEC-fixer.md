# 18_displacement, 31 Dec 2026 (fixer, slot 15:51): Google's auto line box measured at every
# w:sz, and attempt 98 (the face box weighted by the PREVIOUS line's box) — REFUTED and reverted

Two things are left by this run.

1. **A synthetic Google probe** (release `p2w-probe-linebox-31dec`, one document, two faces, 15
   sizes) that measures the auto line box and the advance between two paragraphs of different
   sizes directly. It **refutes the "0.1 pt quantised box"** the 15:00 run left as the next thing
   to measure, and it confirms attempt 95's box constant.
2. **Attempt 98**: the attempt-95/97 face box widened to every paragraph *and* weighted by the
   previous line's box (`0.2*box_prev + 0.8*box_this`). 125 of 244 `word/document.xml` moved, all
   125 measured in Google: **2 gained CLEAN, 3 LOST CLEAN**, 8 more lost a check. Clean 45 -> 44
   if landed. **Reverted**; engine, corpus and store are back at HEAD `7e2fef3ec862abd5`;
   `regress.py --check` PASS.

## 1. The probe: Google's auto line box is exactly 1.1499 em of the WRITTEN w:sz

Release `p2w-probe-linebox-31dec` / `probe-linebox-31dec.docx` (built by this run, kept as a
release asset — never deleted). For each face (Times New Roman, Arial) and each w:sz in
{14,16,17,18,19,20,21,22,24,26,28,30,32,36,40} (7..20 pt) two one-line paragraphs,
`w:before=0 w:after=0 w:line="240" w:lineRule="auto"`, plus one pair with `w:before=200` at
sz 20. Rendered through Google (upload -> copy to a Doc -> export PDF), read back with PyMuPDF
by span origin (the BASELINE, not the bbox top — the bbox top is size-dependent and gives a
false cross-size law).

| | measured |
|---|---|
| box at every w:sz 14..40, TNR and Arial | `1.1499 x (w:sz/2)` pt, every size to 0.001 pt |
| `w:before=200` at sz 20 | pitch 21.4990 = 10.000 + 11.4990 — **w:before is additive** |
| step from a line of size s1 to a line of size s2 (before=0) | `0.2*box(s1) + 0.8*box(s2)`, within 0.007..0.03 pt over 13 size steps, both faces |

Consequences:

* The 15:00 finding's "the box looks quantised to a 0.1 pt grid (8.5 -> 9.8, 9.0 -> 10.5)" is
  **refuted**: the box is linear in the written size at every size, so attempt 95's constant
  (1.1499) is right and no per-size table is needed.
* The advance between two lines is **not** `box(this)` when the two lines differ in size: it is
  `0.2*box_prev + 0.8*box_this`. The engine's model takes 0.2 of the previous line's HAIRLINE box
  (`0.069*size`) out of the pitch, so a face box written on this line is short by
  `0.2*(box_prev - box_this)` whenever the previous line is a different size (5.75 pt on 70's
  34 pt drop cap above 9 pt body).
* Confirmed on a real document: 70_magazine_drop_cap_photo_caption's HEAD render read back line
  by line matches the law exactly (10.349 -> 9.774: 9.88 pt measured, 9.89 predicted; 9.774 ->
  8.97: 9.12 measured, 9.13 predicted).

## 2. Attempt 98 — the weighted face box. 125 moved, 2 gained CLEAN, 3 LOST CLEAN.

Change (`DocxWriter.java`): the attempt-95/97 face box `boxTw = round(1.1499*writtenSize*20)` is
now `round(0.2*prevBox + 0.8*boxThis)` where `prevBox` is the Google box of the previous auto
paragraph (a static set at the end of the auto branch: `lineOut/240 * 1.1499*writtenSize*20`), and
the face box is passed for every paragraph (as attempt 97). Engine `b60dd8c7790a41cc`, 244/244
converted, **125 of 244 `word/document.xml` moved** (attempt 97 moved 84), all 125 measured in
Google (release `p2w-att98-prevbox-31dec`, suffixes `att98prev`..`att98h`).

| document | HEAD | arm | |
|---|---|---|---|
| `61_two_col_abstract_spanning` | 41/42 | **42/42** | GAIN (clean) |
| `annual-review-2col-uneven-columns` | 41/42 | **42/42** | GAIN (clean) |
| `brochure-3col-with-sidebar-box` | 39/42 | 41/42 | +2 checks |
| `form16-part-b` | 44/47 | 45/47 | +1 |
| `table-across-page-break-repeated-header` | 44/47 | 45/47 | +1 |
| `70_magazine_drop_cap_photo_caption` | **42/42** | 41/42 (med 0.7 -> 9.6) | **LOST CLEAN** |
| `checkbox-mixed-07` | **42/42** | 41/42 | **LOST CLEAN** |
| `legal-pleading-us-01` | **42/42** | 41/42 | **LOST CLEAN** |
| `12_stamp_across_page_break`, `28_value_overflows_cell_txtpos`, `balance-sheet-and-profit-loss`, `journal-2col-with-footnotes`, `legal-indian-court-03`, `newsletter-3col-header-footer`, `newspaper-2col-fullwidth-headline`, `table-of-contents-dot-leaders` | | | each lost one check |

Clean **45 -> 44** if landed. Reverted.

**Why it fails.** The weighted term is an extrapolation: the probe measured it only for
`w:line=240` on both lines. In 70 the previous line is the drop cap paragraph written
`w:line="60"` (box 0.25 of the full box) and in the body a paragraph follows a floored
`w:line="208"` line; weighting by those scaled boxes moved the whole page **+9.6 pt** (med_dy
0.7 -> 9.6, n_out 0 -> 20) where attempt 97 had moved it +3.6. So the `0.2*box_prev` split does
not hold for a line whose `w:line` is not 240 — a measurement nobody has taken yet.

**What attempt 97 and attempt 98 together say.** Both widen the same construct; both gain the
two-column abstracts whose pitch is exact at HEAD and whose Google advance is short by the
half-point floor (61, annual-review), and both cost documents whose HEAD advance already
cancelled an engine pitch that overshoots by the same amount (70, checkbox-mixed-07,
legal-pleading-us-01). **The box is not the discriminating variable: whether the engine's own
pitch model (`beforeTw + lineTw`) equals the page's pitch is.** A construct that fires only where
the engine pitch equals the source pitch cannot be decided from the docx alone — it needs the
per-paragraph source baseline, which the writer has at solve time.

## 3. Numbers this run leaves

Google clean **45 of 244**; LibreOffice **79 of 244**; refused **0 / 0**; .txt 243 of 244.
Attempt 98 recorded on `18_displacement` as **reverted**, 125 of 244 moved, 5 improved, 2
completed (clean), 3 lost clean.
