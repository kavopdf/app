# Word placement on the document grid is the right fix - the plumbing is half built

After four failed attempts (three on the gap, one on the indent), the shape of the correct fix is now
clear and partly written. Recording it so the next attempt does not start from zero.

## The three wrong places, all measured

    the SEPARATOR   textOf's sb.append(' ') -> round(gap/cell) spaces   no output change, 3 attempts
    the INDENT      column(lx, 0.6 * lsize) instead of column(lx, charW)  moved every word LEFT:
                    REPUBLIC 11 -> 7, OF 20 -> 16, INDIA 23 -> 19
    the RULER       per-line charW for the whole line                    same as the indent attempt

All three change the WIDTH in a place where the .txt reader does not use it. The .txt is one
monospace grid; a reader resolves column N with one width for the whole file. So the width belongs to
the WORD PLACEMENT, and nowhere else.

## The right fix, and how far it got

Keep the document grid for the line's indent, so two lines that share an x share a column. Then place
each WORD at `round((wordX - lineX) / charW)` inside the line, padding with spaces to reach that
column. That needs `charW` at the moment the line text is built - inside `PdfToWord.textOf` - while
`charW` is currently computed later, in `TxtWriter.documentCharWidth`. That loop is the whole job.

What was built before running out of room:

    PdfToWord:  private static float TXT_CHARW = 0f;
                set lazily in textOf from the glyphs' dominant size x 0.6
                float firstX = Float.MAX_VALUE;   declared in textOf
                in the gap block: target = round((g.x - firstX) / TXT_CHARW); pad sb to target

It compiled and ran, and the output was UNCHANGED - because `firstX` was assigned at the END of the
loop body, after the gap logic had already run, so the new branch always took the `else`. Moving the
assignment to the top of the loop is the one-line correction; the attempt that tried to move it had
three compile errors and was reverted rather than left half-done.

## The arithmetic that says it will work

`406_passport_mrz_page`, line 0. `firstX` = 40.0, `TXT_CHARW` = 3.60.

    OF     x=98.5   (98.5 - 40) / 3.60 = 16.25 -> pad to 16, plus the line's indent 11 = column 27
    INDIA  x=117.3  (117.3 - 40) / 3.60 = 21.5 -> pad to 21, plus 11 = column 32

Expected are 27 and 33. So the method lands within a column, which is the first approach in five that
does.

## Status

Reverted. Tree at HEAD, engine untouched, clean. The three-line change above is the whole remaining
work for #1, and it needs the full-corpus regression once it produces the right columns.

## The attempt was made. It built, it ran, and it found the two real blockers.

The four edits went in by exact-string replacement (no line numbers this time) and compiled first try.
Measured on `406_passport_mrz_page`, first version put a space inside words - `REPUBLIC` came out
`REP UBLIC` - because every GLYPH was placed at its own column while the page advances 6.88 pt per
character and the cell is 3.60. Gating the placement on `gap > gs * 0.18f` fixed that: words stayed
whole. But the columns did not move: OF at 20 (expected 27), INDIA at 23 (expected 33).

Instrumented the branch. Two blockers, both measured:

    [W] cw=6.0  firstX=40.0  gx=47.7  gap=0.0  gs=10.0  sb=1  tgt=1

**BLOCKER 1 - the width is wrong.** `cw=6.0`. The lazy init took the dominant size of the FIRST line
`textOf` happened to see, and that line is drawn at 10 pt, so 0.6 x 10 = 6.0. The document's own
dominant size - the one `TxtWriter.documentCharWidth` computes, weighted by trimmed line length - is
6 pt, giving 3.60. So the static must be filled from the same weighted computation, not from whichever
line is seen first.

**BLOCKER 2 - there is no gap to detect a word boundary by.** `gap=0.0` on every pair. The page does
not separate words with white space; it emits an actual SPACE GLYPH. So `gap > gs * 0.18f` is
`0 > 1.8`, always false, and the branch never runs. The word boundary is the space glyph, not a gap.

## What the next attempt needs

    fill TXT_CHARW from the same weighted dominant size documentCharWidth uses (line-length weighted)
    trigger the placement on a SPACE GLYPH (g.text is all spaces), not on a gap
    place the glyph AFTER the space at round((g.x - firstX) / TXT_CHARW)

Both are one-line changes on top of the patch already described. The arithmetic still holds: with
cw=3.60, OF lands at 16 within the line, plus indent 11 = column 27.

## Status

Reverted. Tree at HEAD, engine untouched, clean. This is the closest the fix has come: it compiles,
it runs, words stay whole, and the two remaining blockers are named with their measured values.
