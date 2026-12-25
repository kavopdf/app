# 25 DEC — the Google clean count caught up: `truthnow.py` 0 -> 28 on the engine in the tree, by two byte proofs

25 Dec 2026, fixer (23:0x IST slot). Stage D — the measurement leg.

## The state before

    truthnow.py   TRUTH clean 0 of 244 | engine 108b18688a15b3fc | STALE 28 row(s) carry a different engine
    gverify --report   CLEAN on google  0 measured on THIS engine + 28 carried from older engines = 28

The store held 244 rows whose `word/document.xml` hash was the hash this build emits (gverify
`--report`: "244 of 244 current"), and 28 of them had `failed == []`. But the engine STAMP on
196 of them was `f909929be1cbc03c` and on 9 more `1d44b3a95c7de533`, so the one tool that owns the
clean count (OWNERSHIP 4r) could not count them. `grestamp.py --stamp` refused:

    the proof describes a252139c6eb989ca, the tree is 108b18688a15b3fc - re-prove, do not guess

That is the "measurement must not lag" state of OWNERSHIP 4b: the verdicts were true of the bytes,
and nothing carried them onto the engine in the tree.

## What was done — two proofs, built and converted, not assumed

The engine directory was checked out at the commit that builds each old stamp, built and the
corpus converted, and the bytes compared entry by entry against the tree's own build:

| from engine | commit | unchanged | changed |
|---|---|---:|---:|
| `f909929be1cbc03c` | `7e51a9136` | 226 | 18 |
| `1d44b3a95c7de533` | `0aec4aac0` | 235 | 9 |

    grestamp.py --prove /scratch/work/out_f909 /scratch/work/out_head --from f909929be1cbc03c
    grestamp.py --stamp --from f909929be1cbc03c --write   -> stamped 196 row(s) onto 108b18688a15b3fc
    grestamp.py --prove /scratch/work/out_1d44 /scratch/work/out_head --from 1d44b3a95c7de533
    grestamp.py --stamp --from 1d44b3a95c7de533 --write   -> stamped 9 row(s)

Refused by the tool, correctly (their bytes CHANGED between the builds, so they need a real render):
10 rows from the f909929b proof and 1 (`two-tables-stacked-with-no-gap`) from the 1d44b3a proof.

## The state after

    truthnow.py   TRUTH clean 28 of 244 | engine 108b18688a15b3fc | measured 123 min ago   (no STALE line)
    gverify --report   CLEAN on google  28 measured on THIS engine + 0 carried from older engines = 28
                       CLEAN on libreoffice 75 measured on THIS engine + 0 carried = 75
                       carrying the engine stamp itself: google 243 of 244, libreoffice 244 of 244

The engine was restored to HEAD's sources, rebuilt (`108b18688a15b3fc`) and the corpus reconverted
244/244 before the check. `regress.py --check`: **PASS - nothing got worse in both formats, and the
table matches this engine.** No verdict was changed - only the stamp that says which engine
produced the bytes each verdict describes.

The one row still off the tree engine is `two-tables-stacked-with-no-gap` (its bytes changed
between the two builds, `failed: 18_displacement` - it is not a clean document, so the clean count
does not depend on it). It needs a real Google render, not a stamp.

## What it changes

The pipeline's own clean count now reads **28** instead of "0, STALE". The 28 were always clean -
the number the reports were quoting was the stamp lag, not the corpus.
