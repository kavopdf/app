# ATTEMPT 124 - THE TWO-SIDED PITCH-EXACT FACE BOX: 334 GOES CLEAN IN GOOGLE, FOUR DOCUMENTS DEEPEN THE PIXEL DEBT -> REVERTED

01 Jan 2027, fixer. Engine `accb05f18911e9a9` (HEAD `84eaae32edcc7944`).

## The construct

`DocxWriter.faceBoxOn` (both call sites, the flow writer and the row writer) read

    autoBoxFaceDocOk && pitchExact && ctx.prevPitchExact
        && faceBoxShiftTw(p, size) >= FACEBOX_MIN_SHIFT_TW

`faceBoxShiftTw` is `round(1.15*size*20) - round(em*writtenSize*20)` (attempt 104). For a face
whose measured Google box is LARGER than HEAD's 1.15 em - DejaVuSans/Mono 1.215, which attempt 113
added to `autoBoxFaceEm` - the shift is NEGATIVE (8.5 pt: 196 - 207 = -11 tw), so the one-sided
`>= 4` test could never admit it. That is the sentence in the handoff: "faceBoxShiftTw >= 4 is a
one-sided test". The change is `Math.abs(faceBoxShiftTw(...)) >= FACEBOX_MIN_SHIFT_TW`: the 4-twip
floor keeps its purpose (drop the 0-3 tw rounding noise) and admits the DejaVuSans direction.

## What it moved

244/244 converted on engine `accb05f18911e9a9`; **10 of 244 word/document.xml moved**:
302_radiology_report, 315_gazette_notification, 334_patent_document, 340_bill_of_lading,
350_question_paper, 363_warranty_card, 382_architecture_diagram, 391_survey_questionnaire_grid,
394_map_with_legend, checkbox-ticked-06.

All 10 measured in Google and LibreOffice (release `p2w-att124-facebox2sided-01jan`, suffixes
att124fb2 / att124fb2b / att124fb2c), and the full docx table rescored 243/243 on the tree engine.

## Google (the number that matters)

    Google clean 47 -> 48 of 244      refused 0/0 on both renderers
    334_patent_document   ['18_displacement'] -> []   CLEAN (n_out 2 -> 0, med_dy 1.2 -> 1.6)
    315_gazette_notification  [] -> []   (already clean, med_dy 0.1 -> -0.8)
    302_radiology_report  ['18_displacement'] -> ['18_displacement']  med_dy 12.6 -> 11.5, n_out 30 -> 30
    363_warranty_card  med_dy 9.1 -> 8.6; 391 4.7 -> 3.6; 350 -26.0 -> -24.4 (n_out 95 -> 91);
    checkbox 1.7 -> 1.1; 340 14.8 -> 14.9; 382 -55.8 -> -55.8; 394 -43.8 -> -43.8

No document lost a Google check.

## LibreOffice and the pixel table - WHY IT WAS REVERTED

    LO clean 81 -> 80 (302_radiology_report LOST its LO clean: [] -> ['18_displacement'])
    363_warranty_card LO GAINED: ['18_displacement','59_shape_anchor'] -> ['18_displacement']

The docx table (share@5px, p2w.py, 243 scored on the tree engine) moved the debt ratchet on FOUR
documents, so `regress.py --stamp --only docx` REFUSED:

    302_radiology_report      DEEPENED 1.75 -> 6.44   (share5 0.00 -> 6.44: it was pixel-perfect)
    315_gazette_notification  DEEPENED 5.71 -> 6.11
    340_bill_of_lading        DEEPENED 27.67 -> 27.69
    350_question_paper        DEEPENED 58.84 -> 63.81

and it paid two large gains: 363 7.63 -> 2.37, 391 17.98 -> 10.51; 334 43.13 -> 42.99; checkbox
34.88 -> 34.82. Net: one Google-clean document bought with a 0.00 -> 6.44 pixel loss on 302 and a
LO clean lost on the same document.

OWNERSHIP 4d (the user, 19 Dec): a change that makes any document worse on any check, on either
renderer, is reverted in the run that made it - no exception for a change that also improves
something else. 302's LO clean and four documents' pixel debt are that exception being asked for,
and the gate refused the stamp. **REVERTED**: DocxWriter.java back to HEAD, engine
`84eaae32edcc7944` rebuilt, corpus reconverted, gverify/RANKING/STATE restored from git.

## The structural reason no scope rescues it

The construct is pitch-exact for Google only: before' = pitch - r_g*size with r_g = 1.215, while
LibreOffice's own single line box for the same face is 1.1641 em (BOXEXACT_EM / LO_BOX_EM, measured
29 Dec). So LO advances before' + 1.1641*size = pitch - 0.0509 em per line: every rewritten line
rises in LO by 0.05 em. A face box that is exact for Google is therefore a ~0.05 em/line lift in
LO, and the documents where that lift crosses a drawn box or a pixel edge (302, 350, 315) pay it.
The 10 moved documents' features do not separate the losers from the gainers (losers 302/315/340/350
carry 4/10/112/2 wps:wsp, gainers 363/391 carry 30/162), so no docx-visible scope was found that
keeps 334 and drops the four.

## What the next run should not rebuild

Do not re-run the two-sided shift without a LO-side compensation (e.g. a w:line value that is
pitch-exact for BOTH readers - Google reads (w:line/240)*1.215*size, LO reads
(w:line/240)*1.1641*size, so one w:line cannot make both equal to the pitch; the only exact pair
is before' solved per reader, which a single docx cannot carry). The measurable next lever is a
scope keyed on something that separates 302's pixel-perfect render from 334's - none found in the
docx bytes this run.
