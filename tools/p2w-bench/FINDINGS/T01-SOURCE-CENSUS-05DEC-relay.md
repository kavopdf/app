# t01 source census: a control character and a twice-drawn glyph are not lost words

**05 Dec 2026, relay fixer slot 16:24. Status: LANDED (commit `e62b57ac`), measured on 243 of 244
documents, table NOT applied.**

## The change

`tools/p2w-bench/verify_txt.py`, two places, `t01_word_accuracy` only:

1. **`src_c` no longer counts control characters.** `_words()` turns every C0 control into a separator
   (`_CTL`), so a control character can never be part of a word on either side of the comparison. It
   was counted in the source census, and one U+0015 stopped the cap and charged every boundary
   disagreement as a lost word.
2. **`src_c` no longer counts a character the page draws twice at one point.** `glyph_truth()` now
   counts them into `stats["dup_chars"]` and the census subtracts that. A reader sees one character
   and `PdfToWord.dedupe()` (DUPLICATE_TOL 0.5, `PdfToWord.java:3453`) emits one, so the `.txt` was
   charged for the duplicate it correctly did not write.

Both edits only *remove* characters from `src_c`, so `src_c - txt_c` can only shrink and `lost` can
only fall. **No document can be charged more by this rule** - that is a property of the diff, not a
hope.

## Independent verification of the premise

Run with PyMuPDF directly, not through `verify_txt.py`:

| document | control chars in the source | glyphs drawn twice at one point |
|:--|:--|:--|
| `eq-display-02` | U+0015 x1, U+001C x1 | - |
| `eq-matrix-05` | U+0014 x5, U+0015 x5, U+001C x1 | - |
| `script-devanagari-heavy-08` | - | U+092F x26, U+0902 x12 |
| `script-gujarati-04` | - | U+0AB8 x9 |
| `script-telugu-03` | - | U+0C42 x5, U+0C3E x5 |

## The measurement

`restamp_txt.py --run` re-scored all 244 documents with the patched verifier (41 s), then `--report`:

    244 scored | 5 documents newly clean, 0 newly failing, 238 unchanged

    eq-display-02              no longer fails t01_word_accuracy
    eq-matrix-05               no longer fails t01_word_accuracy
    script-devanagari-heavy-08 no longer fails t01_word_accuracy
    script-gujarati-04         no longer fails t01_word_accuracy
    script-telugu-03           no longer fails t01_word_accuracy

The `.txt` half goes **220 -> 225 clean of 236 scored**. The instrument's own self-test is unchanged:
`test_txt_checks.py` reports 7/8 both with and without this patch - the failing case
(`rows glued onto one line fires only t04`) is pre-existing and unrelated.

## Why `RANKING-TXT.csv` was NOT applied - and the defect that blocked it

`restamp_txt.py --apply` refuses:

    REFUSED: 416_many_tiny_pages errored (missing pdf or txt)

**That is a phantom conversion record, and it is a tool defect worth its own fix.**
`corpus-slice.py --status` reports `converted: 244, to go: 0`, and
`corpus-slice.py --only 416_many_tiny_pages` answers *"already converted on this engine - nothing to
do"*. `ls /scratch/work/p2w/out/` holds **243** `.docx`/`.txt` pairs: there is no
`416_many_tiny_pages.*` in either form. The progress record says done; the artefact does not exist.

So the published table still carries the previous verifier's numbers, and this change lands as a
verifier fix with a measured effect but an unpublished table. The next run that has a working
conversion path for `416_many_tiny_pages` should re-run `restamp_txt.py --run && --apply` and the five
documents become clean in the store with no further work.

`416_many_tiny_pages` is exempt from the **docx** comparison (300 pages, three 290 s calls,
`EXEMPT.json`) but `EXEMPT.json`'s `txt` map is empty - the `.txt` half has no such exemption, which
is why one missing file refuses a 244-document table.
