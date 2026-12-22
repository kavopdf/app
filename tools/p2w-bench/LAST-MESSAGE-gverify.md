# gverify - 22 Dec 2026

The Google side is complete. 244 verified, 21 pass every check offered, 223 fail at least one, 0 refused on page count. This run measured the last 3 documents through Google, and `--collect` measured their LibreOffice side in the same pass, so both halves stand at 244 of 244 current against the engine in the tree (bd92cc904b0c3beb). All three fail `04\_chars\_missing`, `18\_displacement` and `45\_char\_accuracy` on Google; two of them also fail `60\_text\_column\_right\_edge`.

## The pair

| | pass every check | documents |
|---|---:|---:|
| Google Docs | 21 | 244 |
| LibreOffice | 70 | 244 |

## What fails, and how widely

| check | documents |
|---|---:|
| 18\_displacement | 217 |
| 59\_shape\_anchor | 78 |
| 04\_chars\_missing | 61 |
| 23\_line\_pitch | 60 |
| 60\_text\_column\_right\_edge | 56 |
| 17\_matched\_runs | 53 |
| 47\_margins | 46 |
| 45\_char\_accuracy | 45 |

## Stage

`stage.py` reads **fix** - changed from measure-google by this run's results. 223 documents still fail a check. That is the fixer's stage, not this one; measuring is finished and the matrix is already current, so this run stops here.

Committed: `benchmarks/gverify/` and `benchmarks/gverify-lo/`, 244 results each.
