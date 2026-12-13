# P2W Google Verify - Run Report

**13 Dec 2026 · 13:27 IST · stage fix**

> 244 of 244 measured in Google (228 scored, 16 refused on page count). Google passes every check on 13 of the 228 scored; LibreOffice on 66 of the 228 pairs measured on the same engine.

This run took the classify stage: both halves were already complete on the tree engine, so I regenerated the Google defect-class table from the committed results, wrote the capability table, committed both and pushed. Nothing was measured and no engine code was touched. The stage now reads fix.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **72 of 228** |
## Measured

| | |
|:--|--:|
| scored | **228** |
| refused on page count | **16** |
| clean in Google | **13** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **66** of 228 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `23\_line\_pitch` | **108** | 14 |
| `18\_displacement` | **202** | 126 |
| `04\_chars\_missing` | **53** | 6 |
| `45\_char\_accuracy` | **38** | 1 |
| `17\_matched\_runs` | **45** | 12 |
| `13\_text\_colours` | **41** | 9 |
| `59\_shape\_anchor` | **74** | 46 |
| `60\_text\_column\_right\_edge` | **48** | 25 |

The first row is the class to take: `23\_line\_pitch`, 108 documents in Google against 14 in LibreOffice.

