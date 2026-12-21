**gverify — 21 Dec**

The Google measurement is complete: 244 of 244 documents scored, 0 refused. The stage this run
finished was `measure-google`; the evidence now reads **fix**, which is the fixer's stage, so this
cron stops here.

| | |
|---|---:|
| corpus | 244 documents |
| measured through Google | 244 |
| scored / refused (page count) | 244 / 0 |
| pass every check offered — Google Docs | 21 of 244 |
| pass every check offered — LibreOffice | 70 of 244 |
| fail at least one check | 223 |

Both halves now sit on the same engine, the one this tree builds: 244 of 244 pairs for Google and
244 of 244 for LibreOffice, and `--lo-stale` found 0 stale to re-measure.

**Top failing checks in Google Docs**

| check | documents |
|---|---:|
| `18\_displacement` | 217 |
| `59\_shape\_anchor` | 78 |
| `04\_chars\_missing` | 61 |
| `23\_line\_pitch` | 60 |
| `60\_text\_column\_right\_edge` | 56 |

`18_displacement` is the one that costs the corpus: 217 documents fail it in Google against 147 in
LibreOffice, which is the absolute-placement-into-flowing-text gap the matrix exists to show.

`benchmarks/GOOGLE-VS-LIBREOFFICE.md` is regenerated and matches the tree, and both result
directories are committed, so the next run starts from a complete measurement instead of a backlog.

Next: not my stage - fix.
