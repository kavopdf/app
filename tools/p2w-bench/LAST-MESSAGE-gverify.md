# P2W Google Verify - Run Report

**11 Dec 2026 · 21:45 IST · stage measure-google**

> 119 of 244 measured in Google (96 scored, 23 refused on page count). Google passes every check on 13 of the 96 scored; LibreOffice on 37 of the 96 pairs measured on the same engine.

This run measured its batch through Google in batched programs, added a further batch while the clock was still running, and cleared the LibreOffice backlog so both halves now sit on the engine in the tree. Nothing was fixed and the engine is untouched.

| check set | |
|:--|--:|
| checks applied | **42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **26 of 96** |
## Measured

| | |
|:--|--:|
| scored | **96** |
| refused on page count | **23** |
| clean in Google | **13** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **37** of 96 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `23\_line\_pitch` | **55** | 3 |
| `18\_displacement` | **79** | 47 |
| `04\_chars\_missing` | **27** | 2 |
| `13\_text\_colours` | **22** | 0 |
| `60\_text\_column\_right\_edge` | **24** | 7 |
| `45\_char\_accuracy` | **17** | 0 |
| `17\_matched\_runs` | **15** | 1 |
| `59\_shape\_anchor` | **37** | 25 |

The first row is the class to take: `23\_line\_pitch`, 55 documents in Google against 3 in LibreOffice.

