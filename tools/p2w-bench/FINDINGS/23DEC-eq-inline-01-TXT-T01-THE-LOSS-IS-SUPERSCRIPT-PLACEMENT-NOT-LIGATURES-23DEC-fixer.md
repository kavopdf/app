# 23 DEC — `eq-inline-01` .txt `t01_word_accuracy` 92.3: THE LOSS IS SUPERSCRIPT PLACEMENT, NOT LIGATURES

Measured this run, not read from a note. **No attempt is recorded against this**: nothing in the tree
was changed, so by OWNERSHIP's five-part test this is a finding, not an attempt. It is written down so
the next run does not have to re-derive it.

    python3 tools/p2w-bench/verify_txt.py /scratch/work/p2w/corpus/eq-inline-01.pdf \
        /scratch/work/p2w/out/eq-inline-01.txt --json /tmp/eq.json

    eq-inline-01.txt   9/12 applicable, 8 passed, 3 abstained   FAIL
        t01_word_accuracy   source=100   txt=92.3

One check from clean on the .txt leg, which is why `txt:eq-inline-01` is in the queue at 1 of 3.

## What the 20 lost tokens actually are

    lost tokens total           20
      ligature words (ff/fi/fl)  0
      math / superscript words  11
      other                      9

**The ligature hypothesis is wrong for this document.** The `.txt` does contain `sti ness` and
`satis es`, and it is tempting to call those `ff`/`fi` ligature loss — but the character-deficit
attribution returns **zero** ligature words. Whatever produces those two spellings, it is not the
ligature-identity defect, and `FINDINGS/ligature-identity-UNRECOVERABLE-2350.md` does not cover it.

## What it actually is

Inline math is emitted with its superscript and subscript runs **detached and placed apart**, so a
single source word becomes two or three `.txt` tokens, or the coefficient lands on the wrong side:

| source token | what the `.txt` holds |
|:--|:--|
| `3πr3` | `πr3` and `3` — the leading coefficient split off |
| `2mv2,` | `mv2,` and `2` |
| `s−2.` | `s−2` and `.` |
| `2at2.` | `1at2.` — coefficient changed side |
| `u2` | `U` and the `2` moved |

The raw output shows it plainly — the fraction and the superscript are on their own lines, above and
below the baseline text:

    time t is s = ut +2
                    1at2. Eliminating t between the two relations gives v2

## What the next run should do

1. This is `TxtWriter`'s run ordering / row-join, not the PDF's glyph identity. Read
   `TxtWriter.appendPara()`'s row-join rule and the superscript/subscript placement for a run whose
   baseline is offset from the row's.
2. **Do not reach for the ligature file.** It is refuted and it does not apply here; citing it would
   close a live row on the wrong evidence.
3. Any change here moves **every** document on the `.txt` leg, so it needs a full `.txt` regeneration
   and `tools/p2w-bench/txt-gate/regress-txt-gate.sh`, not a single-document check. `.txt` clean is
   240 of 244 today with 4 failing, so a regression is cheap to detect and expensive to ship.

## The other three `.txt` failures, for the same reason

    Prakashan_Print_Fidelity_Handbook   t01_word_accuracy t03_symbols t07_symbol_counts t12_word_invention
    eq-inline-01                        t01_word_accuracy
    legal-pleading-us-02                t08_line_order
    script-telugu-03                    t12_word_invention

`Prakashan` is the symbol group's document and is the one `defect-group-closed:symbol` was verified
against; `legal-pleading-us-02` and `script-telugu-03` are separate mechanisms (line order, word
invention) and should not be bundled with this one.
