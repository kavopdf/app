# P2W Google Verify - Run Report

**15 Dec 2026 · 19:44 IST · stage measure-google**

> 140 of 244 measured in Google (137 scored, 3 refused on page count). Google passes every check on 11 of the 137 scored; LibreOffice on 53 of the 137 pairs measured on the same engine.

This run staged the batch to a branch and pulled it through Drive with upload-from-URL, so the platform upload did not pace the slot. It kept planning after its first batch and finished well inside the run, so the ceiling below is a measured one rather than a stopping point. Nothing in the engine changed.

| check set | |
|:--|--:|
| checks applied | **42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **33 of 137** |
## Measured

| | |
|:--|--:|
| scored | **137** |
| refused on page count | **3** |
| clean in Google | **11** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **53** of 137 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **121** | 63 |
| `23\_line\_pitch` | **35** | 3 |
| `04\_chars\_missing` | **32** | 2 |
| `13\_text\_colours` | **24** | 0 |
| `45\_char\_accuracy` | **21** | 1 |
| `60\_text\_column\_right\_edge` | **28** | 9 |
| `17\_matched\_runs` | **21** | 3 |
| `59\_shape\_anchor` | **51** | 34 |

The first row is the class to take: `18\_displacement`, 121 documents in Google against 63 in LibreOffice.

