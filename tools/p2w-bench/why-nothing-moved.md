# Why nothing moved: the eq family

Row 2 of `pending.py`, `regression:eq-display-02` (share5 4.35 -> 9.45). The commit is `5f025c38`
(04 Dec): `attachSuperscripts()` at `PdfToWord.java:4220` folds a raised run into the line it
decorates. A `Line` carries one baseline and a `Run` carried no vertical offset, so an exponent is
folded onto the baseline and re-flowed: `E = mc²` reaches the .docx as `E = mc 2`.

**Attempt 1** - do not fold an exponent (`sameFace()` guard on the fold, because a marker annotates a
line in the line's own face and an exponent is set in the formula's face). Restores the construct:
eq-display-02 9.45 -> 4.35 and eq-inline-01 6.16 -> 3.36, both exactly their 15 Nov value; nothing in
the corpus above noise (eq-matrix-05 +0.79 against a noise floor of 6.80); journal-2col byte-identical.
**Refused by `google_safe.py`, not by the LO leg:** unfolding puts the line back inside a floating text
box (w:drawing 12 -> 29, wp:anchor 12 -> 29 on eq-display-02) and Google drops a floating drawing. The
refusal is correct - on the leg the user opens, the exponent would stop being text.

**Attempt 2** - keep the fold, carry the raise on the run: `Glyph.raisePt`/`Run.raisePt`, the raise in
the `runsOf()` key so the folded exponent becomes its own run, `<w:position>` before `w:sz` in
`runXml()`. eq-display-02 9.45 -> 9.36, eq-inline-01 6.16 -> 6.18, eq-mixed-06 8.25 -> 8.31. **Nothing
moved.** The fold loses the exponent in x as well as in y; `w:position` raises a baseline, it does not
place a run.

**Next:** give the folded run its drawn x - a tab stop or `w:ptab` inside the folded line, or an
inline (`wp:inline`) drawing instead of a floating one, which Google keeps. Both patches are on
`relay/eq-fold-08dec`; neither is on main.

**Also learned:** `5f025c38` landed because the gate tests `delta > 6.80` in absolute points. A
doubling from 4.35 to 9.45 is +5.10 and eq-inline-01's 3.36 -> 6.16 is +2.80, so both were invisible
to the ratchet by construction - on exactly the documents closest to being fixed.
