# Word placement, attempt 2: both blockers fixed, and it still loses - measured

05 Dec, agent slot. Built, compiled, converted over all 244, measured, reverted.

## What was built (PdfToWord.textOf)

    TXT_CHARW = the page's weighted dominant size x 0.6   (3.6 on 406, not the 6.0 the first
                                                          attempt took from the first line)
    firstX    = glyphs.get(0).x, assigned at the TOP of the loop
    boundary  = prevSpace || (prevAdvances && (gap > gs*0.18 || gap < -gs*0.6))
                - the page separates words with a SPACE GLYPH, so gap = 0 on every pair and the
                  gap test alone never fires (BLOCKER 2)
    target    = round((g.x - firstX) / TXT_CHARW); pad sb to it instead of one space
    a space glyph is consumed (not appended) so the padding owns the gap

## It works on the target document

    406_passport_mrz_page line 0:  "REPUBLIC OF INDIA"
        HEAD  REPUBLIC@11  OF@20  INDIA@23
        NEW   REPUBLIC@11  OF@27  INDIA@32      (expected 27 and 33)
        pct_displaced 26.15 -> 23.08, median_disp 1 -> 0

## It loses on the corpus

    244 documents converted twice on this pod.
    .txt files that differ from HEAD   228 of 244
    restamp_txt.py --report            0 documents newly clean, 1 NEWLY FAILING
        602_bookmarked_annual_report   now fails t13_amount_columns  (source=1, txt=0)

    Cause, measured in the diff: the padding puts a different number of spaces in front of each
    amount than the gap rule did, so a money column's RIGHT edge moves - which is exactly what
    t13 asks about. "Shareholders' funds            1,204.86" became
    "Shareholders' funds 1,204.86" when numeric words were excluded, and the aligned form when
    they were not - neither reproduces HEAD's column.

## The finding for attempt 3

Placement must not touch a word whose column is a RIGHT edge. t13 is not the only such check;
the fix belongs where the writer knows the column is numeric (TxtWriter's snap/endCol), not in
textOf, which has no idea what a column is. That is the different mechanism attempt 3 needs.

## State

Reverted. Tree at HEAD, corpus re-converted to 0 diffs against the committed engine,
regress.py --check PASS.
