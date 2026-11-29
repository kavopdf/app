# The two bank forms' 127 U+FFFD are written into the PDF's own ToUnicode - no CMap fix can recover them

**29 Nov 2026 · fixer slot 12:57 → · measured on `041122-Account_Opening_Form`, engine `94a1bbbf417eb7d0`**

## What the txt says today

`verify_txt.py` on `041122-Account_Opening_Form` (and its fillable twin `Account_Opening_Form_Fillable_filled`):

```
t06_encoding        source=47477      txt=127
t09_page_furniture  source=29         txt=125
t12_word_invention  source=48845      txt=14
```

127 U+FFFD in a 270,545-character `.txt`. Every one of them is a ligature: the contexts are
`mandatory.Please ?ll up in BLOCK le`, `(For o?ce use only)`, `Sta?`, `ii. Di?erently abled`,
`Educational Quali?cation`, `Identi?cation Marks`, `O?cers`, `O?cials`, `O?ine`. The user's `.txt`
reads "o?ce" where the page says "office".

## The defect is upstream of this engine, and it is total

`PDFTextStripper` returns U+FFFD because the font is a **PDType0Font with Identity-H encoding**
(`REAQAG+Effra-Regular`, object 111) whose **`/ToUnicode` CMap itself maps the ligature codes to
U+FFFD**:

```
<0123> <FFFD>
<0124> <FFFD>
<0126> <FFFD>
```

The PDF producer wrote the replacement character into the CMap for every ligature glyph. Codes
0x0123 / 0x0124 / 0x0126 account for all 127 hits.

## Both fallbacks are gone as well - measured, not assumed

A fix could still reverse-map glyph id → unicode if the embedded subset carried a `cmap` (or a
`post` table with glyph names). It does not:

```
tables in REAQAG+Effra-Regular (extract_font 111, 20893 bytes):
  OS/2, cvt , fpgm, glyf, head, hhea, hmtx, loca, maxp, name, prep
```

No `cmap`, no `post`. So there is no code→glyph-name and no glyph→unicode table anywhere in the
document: the only thing that distinguishes the "fi" glyph from the "fl" glyph is its outline.

PyMuPDF, which falls back to emitting the raw code point when ToUnicode is unusable, prints the
same page as `Please Ĥll up` / `(For oĦce use only)` - `Ĥ` is U+0124, i.e. the code, not the
letters. That is what "no mapping" looks like in a second extractor; it is not a recovery.

## Why this is written down rather than patched

Every repair that stays inside the engine is either wrong or a rule this project already paid for:

- **Substitute by code number** (`0x0124 → "fi"`) is fitted to this one producer's subset layout.
  The next PDF numbers its ligatures differently, and the substitution would then invent text -
  which is exactly what `t12_word_invention` exists to catch.
- **Delete the U+FFFD** turns "office" into "oce" and fails `t01_word_accuracy` instead of `t06`.
- **Shape-match the glyph against the same typeface's `f` + `i`** is the only route that is
  principled, and it is a glyph-outline comparison (contour concatenation, advance-width check),
  not a CMap lookup. It is a real option and it is not a 20-minute one.

So the two bank forms stay at 3 failing txt checks, and the reason is now measured: **the defect
enters at PDF production, not at conversion, and the document carries no table that could undo it.**

## What would overturn this

A corpus PDF from the same producer that keeps its subset's `cmap` table, or a second extractor
that recovers the letters from the outlines. Both are checkable in one command each - the table
list above is the test, and the glyph-shape route is the only remaining repair.
