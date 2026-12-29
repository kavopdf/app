# regression:364_event_ticket attempt 67 — the cell hairline box IS the mechanism, and the construct is still LO-costly

**30 Dec 2026 · fixer slot 00:52 IST · Stage B (snapshot: 1 frozen row open) · attempt 67 REVERTED**
Engine back at `f3f2ab4802b352ad` · Google clean 38 of 244 · LO 77 of 244 · refused 0/0

## What was asked

`snapshot.py` names one frozen row still owed: `regression:364_event_ticket`. Its Google verdict is
37/42 failing `04_chars_missing, 18_displacement, 23_line_pitch, 45_char_accuracy, 59_shape_anchor`;
the pre-rung verdict (26 Nov) was 39/42 failing only `04, 45, 59`. Attempt 66 (floor back to 9.0 pt)
was a no-op and reverted. Attempt 67 is the second of the row's five.

## What attempt 66 proved wrong, and what this one tried

Attempt 66 showed no size floor separates 364 from the two documents attempt 65 made clean
(364 and 317 both carry an 8.5 pt paragraph). It also showed the flow arm's construct never reaches
364's displacement: 364's body is a **two-column table** (six rows, 7 pt label over 8.5 pt value,
DejaVuSans), and its cell paragraphs are written `w:before="190" w:line="10" w:lineRule="exact"` —
the pitch in `w:before`, a 0.5 pt hairline in `w:line`. Google ignores `exact` and lays its own
`r_g*size` box on top: advance = 9.5 + 8.5 = 18 pt against the 10 pt the page drew, ~8 pt a row over
six rows.

The two table-cell call sites of `DocxWriter.spacing()` passed `0f` and never reached the box-exact
construct. Attempt 67 gave them `boxExactExactEmForFace(face, size)` (the same face table and the
same `eb >= 0` guard as the flow arm 64/65, factored out of `boxExactExactEm`):

    w:before = before + box - r_g*size     w:line = r_g*size     w:lineRule = "exact"

LibreOffice's advance is unchanged (`before'+line' == before+line`); only its baseline moves, by
`0.2*(r_g*size - lineTw)` — the structural cost the 2 Dec CELLBOX finding already named.

## Measured

Engine `c64c0c9ecdc3db98`, 244/244 converted, **46 of 244 `word/document.xml` moved**.

LibreOffice (`measure-moved.py`, all 46):

| | |
|---|---|
| WORSE 7 | 311 0.88→1.30, 322 0.00→**1.48**, 326 4.37→4.61, 340 27.67→27.97, 360 52.24→52.82, 365 14.61→14.67, 370 6.14→6.26 |
| BETTER 3 | 341 5.80→5.73, 364 2.23→1.99, 374 5.47→4.08 |
| SAME 36 | |

Google (`gcheck.py`, release `p2w-att67b-cellbox-30dec`, suffix `att67b30dec`, the 10 probed —
364 + the 7 LO-worst + the 3 LO-best):

| document | Google | displacement |
|---|---|---|
| 364_event_ticket | 37/42 → **38/42**, `23_line_pitch` fixed | med_dy 46.9 → **14.2**, worst 60.7 → **23.1** |
| 311_fir_police_form | 42/47 → **43/47**, `23_line_pitch` fixed | med_dy 44.5 → **15.6** |
| 322_mutual_fund_factsheet | 38/47 → **39/47**, `23_line_pitch` fixed | med_dy 90.3 → **35.2** |
| 360_restaurant_menu | 38/42 → **39/42**, `23_line_pitch` fixed | med_dy 45.1 → 44.3 |
| the other 6 | unchanged | small falls |

0 lost, 4 gained, and **18_displacement still fails on every one of them**: the cell box is the
`23_line_pitch` mechanism and half of the displacement, not the whole of `18_displacement`.

## Why it is reverted

`regress.py --check` refuses any document worse, and seven are worse in LibreOffice. No document
becomes clean in Google — no document in the store fails `23_line_pitch` alone — so there is no
clean-count gain to set against the debt, which is the bar attempt 65 met (364's own +0.59 LO debt
was accepted because two documents became clean in the same commit). Same refusal as attempt 61
(Arial auto box in cells: 0 gained, 1 lost).

The construct is the 2 Dec CELLBOX with `r_g*size` for the box instead of `row/2`; the LO baseline
shift is structural (`0.2*(r_g*size - lineTw)`, no cell-box arm can pass the gate) and the 46-document
blast radius is far wider than the 4 documents that gain a check.

Reverted to `f3f2ab4802b352ad`: 244/244 reconverted, 0 of 244 bytes differ from HEAD, the 10 Google
and LO records restored, `gverify.py --report` 38 clean / 0 refused.

## What this leaves the row

The row stays open (attempt 2 of 5). It is now measured that 364's residual displacement lives in
the table cell's hairline line box, that the box-exact construct closes `23_line_pitch` there, and
that closing `18_displacement` needs something that does not move the LibreOffice baseline — the
remaining 14.2 pt median is the table's own row pitch (`w:trHeight atLeast`), not the paragraph box.

## The two sub-agents (364A-01, 364B-01)

**364A-01 — is any `w:spacing` form LO-neutral?** NO for a single paragraph. With LO advance =
`before + line` and Google advance = `before + r_g*size`, fixing both forces `line = r_g*size`, so
LO's baseline moves by `0.2*(r_g*size − line)` = 1.6 pt on 364's 7 pt cells. `w:after` is charged
identically by both readers and cancels; `contextualSpacing`, `beforeAutospacing` and
`lineRule=auto/atLeast` change nothing. The only form that keeps both is an empty spacer paragraph
before the text paragraph, and it is infeasible at 8.5 pt (needs a 0.97 pt mark, under the 1 pt
`w:sz` minimum) and unproven in Google.

**364B-01 — does a docx-level feature separate the LO-better from the LO-worse moved documents?**
Not separable on the pairs available (364, 311, 322, 374, 341): 364 (BETTER) carries a 1.946 pt
per-paragraph shift against 311 (1.723 pt) and 322 (1.834 pt) WORSE; changed-paragraph counts
(341 300 vs 322 53), font sizes (7.0/7.5/8.0/8.5 interleaved), prior share5 (322 was 0.00 and got
worse) and row heights (200/280 vs 290 vs 220) all interleave. The one cut that works on the five
pairs (total shift ≤ 17.4 pt) cannot be tested because the five other WORSE documents had no
`.docx` pair supplied.
