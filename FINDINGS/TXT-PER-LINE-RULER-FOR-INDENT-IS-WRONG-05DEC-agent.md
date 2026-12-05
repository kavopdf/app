# A per-line ruler applied to the INDENT makes position worse - measured

The position defect is real and documented: on `406_passport_mrz_page` the page advances 6.88 pt per
character while the writer's document-wide `charW` is 3.60, so the .txt packs characters at almost
half the page's width and every word after the first drifts left.

The obvious fix looked like "use the line's own size for its indent". Implemented at
`TxtWriter.java:856`:

    float lineCharW = (lsize > 0f) ? 0.6f * lsize : charW;
    int pad = column(lx, lineCharW);

## Result: every word moved further from its drawn position

    word        expected   before   after
    REPUBLIC        11       11       7
    OF              27       20      16
    INDIA           33       23      19

Before, the first word of the line was exact and the drift started at the second. After, the whole
line is shifted left by about four columns and the drift is larger.

That is arithmetic, not surprise: `lsize` is larger than the document's dominant size on these lines,
so `0.6 * lsize` is a WIDER cell, so `x / lineCharW` is a SMALLER column. The line moves left.

## Why this approach cannot work

The .txt is a monospace grid with no font information in it. A reader - a person, `less`, a diff
tool - reads column N as "N characters from the left edge", using ONE width for the whole file. An
indent computed with a per-line width puts lines on different grids, so two lines that start at the
same x on the page land at different columns in the file. That is not exact position; it is a
different position per line.

## What the fix must actually be

Keep the document grid for the INDENT, so lines that share an x still share a column. Then place each
WORD at `round(wordX / charW)` inside the line, so the text spreads to the width the page gave it
rather than being packed at one character per cell.

That needs `charW` at the moment the line's text is built - which is `PdfToWord.textOf`, and `charW`
is computed later in `TxtWriter.documentCharWidth`. Closing that loop is the whole remaining work:
either compute the same width in `PdfToWord` from the same glyph data, or build the line text in two
passes.

Three attempts at the gap and one at the indent have now all failed, and all for the same reason:
they change the width in the wrong place. The width belongs to the word placement, not to the indent
and not to the separator.

## Status

Reverted. Tree at HEAD, engine untouched, clean. Nothing landed.
