# P2W Google Verify - Run Report

**15 Dec 2026 · 11:40 IST · stage classify**

> 244 of 244 measured in Google (231 scored, 13 refused on page count). Google passes every check on 13 of the 231 scored; LibreOffice on 66 of the 231 pairs measured on the same engine.

This run closed the Google side: the whole corpus was staged to a branch, fetched by Drive and collected in batches, with the LibreOffice pair landing alongside each document. Every result is committed, both halves now sit on one engine, and the capability table has been regenerated from them. Classification is the next stage and belongs to another cron.


| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **72 of 231** |
## Measured

| | |
|:--|--:|
| scored | **231** |
| refused on page count | **13** |
| clean in Google | **13** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **66** of 231 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `23\_line\_pitch` | **109** | 14 |
| `18\_displacement` | **205** | 129 |
| `04\_chars\_missing` | **55** | 6 |
| `45\_char\_accuracy` | **40** | 1 |
| `17\_matched\_runs` | **46** | 12 |
| `13\_text\_colours` | **41** | 9 |
| `59\_shape\_anchor` | **75** | 47 |
| `60\_text\_column\_right\_edge` | **49** | 25 |

The first row is the class to take: `23\_line\_pitch`, 109 documents in Google against 14 in LibreOffice.

