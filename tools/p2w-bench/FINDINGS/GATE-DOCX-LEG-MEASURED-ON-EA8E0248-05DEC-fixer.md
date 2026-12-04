# The docx leg of the commit gate, measured on the engine in the tree — 05 Dec 2026, fixer

Engine in tree: `ea8e0248e6d72c51` (stamp `c14083d9f9959da4`). Corpus 244 PDFs, 1 exempt, 243 scored.

## Before

    python3 tools/p2w-bench/measure_gate.py
      docx   243/244 scored, 1 exempt, 0 blocking, 244 expected
      engine docx 070054f9fae91c57, tree ea8e0248e6d72c51
      - RANKING.csv was measured on docx engine 070054f9fae91c57 and the tree is
        ea8e0248e6d72c51 - the corpus has not been measured on this engine ...
      NOT READY

`regress.py --check` at that moment:

      ENGINE CHANGED (docx): table measured on 070054f9fae91c57, the tree is ea8e0248e6d72c51

## What was run, and what each step cost

| step | command | result | wall |
|:--|:--|:--|--:|
| convert | `pod-prep.sh` (corpus stage) | 89 converted this slice, 0 failed; 244 of 244 total | 198 s |
| score 1 | `score-slice.py --budget 240` | 53 of 243 | 240 s |
| score 2 | `score-slice.py --budget 250` | 111 of 243 | 250 s |
| score 3 | `score-slice.py --budget 250` | 169 of 243 | 250 s |
| score 4 | `score-slice.py --budget 250` | 221 of 243 | 250 s |
| score 5 | `score-slice.py --budget 250` | 233 of 243 | 250 s |
| score 6 | `score-slice.py --budget 250` | DONE 243/243 | 250 s |
| rank | `rank.py` | 244 rows published (1 exempt re-applied), worst `041122-Account_Opening_Form` 98.65 | 2 s |
| stamp | `regress.py --stamp --only docx` | "stamped docx to engine c14083d9f9959da4" | <1 s |

Throughput measured here: **~58 documents per 250 s slice** (0.075 min/document), not the ~43-minute
figure pod-prep's help text carries for the whole corpus. Six slices, ~25 minutes, not 43.

## After — `regress.py --check`

    docx: not re-measured - the tree is the engine the table was measured on (ea8e0248e6d72c51)
    docx: 3 REGRESSION(S) in the table even though the engine did not change
      eq-fraction-03   31.73 -> 31.83   share@5
      eq-display-02     4.35 ->  9.54   share@5
      eq-inline-01      3.36 ->  6.16   share@5
    txt : no document worse than baseline
    lo-leg : BLIND - no LibreOffice result carries the engine in the tree
    google-safe : w:spacing-letter 27 documents (mark 26); w:drawing 14034 (13983);
                  wp:anchor 14034 (13983); w:before-any 22639 (22595); w:spacing-letter 406 (397)
    REFUSED.

The docx leg's "unmeasured engine" refusal is gone. What is left is three named rows and a
population mark.

## The three rows, in the table itself

    eq-fraction-03  share1 60.43 -> 60.46   share5 31.73 -> 31.83
    eq-display-02   share1 42.69 -> 45.88   share5  4.35 ->  9.54
    eq-inline-01    share1 44.54 -> 45.58   share5  3.36 ->  6.16
                    text_recall 99.68 -> 96.83   chars_missing 3 -> 30

`eq-inline-01` is not a renderer artefact on its face: 27 characters left the text layer. `share@5`
rises on the other two are the kind of move `FINDINGS/04DEC-REGRESSION-LIST-IS-A-LIBREOFFICE-ARTIFACT-...`
showed can coexist with 47/47 in Google, so the next step is a Google render of `eq-inline-01`, not a
patch.

`git log 070054f9fae91c57..HEAD` cannot answer when this entered: the clone is depth 1 and git says
`fatal: bad revision '070054f9fae91c57..HEAD'`. Clone with history before bisecting.

## Not done, deliberately

- `regress.py --mark` was not run. The carrier counts exceed their marks because the 244th document was
  converted for the first time; re-basing the mark to match would hide a spread, which rule 4 forbids.
- `benchmarks/RANKING.csv` was published by `rank.py` but **not committed**, because the gate refuses
  this tree and committing it with `--no-verify` would land a table that says three documents got worse.
  The cost is that the next run must re-score (about 25 minutes at the rate measured above).
