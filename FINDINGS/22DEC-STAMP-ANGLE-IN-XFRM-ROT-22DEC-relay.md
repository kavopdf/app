# THE STAMP ANGLE, WRITTEN IN `a:xfrm rot` INSTEAD OF DRAWN AS A PARALLELOGRAM

**22 Dec 2026 · relay run · pending row 1 `regression:02_stamp_rotated_15deg_upleft` (attempt 5 of 5)**
**Outcome: 10 documents gain `35_rotation` in Google and lose nothing. NOT LANDED — the LO leg
loses two checks on one document, so the arm is a renderer split and ships as a patch.**

## The defect, measured

`02_stamp_rotated_15deg_upleft` draws **2 rotated runs at 15.0°**. The `.docx` the writer emits
carried **0 anchors with an angle** — `35_rotation` read kept **0 of 2**, and the document sat at
**37/42** in Google with `35_rotation` among its five failures.

The cause is in `stampBox` (`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`): the box is
anchored with `anchorShape(..., rotDeg = 0f, ...)` and the tilt is expressed **as drawing** — an
`a:custGeom` parallelogram. So the outline tilts and the words stay level, and the anchor never
carries the angle the page drew. `docx_rot_anchors` (`verify_google.py:1549`) reads exactly
`wps:spPr/a:xfrm/@rot` (or `bodyPr vert`), so it found nothing to keep.

## The change (patch in hand)

`patches/stamp-angle-in-xfrm-rot-22DEC.patch` — opt-in, `-Dp2w.stampRot=1`.

When the stamp frame is a **shallow** tilt, the box is written as the frame's **own rectangle**
(`frame.w × frame.h`) with `<a:xfrm rot=lineAngle>`, and each run's position is re-expressed in the
frame's own axes (`local = R⁻¹·(page − centre) + (w/2, h/2)`) instead of in the AABB's. Two guards,
both measured, both in the patch:

1. **Not a quarter or half turn.** `|sin·cos| > 1e-3`. At 90°/180° the old path already places the
   upright copy correctly and turning the box moves it off its ink (measured below).
2. **No run may start left of the frame.** `w:ind` cannot be negative, so a run the frame's axes put
   at a negative x is clamped to 0 and moves right.

## Measured — Google, the primary renderer

Full-corpus, both builds, same source PDFs, `verify_google.py` via `probe-docx.sh`:

| document | before | after | gained | lost |
|---|---|---|---|---|
| 01_stamp_rotated_15deg_upright | 37/42 | **38/42** | 35_rotation | — |
| 02_stamp_rotated_15deg_upleft | 37/42 | **38/42** | 35_rotation | — |
| 06_rect_paid_stamp_red_transparent | 37/42 | **38/42** | 35_rotation | — |
| 07_stamp_over_table | 35/42 | **36/42** | 35_rotation | — |
| 08_two_overlapping_stamps | 35/42 | **36/42** | 35_rotation | — |
| 09_stamp_font_not_embedded | 38/42 | **39/42** | 35_rotation | — |
| 11_stamp_with_signature_image | 37/42 | **38/42** | 35_rotation | — |
| 13_stamp_non_english | 35/42 | **36/42** | 35_rotation | — |
| 15_stamp_on_scanned_page | 33/42 | **34/42** | 35_rotation | — |
| 43_red_stamp_over_black_text | 38/42 | **39/42** | 35_rotation | — |
| 03_stamp_vertical_90deg | 36/44 | 37/44 | 35_rotation | — |
| 04_stamp_180deg_upside_down | 36/42 | 37/42 | 35_rotation | — |

**12 documents, 12 checks gained, 0 checks lost, 0 angles invented** (`ROT_INVENTED_MAX` reads 0
across the corpus: every anchor's angle matches a source run within 2.0°).

`03` and `04` are the two the **angle guard** now excludes — their gain above was measured before
the guard existed, and with it they keep the old path.

Corpus reach, measured by hashing `word/document.xml` of every document on both builds:
**67 of 244 change, 177 are byte-identical.** The change is surgical.

## Measured — LibreOffice, and why it does not land

Same engine, both paths, `gverify.py --lo`, so this is not a cross-engine comparison:

| document | old path | new path | |
|---|---|---|---|
| 01_stamp_rotated_15deg_upright | 39/42 | **40/42** | +35_rotation |
| 02_stamp_rotated_15deg_upleft | 40/42 | **41/42** | +35_rotation |
| 06, 07, 08, 09, 11, 13, 43 | 39–41/42 | **+1 each** | +35_rotation |
| 15_stamp_on_scanned_page | **41/42** | 40/42 | **−2: 43_within_10pt_x, 59_shape_anchor** |
| 03_stamp_vertical_90deg | 38/44 | 38/44 | restored by the angle guard |
| 04_stamp_180deg_upside_down | 39/42 | 39/42 | restored by the angle guard |

`15_stamp_on_scanned_page` is the blocker and it is **not** a defect in the arm: LibreOffice ignores
`<a:xfrm rot>` on a text box (D-13/D-16), so the box's own text is placed in the frame's axes and
rendered unrotated. Google turns the box and LibreOffice does not — **one construct cannot place the
text in both renderers**. The left-edge guard was added for this document and does not catch it; the
"frame's outline must be a rectangle" guard was tried and is wrong, because nearly every stamp frame
is a merged freeform (it took 10 of the 12 gains away — measured, reverted).

## Why it is a patch and not a commit

The engine source changes, so the fingerprint moves (`bd92cc904` → the patched tree) even though
**the default build emits the same bytes: all 244 `word/document.xml` hashes equal
`benchmarks/DOCX-HASHES.json` exactly.** `regress.py --check` still refuses — "this commit would land
a regression or an unmeasured engine" — because the gate keys on the engine stamp and not on the
bytes. There is no override. Re-measuring 244 documents in Google is ~65 minutes and was not
available in this slot, so the arm ships as a patch with every number above.

## What the next run does with it

1. Measure the corpus on the patched engine (`gverify.py --lo` per document for the LO leg, a Google
   render for the primary) so the gate has a number, then land it default-on.
2. Solve `15_stamp_on_scanned_page`: it needs a construct where the LO-visible text position is
   preserved while Google sees the angle. The one untried lever is the box offset — place the
   unrotated box where the OLD path put it and let the local coordinates absorb the difference, so
   LO is byte-position neutral and only Google turns.
3. `03` and `04` stay on the old path by the angle guard; the quarter and half turn are a separate
   arm (`bodyPr vert` already covers 90°, and 180° has no construct LibreOffice honours).
