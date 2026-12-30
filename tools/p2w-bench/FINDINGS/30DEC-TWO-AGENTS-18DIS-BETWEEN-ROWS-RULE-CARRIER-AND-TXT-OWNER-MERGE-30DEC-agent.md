# 30 DEC — two sub-agents: the untried 18_displacement construct, and a route on the two .txt failures

Both ran read-only against this repo. Neither built anything.

## A — `18_displacement`: what has not been tried after 68 attempts

**Answer: the construct space is exhausted except ONE family that was never built** — the
horizontal rule of a ruled table carried by a **zero-height paragraph BETWEEN two `w:tr` rows**
(or by a line shape), instead of `w:tblBorders/insideH`.

- Evidence it is untried: `HYPOTHESES.md` §18_displacement's `next:` line names both halves; the
  first (per-cell `w:pBdr`) is arms 15/36/37/43-48, the second has no attempt in `ATTEMPTS.json`
  and no finding. The engine emits no `w:pBdr` at all at HEAD.
- Cheapest discriminator, no build: one byte edit on the built
  `303_discharge_summary.docx` (delete `insideH`, insert a zero-height `w:pBdr` paragraph between
  each pair of `w:tr`), one Google render. Expected n_out 37 -> ~33, worst_dy 15.6 -> ~12.8,
  **still failing** (the 2.80 pt staircase against a 15 pt median).
- Where it would live: `DocxWriter.borders(...)` (~:9850), `DocxWriter.table(...)` (~:10089,
  the per-row separator emission at ~:11021); `PdfToWord.Table.sideDrawn[]` (~:781),
  `t.sideStroke[4]` (~:8485), `t.rowStroke` (~:8496).
- Blast radius: 26 of the 51 solo-18 documents carry a drawn `insideH` (82 of 244 corpus-wide).
  Cost side measured: attempt 48 (unscoped pBdr) lost 5 Google checks and 10 LO checks.
- Prior: negative. The record says no engine-visible predicate separated the gains from the
  losses (2806 thresholds screened, 0 separators).

## B — the two remaining `.txt` `t01_word_accuracy` failures: is there a route?

**Answer: not "no route".** The previous finding dismissed the mate-attach only in its
line-adding shape.

1. **eq-inline-01 — merge the orphaned row-mates into their OWNER's existing line** (not into a
   new line). Attempts 1-3 released the orphan as a line: +3 lines, t04 35-36 against a ceiling
   of 34, and `w:drawing` 15 -> 16. A merge adds no `p.lines` entry: simulated t01 92.3 -> 100.0
   with t04 unchanged at 32 lines and every other `.txt` check unchanged. Code:
   `PdfToWord.toParagraphs` — `Line.mateOwner` beside `boolean mate` (:4032), the claim loop
   (:6019-6020), `addRowMates` (:6176-6189), the skip at :6107.
   Risk: `t12_word_invention` on `69_two_col_legal_numbered_clauses` and `eq-integral-04`
   (measured for the release variant, unmeasured for the merge).
2. **Prakashan — a NARROW empty-ToUnicode fallback**: only when the font's `/ToUnicode` has an
   explicit `bfchar` whose destination is empty AND the code is single-byte 0x20..0x7E, use
   `(char) code`. Recovers the 5 missing characters (`4`×3 Gurmukhi, `H` Malayalam, `.` Tamil) and
   the zero-deficit cap at `verify_txt.py:2874` then fires: simulated t01 100.0. The refuted broad
   arm fired on every empty unicode and invented 60 characters.
   Risk: `PdfToWord.processTextPosition` (:2345) fires corpus-wide — the docx bytes move on many
   documents and both legs are owed.
3. **Refuted**: "attach only the mates that do not raise the line count past the ceiling" — the
   ceiling allows +2 lines and +2 lines gives t01 94.8 (FAIL); the 27 missing characters are the
   exact multiset of all three mate lines.
