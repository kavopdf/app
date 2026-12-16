# THE EVEN BODY-GAP SHAVE CLEARS ONE GOOGLE REFUSAL AND COSTS SIX LIBREOFFICE PASSES

**Run:** :10 relay, 17 Dec 2026. **Stage:** A (Google refused 7, LibreOffice refused 0 of 244).
**Outcome:** built, converted, measured on both renderers, **refuted by its own measurement, reverted.**
Engine commit `5bfb63724` is reverted in `63db4f796`. `ATTEMPTS.json` 00_page_count attempt 101 is
corrected from `kept` to `reverted`.

## What was built

`shaveLastBodyGap` pays a page's Google debt out of ONE gap - the second-to-last `w:before` on the
page - and returned 0 when that gap is inside a table. On a page whose last body content IS a table
the one gap it looks at is a cell gap it may not touch, so the whole debt went unpaid even when the
page carried thousands of twips of top-level gap above the table.

The arm was given a fallback: an even shave over the page's BODY gaps (every top-level `w:before`
except the last one, which is the foot paragraph's), each giving up at most `EVEN_SHAVE_STEP_TW`.
The scope that decides which pages reach the arm was left alone (`judgedSlack >= 0 && wantTw > 0`,
i.e. inside the 1531-twip Google boundary).

## What it measured, Google

`script-devanagari-heavy-08`, 1 source page, Google rendered 2, the second sheet holding the last
line's 13 words verbatim.

    -Dp2w.debugBudget  written 12791, google extra 2717, budget 16836
                       judged slack 1328, boundary wants 203 twips
                       page carries 12 top-level gaps totalling 8430 twips
                       index 31, the second to last, is at table depth 1 -> arm returned 0

With the fallback: `BODYGAP slack=1328 want=203 gave=198`. Live Drive render: **1 page**, last ink
838.7 of 842.0. Its Google score went from *refused* (scored on nothing) to **40/47**. Google
refused 7 -> **6 of 244**.

## Why it does not land

`gverify.py --lo` on the same bytes, and then on all fifteen documents whose `word/document.xml`
moved:

| document | LO before | LO after |
|---|---|---|
| script-devanagari-heavy-08 | 45/47 | 43/47 (+`18_displacement`, +`59_shape_anchor`) |
| 317_rti_response | pass | +`18_displacement`, +`23_line_pitch` |
| 370_offer_letter | pass | +`18_displacement`, +`23_line_pitch` |
| 373_leave_application_form | pass | +`18_displacement`, +`23_line_pitch`, +`59_shape_anchor` |
| 52_one_cm_margin_wide_body | pass | +`18_displacement`, +`23_line_pitch`, +`59_shape_anchor` |
| 73_marksheet_subject_marks_grade | pass | +`18_displacement` |
| checkbox-blank-05 | pass | +`18_displacement`, +`23_line_pitch`, +`59_shape_anchor` |

LibreOffice "pass every check offered": **68 -> 62 of 237**. Six documents lost the status the
user's goal is stated in, to buy one refusal.

`regress.py --check` did **not** see it: its docx measure is share@5px from the pixel pipeline, which
stayed flat, while the 42-check instrument moved. That is a gap between two detectors, and it is
worth a run of its own - a change can now pass the commit gate and still cost six documents their
clean status on the renderer the goal counts.

## The reason is arithmetic, not tuning

Shaving k gaps by d each removes k*d from the page height, but the **last line moves up by the whole
of it** - the gaps are cumulative down the page. So an even shave cannot keep a 10 pt page reduction
under the `clamp(0.35*size, 1.5, 4.5) pt` tolerance `18_displacement` uses, whatever the per-gap cap.
The comment in `shaveEvenly` that says "a 38 pt debt lands as 2 pt per gap instead of 38 pt on one
line - below the 5 px the displacement check resolves" is **wrong about the cumulative part** and
should be corrected by whoever next touches that function.

Consequence for the six remaining refusals: for a document whose page the model under-counts, the
choice is *one page, displaced* or *refused, scored on nothing*. A shave cannot tell those apart,
because it does not know whether Google actually overflows. The arm that can tell them apart is a
better charge, not a shorter page - see
`17DEC-THE-CHARGE-IS-THE-DEFECT-FOUR-SINGLE-PAGE-OVERFLOWS-agent.md`.

## State after

    engine            cc26032089ec6e51, corpus byte-identical to the run-start build
                      0 of 244 word/document.xml differ
    Google refused    7 of 244
    LibreOffice refused 0 of 244
    LibreOffice clean 68 of 237, Google clean 13 of 237
    pending           153
    regress.py --check PASS
