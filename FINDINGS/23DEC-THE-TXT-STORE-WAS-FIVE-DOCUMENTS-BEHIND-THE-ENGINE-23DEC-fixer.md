# The .txt store was five documents behind the engine. It reads 240 of 244, not 235.

**23 Dec 2026 · fixer slot 09:59 IST · engine `64b0ff96fafdab9b` / txt engine `05fadd32018d06fd`**

## The number that was printed against the wrong thing

`tools/p2w-bench/txt/RANKING-TXT.csv` read **235 clean of 244** with nine failing documents. The .txt
the engine in the tree emits is **240 of 244**. Five documents were recorded as failing while passing.

The .txt files themselves are not the difference. The 244 `.txt` in `/scratch/work/p2w/out` are
byte-identical to a fresh conversion of the corpus on this engine — checked, not assumed:

    for f in txtall/out/*.txt; do cmp -s "$f" "p2w/out/$(basename $f)"; done
    same=244 differ=0

So this was a table lag, not a conversion difference, and the only thing that can produce it is a
verifier or table revision newer than the rows.

## The measurement, from the tool that owns the table

    python3 tools/p2w-bench/txt_rank.py --all
    scored 244 this pass | 240 clean | 4 with a failed check | 0 errors
    wrote tools/p2w-bench/txt/RANKING-TXT.csv
    ratchet: no document got worse

Exactly five rows move, and nothing else moves:

    eq-matrix-05        8/7/1  t12_word_invention   -> 8/8/0  -
    script-bengali-02   9/7/2  t01, t07             -> 9/9/0  -
    script-kannada-05   8/6/2  t01, t07             -> 8/8/0  -
    script-malayalam-06 8/6/2  t01, t07             -> 8/8/0  -
    script-tamil-01     9/7/2  t01, t07             -> 9/9/0  -

Each was then re-read through the CLI, which is a second path into the same instrument:

    script-bengali-02   9/12 applicable, 9 passed, 3 abstained  PASS
    script-kannada-05   8/12 applicable, 8 passed, 4 abstained  PASS
    script-malayalam-06 8/12 applicable, 8 passed, 4 abstained  PASS
    script-tamil-01     9/12 applicable, 9 passed, 3 abstained  PASS
    eq-matrix-05        8/12 applicable, 8 passed, 4 abstained  PASS

## What the .txt half actually stands at

**240 of 244 clean. Four documents fail:**

| document | failing |
|:--|:--|
| `Prakashan_Print_Fidelity_Handbook` | t01_word_accuracy, t03_symbols, t07_symbol_counts, t12_word_invention |
| `eq-inline-01` | t01_word_accuracy |
| `legal-pleading-us-02` | t08_line_order |
| `script-telugu-03` | t12_word_invention |

The target is 243 of 244 (`416_many_tiny_pages` is exempt by name). So the .txt half is **three
documents from done**, not eight, and every earlier report that quoted 235 understated it.

## The second thing this measurement exposed

The `.txt` score is the twelve checks in `verify_txt.py`. A separate instrument,
`txt-structure.py`, offers four more — t15_page_width, t16_columns, t17_token_split, t18_structure —
and on the same 244 `.txt` it reports **28 documents failing at least one of them**:

    python3 tools/p2w-bench/txt-structure.py --corpus /scratch/work/p2w/corpus /scratch/work/p2w/out
    244 measured, 28 fail at least one check

    t15_page_width    22   e.g. 041122-Account_Opening_Form, 312_affidavit_stamp_paper, electricity-bill
    t16_columns        7   e.g. 315_gazette_notification, magazine-2col-pullquote-spanning, 65_two_col
    t18_structure      2   eq-matrix-05, eq-mixed-06
    t17_token_split    0

So "243 of 244 pass every check offered" is true of the twelve checks the score is computed on and
**not** of the sixteen the project's own tools offer. That gap is not a defect in the .txt — it is a
defect in the number, and it is why `defect-group:txt-structure` is a real row and not an empty one.
Both facts are recorded here rather than one of them being quoted as the whole answer.
