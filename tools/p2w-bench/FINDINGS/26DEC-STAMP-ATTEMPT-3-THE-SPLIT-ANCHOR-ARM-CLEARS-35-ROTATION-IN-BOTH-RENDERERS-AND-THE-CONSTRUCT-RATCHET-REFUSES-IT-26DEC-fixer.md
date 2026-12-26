# 26 DEC — `defect-group-big:stamp` attempt 3/10: the SPLIT-ANCHOR arm clears `35_rotation` in BOTH renderers with the ink unchanged, and the construct ratchet refuses it

**Run:** fixer, 26 Dec 16:51 IST slot · **Row:** `defect-group-big:stamp` (2/10) ·
**Outcome: attempt 3/10, REVERTED** — engine `86cd59adce42ed88` restored, corpus 244/244 reconverted,
the two moved documents re-measured at HEAD in Google and LibreOffice, `regress.py --check` PASS.

## What was tried (a different mechanism from attempt 2)

Attempt 2 put `a:xfrm rot=lineAngle` on the EXISTING stamp box (outline + text). It cleared
`35_rotation` in both renderers with 0 checks lost but the debt ratchet refused it: LibreOffice
rotates the OUTLINE of a rotated shape (it ignores `a:xfrm rot` for the text), so the ink moved and
`share@5` rose 22.64→25.85 (03) and 3.28→6.94 (04).

Attempt 3 separates the two effects. For a quarter or half turn (`|ux*uy| <= 1e-3`, not level,
`STAMP_ROT` on) `DocxWriter.stampBox()` writes TWO `wps:wsp` anchors at the same page position and
extent as today's single box:

* **anchor A** — the existing custGeom outline (`a:noFill` + `a:ln`), `rot` absent, **no text**
  (no `wps:txbx` at all; an empty `w:txbxContent` is not a valid body and no corpus .docx has one);
* **anchor B** — `a:prstGeom prst="rect"`, `a:noFill`, `<a:ln><a:noFill/></a:ln>`, the same
  `txbxContent`, and `a:xfrm rot=lineAngle`. Called through the centre form of `anchorShape` so
  `posOffset` stays byte-identical to today's box.

`anchorShape` gained an explicit `clampX` flag (the horizontal clamp was `rotDeg == 0f`) and a
null-`inner` guard; `stampBox` slices each anchor's `<w:r>` on its own (a slice of the whole buffer
would put `</w:p><w:p>` inside a `w:r`).

Engine `1eebd5fe7f18bf15`, corpus 244/244 (1.7 min). `word/document.xml` moved on **exactly 2 of
244**: `03_stamp_vertical_90deg` and `04_stamp_180deg_upside_down` (w:drawing 22→23, 16→17).

## Measured

| document | Google HEAD | arm | LibreOffice HEAD | arm | share@5 HEAD | arm |
|---|---:|---:|---:|---:|---:|---:|
| 03_stamp_vertical_90deg | 36/44 | **37/44** (+`35_rotation`) | 38/44 | **39/44** (+`35_rotation`) | 22.64 | **22.64** |
| 04_stamp_180deg_upside_down | 36/42 | **37/42** (+`35_rotation`) | 39/42 | **40/42** (+`35_rotation`) | 3.28 | **3.28** |

0 checks lost in either renderer, 0 refused (pages 1 vs 1). `share@5` measured with
`benchmarks/p2w.py::measure_doc` on the arm's own .docx (`benchmarks/p2w.py` is the instrument the
gate uses); both values are exactly HEAD's, which is the whole point of the split: the outline does
not rotate and LibreOffice leaves the text where it was.

## Why it is NOT landed

`regress.py --check` passes the debt ratchet ("no document got worse, and no new one joined the
debt") and then REFUSES on the construct ratchet:

    03_stamp_vertical_90deg: w:drawing 23 now, the mark has 22 for this document
    03_stamp_vertical_90deg: wp:anchor 23 now, the mark has 22 for this document
    04_stamp_180deg_upside_down: w:drawing 17 now, the mark has 16 for this document
    04_stamp_180deg_upside_down: wp:anchor 17 now, the mark has 16 for this document

`google_safe.py --corpus --mark --reason` exists but its own text says the reason is for "what
proves the old number was measured on something other than this engine's output". The old mark is
not wrong: HEAD's build emits exactly 22 / 16 for these documents, and the arm adds one anchor per
stamp. Raising the mark to record a construct the arm deliberately adds is not that escape hatch, so
the arm was reverted rather than landed on a loosened ratchet.

**What the next run (or the ratchet's owner) needs to decide:** is one extra `wps:wsp` anchor per
quarter/half-turn stamp acceptable? The measurement says it costs no page, loses no check, and the
construct is honoured by Google (`35_rotation` is a .docx read and it flips to PASS; the Google
render lost nothing). The corpus carries two such documents.

## A second form, measured and dead

The single-anchor form was also built: keep ONE box with `rot=lineAngle` and pre-turn the custGeom
outline by `-lineAngle` about the box centre, so the renderer's own rotation puts the outline back.
04 came out exactly at 3.28, but 03 read **23.89** (HEAD 22.64): the box is the AABB of the turned
frame (108.45 × 121.5 pt) and the un-turned frame (121.5 × 108.45 pt) does not fit inside it, so
`pt()`'s clamp to `[0,cx]×[0,cy]` clips the outline. The extent cannot be widened without moving
the rotation centre. Dead end; do not rebuild it.

## State left in the tree

Engine at HEAD `86cd59adce42ed88`, corpus 244/244 reconverted, `benchmarks/gverify/` and
`benchmarks/gverify-lo/` for 03/04 re-measured at HEAD (36/44 and 36/42 Google, 38/44 and 39/42 LO,
`35_rotation` failing again), `benchmarks/DOCX-HASHES.json` / `DOCX-CHANGED.json` recorded,
`regress.py --check` PASS, `gverify.py --report` 28 Google clean / 75 LO clean / 0 refused both
gates.
