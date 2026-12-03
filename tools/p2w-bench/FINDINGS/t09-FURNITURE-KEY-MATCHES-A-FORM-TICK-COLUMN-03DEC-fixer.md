# t09_page_furniture counts a form's tick column as a running head — the two form documents' txt failure is the check, not the writer

**03 Dec 2026, fixer slot 05:12 IST.** Documents: `041122-Account_Opening_Form` and
`Account_Opening_Form_Fillable_filled`, each 8 of 10 txt checks, failing `t06_encoding` and
`t09_page_furniture`. The txt half stands at **211 of 214 clean**; these two and
`Prakashan_Print_Fidelity_Handbook` are the three.

## What the check reports

    t09_page_furniture    source=29    txt=124

`owed` 29 is the number of furniture glyphs the source draws in the top and bottom bands;
`present` 124 is the number of `.txt` lines whose furniture key matches. The breakdown, computed with
the check's own `_furniture_key`, `_src_pages` and `FURNITURE_BAND`:

| key | pages | owed (drawn) | present (in .txt) |
|:--|--:|--:|--:|
| `Y` | 3 | 12 | **40** |
| `D` | 3 | 8 | **33** |
| `M` | 3 | 6 | **45** |
| `Date` | 3 | 3 | **6** |

## Why — measured, not argued

`D`, `M` and `Y` are the **single glyphs of the form's date field**, `D D / M M / Y Y Y Y`, which
sits in the top band and is therefore classified as furniture. `_furniture_key` folds every digit to
`#` and leaves letters alone, so each of those glyphs keys to a one-letter string.

The `.txt` has 40 lines that key to `Y`. They are **not** copies of the date field: every one is a
line of spaces with a `Y` at some column to the right — the form's Yes/No tick column. `_furniture_key`
is applied to `ln.strip()` of the **whole line**, so `"                    Y"` and the date field's
`Y` are the same key, and the check counts every tick in the document as a copy of the running head.

The same mechanism makes `Date` read 6 against an owed 3: the label `Date` appears once in the band
and once more in the body.

The check's own note already excludes one class of false positive for exactly this reason — *"A key
with no letter in it is not furniture … a column of amounts does not [carry a letter]"* — and a
single letter passes that filter. The corpus has no furniture element that is genuinely one character.

## Why this was not fixed

**A check is the measurement, and editing one to make a number improve is the thing this pipeline
forbids.** The repair that would clear these two documents — require a furniture key to carry more
than one character, or match furniture only against lines inside the band rather than the whole file —
is a change to the check, and it must be argued and measured on its own, not used to buy two clean
rows. Recorded here so the next run can decide it with the evidence in front of it.

Note the check is not wrong in general: it caught real duplication elsewhere (the note at
`verify_txt.py:1560` records `gst-invoice-multipage-item-table`, 39 owed against 43 present). The
defect is the key, not the question.

## What this leaves for these two documents

`t06_encoding` still fails on both, independently: 127 U+FFFD in a 270 019-character `.txt`, written
into the PDF's own `/ToUnicode` CMap (the open lead of 29 Nov). Clearing `t09` would not make either
document clean on its own — both checks have to go.

## One more measured fact, from the same document

The conversion cache had been treating a `.docx` on disk as proof that the pair was written. On a
214-document slice the corpus held **214 `.docx` and 213 `.txt`**: `041122-Account_Opening_Form` had
no `.txt` at all, and its cache key was written from the `.docx`, so every later slice skipped it and
it would never have been converted again. Fixed this slot in `corpus-convert.py:_docx_ok`; after the
fix `corpus-slice.py` reported 213 converted / 1 to go and one 18 s slice wrote the missing file —
214 `.docx`, 214 `.txt`. **The `.txt` half's clean count was, until this slot, being computed with
one document scored against a file that did not exist.**

---

## The 127 U+FFFD are ligature glyphs — measured, and the lead for the next run

The same document's `t06_encoding` failure is **not** an unrecoverable `/ToUnicode` CMap, which is
what the 29 Nov lead says. Every replacement character sits where a ligature was drawn:

| `.txt` reads | the page says |
|:--|:--|
| `Please \uFFFDll up in BLOCK letters` | fill up |
| `Bank/Branch to a\uFFFDx rubber stamp` | affix |
| `(For o\uFFDCce use only)` | office |
| `Sta\uFFFD` | Staff |
| `ii. Di\uFFFDerently abled` | Differently |

**PyMuPDF reads the same PDF with zero replacement characters** (`041122-Account_Opening_Form.pdf`,
9 pages, 48 837 characters). The character is in the file; the engine is losing it.

**Where the engine loses it.** `PdfToWord.processTextPosition` (:2172) takes `tp.getUnicode()` and
re-decodes only when `isJunk(u)`. `isJunk` (:2602) rejects control characters and nothing else, so a
`U+FFFD` is accepted as the page's own text and written through to the `.txt`. `decodeThroughFont`
(:2614) asks the font's ToUnicode CMap, which answers `U+FFFD` for these codes, and stops there.

**What the next run should try, in this order.**

1. Treat `U+FFFD` as "not decoded" in the `isJunk(u)` test at :2180, so the font is asked again.
2. In `decodeThroughFont`, when the CMap answers `U+FFFD`, ask the **font's own encoding** for the
   glyph name and run it through `GlyphList.getAdobeGlyphList().toUnicode(name)`. The glyph is named
   `fi`; the AGL knows it.
3. Expand the seven Latin ligature code points `U+FB00`–`U+FB06` to ASCII on the way out.

**Attempted this slot and not landed.** Steps 1 and 3 built and converted cleanly but changed nothing
(127 U+FFFD before and after) — the CMap's `U+FFFD` is returned as a valid string, so the re-decode
never ran. Step 2 needs `PDFont`'s encoding accessor, which is not on the base class in this PDFBox
port; my first attempt did not compile (2 errors) and the slot's remaining time went to the report
rather than to an unverified API hunt. `app/` is at HEAD and the engine builds.

**Two cautions for whoever takes it.** `t03_symbols` and `t07_symbol_counts` read glyph truth, so
expanding a ligature from one drawn glyph to two characters may move them — score the whole `.txt`
half before and after (46 s for 214 documents with `restamp_txt.py --run`), not one document.
And even a clean `t06` does not make either form document clean: `t09` still has to go.
