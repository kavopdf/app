# The .txt rows gate was RED at HEAD, and `eeab1df6e` is what made it red

**Run:** fixer, 09 Dec 2026, slot 03:10 IST. **Landed.** Measured both ways, on the whole corpus.

## What was found

`bash tools/p2w-bench/txt-gate/regress-txt-gate.sh` at HEAD (`e9c487f24`) is **RED**:

    REGRESSED: 3 document(s)
      315_gazette_notification            [rows] 12/21 intact -> 8/21 intact   (4 rows broken)
      62_two_col_newsletter_pull_quote    [rows] 28/31 intact -> 26/31 intact  (2 rows broken)
      magazine-2col-pullquote-spanning    [rows] 29/35 intact -> 27/35 intact  (2 rows broken)
    GATE FAILED

`RANKING-TXT.csv` said nothing about it: `restamp_txt.py --report` printed "244 scored | 0 documents
newly clean, 0 newly failing, 244 unchanged" and the .txt table read 233 of 244. **Two instruments,
one quantity, opposite answers** — the table counts checks, the gate counts rows that survived the
round trip, and only the gate was red.

## Bisected, by building and re-measuring

`TxtWriter.java` from `eeab1df6e^` (the commit before "txt: a prose right column passes the
modal-edge test at 0.5, not 0.8"), rebuilt, whole corpus re-scored and the gate re-run:

| writer | rows gate | .txt table |
|---|---|---|
| HEAD (`eeab1df6e`) | **FAILED** — 3 documents, 8 rows broken | 233 of 244 |
| `eeab1df6e^` | **PASSED** — no document worse on rows, t02, t13, t08 or pushed cells | 233 of 244 |

**The .txt clean count is 233 either way.** The relaxation bought one `t16_columns` pass
(`magazine-2col-pullquote-spanning`, which `eeab1df6e` was written for) and cost three documents
their row structure. Row structure is content arriving split into the wrong rows; a `t16` miss is a
column-detection miss. The trade is not close, and `eeab1df6e`'s own commit message claims "no
document newly failing" — it measured `txt-structure` and `t16`, and neither of those is the rows
gate.

## The change that landed

`eeab1df6e`'s `edgeFrac` hunk reverted: the prose right column is back to the `0.8` modal-edge test
instead of `0.5`. One hunk, 12 lines removed. Then, in order, so the table is not a table nobody
measured:

    restamp_txt.py --run --budget 240      # 244 scored in 12 s on the rebuilt writer
    restamp_txt.py --apply                 # RANKING-TXT.csv rewritten, STATE-TXT.json written
    regress.py --stamp --only txt          # stamped 391742f023d38d6b
    regress.py --check                     # PASS - nothing got worse in the .txt
    txt-gate/regress-txt-gate.sh           # GATE PASSED

## The instrument defect underneath it, which the next run should fix

`restamp_txt.py:_stamp_engine()` reads `/scratch/work/p2w/.stamp`'s `engine`, which is
**sha256 over every `engine/*.java` including `DocxWriter.java`** (`391742f023d38d6b` here).
`regress.py:engine_fingerprint("txt")` is sha256 over the same files **excluding `DocxWriter.java`**
(`e1a40f7d65229118`). Two different quantities under one name, so `regress.py --check` reported
`ENGINE CHANGED (txt): table measured on c5b81f1d18672a9d, the tree is e1a40f7d65229118` immediately
after `restamp_txt.py --apply` had just measured all 244 documents on that very tree. It is the same
class of defect as `docpick.py`'s commit key (fixed earlier in this run) and `report.py`'s (fixed
25 Nov): a stamp that answers a different question than the one it is compared with. The workaround
used here — `regress.py --stamp --only txt` after `--apply` — is honest only because the whole table
really was re-measured first; a run that skips `--run` and stamps anyway writes a lie, which is
exactly what `restamp_txt.py`'s own header warns about.

`62_two_col_newsletter_pull_quote` and `magazine-2col-pullquote-spanning` are the two documents the
`0.5` test was reaching for. Whoever takes `t16_columns` next should make the relaxation carry the
rows test with it — a prose column passes at 0.5 only where the gutter has no line pairing a left
line with a right one on the same baseline — rather than relaxing the fraction for every document
whose right side looks like prose.
