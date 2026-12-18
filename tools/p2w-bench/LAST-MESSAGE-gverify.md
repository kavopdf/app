**gverify — stage: classify (my last stage)**

Measuring is finished on both halves: `gverify.py --lo-stale` reports LibreOffice on the tree engine at 244 of 244 documents, 0 of 0 stale, and `--matrix` reads 241 of 241 pairs on the tree engine. Corpus is 244 documents, 241 scored and 3 refused on page count.

I regenerated the capability table (`gverify.py --matrix` into `benchmarks/GOOGLE-VS-LIBREOFFICE.md`): it is byte-identical to the committed copy, so there was nothing new to commit.

| | LibreOffice | Google Docs |
|---|---:|---:|
| pass every check offered | 68 of 241 | 13 of 241 |

Top failing checks, from `gverify.py --report`:

| check | documents failing |
|---|---:|
| `18\_displacement` | 214 |
| `59\_shape\_anchor` | 76 |
| `23\_line\_pitch` | 61 |
| `04\_chars\_missing` | 58 |
| `60\_text\_column\_right\_edge` | 51 |

228 documents fail at least one check. `stage.py` still prints `classify` because `benchmarks/DEFECT-CLASSES-GOOGLE.md` (last commit 11:17) is older than the results in `benchmarks/gverify` (last commit 12:46) — that is the classifier cron's table, not this one's. I wrote no class and touched no engine code; stopping here.
