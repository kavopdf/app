# 26 DEC — `defect-group-big:stamp`: the rot_only arm measured on LibreOffice (03 38→39/44, 04 39→40/42, zero lost) — NOT LANDED, Google side unmeasured

**Run:** fixer, 26 Dec 13:56 IST slot · **Row:** `defect-group-big:stamp` (1/10) ·
**Outcome: attempt 2/10, REVERTED** — the arm was built, converted and measured in Google this run (Google 36->37/44 on 03 and 36->37/42 on 04, +35_rotation, 0 lost; LO 38->39/44 and 39->40/42, 0 lost) and REFUSED by the p2w ratchet: share@5 03 22.64 -> 25.85, 04 3.28 -> 6.94 (both within the 6.8 noise floor, both a rise, and `regress.py --check` refuses any rise on a document whose .docx bytes changed). Reverted; engine 86cd59adce42ed88 restored, corpus 244/244, regress.py --check PASS.

## The state today (measured)

`docx_rot_anchors()` = `[]` for both `03_stamp_vertical_90deg` and `04_stamp_180deg_upside_down`:
each stamp is ONE `wps:wsp` text box with **no `rot` attribute and no `bodyPr vert`**; the angle
lives only in the drawn outline. Google 36/44 (03) and 36/42 (04); LO 38/44 and 39/42;
`35_rotation` fails with source 3 / kept 0 (03) and source 2 / kept 0 (04).

`35_rotation` (verify_google.py:3562–3730) reads the **.docx**, not the render: every source run
whose baseline is off-level must be contained in the text of a `wps:wsp` anchor whose angle (from
`wps:spPr/a:xfrm/@rot`, or `wps:bodyPr/@vert`) is within 2.0° — keep floor 0.8, no invented
rotated run.

## Why the 22 Dec rotBox arm lost LibreOffice checks (reproduced to the check)

Rebuilding that arm's bytes by hand reproduces 36/44 and 38/42 exactly. LO **ignores
`a:xfrm rot` for the text** but rotates the outline, so the frame-axis text coordinates are drawn
unrotated and go off-page: 03 lost `04_chars_missing`, `27_text_off_page`, `28_clipped_at_edge`;
04 lost `04_chars_missing`, `60_text_column_right_edge`. (`bodyPr vert="vert270"` is worse: LO lays
Latin as vertical CJK, 37/44.)

## The arm that is LO-neutral, measured

Leave the existing AABB box, geometry and run placement untouched (`boxRot = 0f`,
DocxWriter.java:8500) and carry the angle only in the attribute: `boxRot = lineAngle` for the
quarter/half-turn case and `anchorShape(... boxX + bw/2f, boxY + bh/2f, boxW/2f, boxH/2f, bw, bh,
boxRot ...)` at :8574-8575 so `posOffset` stays byte-identical. Built by hand as today's docx plus
`rot="16200000"` / `"10800000"` and measured on the LO leg: **03 38→39/44, 04 39→40/42, zero
checks lost, `35_rotation` 3/3 and 2/2.** It clears the Google check too, because 35_rotation is a
.docx read.

## Why it is NOT landed

Google honours `a:xfrm rot` on a text box, LO does not, so the box would turn about its centre in
Google: text displaced 32.9 / 72.0 / 82.4 pt on 03 and 106.9 / 169.0 pt on 04 (all still on-page).
Both documents already fail `18_displacement` in Google, so no *new* Google failure is predicted —
but that is a prediction and Google was not measured. Falsifier for the next run: a Google
round-trip of the rot_only bytes losing any Google check (especially `27_text_off_page`, which
passes today) kills the arm.

## What this run measured (attempt 2/10)

Change: `DocxWriter.stampBox()` — for a quarter or half turn (`|ux*uy| <= 1e-3`, `|lineAngle| > 1e-3`)
keep the AABB box and the run placement exactly as today and set `boxRot = lineAngle`, passing the
centre form `anchorShape(boxX + bw/2, boxY + bh/2, boxW/2, boxH/2, ...)` so `posOffset` is
byte-identical; the horizontal clamp in `anchorShape` was widened from `rotDeg == 0f` to also accept
exact multiples of 90 (today's 03 is clamped, and the rotated attribute must not skip it).
Engine 98200be5d1171d0c, corpus 244/244, `word/document.xml` moved on **2 of 244** (03, 04).

| document | Google HEAD | this arm | LibreOffice HEAD | this arm | share@5 |
|---|---:|---:|---:|---:|---|
| 03_stamp_vertical_90deg | 36/44 | **37/44** (+35_rotation) | 38/44 | **39/44** (+35_rotation) | 22.64 -> **25.85** |
| 04_stamp_180deg_upside_down | 36/42 | **37/42** (+35_rotation) | 39/42 | **40/42** (+35_rotation) | 3.28 -> **6.94** |

0 checks lost in either renderer, 0 refused (pages 1 vs 1). The arm is REFUSED by
`regress.py --check`: "docx: 2 REGRESSION(S) ... share@5 up" and "debt ratchet: 2 document(s)
move the debt and are NOT justified". The ink metric rose because LibreOffice does rotate the
outline (it ignores `a:xfrm rot` for the text only), so the box's frame moves on the page.
Per OWNERSHIP 4d any rise is a regression, so the arm is reverted and this is the record.
