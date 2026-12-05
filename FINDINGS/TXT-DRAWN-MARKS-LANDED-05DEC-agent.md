# Drawn marks: landed. The tick is a stroked path, and t12 now knows it

Written 05 Dec (agent slot, 23:54 start). Every number below was produced on this pod, this run,
from this tree.

## What was open and what closed it

The queue's #3 (drawn marks) was built and measured by the previous run but refused by the gate on
exactly one check: t12_word_invention, because a tick character has no text-layer counterpart - the
page DREW it. That finding named the next attempt: "(A) a drawn-path carve-out inside t12". This
run built (A), and it lands.

## The engine change (TxtWriter only)

    a tick is a STROKED SMALL PATH inside a stroked 6..12 pt near-square.
    TxtWriter.Marks walks each page with PDFGraphicsStreamEngine and records every painted path
      whose box is <= 12 x 12 pt, top-down.
    TxtWriter.Ticks pairs a mark (<= 6x6, stroked, short/long <= 0.75) with the square it sits in
      and writes ONE 'X' at the box's own column, on the row whose baseline the box is on.
      An unticked square writes nothing; a box left of its label writes " X" after the label.

    scope.py: txt   (TxtWriter.java is excluded from the docx fingerprint, so no .docx can move)
    the 3-arg TxtWriter.write(result, out, sourcePdf) is called from ConvertAll, ConvertOne and
    ToolsActivity; the 2-arg form still exists and writes no ticks.

Discriminators (both measured on the first build's false positives):
    MARK_ASPECT       a mark must be a stroke, not a square: short/long <= 0.75 (a QR module is 1.0)
    MAX_NEIGHBOURS    a checkbox stands alone: <= 6 drawn paths in its 12 pt window (QR/seal: dozens)

## Measured, full corpus, this pod

    244 documents converted on this engine.
    .txt files that differ from HEAD   2 of 244
    .txt files that regress            0
    .docx bytes                        scope.py proves none can move (TxtWriter-only)

    391_survey_questionnaire_grid   0 of 8 answers -> 8 of 8, rows 5..12, columns
                                    107, 83, 83, 107, 62, 95, 73, 62.
                                    Cross-checked against the header's own x: charW = 4.46, and
                                    "Strongly agree" sits at x=253.1 -> column 56, "Neutral" at
                                    364.7 -> 81, "Strongly disagree" at 487.4 -> 109. Each tick
                                    lands in its box's option column (boxes at x=280.5/330.5/
                                    375.5/425.5/480.5 -> cols 62/73/83/95/107).
    318_court_summons_form          "Served in person" -> "Served in person X" (the box is drawn
                                    LEFT of the label at x=48; the tick is appended, not overlaid)

## The t12 carve-out (verify_txt.py)

    _drawn_mark_budget(src_pdf) counts, with pymupdf, the small stroked marks drawn inside a
    6..12 pt square - independently of the engine. t12 then forgives a surplus tick glyph ('X',
    U+2713, U+2714) only up to that budget. It can only LOWER invented_chars, so it cannot fail a
    document the character count passes.

    measured:  391 budget 16 (8 boxes x 2 marks), needs 8   -> t12 PASS
               318 budget  1,                             needs 1   -> t12 PASS
               every other document                     budget 0   -> t12 byte-identical

    NOTE the earlier finding said "fitz page.get_drawings() returns 0 such paths on 391". It does
    not: pymupdf returns 81 drawings, 24 small. The zero was a filter artefact, not a missing walk.

## Gate

    python3 tools/p2w-bench/regress.py --check   -> PASS (txt; docx out of scope)
    restamp_txt.py --apply                       -> 221 of 244 clean (was 219), 3 not measured
    txt : no document worse than baseline
