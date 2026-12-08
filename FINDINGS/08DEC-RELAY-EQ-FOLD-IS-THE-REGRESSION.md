# The eq family's regression is the superscript fold in `toLines()`, and the construct that restores it is refused by Google, not by the LO leg

**Run:** 08 Dec relay fixer, slot 19:14-20:30 IST. Row 2 of `pending.py` (`regression:eq-display-02`,
share5 4.35 -> 9.45). Two attempts, both measured, neither landed. Both patches are on
`relay/eq-fold-08dec` so they are not lost.

## The commit

`5f025c38` (04 Dec 17:19 UTC) added `attachSuperscripts()` at `PdfToWord.java:4220`, at the tail of
`toLines()` - the line model **both** writers are built from. It exists to fold a raised run into the
line it decorates, so a footnote marker stops being a line of its own. Its own commit message records
the first casualty and mistakes it for an acceptable one:

> `Aur eq-mixed-06 t02_position kho deta hai (91->88) kyunki exponent geometrically footnote marker jaisa hai.`

An exponent is geometrically a footnote marker. A `Line` carries one baseline and a `Run` carried no
vertical offset, so folding an exponent **discards the only record of where it sat**.

## What the reader sees

HEAD, `eq-display-02`: `E = mc²` reaches the `.docx` as `E = mc 2`; equation (4) splits over two rows;
`r n` drops below the fraction; 28 paragraphs instead of 43.

## Attempt 1 - do not fold an exponent (`sameFace` guard)

A marker annotates a line in the line's **own** typeface; a mathematical exponent is set in the
formula's face at a smaller optical size (`Glyph.font` already says which). Measured with
`p2w.py measure_doc`, one document at a time, HEAD build vs this build, same corpus:

| document | 15 Nov | HEAD | attempt 1 | vs floor |
|:--|--:|--:|--:|--:|
| eq-display-02 | 4.35 | 9.45 | **4.35** | 0.00 |
| eq-inline-01 | 3.36 | 6.16 | **3.36** | 0.00 |
| eq-fraction-03 | 31.73 | 31.75 | 31.65 | -0.08 |
| eq-integral-04 | 10.57 | 10.52 | 10.57 | 0.00 |
| eq-mixed-06 | 11.38 | 8.25 | 11.37 | -0.01 |
| eq-matrix-05 | 33.92 | 25.90 | 34.71 | +0.79 (noise floor 6.80) |
| journal-2col-with-footnotes | - | 6.31 | 6.31 | .docx and .txt byte-identical |
| checkbox-ticked-06 | - | 1.02 | 1.02 | 0.00 |
| Prakashan_Print_Fidelity_Handbook | 100.00 | 100.00 | 100.00 | 0.00 |

It restores three documents to their 15 Nov value and costs nothing above noise. **It cannot land.**
`google_safe.py` refuses it, per document:

    eq-display-02: w:drawing 29 now, the mark has 12 for this document
    eq-display-02: wp:anchor 29 now, the mark has 12 for this document
    eq-display-02: w:before-any 53 now, the mark has 50
    eq-fraction-03 / eq-integral-04 / eq-mixed-06: w:before-any up by 1 to 12

Unfolding puts each line back inside a floating text box, and Google **drops** a floating drawing.
On the LO leg the ink returns; on the leg the user opens, the exponent stops being text and becomes a
shape Google throws away. The refusal is correct.

## Attempt 2 - keep the fold, carry the raise (`w:position`)

`Glyph.raisePt` and `Run.raisePt`, the raise in the `runsOf()` grouping key so a folded exponent
becomes its own run, and `<w:position w:val="half-points"/>` in `runXml()` before `w:sz`.

| document | HEAD | attempt 2 |
|:--|--:|--:|
| eq-display-02 | 9.45 | 9.36 |
| eq-inline-01 | 6.16 | 6.18 |
| eq-fraction-03 | 31.75 | 31.75 |
| eq-integral-04 | 10.52 | 10.55 |
| eq-matrix-05 | 25.94 | 25.86 |
| eq-mixed-06 | 8.25 | 8.31 |
| journal-2col-with-footnotes | 6.31 | 6.34 |

Nothing moved; two documents moved the wrong way. **Why:** the fold loses the exponent in **x** as
well as in y. `w:position` raises a baseline, it does not place a run - a folded glyph takes its x
from the flow of the line it was folded into, and the page drew it at an x of its own.

## What the next run should do

Give the folded run its **drawn x**, not another vertical offset: a tab stop or `w:ptab` inside the
folded line, or keep the line a box and find a construct Google keeps (an inline drawing is not
dropped the way a floating one is - `wp:anchor` vs `wp:inline`). Anything that re-floats the line is
refused by the same gate, correctly.

## Second finding, independent of the fix

`5f025c38` landed because `gate.py`'s ratchet never saw it: the regression is +5.10 points and
`NOISE_FLOOR` is 6.80, tested in absolute points. A doubling of a document's error is invisible by
construction on exactly the documents closest to being fixed - `eq-display-02` 4.35 -> 9.45 and
`eq-inline-01` 3.36 -> 6.16 both slipped through on 04 Dec.
