# Two .txt false negatives on the account-form pair, both closed: t09's band, and the ligature

**22 Dec 2026, fixer slot.** Rows 1 and 2 of `pending.py` were
`txt:041122-Account_Opening_Form` and `txt:Account_Opening_Form_Fillable_filled`, each failing
`t06_encoding` and `t09_page_furniture`. Both checks were wrong about the same two documents, in
two different ways, and neither was a defect in the writer.

## 1. t09 was pooling the top and bottom bands

`verify_txt.py`'s t09 says in its own comment that furniture "lives in the top or bottom band of
the page", and then keyed `element_pages` on the folded text alone. The form draws its date-entry
field - `Date D D M M Y Y Y Y` - at the TOP right of pages 1 and 3 and at the BOTTOM left of page
2, so `Date`, `D`, `M` and `Y` each pooled to three pages and became "running heads": **owed 29,
present 68**, on a `.txt` that carries every one of those glyphs exactly where the page drew it.

The band is now part of the element's identity. Present is summed once per distinct TEXT, because
the `.txt` is matched on text alone - summing it once per `(text, band)` group counted the same
lines twice and turned `gst-invoice-multipage-item-table` from 43/43 PASS into 43/51 FAIL, a
regression invented by the measurement.

Measured over all 244 documents with both rules side by side: **2 newly clean, 0 newly failing,
242 unchanged**. Both are this pair, and t09 now abstains on both - correctly, because the form
draws no running head at all. Every one of the 65 elements the corpus carries sits in one band on
every page it appears on with an x spread of 0.0 pt, so the band split leaves them untouched.

## 2. The 127 U+FFFD are ff/fi/ffi/ffl, and the outline names them

The 03 Dec finding (`FFFD-ARE-LOST-FI-LIGATURES-STRIPPING-REFUTED`) was right that the character
must be repaired in the glyph -> character path and right that stripping it turns one defect into
four (98.2 / 7 / 596). It left the identity open.

**The width cannot decide it, and this is measured:** `fi`(552) is 10 units from `fl`(542) and
`ffi`(882) is 10 from `ffl`(872). A nearest-width rule answers two of the four WRONGLY - it gives
`fl` for 0x124 (which is `fi`) and `ffl` for 0x126 (which is `ffi`). A second run must not rebuild
that arm.

**The outline decides it.** Each letter of a ligature contributes one stem at the baseline, and the
ink above that stem names the letter:

    two intervals on a ray through the stem  -> i   (stem stops at x-height, dot floats above)
    one interval reaching the ascender       -> l
    one interval stopping at the x-height    -> f   (the stem runs into the top arc)

The scan line (3 % of the `l` glyph's own height) and the `f`/`l` threshold (the midpoint of the two
measured stem tops, 573.0 and 667.0 -> 620.0) are read from the font's own glyphs, so nothing is
tuned to one document. Applied only where `/ToUnicode` already said U+FFFD; a composition that is
not a real Latin ligature keeps U+FFFD.

    CID     width   verdict   evidence (intervals, top of the lowest)
    0x123   637     ff        f(1, 571.3) f(1, 571.0)
    0x124   539     fi        f(1, 559.7) i(2, 465.0)
    0x126   847     ffi       f(1, 571.3) f(1, 559.7) i(2, 465.0)
    0x127   858     ffl       f(1, 571.3) f(1, 561.8) l(1, 671.4)

Two independent implementations of the rule agree on all four: the engine's
(`PdfToWord.ligatureThroughGlyphs`, over PDFBox's glyph program) and the verifier's
(`verify_txt._ligature_map`, over fontTools). That agreement is what makes the two sides compare
letters with letters instead of U+FFFD with letters - fixing one side alone is the 98.2 / 7 / 596
row above.

## What moved

    U+FFFD in the whole corpus build     127 x 2 documents  ->  0
    .txt clean (RANKING-TXT.csv)         233 of 244         ->  235 of 244
    .txt newly failing                   0
    .docx re-scored on the new engine    243 of 243, rank.py 'OK: no regressions'
    regress.py --check                   PASS, 0 refusals on either gate
    Google, both changed documents       26/47 and 24/47, 0 refused
    LibreOffice, both changed documents  29/47 and 28/47

The `.docx` text changes too ("o?ce" -> "office"), which is why the two documents were re-measured
on the Google leg rather than carried: a text change can reflow a form.

## What this leaves

The rule needs the glyph program, so it only fires on an embedded TrueType font whose `/ToUnicode`
declines a code. That is the whole of the corpus (2 documents, 254 glyphs). A font with no embedded
program, or one whose ligature merges the dot into a single contour AND whose stems are not
separable at the baseline, would keep U+FFFD - which is the honest answer for a glyph the rule
cannot read.
