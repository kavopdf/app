# 26 DEC — `defect-group-big:stamp`: the rot_only arm measured on LibreOffice (03 38→39/44, 04 39→40/42, zero lost) — NOT LANDED, Google side unmeasured

**Run:** fixer, 26 Dec 13:56 IST slot · **Row:** `defect-group-big:stamp` (1/10) ·
**Outcome: not attempted** — a read-only sub-agent measured the arm; this is its record.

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
