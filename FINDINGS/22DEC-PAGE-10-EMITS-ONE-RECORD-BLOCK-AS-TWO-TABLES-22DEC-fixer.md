# THE .txt ROW-1 DEFECT IS IN THE MODEL, NOT THE WRITER: PAGE 10 OF `Prakashan_Print_Fidelity_Handbook` EMITS ONE RECORD BLOCK AS TWO TABLES

Date: 22 Dec 2026. Fixer run. Stage B, pending row 1 (`txt:Prakashan_Print_Fidelity_Handbook`).
Attempts 1 and 2 on that row, both `reverted`. Nothing in this file is landed; it is the evidence
for the next run, measured, not reasoned.

---

## 1. THE ROW AND ITS FOUR FAILURES, MEASURED BEFORE ANYTHING

    python3 tools/p2w-bench/verify_txt.py \
      /scratch/work/p2w/corpus/Prakashan_Print_Fidelity_Handbook.pdf <its .txt>

    Prakashan_Print_Fidelity_Handbook.txt    11/12 applicable, 7 passed, 1 abstained  FAIL
        t01_word_accuracy          source=100        txt=98.3
        t03_symbols                source=421        txt=390
        t07_symbol_counts          source=1171       txt=1120
        t12_word_invention         source=23240      txt=88

This document is 9th from the bottom of the .txt half: the corpus measures **235 of 244 clean**
at HEAD, and the 9 failures are

    Prakashan_Print_Fidelity_Handbook   t01 t03 t07 t12
    eq-inline-01                        t01
    eq-matrix-05                        t07 t12
    legal-pleading-us-02                t08
    script-bengali-02                   t01 t07
    script-kannada-05                   t01 t07
    script-malayalam-06                 t01 t07
    script-tamil-01                     t01 t07
    script-telugu-03                    t12

That 235 was produced by a harness written this run
(`/scratch/work/measure_all.py`, `verify_txt.compare` over all 244, 4 workers, 18 s) and it
**agrees with the project's own recorded number**, so the harness is the same instrument and not a
second opinion. Use it: `python3 measure_all.py <txtdir> <out.json> 4`.

---

## 2. TWO INDEPENDENT ROOT CAUSES, AND NEITHER IS THE .txt WRITER

### 2a. t12's 88 surplus characters are ONE duplicated table, and it is duplicated in the .docx too

Per-page non-space character counts, source vs .txt:

    page  1  src 1515  txt 1511
    page  2  src 3568  txt 3568
    page  3  src 2484  txt 2484
    page  4  src  973  txt  973
    page  5  src 1773  txt 1773
    page  6  src 1709  txt 1709
    page  7  src 1312  txt 1312
    page  8  src 2094  txt 2027      <- the Urdu/Arabic deficit, see 2b
    page  9  src 1893  txt 1893
    page 10  src 1865  txt 1961      <- 96 characters the page never drew

**Page 10 is the whole of t12's surplus.** The .txt carries the record block's right-hand column
twice: once as the right half of the two-column row, and again as eight separate lines indented
eight columns further right.

    line  9  '        DOCUMENT TITLE                                          DATE OF ISSUE'
    line 10  '        Print Fidelity Handbook                                 27 November 2026'
    ...
    line 18  '                                                                DATE OF ISSUE'
    line 19  '                                                                27 November 2026'
    ...
    line 25  '                                                                26 November 2027'

**The PDF draws each of those cells ONCE.** Verified three ways on page 10: `get_text()`,
`get_text("rawdict")` and `get_texttrace()` each return exactly one span for `DATE OF ISSUE`, at
bbox `[306.1, 162.0, 358.2, 170.7]`. The page has 0 widgets and 0 annotations; its single Form
XObject (xref 290) is an image (`/ia420669435f4bacd874aaf7b8ae41c711 Do`) and carries no text.

**And the .docx has it twice as well**, so this is the model and it is a defect in the PRIMARY
product:

    table 9   8 rows x 2 cols   DOCUMENT TITLE | DATE OF ISSUE ...            <- correct
    table 10  6 rows x 1 col    'DATE OF ISSUE\n27 November 2026',
                                'TIME, IST\n11:42',
                                'CLASSIFICATION\nConfidential - specimen',
                                'REVIEW DUE\n26 November 2027',
                                '',
                                'Seal. Circular, 41 mm, ... struck by hand. Serial embossed ...'

Table 10 is the right-hand column of table 9, re-emitted as label-over-value cells, plus the seal
caption. Reproduce with

    cd tools/engine-verify && java -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
      ConvertAll <dir holding only this pdf> <outdir>
    python3 -c "import docx;d=docx.Document('<out>.docx');[print(i,len(t.rows),len(t.columns)) for i,t in enumerate(d.tables) if 'DATE OF ISSUE' in ' '.join(c.text for r in t.rows for c in r.cells)]"

### 2b. t03/t07/t01's 31 missing symbols are a face whose /ToUnicode answers the EMPTY STRING

The missing characters are `¬ è Ę į Ķ Ĺ Ŀ Ō Ŭ Ű Ŵ ż Ƅ ƚ Ƭ Ǉ ǥ Ǭ Ȋ ȕ Ȣ Ƀ ə ɛ ɝ ɵ ʂ ʘ ʷ ʾ ό ύ` -
Latin Extended-A/B, IPA and two Greek letters. They are **not** in a glyph-specimen table. They sit
inside the correct Urdu and Arabic paragraphs of page 8, whose faces
`QXPZAC+Noto-Nastaliq-Urdu` (Type0/Identity-H subset) and `RDJXQU+Noto-Sans-Symbols` carry a
partly-broken ToUnicode:

    <026b> <0637>      <- correct
    <00e8> <>          <- the font says: no Unicode for this code
    <03cd> <>
    <0118> <>
    <0022> <>

PyMuPDF's last resort for a code the CMap will not name is to print **the code as a character**, so
code 0x00E8 becomes `è`, 0x0118 becomes `Ę`, 0x03CD becomes `ό`. The page prints clean Urdu; the
text layer reads `όʂض طوط ĶόŴی`. PDFBox - the writer - emits **nothing** for an empty destination,
which is why the .txt of this document carries the real Arabic and none of the invented letters.
The .txt is the more faithful of the two. Rendered page 8 to confirm the ink:
`pymupdf.Rect(0,330,595,470)` at 200 dpi shows `آواز` and `مرحبا` correctly.

`_unnameable_codes()` already handles the U+FFFD spelling of the same statement and **explicitly
skips the empty one**:

    if dst.upper().strip("0") == "":
        continue

So one source-side fault is charged four times - t03 (set), t07 (count), t12 (surplus) and t01 (a
word per invented token).

---

## 3. WHAT WAS TRIED AND WHY IT FAILED (do not rebuild either)

**Attempt 1 - `_unmapped_codes()` + global count-based removal.** Added the parser and, for each
code the font maps to nothing, removed `chr(code)` from the declared page when the glyph walk found
exactly as many drawn glyphs carrying that code as the declaration held that character.

    t03 421 -> 392   t07 1171 -> 1134   t01 98.3 -> 97.9   t12 88 -> 121

t03 and t07 improve; **t01 and t12 get worse.** The guard is too weak: code 0x0022 maps to nothing
and the same page prints real quotation marks from another face, so a count-based removal takes the
real ones too and manufactures surplus the page never had.

**Attempt 2 - positional removal (`_apply_dropped_codes`, ordinals over non-whitespace).** Same
idea, removal at the ordinal of the drawn glyph instead of by count:

    t03 421 -> 421   t07 1171 -> 1171   t01 98.3 -> 97.5   t12 88 -> 158

Worse again. The ordinals do not align: `raw_spans` comes from `get_text("rawdict")` and the
ordinal sum can match `declared_page`'s non-space count while the ORDER does not, so the mapping
lands on legitimate characters. Both attempts reverted with `git checkout --`; the tree is at HEAD
and no .txt changed.

**What attempt 1 and 2 prove:** the source-side repair cannot be done from the declaration alone
for this document, because for these two faces the declaration and the glyph trace disagree about
the span boundaries themselves (declaration `όʂض` is 3 characters, the trace span is 6). A repair
needs the ordinal to come from a source both readers agree on; for this face there is none.

---

## 4. WHAT THE NEXT RUN SHOULD DO, IN ORDER

1. **Table 10 first, because it is the .docx product and it is worth 3 documents.** It is *not*
   produced by the row-table detector. Read from the code, not inferred:
   * `buildRowTable` cannot return a one-column table - `if (columns.size() < 2 || columns.size() > 24) return null;`
   * `keyValuePanels` is a pass-through at 2 columns - `if (cols < 4 || t.colX.length != cols + 1) return t;`
   * the run loop consumes rows monotonically (`i = Math.max(j, i + 1)`), so one run cannot emit two tables.

   So table B comes from a **different builder** - the page/region driver, a key/value or panel
   reader, or `parasOfLines`. Find the caller of `rowTables` and the builder that emits
   label-over-value cells. The one hole visible in the detector is that the input filter consults
   `ruled` but never the `claimed` glyphs the detector itself records, and `claimed` is local to
   `rowTables` - hoisting it to per-page state and refusing an already-claimed line is the smallest
   guard, with the caveat that the table with more columns must win if the order can invert.

2. **Then 2b**, and do it as a measurement fix with a corpus-wide before/after, because the honest
   statement is narrow: a code whose /ToUnicode destination is the empty string is a code the font
   declines to name, exactly as U+FFFD is, and `_unnameable_codes` should not skip it. Do **not**
   land a count-based or naive-ordinal removal - measured twice above, both make t01 and t12 worse.

3. `eq-matrix-05` and `script-telugu-03` also fail t12 and are worth checking against the same two
   causes before assuming a third.

---

## 5. HONEST STATUS OF THE ROW

`txt:Prakashan_Print_Fidelity_Handbook` is **not closed.** It is not a writer defect and it cannot
be closed by the .txt writer without making the product worse (emitting `όʂ` where the page prints
`آواز`). Its four failures are one model defect on page 10 and one source-side measurement defect on
page 8. Attempts 1 and 2 are recorded with numbers. The next attempt is step 1 above, in the model,
not in `TxtWriter`.

---

## 6. PRIOR ART - THE PAGE-10 DUPLICATE WAS ALREADY WORKED ON 18 DEC AND THE ARM IS GONE

Found after writing sections 1-5, by reading `ATTEMPTS.json` rather than trusting the row. This
matters more than the rest of this file, because the repo's stated failure mode is a run rebuilding
what an earlier run already refuted.

`ATTEMPTS.json` -> `page-count:Prakashan_Print_Fidelity_Handbook`, history entry `2026-12-18 12:35`,
`outcome: reverted`:

> **row ink dedupe: a table row whose glyphs another table already writes is not written again.
> Removed the record panel's second copy (8 tokens, 8865 tw of duplicated flow) on Prakashan p10.
> Google 11 pages, 12/12/12/2 on the other three refusals - NO refusal cleared. Gate refused: 4 extra
> hairline anchors (3168000x6350 EMU) on the page. Reverted.**

And the arm before it, `2026-12-18 11:54`, `outcome: kept`:

> sameBlockAcrossGap: one source key/value block emitted as two stacked tables; Prakashan 12 -> 11
> pages in Google, 6 of 244 docx changed with identical text, LO pages unchanged, full-corpus
> regress PASS. Refusal NOT cleared.

So, in order:

1. The "one key/value block emitted as two stacked tables" defect is **real, already identified, and
   its first half was LANDED on 18 Dec** (`sameBlockAcrossGap`). It did not remove the second copy.
2. The second half - "a table row whose glyphs another table already writes is not written again" -
   **was built, measured, and reverted**, and the reason it was reverted was **not** that it failed
   to remove the duplicate. It removed it ("8 tokens, 8865 tw of duplicated flow"). It was reverted
   because **the gate refused: 4 extra hairline anchors (3168000x6350 EMU) on the page.**
3. That is the same `claimed`-set mechanism section 4 proposes, already written once. **Do not write
   it again from scratch.** Find why it emitted four extra hairline anchors and fix that, or narrow
   the rule so the anchors are not emitted. The `3168000x6350 EMU` hairline is the exact signature.
4. And note what it did **not** achieve: it did not clear a page-count refusal, because by then
   Prakashan's page count was already 11 for a 10-page source. **This document's remaining work is the
   .txt row's t12 and the 31 unnamed symbols - not a page count.** A run that picks this up should
   measure t12, not pages.

This run's contribution is therefore narrower than sections 1-5 imply: it confirms the duplicate with
a second instrument (the .docx `tables[9]`/`tables[10]` pair and the .txt's 96-character surplus on
page 10), and it records that the removal arm exists, works, and died on four hairline anchors.

---

## 7. CORRECTED - `eq-matrix-05` IS *NOT* A THIRD INSTANCE. IT IS THE DETERMINANT BARS.

This section first claimed `eq-matrix-05` was a third instance of the extra-copy family because it
gains 44 characters on page 1. **That claim is wrong and the same instrument refutes it.** The
surplus is not spread over letters, it is one character:

    surplus 46 :  '\u2223' (DIVIDES, the vertical determinant bar) +44,  '[' +1,  ']' +1
    deficit  2 :  U+0015, U+0014  (control characters, which t01 already excludes by design)

So `eq-matrix-05`'s t12 failure is 44 vertical bars written where the page drew fewer of them - a
determinant's bars re-emitted, most likely one pair per row of the matrix rather than one pair for the
matrix. That is a different and much narrower defect than page 10's, and a run that fixes one will not
fix the other.

    Prakashan_Print_Fidelity_Handbook  page 10  +96 chars, spread over letters -> a duplicated BLOCK
    eq-matrix-05                       page  1  +44 chars, all U+2223          -> duplicated BARS
    script-telugu-03                   page  1  -9 chars                        -> a DEFICIT, different again

**Lesson, and it is the one this file exists for:** a per-page character delta tells you WHERE the
surplus is and says nothing about WHAT it is. Two documents with the same delta can be two unrelated
defects. Always print the surplus counter before naming the cause:

    python3 -c "import sys; sys.path.insert(0,'tools/p2w-bench'); import verify_txt as V
    from collections import Counter
    tt,_=V.glyph_truth('<pdf>'); tx=chr(10).join(V._txt_lines('<txt>'))
    sc=Counter(c for c in tt if not c.isspace()); tc=Counter(c for c in tx if not c.isspace())
    print(sum((tc-sc).values()), (tc-sc).most_common(8))"
