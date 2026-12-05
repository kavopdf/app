# The eight lost survey answers ARE recoverable - the ticks are drawn paths with known positions

`391_survey_questionnaire_grid` draws 8 ticked checkboxes and the `.txt` carries none of them, so the
document arrives as a list of statements with no answers. Earlier notes called this "drawn-but-not-
text content is dropped" and left it there. It is more specific than that, and it is fixable.

## What the page actually draws

Measured with PyMuPDF on page 1 - 81 drawings in total, and they cluster into exactly three shapes:

    w=8  h=8  items=1   count=8     <- the eight CHECKBOX SQUARES
    w=2  h=2  items=1   count=8     <- eight small marks
    w=4  h=5  items=1   count=8     <- eight small marks

Eight squares and eight small marks. There are eight ticked answers. **The ticks are separate small
paths, not a fill inside the square** - which is why `fill` is null on every checkbox rect and why a
"filled rect" detector found nothing.

## So the fix is concrete

1. Read the page's drawings. `PdfToWord` already imports `PDFGraphicsStreamEngine` (line 3), so the
   path data is reachable without a new dependency.
2. A mark smaller than ~6x6 pt that sits inside or beside a checkbox-sized square (6-12 pt) is a
   tick. Emit `☑` at that mark's column, on its own line, in the row it belongs to.
3. The square itself stays unemitted - an unticked box needs no character, and emitting one for every
   box would put 24 marks on a page that has 8 answers.

## Why this is the right level to fix it

The `.txt` is a text grid. A tick has a position and a meaning; both are in the path data. Writing
`☑` at the tick's own column preserves the position, which is the user's actual requirement - and it
is the same rule the rest of the writer follows.

## What this also covers

The 8 documents that used to convert to a zero-byte `.txt` (hand-note-*, scan-*) were fixed through
the OCR sidecar instead, because those pages are images. This finding is the other half: pages that
draw their meaning with paths rather than images. `391_survey` is the measured case; a bullet glyph,
a filled radio button and a drawn checkmark are the same shape of defect.

## Status

Not implemented. This is a `PdfToWord` change (capture the paths) plus a `TxtWriter` change (emit the
glyph at the mark's column), and it needs the full-corpus regression. The measurement above is what
makes it a spec rather than a guess: eight 8x8 squares, eight 2x2 marks, eight 4x5 marks, and eight
answers to account for.
