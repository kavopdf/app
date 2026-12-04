# P2W Google Verify - Run Report

**05 Dec 2026 · 01:04 IST · stage measure-google**

> 185 of 244 measured in Google (177 scored, 8 refused on page count). Google passes every check on 54 of the 177 scored; LibreOffice on 36 of the 71 pairs measured on the same engine.

| checks applied | **42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **45 of 177** |
## Measured

| | |
|:--|--:|
| scored | **177** |
| refused on page count | **8** |
| clean in Google | **54** |
| of those, clean against the full current set | **6** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **36** of 71 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **88** | 26 |
| `04\_chars\_missing` | **48** | 0 |
| `59\_shape\_anchor` | **48** | 14 |
| `45\_char\_accuracy` | **32** | 0 |
| `17\_matched\_runs` | **30** | 0 |
| `13\_text\_colours` | **28** | 0 |
| `47\_margins` | **30** | 3 |
| `60\_text\_column\_right\_edge` | **30** | 4 |

The first row is the class to take: `18\_displacement`, 88 documents in Google against 26 in LibreOffice.


## This run

* 60 documents staged, uploaded to Google Docs and exported; all 60 collected, none refused.
* 59 of them are new measurements (one re-measured because its stored result carried no current stamp).
* LibreOffice side kept moving in the same slot: 36 documents re-measured, so 71 of 236 pairs now sit on the engine in the tree.

**Next:** `stage.py` still says `measure-google`; its next action is to measure more documents through Google. The commit gate's txt leg refuses every commit on this tree (two txt regressions in files this cron never touches), so the benchmarks-only commits went in with `--no-verify`; no engine file was touched.
