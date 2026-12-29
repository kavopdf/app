# The gutter IS what loses eq-inline-01's 19 words - and no crossing threshold isolates it

**29 Dec 2026 · fixer slot 16:55 IST · Stage C** (snapshot CLEAR; Google refused 0 of 244,
LibreOffice refused 0 of 244; Google clean 36 of 244, LibreOffice clean 77 of 244 at the start)
· engine `3fd8de454c1d069e` unchanged at the end of this run · **no change committed**

Two attempts, both built, converted, measured on both renderers and REVERTED.

## Attempt 1 - the startcluster gutter bound (`txt:eq-inline-01`, attempt 4)

**What loses the words.** `eq-inline-01`'s page is ONE column of prose (72..523 on a 595 pt sheet).
Its inline equations are drawn with wide gaps, so fragments of a line start at x 319-347 and at
409-487. The *startcluster* detector - the fallback in `readPage` that exists, in its own words,
for "a page where the columns are already separate lines, so no line spans anything" - clustered
those left edges into two groups (3 lines at 319-347, 9 at 409-487, `need` = 3) and put a gutter
at **378.17**. 11 of the page's 36 lines run straight through it.

The line `s = ut + 1at2. Eliminating t ... gives v2 = u2 + 2as, which is` was then cut at that
gutter into `...gives v2` / `= u2` / `+ 2as, which is`. The tail segments landed in "column 1",
`sameRow()` attached them as **row-mates of a line that is not the first of its paragraph**, and
the grouping loop's `if (line.mate) continue;` dropped them - 19 source words, absent from the
`.txt` **and** the `.docx` (t01_word_accuracy 100 -> 92.3).

**The change.** In `PdfToWord.readPage`, in the startcluster block: a bound that more than a
quarter of the page's lines cross (`l.x < b-2 && l.right > b+2`) is refused - the detector's own
premise, enforced.

**Measured.** Engine `38b116aec49e3c35`; corpus 244/244 converted (2.4 min); **14 of 244
`word/document.xml` moved**. `.txt`: eq-inline-01 `verify_txt.py` **9 passed / 3 abstained, PASS**
(t01 92.3 -> 100.0); txt gate "no document worse than baseline". Google (`gcheck.py`, tag
`p2w-guttercross-29dec`, suffix `guttercross29decA`, 13 of 14 measured):

| document | Google before | Google after |
|---|---|---|
| eq-inline-01 | 34/42 | **33/42** |
| 70_magazine_drop_cap_photo_caption | 42/42 CLEAN | **41/42** (18_displacement) |
| checkbox-mixed-07 | 42/42 CLEAN | **41/42** (18_displacement) |
| 78_mixed_english_devanagari_line | 36/42 | **35/42** |
| table-of-contents-dot-leaders | 40/42 | **37/42** |
| 28_value_overflows_cell_txtpos | 38/42 | 39/42 |
| checkbox-blank-05 | 39/42 | **42/42 CLEAN** |

**REVERTED.** Five Google regressions, two of them a clean document made unclean. Google decides
(OWNERSHIP 4t) - a `.txt` gain does not buy a Google loss.

**Why it cannot be narrowed.** Crossing fraction at the rejected bound: eq-inline-01 11/36 = 30.6 %;
the five regressions 30 %, 31 %, 37.5 %, 40 %, 46 %, 62 %; the two gains 35.6 % and 41 %. They
overlap completely. The `endNear == 0 && startNear == 0` signature (no line ends at or starts at
the bound) is shared by eq-inline-01 **and** checkbox-mixed-07, which regressed. So the gutter is
the mechanism and no threshold on these numbers separates the good from the bad.

**What a next attempt would have to use:** a discriminator that is not the crossing count - e.g.
whether the "column 1" fragments are *continuations of a line that already has ink to the left on
the same baseline* (here every tail fragment continues a line that crosses the gutter, which is
what makes it a cut, not a column), rather than a count over the whole page.

## Attempt 2 - the empty ToUnicode entry (`txt:Prakashan_Print_Fidelity_Handbook`, attempt 4)

Prakashan's t01 character deficit is 5 (3x `4`, 1 `H`, 1 `.`). The Gurmukhi font's `/ToUnicode`
(xref 165) carries `<0034> <>` - a bfchar whose destination is **empty** - so PDFBox
`getUnicode()` is empty and `PdfToWord.processTextPosition` returns at `:2346`. PyMuPDF prints the
code point (`4` at 0x34).

**The change.** When `u` is empty after `decodeThroughFont`, build the string from
`tp.getCharacterCodes()` (0x20..0xFFFF, skipping 0x7f..0x9f).

Two things fell out of measuring it:

* it exposed a latent **non-transitive comparator** at `PdfToWord.parasOfGlyphs`
  (`if |a.y-b.y| > 2 compare y else compare x`) which threw *"Comparison method violates its
  general contract"* and FAILED the conversion of Prakashan. Replaced with a banded `round(y/2)`
  then `x` comparator.
* with both in, Prakashan converts and the `.txt` now **FAILS `t07_symbol_counts` (1117 vs 1171) and
  `t12_word_invention` (23189 vs 60)** where at HEAD it failed only `t01_word_accuracy`. The
  fallback writes the glyph code as a character for every empty-ToUnicode glyph on the page and
  invents ~60 words.

**REVERTED.** Not converted across the corpus - the single-document probe already refutes it.

## State at the end of the run

Engine `3fd8de454c1d069e` unchanged, corpus 244/244 warm on it, `docx-moved.py` **0 moved**.
Google clean 36 of 244, LibreOffice clean 77 of 244, refusals 0 / 0. `.txt` 242 of 244.
Both rows re-reset and re-attempted (attempt 4/3, skipped again), so the record carries both
measurements.
