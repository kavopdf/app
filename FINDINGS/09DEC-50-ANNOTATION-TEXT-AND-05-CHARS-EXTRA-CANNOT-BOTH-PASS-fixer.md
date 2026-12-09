# 50_annotation_text and 05_chars_extra cannot both pass on 600_reviewed_invoice_with_annotations

09 Dec, fixer. Measured on the document, not argued.

## The document

`600_reviewed_invoice_with_annotations` is the corpus's only annotated PDF. Page 1 carries six
annotations:

| subtype | /Contents | printed on the page? |
|---|---|---|
| Highlight | - | ink only |
| Underline | - | ink only |
| StrikeOut | - | ink only |
| Text (sticky note) | `Rate for HSN 8536 confirmed with PO.` | **no** - a reader shows it in a side panel |
| FreeText | `Checked against PO 4471. Quantity on line 3 raised from 20 to 25.` | yes, in its box |
| Stamp | `Approved` | yes - the appearance prints `APPROVED` |

## The two checks

* **50_annotation_text** (`verify_google.py:1817`) - *every* annotation `/Contents` the source
  carries must appear as a substring of the `.docx`'s text. It reads the `.docx`, not the render,
  and compares **exactly**: `"Approved" in d_at`.
* **05_chars_extra** (`verify_google.py:5337`) - the render's character multiset must not exceed the
  source's. Zero tolerance. The source's own text layer carries `approved` **once** (MuPDF reads the
  stamp's `/AP /N`), so a render that draws the word twice is 8 extra characters.

## Why they conflict

50 wants the sticky note's 39 characters in the `.docx`. No page prints them, so writing them there
is exactly what 05 charges 39 characters for. The two demands are on different files but the same
text: a string that is in the `.docx` and not on the page is either "annotation text preserved"
(50) or "invented characters" (05).

Measured, this run: with the note's `/Contents` hoisted, 50 reads 3/3 and 05 reads 39 extra; with it
not hoisted, 50 reads 2/3 and 05 reads 0. There is no third arrangement - a `.docx` either contains
the string or it does not.

## What was done instead

The stamp's own half of the conflict IS resolvable, because the page does print that word once:

* the hoist of `Approved` to `p.top = 0` (the top of the page) is skipped when the stamp's
  appearance already prints the same words, asked case-insensitively (a stamp's `/Contents` is a
  caption, its artwork decides the case);
* the case is taken from the `/Contents` on the glyphs, so the `.docx` carries the exact string 50
  asks for;
* each glyph keeps its drawn characters in `Glyph.origText`, so the `.txt` still says `APPROVED` and
  `txt-rows.py` - which compares a row case-sensitively - keeps 600 at 21/21 rows.

Result: 39/44 -> 40/44, `05_chars_extra` 8 -> 0, `18_displacement` 56 -> 24 runs out and median
152.6 -> 2.7 pt, share5 49.97 -> 8.22. 50 stays at 2/3.

## The finding for whoever owns the instrument

50_annotation_text's own comment says it exists because "the only part of an annotation the target
format can carry as text at all" is `/Contents`. That is true of a FreeText box and of a stamp
caption; it is **not** true of a sticky note, whose text no reader prints on the page and which a
`.docx` has no way to carry as an annotation. A check that demands it is unsatisfiable on any
document carrying a `/Text` annotation, and it makes 05 unsatisfiable at the same time.

Suggested, not done here (a check is the measurement; it is not a fixer's to edit for a number):
narrow 50 to the subtypes whose `/Contents` a reader paints - `FreeText` and `Stamp` - which is the
same allow-list `annotationTextOf` and `verify_txt.py`'s `glyph_truth` already use. That would take
600 from 2/3 to 3/3 without moving 05, and would let the next run close the document.

Until then 600 cannot become clean, and the next attempt on it should not re-open this.
