# gverify — measurement pass complete, nothing left to measure

| | |
|:--|--:|
| Measured through Google | 214 |
| Scored | 206 |
| Refused, page count did not match | 8 |
| Pass every check offered | 52 |
| Fail at least one check | 154 |

`--plan` prints 0 to go, and `--lo-stale` re-measured 0 of 0 stale. Both halves sit on the engine in the tree (`2d7332b40254490c`): Google 206 of 206 pairs, LibreOffice 206 of 206 pairs. The LibreOffice backlog the brief warns about is empty.

## The capability table

`benchmarks/GOOGLE-VS-LIBREOFFICE.md` was regenerated from `gverify.py --matrix` and is byte-identical to the committed copy, so this slot had no table change to commit. It reads:

    LibreOffice : 88 of 206 pass every check offered
    Google Docs : 52 of 206 pass every check offered

Top five checks Google fails, from `--report`:

| check | documents |
|---|---:|
| `18\_displacement` | 107 |
| `04\_chars\_missing` | 54 |
| `59\_shape\_anchor` | 49 |
| `60\_text\_column\_right\_edge` | 48 |
| `13\_text\_colours` | 32 |

## Stage

`stage.py` says **classify**, on 154 failing documents. That row is the class table, `benchmarks/DEFECT-CLASSES-GOOGLE.md`, which was last regenerated on an earlier engine than the one in the tree — the classifier cron's work, not this one. Per the brief this cron stops after publishing the matrix; nothing was measured, classified or fixed here, and no engine code was touched.
