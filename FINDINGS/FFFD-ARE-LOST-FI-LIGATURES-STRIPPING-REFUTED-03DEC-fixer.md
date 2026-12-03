# The 127 U+FFFD in `041122-Account_Opening_Form.txt` are lost `fi` ligatures, and stripping them is refuted

**Probed 03 Dec 2026, fixer slot. No change made. This is a lead with a measured negative.**

## What was seen

`tools/p2w-bench/txt/RANKING-TXT.csv` has 3 failing documents. Two are the account-opening form pair
(`041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`), each failing `t06_encoding`
and `t09_page_furniture`. Scored one at a time with `verify_txt.compare()`:

| check | 041122-Account_Opening_Form |
|:--|:--|
| t06_encoding | 47477 glyphs, **127 undecodable**, FAIL |
| t09_page_furniture | owed 29, present **124** - every running head is emitted about four times |
| t01 / t03 / t07 / t08 / t10 / t11 | pass |

The file is valid UTF-8 (`raw.decode('utf-8')` succeeds, no BOM), so the 127 are literal U+FFFD
characters in the text. In context they are one character in the middle of a word:

    'Fields marked asterix (*) are mandatory.Please \ufffdll up in BLOCK letters only'

That is `fill`. The page draws the `fi` ligature glyph and nothing in the writer's mapping turns it
back into the two letters, so it arrives as U+FFFD - the same defect, one layer up, that
`t06_encoding`'s own comment describes.

## The obvious repair, measured and refuted

Strip U+FFFD from the `.txt`. Measured by rewriting the file and re-scoring it with the same
verifier:

| check | as shipped | U+FFFD stripped |
|:--|:--|:--|
| t06_encoding | 47477, 127, FAIL | 47477, **0, PASS** |
| t01_word_accuracy | 100, **99.9**, PASS | 100, **98.2, FAIL** |
| t03_symbols | 8, 8, PASS | 8, **7, FAIL** |
| t07_symbol_counts | 723, 723, PASS | 723, **596, FAIL** |

`t06` is the only check that gets better. The source side of `t01`/`t03`/`t07` is glyph truth and it
carries the same U+FFFD, so deleting the character from the `.txt` turns one encoding defect into
three fidelity defects. **Do not strip it.**

## Where the repair has to be

The character has to arrive as the letters the page drew, in the writer's own mapping, so that both
sides agree on `f` + `i` instead of on U+FFFD. That is a change in the glyph -> character path
(`PdfToWord`'s extraction, where `PdfEngine.java:1870` already notes that one glyph can map to more
than one char for exactly this reason), not in `TxtWriter` and not in the verifier. The `fi`
ligature is the common case; `fl`, `ff`, `ffi`, `ffl` are the same mechanism.

A candidate for the next run, in one document and a few minutes: convert this form with a mapping
that expands the standard Latin ligature glyphs and re-score it. If `t06` goes to 0 with `t01`,
`t03` and `t07` unchanged, the class is real and both forms are 2 documents away. If `t03`/`t07`
move, the glyph-truth reader disagrees about the same glyph and the two sides have to be fixed
together - which is a larger change than one slot.

## The second failure on the same documents

`t09_page_furniture` owed 29 against present 124: the running heads of this 9-page form are written
about four times each. That is the duplication case the check's own comment describes ("not two,
which is what a writer that emits a header once per paragraph produces"). Not attempted this run;
recorded here because it is the same two documents and a second, independent defect.
