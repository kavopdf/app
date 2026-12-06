# The .txt store was 4.4 h old and mixed engines - re-measuring it made 3 documents clean

**Class:** t07_symbol_counts (the .txt leg) · **Outcome:** kept · **Engine:** ebbffd9f8191d9ca

## What the store said, and what the tree does

`LAST-MESSAGE.md` and the brief both carried **224 of 244 clean** in the .txt, with
`t01_word_accuracy` failing 15 documents. Ten of those twenty failures were the scanned and
script documents, which is a shape: `scan-form-clean-05`, `scan-form-shadow-06`, `scan-receipt-07`
and `scan-tilted-08` all failed the same three checks (`t01`, `t03`, `t07`).

Running `verify_txt.py` on the **freshly converted** output in `/scratch/work/p2w/out` refuted that
for the scans, one at a time, before any corpus pass:

    scan-receipt-07.txt          5/12 applicable, 5 passed, 7 abstained   PASS
    scan-form-clean-05.txt       5/12 applicable, 5 passed, 7 abstained   PASS
    scan-form-shadow-06.txt      5/12 applicable, 5 passed, 7 abstained   PASS
    scan-tilted-08.txt           5/12 applicable, 5 passed, 7 abstained   PASS
    hand-note-ruled-01.txt       3/12 applicable, 3 passed, 9 abstained   PASS

The store's rows were not describing this engine. The same probe confirmed the failures that are
real, so the re-measure was not a blanket pass:

    script-tamil-01.txt           FAIL  t01_word_accuracy source=100 txt=60.5
    eq-inline-01.txt              FAIL  t01_word_accuracy source=100 txt=91.9
    041122-Account_Opening_Form   FAIL  t06_encoding source=47477 txt=127

## The measurement

`txt_rank.py --all` over the whole corpus, on the engine in the tree:

    scored 244 this pass | 231 clean | 13 with a failed check | 0 errors

Against `RANKING-TXT-BASELINE.csv`, document by document:

    compared 244   same 235   BETTER 9   WORSE 0
    clean    228 -> 231

    eq-display-02                 3 -> 0    CLEAN
    script-devanagari-heavy-08    2 -> 0    CLEAN
    script-gujarati-04            2 -> 0    CLEAN
    script-telugu-03              4 -> 1
    eq-inline-01                  5 -> 3
    eq-integral-04                5 -> 3
    eq-mixed-06                   4 -> 3
    eq-matrix-05                  3 -> 2
    script-malayalam-06           3 -> 2

`regress.py --check --only txt` -> **PASS**, `txt : no document worse than baseline`. Committed as
`5009f501` through the gate.

## What this does NOT say

The nine improvements are **not** new engine work. They are work already committed (the drawn-marks
landing `8c2eef47` and the two-column reorder `627669db`) that was never re-measured into the table,
so the report kept crediting the tree with failures it no longer had. The lesson is the one
`SETTLED.md` already carries in another form: judge a document by a fresh render, not by the table.

## What is left in the .txt, with the cause now visible

Thirteen documents still fail. Two shapes, and they are different work:

    script-tamil-01   60.5   t01_word_accuracy, t07_symbol_counts    Indic script, not OCR noise
    eq-*             91.9-97  t01_word_accuracy, t07_symbol_counts    TeX math, symbol faces
    041122-*         127      t06_encoding (source 47477 chars)      widget/appearance text

The `eq-*` and `script-*` families are the `t07_symbol_counts` lead this class already carries. The
next attempt should take `eq-integral-04` (now 3, was 5) and print the symbol pairs `t07` counts,
because that family moved twice without an engine change and nobody has yet written down which
characters it is missing.
