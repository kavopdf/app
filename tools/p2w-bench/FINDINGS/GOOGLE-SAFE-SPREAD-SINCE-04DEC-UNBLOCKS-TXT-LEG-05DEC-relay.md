# The txt leg now passes; google_safe refuses on a spread this run did not make

**05 Dec 2026, relay fixer run, slot 12:18 IST.** Engine in the tree: `f6dc0e8e60f2b41a` (txt),
`80af8cbfd6c3df35` (docx). No engine source was edited this run.

## What was measured, and how

`scope.py` proves this tree's difference from the last stamp is txt-only, so the docx leg was not
re-measured (`regress.py --check`: "docx: not re-measured - the tree is the engine the table was
measured on"). The txt leg was, because `regress.py --check` refused at HEAD with

    ENGINE CHANGED (txt): table measured on 6d0837dafa7d83c0, the tree is f6dc0e8e60f2b41a
    txt : 1 REGRESSION(S)  price-list-2col-dense-right-aligned  new failing: t13_amount_columns

Full txt corpus, `restamp_txt.py --run --budget 240` (244 scored in 96 s), then `--report`:

| quantity | before | after restamp |
|:--|--:|--:|
| documents scored | 244 | 244 |
| newly clean | - | **1** (`price-list-2col-dense-right-aligned`, no longer fails t13) |
| newly failing | - | **0** |
| unchanged | - | 243 |
| clean documents (every applicable check) | 219 | **220 of 244 (90.2%)**, 8 not measured |

Checked independently of the restamp tool: `verify_txt.py` on the source PDF and the current engine's
`.txt` returns `10/12 applicable, 10 passed, 2 abstained  PASS`, and the per-column ruler in
`/tmp/t13diag.py` shows all four source amount columns ending at one character column each
(col 61 -> 62, col 62 -> 62, col 117 -> 118, col 118 -> 118). The "new failing t13" the gate reported
was a stale row: it was measured before `1d146cea` (the figure-starts-its-own-line change) and never
re-stamped.

**So the txt leg passes: `txt : no document worse than baseline`.** The published table
(`tools/p2w-bench/txt/RANKING-TXT.csv`) was rewritten by `--apply`; `RANKING-TXT-BASELINE.csv` was
**kept**, not re-based ("a baseline is a reference - delete it to re-base"). The stamp now reads
`stamped txt to engine f6dc0e8e60f2b41a`.

## What still refuses, and it is not this run's change

    REFUSED - a construct Google ignores has spread:
    w:spacing-letter: 27 documents carry it, the mark is 26
    w:drawing:        14034 instances, the mark is 13983
    wp:anchor:        14034 instances, the mark is 13983
    w:before-any:     23496 instances, the mark is 22595
    w:spacing-letter: 406 instances, the mark is 397

`GOOGLE-SAFE-MARK.json` was re-based to 244 documents at `d32e63ef`, 04 Dec 14:47 UTC. Every count
above is docx-side, and this tree's docx engine is the one the docx table was stamped on, so the
spread is not this run's work - it is either a docx engine change between 04 Dec 14:47 and HEAD, or
the re-conversion of the corpus on the current engine exposing constructs the mark's population did
not carry. **Not bisected: no slot left.** The next run's first job is to bisect it with
`google_safe.py --mark` on each engine commit from `d32e63ef` forward, or to find the construct in
`DocxWriter` and remove it. Re-basing the mark without that bisect would silence the one leg that
catches a construct Google ignores, and it was not done.

## Cost note for the next run

`install-gate.sh` still exceeds a 300 s call on a cold pod: it calls `pod-prep.sh`, which converts
the corpus. Run `bash tools/p2w-bench/pod-prep.sh` first in its own call (it is resumable and prints
"skipped (warm)" on a second pass); `install-gate.sh` then finishes in seconds.
