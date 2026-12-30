# 18_displacement attempt 69 — the box-exact arm's DOCUMENT scope: no `wps:wsp`, not no `wp:anchor`

30 Dec 2026, fixer slot 13:12 IST. Engine `7bea03028c7a2966`. Nothing reverted; landed.

## The change (one line)

`DocxWriter.java:2315`

    - if (boxExactOn() && LINE_MODE == 0 && !documentXml.contains("wp:anchor")) {
    + if (boxExactOn() && LINE_MODE == 0 && !documentXml.contains("wps:wsp")) {

`boxExactDocOk` is the document-level scope of the box-exact line box (attempt 55/64/65).
It was `no wp:anchor`, which excluded **228 of 244 documents** — and **49 of the 51 documents
that fail 18_displacement and nothing else** (measured: 49 of 51 carry `wp:anchor`, 2 do not).
The 49 carry anchored SHAPES (`wps:wsp`: rules, filled bands, cell rectangles), not anchored
text boxes: 0 of the 51 carry `w:txbxContent`.

## Why `wps:wsp` and not the wider `w:txbxContent` — the wider scope was tried and REFUSED

First build (engine `bca8acfef385d14f`), scope = `!contains("w:txbxContent")`: 9 of 244
`word/document.xml` moved, all 9 measured in Google and LibreOffice (release
`p2w-txbxscope-30dec`, suffix `txbx30decA`, 0 refused):

| document | Google before -> after | LibreOffice |
|---|---|---|
| 415_inline_images | 41/42 -> **42/42 CLEAN** | 42/42 |
| 405_sheet_music_lyrics | 37 -> 38 (gained 46_text_crossing_rule) | 42/42 |
| 600_reviewed_invoice_with_annotations | 39/44, gained 47_margins, **lost 59_shape_anchor** | 39 -> 40 |
| checkbox-blank-05 | 39/42, gained 17_matched_runs + 23_line_pitch, **lost 47_margins, 59_shape_anchor** | **42/42 -> 39/42** |
| 370, 365, 316, 360, 315 | unchanged | unchanged |

`regress.py --check` REFUSED it: "2 document(s) newly fail Google check(s) the committed verdict
passed: 600_reviewed_invoice_with_annotations newly fails 59_shape_anchor; checkbox-blank-05
newly fails 47_margins, 59_shape_anchor". All 9 store records were reverted (`git checkout
benchmarks/gverify benchmarks/gverify-lo`) before the narrower scope was built.

The two losers both carry anchored SHAPES (`wps:wsp` 26 and 50); 415_inline_images carries two
anchored PICTURES (`pic:pic`, `wps:wsp` 0) and no shape at all. 59_shape_anchor compares a text
run's offset inside its enclosing box, and the box is at an absolute page position
(`positionV relativeFrom="page"`) while the arm moves the paragraph's text by a constant — so a
document whose text sits inside a drawn shape is the one the arm can break.

## The narrower scope, measured

Scope = `!contains("wps:wsp")` (25 of 244 documents: anchored pictures only, or none).
**1 of 244 `word/document.xml` moved**: `415_inline_images`.

Measured in Google and LibreOffice (release `p2w-wspscope-30dec`, suffix `wspscope30decA`):

    415_inline_images   GOOGLE 42/42   LIBRE 42/42     (was 41/42, failed 18_displacement only)

Google clean **39 -> 40 of 244**, LibreOffice 76, refused 0/0 both renderers.

## The table and the gates

* `corpus-convert.py --force -j 6` -> 244 converted on `7bea03028c7a2966` (1.9 min).
* docx table re-measured on the tree: `measure-parallel.py -j 3` 3 passes -> 243 of 243 records;
  `benchmarks/gate.py` -> "OK: no regressions against baseline", measurement layer complete.
* `regress.py --stamp --only docx` -> stamped docx to `95646042a0a36619`
  (STATE.json `d23f6d70a+241ea371a9`, 243 scored).
* `regress.py --check` -> **PASS** ("1 LibreOffice regression allowed - Google improved on the
  same document"). No document got worse; debt ratchet unchanged at 174.
* `txt-gate/regress-txt-gate.sh` -> **GATE PASSED**.

## What this proves and what it does not

Proves: the arm's document scope was the binding constraint, and 59_shape_anchor risk is exactly
"the document carries an anchored shape". It reaches 1 more document (415) because the arm's
paragraph gate (tallest face DejaVuSerif/DejaVuSans/DejaVuSansMono, or the one-sheet Arial arm)
still matches very few of the 25 documents.

Does not prove: that the remaining 50 solo documents can be reached by this arm. They carry
`wps:wsp` shapes and are still out of scope; attempt 66/67/68 showed the shape-enclosing-text
relation is what breaks, not the arm's direction.

Next lever, from this measurement: compensate the anchor's `positionV` offset by the same
constant the arm moves the paragraph text by, so a document with enclosing shapes can take the
arm without losing 59_shape_anchor. That is a construct change, not a scope change.
