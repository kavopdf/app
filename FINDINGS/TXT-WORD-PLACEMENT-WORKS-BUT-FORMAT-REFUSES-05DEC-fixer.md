# Word placement works, and it cannot be used: the .txt column separator is two spaces

**Verdict: NOT LANDED.** The placement lands the right columns on the document it was designed for.
On the full corpus it makes 213 documents worse and 0 better, and the reason is the file format, not
the arithmetic. This is attempt 3 of the row, and it is the attempt that found the root cause.

## What was built

Both named blockers were fixed, as the previous finding asked:

    BLOCKER 1  TXT_CHARW was filled from the first line's size (10 pt -> cw=6.0).
               Now setTextCharWidth() runs at the TOP of toLines() over the PAGE's glyphs,
               weighted by glyph text length, taking the weighted median size x 0.6.
    BLOCKER 2  the word boundary was a gap, and gap=0.0 on every pair because the page draws a
               SPACE GLYPH. Now `atWordStart` is set when a glyph's text trims to empty, and the
               glyph after it is placed at round((g.x - firstX) / TXT_CHARW).

Patch kept: `FINDINGS/TXT-WORD-PLACEMENT-ATTEMPT3-05DEC-fixer.patch`. Builds clean, converts
244/244 with 0 failures.

## It does what it says on the document that named the defect

`406_passport_mrz_page`, line 0. Expected columns: OF 27, INDIA 33.

    HEAD     `           REPUBLIC OF INDIA`          OF 11, INDIA 11
    ATTEMPT3 `           REPUBLIC        OF   INDIA` OF 27, INDIA 32

Column 27 exact, 32 within one of 33 - the first approach in six that lands the columns at all.

## And it is wrong for the corpus

    gate FAIL    improved 0    regressed 213    compared 244

The mechanism is visible in one line. `table-with-merged-cells`, line 1:

    HEAD     BLUE HARBOUR LOGISTICS PVT. LTD.
    ATTEMPT3 BLUE    HARBOUR       LOGISTICS      PVT.  LTD.

That heading is justified - the page spread its words to the measure - so placing each word at its own
column puts TWO OR MORE SPACES between them. **The .txt's own column separator is two or more spaces**
(`gate_metrics.py: SEP = re.compile(r"(?: {2,})")`, and every reader of the format, including the four
structure checks, splits a row on the same rule). So the padding does not describe a line: it declares
a five-column table row on a line that is one heading.

Every justified line, every letter-spaced heading and every centred line does this, which is why the
regression is 213 of 244 and not a handful. The t02 and t08 populations fall everywhere because the
pairs are re-tokenised into cells that the page never drew.

## Why this closes the row

Six attempts have now been spent here. The first five patched the width in one of three places - the
separator, the indent, the per-line ruler - and none of them could work, because the defect is not the
width. It is that the .txt has exactly one way to express horizontal position - a run of spaces - and
that same run of spaces already means "a new column". Placing words at their page columns and
separating cells with columns are the same bytes.

    the fix is not in the writer's arithmetic, it is in the format

Anything that lands the columns has to change what a column separator is (a tab, or a fixed-width
convention agreed with every reader) - and that is a format decision, not a patch. Until then the .txt
keeps its words on one grid per line, and the position defect stays open by design rather than by
failure.

## Numbers for the record

    406_passport_mrz_page   OF 11 -> 27 (expected 27)   INDIA 11 -> 32 (expected 33)
    corpus                  244 converted, 0 failed
    gate                    improved 0, regressed 213, compared 244
    engine reverted to HEAD, regress.py --check PASS
