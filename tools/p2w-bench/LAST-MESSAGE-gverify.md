# P2W Google Verify - Run Report

**20 Dec 2026 · 23:39 IST · stage fix**

> 244 of 244 measured in Google (244 scored, 0 refused on page count). Google passes every check on 21 of the 244 scored; LibreOffice on 70 of the 244 pairs measured on the same engine.

This run finished the Google side and handed the pipeline on. The documents that still had no Google render were staged, converted and collected, including one whose earlier result predated the engine now in the tree, and the LibreOffice half was already complete on that same engine, so both halves of every document now sit on one engine and the capability table is no longer stale. Both result directories are committed. That moves the stage off measure-google: it is not my stage - fix.


| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **79 of 244** |
## Measured

| | |
|:--|--:|
| scored | **244** |
| refused on page count | **0** |
| clean in Google | **21** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **70** of 244 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **217** | 146 |
| `04\_chars\_missing` | **61** | 9 |
| `23\_line\_pitch` | **60** | 16 |
| `45\_char\_accuracy` | **45** | 1 |
| `17\_matched\_runs` | **53** | 17 |
| `13\_text\_colours` | **33** | 1 |
| `59\_shape\_anchor` | **78** | 50 |
| `60\_text\_column\_right\_edge` | **56** | 35 |

The first row is the class to take: `18\_displacement`, 217 documents in Google against 146 in LibreOffice.

