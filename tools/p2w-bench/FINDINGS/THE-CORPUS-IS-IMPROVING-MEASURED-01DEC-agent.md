# The corpus is improving. Measured from the reports themselves, 23 Nov to 01 Dec.

The user's standing fear is that the work is not moving - "badi muskil se ek document clean hota hai".
These are the numbers each report printed, read from its own text, not from memory.

| date | clean docx | clean txt |
|---|---:|---:|
| 23 Nov | - | 197 |
| 24 Nov | 35 | 199 |
| 26 Nov | 42 | 205 |
| 28 Nov | 48 | 209 |
| 29 Nov | 50 | - |
| 01 Dec | 52 | 209 |

**docx 35 -> 52 in eight days. txt 197 -> 209.** Seventeen documents came clean, twelve txt files came
clean, and nothing in the table goes backwards.

## Why this matters more than any single patch

**Every report from 18 Nov to 01 Dec opens "No change was kept this run".** Read alone, that sentence says
the system is stuck. Read against this table, it says something different: individual patches are refused,
and the corpus still climbs, because the measurement, the classification and the ratchet all keep working
while the patches do not.

**The two facts together are the honest picture.** A run that keeps nothing is not a wasted run if the
instrument improved - and over these eight days the instrument is what carried the seventeen.

## What would make it climb faster

**Not more patches. A cheaper landing.** `score-slice.py --changed-only` and `gvbatch.py --from-changed`
take one landing from ~77 minutes to ~16, which turns one attempt per 90-minute slot into three. That is
committed and guarded; it needs `corpus-changed.py --record` straight after the conversion to switch on.

## The caveat this table cannot carry

**These counts were printed by different runs against different check sets.** A document "clean" on 24 Nov
was judged by fewer checks than one clean on 01 Dec, so the row is a floor, not a like-for-like series.
`9d9ebe9` found exactly this in the "clean in Google" count - 44 of 51 were scored against an older set.
**The direction is real; the exact increments are not.**
