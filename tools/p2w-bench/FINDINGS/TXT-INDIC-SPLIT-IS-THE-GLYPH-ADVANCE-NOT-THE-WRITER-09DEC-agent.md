# The Indic split is the glyph ADVANCE, not the writer

**09 Dec 2026, agent.** `script-tamil-01` and the four other Indic documents
(`script-bengali`, `script-kannada`, `script-malayalam`, `script-telugu`) fail
`t01_word_accuracy` / `t07_symbol_counts`. This records what is fixed, what is
not, and the measurement that separates the two.

## FIXED in fe6d8f0bc — a space before a zero-width glyph

`textOf` inserted a word space when the gap before a glyph exceeded 0.18 em,
but only ever asked whether the **left** glyph advances. A combining mark has
no advance of its own, so the distance measured before it is not a word
boundary and the space landed inside the word.

Measured on `script-tamil-01` at 11 pt, space test instrumented. Every real
word gap on the page is an actual space character of width 2.86 pt. The only
two gaps that produced a space without one:

    [ப] width 9.878  -> [்] width 0.0   gap 5.907
    [ம] width 10.164 -> [்] width 0.0   gap 6.127

The virama. They wrote `இலவசப ்` and `பாடநூல்களும ்` where the page prints
`இலவசப்` and `பாடநூல்களும்`.

**Proof:** the .txt word count goes **146 -> 129**, and the source document has
exactly **129 words**. The 17 extra words were false splits. Corpus: docx
147 clean unchanged, txt 233 clean unchanged, Google-safe clean, `regress.py
--check` PASS.

## NOT FIXED — the line is still cut at the virama

`பள்ளி` still arrives as `பள்` + `ளி`, on two lines. Two `Line` objects on the
SAME baseline (y=97.00079), which `sameParagraph` refuses because `gap <= 0`.

The cut test is `outlier = Math.max(6f, median * 0.85f)` and `wideGap =
gapPts > outlier`. On this line the median inter-glyph gap is **0.0**, so the
floor is the whole test, and the Tamil word space reads **6.19 pt** against a
**6.0 pt** floor.

Two levers measured and **rejected** — do not re-try them:

- **em-relative floor, 0.75 em** (`max(6f, emSize*0.75f)`): fixes the Tamil
  line split, but `journal-2col-with-footnotes` goes **2 -> 40 `w:drawing`**.
  Segments that must stay apart are merged and the page falls back to raster.
- **the zero-width guard on the cut alone** (`&& g.width > g.size*0.05f`): makes
  Tamil WORSE — `சென்னை` becomes `செ்ன` + `னை`.
- **floor 0.60 em**: journal stays at 2 drawings but Tamil is not fixed, because
  the average glyph size is below 11 pt so the floor stays under 6.19.

## The real cause to attack

The gap is measured as `g.x - (prev.x + prev.width)`. The base `ப` reports
width 9.878 but the virama sits at x 326.285, i.e. **15.8 pt** after the base
started. The reported width is the glyph's **ink box**, not its **advance**.
A combining sequence therefore always shows a false gap of 5-6 pt at the mark,
and every downstream test that reads a gap inherits it.

Fix the advance in the glyph collector, not the thresholds: a glyph's width
must be its text-space advance, so a base+mark cluster closes to zero. That
would remove the false gap at its source and leave the 6 pt floor alone.

## Second, separate symptom

`ஆண்டில்` arrives as `ஆ்ண` + `டில்` — the virama is ordered BEFORE its base
consonant. Same family: when two glyphs share an x within a mark's width, the
zero-width one must not sort ahead of the base it attaches to.

Measured glyph x on the same page: `'ப' 51.10, 'ள' 60.99, '்' 74.86, 'ள' 74.78,
'ி' 88.68` — the virama and the next consonant share an x to 0.08 pt, so a
plain x sort decides the order by a rounding error.
