# ATTEMPT 125 - THE NEGATIVE-SHIFT FACE BOX UNDER A 9 PT SIZE CAP: LANDED, 334 CLEAN IN GOOGLE

01 Jan 2027, fixer. Engine `67b6838169db6e7a` (HEAD `84eaae32edcc7944`).

Attempt 124 (`Math.abs(faceBoxShiftTw) >= 4`, the two-sided pitch-exact face box) cleared
334_patent_document in Google (47 -> 48) and deepened the pixel debt on four documents
(302 1.75 -> 6.44, 315 5.71 -> 6.11, 340 27.67 -> 27.69, 350 58.84 -> 63.81). It was reverted
under OWNERSHIP 4d - see 01JAN-ATT124-TWO-SIDED-FACEBOX-CLEARS-334-AND-DEEPENS-FOUR-01JAN-fixer.md.

## The narrowing

A sub-agent census over the 244 HEAD .docx (58 docx-visible features, 5090 admission sets) found
one bound that admits 334 and excludes all four losers: **the tallest written `w:sz` in the
document is at most 9 pt** (334: 9.0; losers 302: 12.0, 315: 14.0, 340: 11.0, 350: 10.0). It admits
9 of 244 documents, and the arm moves three of them: 334_patent_document, 382_architecture_diagram,
394_map_with_legend. No predicate on the construct's own terms (DejaVu presence, auto-paragraph
count, odd half-point sizes) separates: 315 (worse) and 363 (better) received the identical change.

    faceBoxNegOk = autoBoxFaceDocOk && tallestWrittenPt(documentXml) <= FACEBOX_NEG_MAX_PT (9 pt)
    faceBoxOn    = autoBoxFaceDocOk && pitchExact && ctx.prevPitchExact
                   && (shift >= 4 || (faceBoxNegOk && shift <= -4))

at both call sites; the positive-shift arm is unchanged, so every document attempt 104/113 moved is
byte-identical to HEAD.

## Measured

    engine 67b6838169db6e7a, 244/244 converted, 3 of 244 word/document.xml moved
    release p2w-att125-faceboxneg9-01jan, suffix att125neg9, Google + LibreOffice measured on all 3

    334_patent_document        Google ['18_displacement'] -> []  CLEAN (42/42); LO unchanged
    382_architecture_diagram   Google ['18_displacement','23_line_pitch'] unchanged
    394_map_with_legend        Google ['18_displacement','59_shape_anchor'] unchanged

    Google clean      47 -> 48 of 244
    LibreOffice clean 81 -> 81 of 244
    refused (page count) google 0 of 244, libreoffice 0 of 244
    docx table 243/243 rescored on the tree engine; rank.py published
    regress.py --stamp --only docx: no document joined or deepened the debt
    regress.py --check PASS; txt gate PASS

## Second sub-agent (reading, no engine change)

No single `(w:before, w:line, w:lineRule)` triple makes Google (1.215 em) and LibreOffice (1.1641 em)
advance the same pitch at any expressible `w:sz`: under `auto` the charges are equal only at
L = 0 (both read it as unset); under `exact` only at sz = 9.87654 pt (not a half point). The closest
expressible form is `w:lineRule="atLeast"` with `w:line = round(12*N(sz)/(1.215*sz))` (~230 at
10 pt) and `before = pitch - N(sz)/20`, which leaves Google 0.006 pt/line short instead of
0.0509 em - untested on a real Google render. `w:docGrid` is the only per-section construct LO
honours and Google ignores; it moves LO's first baseline (+7.1 pt measured) and is at most one
experiment.
