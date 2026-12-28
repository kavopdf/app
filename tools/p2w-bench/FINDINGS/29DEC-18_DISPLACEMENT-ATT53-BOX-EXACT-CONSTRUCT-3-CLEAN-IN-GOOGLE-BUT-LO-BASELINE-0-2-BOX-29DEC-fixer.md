# 18_displacement attempt 53 — the BOX-EXACT construct: `lineRule="exact"` with `w:line` = the face's own GOOGLE line box

**29 Dec 2026 · fixer slot `:10` (04:11 IST) · Stage C** (snapshot CLEAR; Google refused 0 of 244,
LibreOffice refused 0 of 244; Google clean 30 of 244, LibreOffice clean 77 of 244 at the start)
· engine in the tree `d18f7d0f42813e8d` · **REVERTED** (regress.py --check REFUSED)

## The wall the class was stuck on

`18_displacement` fails 206 of 244 and is the only failing check on 53. `classpick.py` read the
ceiling at 38 of 244 while the class is skipped; the run reopened it
(`skip.py --reset 18_displacement`) — ceiling 244 of 244, 0 documents held back.

Attempts 49-52 raised `AUTO_LINE_EM` from 1.15 to the face's measured GOOGLE box (DejaVuSerif
1.2002 at 10 pt) and cleared 3-4 documents in Google — but LibreOffice then laid
`(w:line/240)*r_lo*size` = its own 1.1641 em box and LOST 18_displacement on the same three.

## What this attempt changed

`DocxWriter.spacing()`: in the auto branch, when the paragraph's tallest run is a face whose
Google em was measured (DejaVuSerif 1.2002) and the size is >= 9.5 pt, write

    w:before = pitch - r_g*size      w:line = 20 * r_g * size      w:lineRule="exact"

instead of `w:before = pitch - 1.15*size, w:line="240" lineRule="auto"`.

The two readers separate under `exact`: **Word and LibreOffice honour w:line as twips**
(advance = before + w:line/20 = pitch) and **Google ignores w:line and lays its own box**
(advance = before + r_g*size = pitch). The same number makes both advance exactly the pitch the
page drew. `-Dp2w.boxExact=0` reproduces HEAD byte for byte.

Measured first as a byte arm on the HEAD `.docx` of `313_power_of_attorney` (release
`p2w-boxexact-29dec`, suffix `boxexact29dec`): **GOOGLE 42/42 and LIBREOFFICE 42/42** — 313 was
41/42 Google (18_displacement alone) at HEAD.

## Measured, the engine at 90018e28d2cbdf9c

26 of 244 `word/document.xml` moved; all 26 measured in Google (release
`p2w-boxexact-eng-29dec`, suffix `boxexacteng29`, 24 of 26 scored before the chunk ended) and in
LibreOffice (gcheck writes both records).

| | HEAD `d18f7d0f42813e8d` | attempt 53 |
|---|---:|---:|
| Google clean, whole corpus | 30 of 244 | **33 of 244** |
| became CLEAN (Google) | - | 3 — `310_court_judgment`, `313_power_of_attorney`, `321_auditors_report` |
| gained a check (Google) | - | 5 — the three above + `352_certificate_ornate_border` + `371_experience_certificate` (18_displacement), `405_sheet_music_lyrics` (46_text_crossing_rule) |
| lost a check (Google) | - | **1** — `312_affidavit_stamp_paper` +59_shape_anchor |
| page-count refused | 0 | **0** (370_offer_letter stays 1 page — attempt 52 refused it) |
| LibreOffice | 77 | **75** — `370_offer_letter` and `405_sheet_music_lyrics` LOST 18_displacement |

`regress.py --check`: **REFUSED** — "1 document(s) newly fail Google check(s) the committed verdict
passed: 312_affidavit_stamp_paper newly fails 59_shape_anchor".

## What it settles

1. **The construct works on Google, and it does not need attempt 52's page-count refusal.**
   Google clean 30 -> 33, 6 check-instances gained, 0 refused.
2. **Its cost is systematic and is LO's, not the document's.** A `lineRule="exact"` line box puts
   the baseline at `0.8 * box` in LibreOffice (LINE_BASE, measured), so the box-exact construct
   places every line `0.2 * box` = **0.24 em = 2.4 pt at 10 pt** higher than the auto construct
   did. Under the `0.35*size` tolerance for body sizes, over the 4.5 pt cap for 24 pt text
   (405's three 24 pt "G" runs, dy -5.4). It is not a dose error: `before` is pinned by Google's
   advance (`before + r_g*size = pitch`) and `w:line` is pinned by LO's advance
   (`before + w:line/20 = pitch`), so `0.8*w:line` is forced.
3. **Tried and refuted as a rescue:** adding `x = 0.25*r_g*size` to `w:line` (to put LO's baseline
   back at `pitch`) — LO then fails **23_line_pitch** on all three documents tested
   (313 source 18.5 -> 21.5, 370 18.3 -> 18.7, 405 120.0 -> 127.4). LO's pitch must stay exact.
4. **A size or face scope cannot separate the 3 gains from the losses**: 312 (the Google loss) is
   14 DejaVuSerif paragraphs at 9.5 pt and one at 13 pt — the same population as 321 (33 at 9.5).

## Next

The construct is a real lever: it is the first form that makes BOTH readers advance the pitch the
page drew (measured 42/42 on 313 in both). What is left is the `0.2 * box` LO baseline term. A
construct that keeps LO's baseline where the auto construct put it — an ascent-box form of the
same idea, or an exact box whose `LINE_BASE` factor the engine corrects for in `w:before` while
Google's advance is held by something other than `w:before` — is the next arm, not another dose of
this one.

## Sub-agents: 1 deployed, landed

* `0QQCYZZ1YF8P19PJQB0ZA7S1CJ` — "has a w:line other than 240 under lineRule=auto ever been
  measured, and what is the prior art on a paragraph-mark line box?" Answer: **yes, Google honours
  an `auto` multiple proportionally** (FINDING-GOOGLE-LINE-ADVANCE-MECHANISM-16DEC-agent.md:
  line=180 auto -> 0.90 em, exactly 0.75x), so `w:line` is not a LO-only knob; and the
  paragraph-mark `w:pPr/w:rPr` line-height device is refuted (16DEC-THE-EMPTY-CELL-PARAGRAPH-MARK-IS-INERT-IN-GOOGLE).
  That closed two candidate levers and is why this attempt used `exact` instead.
  FINDINGS/29DEC-AGENT-WLINE-MULTIPLE-AND-PARAGRAPH-MARK-PRIOR-ART-29DEC-agent.md.
