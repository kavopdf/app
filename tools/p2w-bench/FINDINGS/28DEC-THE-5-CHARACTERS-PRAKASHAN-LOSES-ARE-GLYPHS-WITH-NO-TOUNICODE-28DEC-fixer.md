# The 5 characters Prakashan loses are glyphs with no /ToUnicode, and the reverse cmap gives the wrong letter

**28 Dec 2026 · fixer slot 18:23 IST · engine 2adf93eb9e144e04 (unchanged) · no engine change this run**

A measurement, taken after the Stage D work landed, to find whether the `.txt` half's last
document (`Prakashan_Print_Fidelity_Handbook`, `t01_word_accuracy` 98.6, .txt 242 of 244) has a
narrow engine-side fix. **It has a mechanism, and the obvious fix is refuted.**

## The three words

`FINDINGS/txtA-01-28DEC-...` measured that Prakashan's `t01` is 57 boundary disagreements with a
**character deficit of 5** after `dup_chars`: three `4`, one `H`, one `.`. If those 5 characters
come back, `verify_txt.py:2874`'s cap fires (`if not (src_c - txt_c): lost = 0`) and `t01` reads
100.0 whatever the 57 boundary tokens do.

Measured this run: the `.docx` at HEAD drops the same characters, so it is not a TxtWriter fault.
`word/document.xml` of `/scratch/work/p2w/out/Prakashan_Print_Fidelity_Handbook.docx` holds
`'ਸ ਤਿ ਸ੍ਰੀ ਅਕਾਲ '` where the source has `'ਸ4ਤਿ ਸ੍ਰੀ ਅਕਾਲ '`, and `'ഈ രഖ'` where the source has
`'ഈ Hരഖ'`.

## Where they go: the glyph's Unicode is EMPTY

PyMuPDF, the source side (`fitz` page 1, `get_text("dict")`), gives these spans:

    'ਸ'                    Noto-Sans-Gurmukhi 8.4   x 307.4-312.4
    '4ਤਿ ਸ੍ਰੀ ਅਕਾਲ '        Noto-Sans-Gurmukhi 8.4   x 312.6-353.3
    'నమ'                   Noto-Sans-Telugu   8.4
    '¬స్కారం '              Noto-Sans-Telugu   8.4
    'ನಮಸ'                  Noto-Sans-Kannada  8.4
    '<್ಕಾರ '               Noto-Sans-Kannada  8.4

The same three losses (`¬`, `<`, `4`) are the **first glyph of a span that continues a word** the
previous span started. Measured with PDFBox, the engine's own reader, on page 1 of the source PDF
(`TextPosition.getUnicode()` per glyph, Noto-Sans-Gurmukhi, x > 305, y < 620):

    u=[ਸ]   codes=[48]  gid=48  x=307.41
    u=[]    codes=[52]  gid=52  x=312.58   <- the glyph the source calls '4'
    u=[ਤਿ]  codes=[32]  gid=32  x=314.75

`getUnicode()` returns the EMPTY STRING for that glyph: the subset font carries no `/ToUnicode`
entry for code 52. `PdfToWord.processTextPosition` (`PdfToWord.java:2313-2321`) then does

    if (f0 != null && isJunk(u)) {            // isJunk("") is true (PdfToWord.java:2990)
        String again = decodeThroughFont(tp, f0);
        if (again != null && !isJunk(again)) u = again;
    }
    ...
    if (u == null || u.isEmpty()) return;     // PdfToWord.java:2346 - the glyph is dropped here

`decodeThroughFont` (`:3085`) asks `font.toUnicode(code)` and gets null (no ToUnicode), so `u` stays
empty and the glyph never enters the model. Nothing downstream can write it.

## The obvious fix is REFUTED: the reverse cmap gives the wrong character

A reverse lookup in the font's own Unicode cmap for gid 52 returns **U+0A3F (Gurmukhi vowel sign
ਿ)** - not the `4` the source text says. Measured with the same probe: `cmap.getGlyphId(0x34)` is
not 52 (the scan 0..0x3000 finds exactly one hit, U+0A3F). So a "resolve the glyph through the
font's cmap" fix would write `ਿਤਿ` where the page prints `4ਤਿ`, and the token would still not match
the source.

That is the finding: the character is not recoverable from this font's cmap, and the page's own
text (what `verify_txt.py` compares against) comes from a table the subset font does not carry.

**Next probe, not taken this run:** how PyMuPDF gets `4` for that glyph - the `/Differences`
encoding, the font's post table glyph name, or an alternate table - and whether that source exists
in the PDFBox model (`PDType0Font`'s descendant encoding / `getPostScript().getName(gid)`).

## What this run did NOT do

No engine change: the mechanism is located but the one candidate fix is refuted by measurement, so
there is nothing to build. Nothing was reverted, the corpus was not reconverted, engine unchanged
(`2adf93eb9e144e04`), `regress.py --check` PASS.

## Addendum - the font offers no other name for it either

Measured with the same probe on the same glyph (code 52, gid 52, `QNNKSG+Noto-Sans-Gurmukhi`):

    postFormat=3.0   name=null      (no glyph names at all)
    cmap(0x34 '4') = 0               (the font's Unicode cmap has no '4')
    cmap(0x0A3F)   = 52              (its only claim on gid 52 is the vowel sign)

So the character is named by neither the `/ToUnicode`, the post table, nor the Unicode cmap - the
three places PDFBox can ask. PyMuPDF still reports `4` for that span, and PyMuPDF is the source
side `verify_txt.py` compares against. The next question is which table PyMuPDF read, and it is a
read-only probe: not taken this run.
