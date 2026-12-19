# P2W Google Verify - Run Report

**19 Dec 2026 · 20:30 IST · stage classify**

> 244 of 244 measured in Google (244 scored, 0 refused on page count). Google passes every check on 13 of the 244 scored; LibreOffice on 62 of the 244 pairs measured on the same engine.

This run closed the measurement. The last two documents went through Google and had their LibreOffice partner taken in the same pass, both halves now sit on the engine in the tree, and the capability table was regenerated from the committed results and committed with them. Nothing was changed in the engine.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **79 of 244** |
## Measured

| | |
|:--|--:|
| scored | **244** |
| refused on page count | **0** |
| clean in Google | **13** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **62** of 244 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **217** | 146 |
| `04\_chars\_missing` | **61** | 9 |
| `23\_line\_pitch` | **61** | 16 |
| `45\_char\_accuracy` | **45** | 1 |
| `17\_matched\_runs` | **53** | 17 |
| `13\_text\_colours` | **41** | 9 |
| `59\_shape\_anchor` | **78** | 50 |
| `60\_text\_column\_right\_edge` | **57** | 35 |

The first row is the class to take: `18\_displacement`, 217 documents in Google against 146 in LibreOffice.

