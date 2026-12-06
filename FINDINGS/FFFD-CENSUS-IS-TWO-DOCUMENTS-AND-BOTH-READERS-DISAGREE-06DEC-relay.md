# The U+FFFD class is exactly 2 documents, and the two readers disagree about the same glyph

**06 Dec 2026 · relay fixer slot 07:16 IST · no engine change · 2 documents censused, 0 landed**

This run did not attempt a repair of this class. It bounded it, and it found that the
03 Dec finding's premise - "the page draws the `fi` ligature and the writer loses it" - is
not what the source actually declares. Recorded so the next run does not start from the
wrong layer.

## 1. The census: 2 documents, not a corpus-wide construct

Every converted `.txt` and `.docx` in `/scratch/work/p2w/out` (244 of each, produced by
`corpus-slice.py` on engine `ebbffd9f8191d9ca`) was read and counted for U+FFFD.

| store | documents carrying U+FFFD | characters |
|:--|--:|--:|
| `.txt` | **2** | **254** |
| `.docx` | **2** | **282** |

| document | `.txt` U+FFFD | `.docx` U+FFFD |
|:--|--:|--:|
| `041122-Account_Opening_Form` | 127 | 141 |
| `Account_Opening_Form_Fillable_filled` | 127 | 141 |

Both documents currently score **8/10** in the `.txt` store
(`tools/p2w-bench/txt/RANKING-TXT.csv`, re-measured this run with the current verifier and
matching the store exactly), failing `t06_encoding` and `t09_page_furniture`. So the whole
class is worth **2 documents**, and both need `t09_page_furniture` fixed as well - a
`t06`-only repair closes nothing.

That answers, before anyone spends a slot: *if this works, which documents become CLEAN?*
Two. Not twenty.

## 2. The readers disagree, and that is the finding

The 03 Dec finding says the writer fails to turn the ligature back into two letters and
that the glyph-truth reader carries "the same U+FFFD". Reading the source PDF directly
says something different:

    PyMuPDF, 041122 page 1:  ' marked asterix (*) are mandatory.Please Ĥll up in BLOCK letters only'
                             U+FFFD count on page 1: 0
    engine .txt:             ' marked asterix (*) are mandatory.Please �ll up in BLOCK letters only'
                             U+FFFD count: 127

The PDF's text layer declares **U+0124 LATIN CAPITAL LETTER H WITH CIRCUMFLEX** where the
page prints `fi`. Four occurrences on page 1 alone, all `font='Effra-Regular'`, size 6.0 pt,
each 3.3 pt wide - a two-letter ligature's advance at 6 pt, not one letter's.

    font: EIMQAG+Effra-Regular, TrueType, simple font, WinAnsiEncoding

So there are three different answers for one glyph: the PDF says `Ĥ` (U+0124), PyMuPDF
repeats it, and the engine writes U+FFFD. Neither reader is authoritative here, which means
a repair that trusts either one is guessing:

- expand on the engine side only, and the `.txt` says `fi` while glyph truth says `Ĥ`
  (or U+FFFD) - `t01`/`t03`/`t07` disagree, which is exactly what the 03 Dec run measured
  when it tried stripping;
- expand on the verifier side only, and the instrument is being tuned to pass the engine.

The only evidence that is independent of both readers is the **glyph name in the embedded
font**, which this run did not extract. That is the first thing the next attempt should do:
`/fi` (or `/f_i`) in `Effra-Regular`'s glyph list is the proof that the page draws two
letters, and it justifies expanding on both sides. If the glyph is named `/uni0124`, the
PDF really does mean `Ĥ` and the class is a 2-document OCR artifact, not a ligature defect.

## 3. What this run did not do, and why

The repair touches the shared glyph -> character path (`PdfToWord`), so `scope.py` puts it
in **docx** scope, and a docx commit needs a full-corpus re-measure. This slot had ~28
minutes left when the census finished; the 06 Dec finding measured that pass at ~43
minutes. An unmeasured engine change is not landable, so none was made.

## 4. The next attempt, in order

1. Extract the glyph name for the byte behind U+0124 in `Effra-Regular` (page 1 of 041122).
   That single fact decides whether this is a ligature defect or an OCR artifact.
2. If it is a ligature name: expand it in the glyph -> character path **and** in
   `verify_txt.glyph_truth`, together, in one change - then both sides agree on `fi`.
3. Score `t01`, `t03`, `t07` on both forms before and after; a `t06` that goes to 0 while
   `t03`/`t07` move is the refutation the 03 Dec run already measured once.
4. `t09_page_furniture` (owed 29, present 68) is a second, independent defect on the same
   two documents. Without it, a perfect `t06` still closes nothing.
