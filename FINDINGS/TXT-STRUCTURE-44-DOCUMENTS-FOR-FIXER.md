# 44 documents fail the four structure checks - this is your Stage 1

Added 05 Dec. These are NOT in pending.py yet. Treat them as Stage 1 work, ahead of new classes.

## The four checks (tools/p2w-bench/txt-structure.py)

    python3 tools/p2w-bench/txt-structure.py --corpus <corpus> <out>   # the list
    python3 tools/p2w-bench/txt-structure.py <src.pdf> <out.txt>       # one document

    t15_page_width   a .txt line must fit the page it came from. Page width in columns is the
                     PDF's own page width divided by the PDF's own median character advance, so
                     the bound is the document's, not a constant.
    t16_columns      two columns must not be interleaved. Consecutive lines alternating between
                     two left edges, 8+ times. ABSTAINS on right-to-left text (an RTL page is
                     right-aligned, so its indent is not a left edge).
    t17_token_split  a line whose visible content is only delimiters ('/', '|', '-', ':') cannot
                     be a line the page drew - it is always a fragment of the line above.
    t18_structure    a bracket the page drew around content must not arrive empty.

## The count, measured today on 244 documents

    fail 44 of 244
    t15_page_width   23
    t16_columns      21
    t17_token_split   5
    t18_structure     2

The full list is FINDINGS/TXT-STRUCTURE-CORPUS-SCAN.txt.

## Why these exist

Five documents were opened by hand. THREE of them PASSED verify_txt.py's twelve checks and were
visibly broken:

    360_restaurant_menu        PASS 6/12   two columns welded onto one 158-character line
    journal-2col-with-footnotes PASS 9/12  two columns INTERLEAVED line by line (indent 9, 57, 9, 57)
    77_arabic_rtl_document     PASS 9/12   invoice number split into three lines, out of order

None of the twelve checks asks whether the line you are reading fits the page, or whether two
columns were interleaved. So "219 of 244 clean" was a statement about twelve checks, not about
the files being right.

## Three of these checks were wrong before they were right - do not re-derive them

    t16 v1 fired on every Arabic document (12 "alternating indents" that were ragged-left RTL).
           Fixed by abstaining when more than a quarter of letters are RTL.
    t18 v1 looked for exploded subscripts and missed eq-matrix entirely. The real shape is an
           EMPTIED bracket: '[' then spaces then ']', with the entries lines later.
    t18 v2 failed any document with a run of 3+ blank lines. That is 173 of 244 - every invoice,
           every stamp sheet - because paragraph gaps are blank runs. A blank run is now CONTEXT
           in the message and never decides the verdict.
    t17 v1 looked for one drawn token whose parts land on separate lines: 0 of 244, because the
           page draws 'ME/INV/' as one word and '/' as another.
    t17 v2 looked for a drawn baseline whose tokens land on 2+ .txt lines: 212 of 244, because
           'Total' appears on many lines and it counted any line, not the baseline's own.
    t17 v3 counts only a line that cannot be a line of its own - delimiters and nothing else.
           5 of 244.

## One thing not yet verified

`01_stamp_rotated_15deg_upright` fires t16. It is a stamp sheet, not obviously a two-column
document. Check whether that is a real interleave or a false positive before fixing it. The
other t16 documents spot-checked (54_two_column, 61_two_col_abstract, 382_architecture_diagram,
315_gazette_notification) are genuinely two-column.

## What the fix has to achieve

A line must not exceed the page's own width. Two columns must not be interleaved. A line made
only of delimiters must not exist. A bracket must not arrive empty.

These are the four things that made three PASSING documents wrong.
