# The position defect is real, is INSIDE lines, and no check charges it - so the ruler lead cannot move a document

Measured 05 Dec, relay run 19:21-20:50, on the current engine (`ef0f3dc7d378f4bb`), 244 documents.

## What the last three runs were chasing

`MASTER-HANDOFF-05DEC-FOR-FIXER.md` item 7 and `FINDINGS/TXT-WORD-PLACEMENT-IS-THE-RIGHT-FIX-05DEC-agent.md`
both say the same thing: the page advances 6.88 pt per character on its body lines while
`TxtWriter`'s document cell is 3.60, so "every word after the first drifts left", and the fix is to
place each word at `round((wordX - lineX) / charW)`.

Three attempts at the gap, one at the indent and one at the ruler went into it. This run asked the
question the brief asks before every attempt: **if this works, which documents become CLEAN?**

## The answer is none, and here is the measurement

A full-corpus `verify_txt.py` sweep - all 244 documents, 8 workers, the current engine and the
corpus already converted on it - gives:

    documents measured      244
    t02_position FAIL         0        <- the check that measures a line's x as its leading spaces
    clean (no check fails)  229        <- 8 of these had no applicable check, so the store counts
    failing                    15           221 clean of the 236 scored, and it agrees on the 15
      t07_symbol_counts        12
      t01_word_accuracy         8
      t12_word_invention        6
      t06_encoding              2
      t09_page_furniture        2
      t03_symbols               1
      t08_line_order            1

The 15 are two clusters and nothing else: **8 Indic-script documents** (`script-*`) and **5 equation
documents** (`eq-*`), plus the two account-opening forms (`t06` + `t09`) and `legal-pleading-us-02`
(`t08`).

**t02_position fails on ZERO documents.** The check calibrates its own ruler - a leverage-weighted
least-squares fit of x against the column the .txt actually used - and on `334_patent_document`,
`66_two_col_footnotes_bottom` and `393_spectrum_peak_table` it reports **100 % of pairs inside
tolerance**. The .txt's line starts are exactly `round(x / R)` for one R per document. Whatever the
ruler is, the writer applies it consistently, and the check agrees with it.

## The displacement is inside the line, and the check cannot see it

t02 compares the column a LINE starts at (and a cell that is separated by two or more spaces). Inside
a line, words are packed at the source font's own advance. On `406_passport_mrz_page` that advance is
6.88 pt per character while the writer's cell is 3.60, so word 8 of that line sits at column 20 when
`round(x/3.60)` says 27. That is the defect the agents described, and it is real.

It is also invisible: no check in `verify_txt.py` pairs a word INSIDE a line with the x the page drew
it at. t02's line pairs are unaffected because the line's indent is computed with the same cell as the
rest of the document.

## So the instrument that was supposed to see it does not, and I repaired it - it still disagrees

`tools/p2w-bench/txt-position.py` is the only probe that compares word columns with drawn x, and its
own header says its 212-of-213 FAIL "cannot be true ... it is measuring its own ruler". Two defects
were real and are now fixed:

1. **The ruler was a MODE, not the writer's WEIGHTED MEDIAN.** `TxtWriter.documentCharWidth()` buckets
   each size to a half point, weights it by the trimmed length of every drawn line, and returns the
   bucket where the running total reaches half. The probe took `max(weight)` - the single most
   frequent size. It now reproduces the writer's rule exactly.
2. **The size was a word's bbox HEIGHT**, which carries ascender and descender: a 9 pt face measured
   9.8-10.6. Sizes now come from the spans, which are real font sizes.
3. The `left_edge` origin correction was computed and never used, with a comment asserting that the
   writer puts the leftmost text at column 0. It does not - `TxtWriter.column(x, charW)` is
   `round(x / charW)`. The dead value and the wrong comment are gone.

**Repaired, the probe still fails 19 of 20 documents (median 2-9 columns displaced).** So the residual
is not the mode-versus-median error and not the height-as-size error. It is the intra-line packing
above: the probe is right that words inside a line are off the grid, and t02 is right that line starts
are on it. Both measurements stand, and they describe different things.

**Until a check pairs a word inside a line with its drawn x, no engine change can move the goal.**
A run that pads words to their columns changes no check's verdict on any of the 244 documents, and
it will show up as "nothing moved" - which is what happened to the five attempts already spent.

## What would make this work landable

Write the check first: a t14 that pairs each word inside a line with `round(x / R)` using the fitted R
that t02 already computes, and fails a document when more than 5 % of words are off by more than the
t02 tolerance. Then the placement patch has a number to move, and `regress.py --check` can refuse a
regression on it. Until then the patch is unmeasurable, and rule 2 says an unmeasurable change goes
into `FINDINGS/`, not into the engine.

## The real txt work list, measured

The 15 failing documents, in full, are the whole of the `.txt` gap on this engine:

    041122-Account_Opening_Form            t06_encoding, t09_page_furniture
    Account_Opening_Form_Fillable_filled   t06_encoding, t09_page_furniture
    Prakashan_Print_Fidelity_Handbook      t01, t03, t07, t12
    eq-inline-01                           t01, t07, t12
    eq-integral-04                         t01, t07, t12
    eq-matrix-05                           t07, t12
    eq-mixed-06                            t01, t07, t12
    legal-pleading-us-02                   t08_line_order
    script-bengali-02                      t01, t07
    script-devanagari-heavy-08             t07
    script-gujarati-04                     t07
    script-kannada-05                      t01, t07
    script-malayalam-06                    t01, t07
    script-tamil-01                        t01, t07
    script-telugu-03                       t07, t12

Two causes, and only two, would take 12 of the 15: the Indic symbol count (t07 on all seven `script-*`)
and the equation symbol count (t07 on all four `eq-*`). `script-tamil-01` is the smallest miss in the
corpus: **t07 source=758, txt=756 - two symbols short**, while its t01 is 60.5 %.

## What I now know that I did not know before

* `verify_txt.py` on this engine is **221 of the 236 scored clean, 15 failing, 8 not scored** - my own
  sweep of all 244 agrees on the same 15 documents. The charter carries 219 of 236, which is stale
  against its own store (221); `charter.py --write` is owed.
* The `.txt` leg is **not** a position problem. It is an Indic-and-equation symbol problem, and t07 is
  the check that pays.
* The five attempts spent on the ruler since 05 Dec could not have moved a document, because the
  defect they were aimed at has no check.

What would prove me wrong: a document where t02_position fails, or a word-level measurement that shows
the intra-line displacement is NOT there. Neither exists in the 244 measured above.
