# P2W Google Verify - Run Report

**18 Dec 2026 · 12:30 IST · stage classify**

> 244 of 244 measured in Google (240 scored, 4 refused on page count). Google passes every check on 13 of the 240 scored; LibreOffice on 68 of the 240 pairs measured on the same engine.

This run found the stage was classify, so it took no new Google measurement. The capability table had been built while part of the LibreOffice half still described an older engine, so that half was re-measured first and both columns now sit on the engine in the tree. The regenerated table is committed.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **76 of 240** |
## Measured

| | |
|:--|--:|
| scored | **240** |
| refused on page count | **4** |
| clean in Google | **13** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **68** of 240 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **214** | 23 |
| `59\_shape\_anchor` | **76** | 9 |
| `23\_line\_pitch` | **61** | 1 |
| `04\_chars\_missing` | **57** | 0 |
| `17\_matched\_runs` | **48** | 2 |
| `60\_text\_column\_right\_edge` | **50** | 8 |
| `45\_char\_accuracy` | **41** | 0 |
| `47\_margins` | **38** | 4 |

The first row is the class to take: `18\_displacement`, 214 documents in Google against 23 in LibreOffice.

