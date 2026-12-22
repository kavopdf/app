# The .txt splits a Tamil word the .docx keeps whole - the defect is in TxtWriter's row assembly

**Run:** fixer, 22 Dec 2026, second attempt of the slot, row `txt:script-tamil-01`.
**Outcome: not landed.** No code changed. What follows is measured and localises the defect; the
next run starts here rather than at the top.

## The measurement

    python3 tools/p2w-bench/verify_txt.py corpus/script-tamil-01.pdf out/script-tamil-01.txt
    script-tamil-01.txt   9/12 applicable, 7 passed, 3 abstained   FAIL
        t01_word_accuracy   source=100   txt=62.0
        t07_symbol_counts   source=758   txt=756

Four documents fail the same pair of checks - `script-bengali-02`, `script-kannada-05`,
`script-malayalam-06`, `script-tamil-01` - and all four are t01 + t07. One mechanism in this
writer closes four documents.

## Where the word breaks

    .txt                                        out/script-tamil-01.txt
        பள்
           ளி விழா அறிக்கை

    .docx, word/document.xml, tags stripped
        ...பள்ளி விழா அறிக்கைசெ்னனை மாநகராட்சிக்கு...

    source PDF, span dump
        bbox [51.1, 88.2, 180.3, 99.2] origin [51.1, 97.0] 'பள்ளி விழா அறிக்கை' NotoSerifTamil 11.0

**The word is whole in the source and whole in the .docx.** It is broken only in the .txt, so the
defect is not in the extraction and not in the shared model - it is in `TxtWriter`, in the row
assembly `appendPara()` (TxtWriter.java, the block starting at the comment "A ROW IS A BASELINE, NOT
A PARA LINE", around line 1300). A line joins the open row when its baseline matches within
`ROW_TOL` (0.5 x the line's size) **and its column starts to the right of the row's last
character**. One of those two tests is refusing a continuation that a reader sees as the same word;
the 11-character pad in the output says the writer treated the continuation as a new row at its own
column, not as the tail of the previous one.

## A second, separate defect the same dump shows

`சென்னை` in the source arrives in the .docx as `செ்னனை` - the vowel sign and the virama are
**reordered**. That is a cluster-ordering defect upstream of both writers (it is present in the
.docx, so it is in the model, not in TxtWriter), and it is charged to `t01_word_accuracy` in the
.txt as well. It is a different fix from the row assembly and should be tracked separately: a
document whose marks are reordered is wrong in the product the user opens, not only in the .txt.

## What I did not do, and why

I did not change the row-join test. The two candidate repairs - loosening the baseline tolerance and
loosening the column test - are exactly the two rules the comment above that block says were put
there deliberately ("two cells that overlap horizontally are not a row and must never be welded
together"), and welding two columns of a table into one line is a worse defect than splitting a
word. Picking between them needs the per-line `lineY` and `lineX` values for this document printed
from the writer, which needs a build, a single-document conversion and a re-run of the txt gate -
about twenty minutes - and I had the slot's last minutes, not twenty. Guessing which test fails and
landing it would be the one thing this pipeline forbids.

## The next probe, in order

1. Print `lineY`, `lineX`, `lineSize` and the computed `column(lx, charW)` for every line of the
   para that holds "பள்ளி" on page 1 of `script-tamil-01`. The answer is one of two numbers.
2. If the baselines differ by more than `0.5 x size`, the fix is in the line model's y for Indic
   clusters (a mark that sits below the baseline drags the line's y), not in the writer.
3. If the baselines match and the column test refuses, the fix is a **join with no padding** when
   the continuation starts within one character of the row's end - which is what a reader sees as
   one word - and it must be gated so it can never join two cells of a table.
4. Re-run `txt-gate/regress-txt-gate.sh` over all 244 before and after. The .txt half is 235 of 244
   tonight, so there are 235 documents that must not move.
