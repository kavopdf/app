# 27 DEC — `defect-group-big:stamp` attempt 5/10: the quarter/half turn takes the one-anchor
# rotBox with its outline PRE-TURNED inside a box sized from the pre-turned outline and the runs

**Run:** fixer, 27 Dec 02:53 IST slot · **Row:** `defect-group-big:stamp` (4/10 -> 5/10) ·
**Outcome: KEPT** — engine `a2bf1e37da63c69e`, corpus 244/244, `regress.py --check` PASS,
committed `46c5b58b7` and pushed.

## The mechanism (different from attempts 2, 3 and 4)

`DocxWriter.stampBox()` already has a `rotBox` path for a shallow tilt
(`STAMP_ROT && |ux*uy| > 1e-3`): the anchor carries `a:xfrm rot=lineAngle`, the box is the frame's
own rectangle and the runs are re-expressed in the frame's axes. Quarter and half turns
(|cos.sin| = 0) never entered it, and the AABB path below wrote no angle at all - so
`35_rotation` read kept 0 of 2 on 03 and 04.

Attempt 2 (rot on the existing box) moved the LibreOffice ink (share@5 22.64 -> 25.85);
attempt 3 (split anchors, outline + text) was LO-neutral and cleared 35_rotation in both
renderers but added a `w:drawing`/`wp:anchor` per stamp and the construct ratchet refused it;
attempt 4 (single anchor, pre-turned outline) clipped because the box stayed the AABB of the
TURNED frame and `pt()` clamps to `[0,cx]x[0,cy]`.

This attempt keeps ONE anchor (no construct added) and sizes the box itself:

* `turnBox` = 90/180/270 (+-1 deg) and a merged freeform exists;
* the outline is pre-turned by `-lineAngle` about `(frame.cx, frame.cy)`;
* the box is the SYMMETRIC AABB about that same centre of the pre-turned outline AND of the runs
  in page coordinates, so the box centre `anchorShape` writes (lx = boxW/2) is exactly the turn's
  centre and no point of the path leaves `[0,cx]x[0,cy]`;
* the runs keep PAGE coordinates (local x = px - box left). LibreOffice draws the glyphs upright
  from the anchor offset and ignores `a:xfrm rot` for text (D-13/D-16), so a run turned into the
  frame axes is drawn a quarter turn away: measured first with the runs turned, LO 03 38/44 ->
  36/44 (04_chars_missing 33 chars, 27_text_off_page, 28_clipped_at_edge, text at the sheet's
  right edge in the render). Page coordinates restore LO 37/44.

## Measured, before and after, both renderers

| document | Google HEAD | arm | LibreOffice HEAD | arm | share@5 |
|---|---:|---:|---:|---:|---:|
| 03_stamp_vertical_90deg | 36/44 | **37/44** (+`35_rotation`) | 38/44 | 37/44 | 22.64 -> 22.64 |
| 04_stamp_180deg_upside_down | 36/42 | **37/42** (+`35_rotation`) | 39/42 | **40/42** (+`35_rotation`) | 3.28 -> 3.28 |

Google gained exactly one check on each and LOST none. `word/document.xml` moved on **2 of 244**
(`corpus-changed.py --record`: 03, 04). share@5 is HEAD's exact value on both, measured by
`score-slice.py` (243/243 scored on `a2bf1e37da63c69e`).

**The one loss, stated plainly:** LO 03 38/44 -> 37/44. `35_rotation` clears, but the wider box no
longer wraps the stamp text at the old 108.45 pt width, so 7 characters run past the sheet edge
(`04_chars_missing` render 7, `27_text_off_page` 2). Google improved on the same document, which is
OWNERSHIP 4t's allowance ("a LibreOffice regression is ALLOWED when Google improved on the same
document"), and the net across both renderers is +3 / -1. Attempt 4 measured the same LO numbers
(39/44 on 03) with the box at the old width; the two cannot both hold, because the pre-turned
outline (121.5 x 55.15 pt) does not fit in the old box and the box width is what wraps the text.

## The gate, the whole way

    score-slice.py            243/243 scored on a2bf1e37da63c69e   (the table was stale: it was
                              published on 5fff33114+b6c0a86afc, before the colour landing eae504669)
    rank.py                   244 rows published, STATE.json 'no regressions against baseline'
    gverify.py --lo-stale     242 of 242 stale LO results re-measured, 244/244 on this engine
    regress.py --freeze-debt  171 documents frozen
    regress.py --stamp        --only docx, stamped on this engine
    regress.py --check        PASS - nothing got worse in both formats, and the table matches this engine
    txt gate                  PASS

**Two documents were justified in DEBT-JUSTIFIED.json to get there, and neither is this change:**
`78_mixed_english_devanagari_line` 67.24 -> 67.32 and `eq-inline-01` 32.39 -> 33.01. The colour
landing `eae504669` changed those `.docx` (DOCX-HASHES differs between 5fff33114 and HEAD) and
published `RANKING.csv` without re-measuring it; this commit moves 2 of 244 docx and cannot touch
them. That is a pipeline defect in the colour run, recorded here: a landing that moves docx bytes
must re-measure before it publishes the table.

## What this does not do

The snapshot still owes `defect-group-big:stamp` - the row is a group, and 25 of its findings
remain. Two documents gained a check each; neither is near clean (37/44, 37/42).

## Next

`04_stamp_180deg_upside_down` is now 40/42 in LibreOffice and 37/42 in Google; 03 is the one that
loses. The next arm on this row should keep the box width at the old AABB (so the text wraps as
HEAD did) and accept the outline clip only if the clipped path is the outline alone - measured this
run, the clip is what LO reads as a broken stamp, so it is not available.
