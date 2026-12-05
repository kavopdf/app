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
