# P2W Google Verify - Run Report

**23 Dec 2026 · 12:39 IST · stage fix**

> 244 of 244 measured in Google (244 scored, 0 refused on page count). Google passes every check on 27 of the 244 scored; LibreOffice on 70 of the 244 pairs measured on the same engine.

This run closed the Google side. The two documents that had never been rendered through Drive, and one whose result still carried an older engine, were staged, converted, exported and scored; both result stores are committed on the engine in the tree.

The clean count, quoted from truthnow.py: clean 27 of 244, engine 64b0ff96fafdab9b.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **79 of 244** |
## Measured

| | |
|:--|--:|
| scored | **244** |
| refused on page count | **0** |
| clean in Google | **27** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **70** of 244 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **208** | 148 |
| `04\_chars\_missing` | **61** | 9 |
| `45\_char\_accuracy` | **45** | 1 |
| `17\_matched\_runs` | **57** | 18 |
| `23\_line\_pitch` | **53** | 17 |
| `13\_text\_colours` | **34** | 1 |
| `59\_shape\_anchor` | **75** | 50 |
| `60\_text\_column\_right\_edge` | **55** | 36 |

The first row is the class to take: `18\_displacement`, 208 documents in Google against 148 in LibreOffice.

