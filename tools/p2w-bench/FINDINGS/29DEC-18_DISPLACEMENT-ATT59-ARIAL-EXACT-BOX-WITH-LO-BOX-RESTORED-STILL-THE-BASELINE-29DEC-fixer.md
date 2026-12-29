# 18_displacement attempt 59 — the ARIAL EXACT BOX WITH LIBREOFFICE'S OWN BOX RESTORED: measured, refused by the pixel ratchet

**29 Dec 2026 · fixer slot `:50` · Stage C** (Google refused 0 of 244, LO refused 0 of 244,
snapshot CLEAR; Google clean 33 of 244, LO 77 of 244, .txt 242 of 244 at the start).
Engine in the tree `315bbe2480f682a8` → arm `e7358460f96655e9` → **REVERTED**.

## What was tried, and why it was not one of attempts 56-58

Attempt 57's §4 named the exact form as the untried construct. Attempt 58 then measured it — but
wrote `w:line = 1.15*size*20`, i.e. **Google's** box (1.15 em) and not the number the landed
DejaVuSerif arm (attempt 55) uses. Attempt 55's formula is

    w:line = (r_g + (LO_BOX_EM - AUTO_LINE_EM)) * size      w:before = pitch - r_g*size

which for DejaVuSerif is 1.2143 em, and for Arial — r_g 1.15, LO_BOX_EM 1.1641 — is **1.1641 em,
LibreOffice's own box exactly**. So the construct attempt 57 described was never measured, and
that is what this attempt built.

Change (DocxWriter.java): `boxExactFace` returns the face's own Google line-box em instead of a
boolean (DejaVuSerif 1.2002 as before, **Arial 1.15**), `spacing()` takes that em instead of a
boolean, and the auto branch is FORCED for the Arial face (`boxExactForceAuto`, attempt 57's
`arialAscentFace` shape) because `spacing()` returns the exact form at its top when `auto` is
false and under `LINE_MODE == 0` that flag is `widgetAuto()` — a one-sheet form document. Without
the force the box is never written on an ordinary flow page: the first build of this attempt
moved **0 of 244** docxml for exactly that reason.

## Measured

`docx-moved.py`: **7 of 244** `word/document.xml` moved — 410, 412, 413, 414, 416, 417, 602,
the same seven attempts 56-58 moved (the predicate is unchanged). w:line 279 at 12 pt and 256 at
11 pt = 1.1641*size*20, as designed.

LibreOffice share@5, the six documents the pixel ratchet judges (`measure-parallel.py -j 3`):

| document | HEAD | att 56 (plain auto) | att 57 k=0.2 | att 58 (exact 1.15) | **att 59 (exact 1.1641)** |
|---|---:|---:|---:|---:|---:|
| 410_form_xobject_reused | 0.00 | 0.00 | 1.20 | 3.49 | **0.00** |
| 412_page_labels_roman | 0.00 | 1.74 | 0.00 | 2.10 | **1.74** |
| 413_tagged_pdf_actualtext | 0.38 | 0.78 | 0.46 | 0.78 | **0.78** |
| 414_transparency_softmask | 0.00 | 0.06 | 0.00 | 0.12 | **0.06** |
| 417_rotate180_and_mirrored | 5.50 | 10.69 | 8.91 | 13.06 | **10.40** |
| 602_bookmarked_annual_report | 0.00 | 1.72 | 1.04 | 2.55 | **2.55** |

**REFUSED by the pixel ratchet** (417 5.50 → 10.40, 412 0 → 1.74, 602 0 → 2.55, 413 0.38 → 0.78,
414 0 → 0.06). Reverted; engine 315bbe2480f682a8 restored, corpus reconverted 244/244,
`docx-moved.py` 0 moved.

## What this settles

1. **It is not the advance.** 1.1641 em is LibreOffice's own box to the digit, so the advance
   drift is only 0.0141 em a line (0.155 pt at 11 pt) — and 417, the document with 8 rewritten
   paragraphs over 2 pages, still rises 5.50 → 10.40, the same as the plain auto box (10.69).
   Restoring LibreOffice's own box changes nothing, so the loss is NOT the `w:line` value.
2. **It is the baseline, and the exact form cannot put it back.** Under `lineRule="exact"` the
   reader puts the baseline at the box TOP (attempt 57's own measurement, 0.52 pt); the auto box
   puts it one ASCENT (0.905 em) below the top. `w:before = pitch - 1.15*size` is what Google
   needs for the pitch, and it lifts every rewritten paragraph's first baseline by
   `1.15*size - 0.65 pt`. So the two readers disagree about where the baseline sits inside a box
   of the same height — the same wall attempts 56-58 hit from the other three sides.
3. **The Arial box class is now four measured forms and four refusals** (56 plain auto, 57 auto
   ascent box two doses, 58 exact at 1.15 em, 59 exact at 1.1641 em). No `w:spacing` on a single
   paragraph can give Google the pitch and LibreOffice HEAD's baseline: Google needs
   `before' = pitch - 1.15*size`, LibreOffice's baseline needs `before' = pitch - 0.13 - 0.905*size`,
   and those differ by `0.245*size - 0.13` = 2.57 pt at 11 pt. Do not rebuild any of the four.
4. **The Google half was not re-measured this run** (the ratchet refused the arm before the Drive
   leg was spent). Attempt 56 measured the same Google-side construct — exact and auto both leave
   Google `before' + 1.15*size = pitch` — and read 410 42/42, 413 42/42, 414 42/42, clean 33 → 36.
   That is a statement about attempt 56's measurement, not this run's.

## State left behind

Engine reverted, corpus at 244/244 on 315bbe2480f682a8, `docx-moved.py` 0 moved.
`ATTEMPTS.json`: 18_displacement attempt 59 recorded `reverted`, and the class is now SKIPPED at
its tally (10 attempts). `regress.py --check` PASS.
