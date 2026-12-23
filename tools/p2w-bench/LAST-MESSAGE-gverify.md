# gverify — the Google measurement is complete: 244 of 244

The last Google result landed this run. `stage.py` now reads **fix**; the measuring stage is finished and the fixer takes it from here.

| | |
|:--|--:|
| measured through Google | 244 of 244 (244 scored, 0 refused) |
| added this run | 2 documents |
| clean in Google (truthnow) | 28 of 244, engine f909929be1cbc03c, measured 0 min ago |
| clean in LibreOffice | 74 of 244 pairs |
| documents failing at least one check | 216 |

The two documents measured this run were `very-long-single-column-table` (Google 45/47, failing `18\_displacement` and `44\_header\_footer`) and `32\_serif\_nondefault\_body` (42/42 — the one clean row that still carried an older engine stamp, now stamped on the tree engine, so truthnow no longer reports STALE).

## Top five checks Google fails

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | 208 | 148 |
| `59\_shape\_anchor` | 75 | 51 |
| `04\_chars\_missing` | 61 | 9 |
| `17\_matched\_runs` | 57 | 18 |
| `60\_text\_column\_right\_edge` | 55 | 36 |

The class to take first is `18\_displacement`, 208 documents in Google against 148 in LibreOffice.

## What this run committed

`benchmarks/gverify/` and `benchmarks/gverify-lo/` carry both new results; `benchmarks/GOOGLE-VS-LIBREOFFICE.md` was regenerated from `gverify.py --matrix` and now reads 74 of 244 LibreOffice and 28 of 244 Google on engine f909929be1cbc03c.

No engine code was changed. Stage is now fix — not this cron's stage.
