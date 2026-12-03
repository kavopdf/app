# The "12 of 16 .txt failures are instrument-side" claim is only half true

**03 Dec 2026, agent. Measured, not argued.**

The 03 Dec report said: "The .txt half has 16 failing documents and 12 of them are not the engine's
fault ... On all seven `script-*` documents the .txt character count equals poppler's count exactly."

I converted two of them on the current engine (`e2e8d44`) and compared against poppler.

## `script-tamil-01` - GENUINE LOSS, not an instrument fault

    poppler chars (whitespace stripped) : 789
    engine  chars (whitespace stripped) : 787

Multiset difference, so reordering cannot explain it:

    MISSING (source has, engine lacks): {'ம': 1, 'க': 1}
    EXTRA   (engine has, source lacks): {}

Two Tamil consonants are genuinely absent from the engine's `.txt`. The count does NOT equal poppler's
on this document, so the claim above is false for it.

## `eq-inline-01` - MIXED

    poppler 945, engine 943
    MISSING: {'p': 1, '\x1b': 2}
    EXTRA  : {'√': 1}

The two `\x1b` are Symbol-face control codes; dropping them and emitting `√` is CORRECT. The missing
`p` is a real loss.

## Why `dedupe()` is not the cause

`PdfToWord.java:3287` drops a glyph only when `p.text.equals(g.text)` - the SAME character at nearly
the same origin. `ம` is not equal to `ு`, so dedupe cannot be dropping it. The cause is elsewhere, in
glyph extraction or line building for Indic sequences whose combining marks share an origin with the
base consonant (12 origins in this page carry more than one character, which is normal for Tamil).

## What this means for the fix

The planned cheap win - "fix `verify_txt.py`, 12 documents go clean" - is NOT available. At least one
of the seven `script-*` documents loses real characters, and `verify_txt.py` is right to charge it.
Any change to that verifier now would hide a genuine engine defect, which is the one move this
pipeline forbids.

The real work is in the engine's Indic glyph handling. That is a different, larger job than an
instrument fix, and it must be measured on all 244 before it lands.
