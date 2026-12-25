# P2W Google Verify - Run Report

**25 Dec 2026 · 06:39 IST · stage fix**

> 244 of 244 measured in Google (243 scored, 1 refused on page count). Google passes every check on 28 of the 243 scored; LibreOffice on 75 of the 243 pairs measured on the same engine.

This run measured the remaining documents through Google with the upload-from-url route, committed the results, and the stage has moved on to the fixer.

## Clean count

truthnow.py: **clean 29 of 244** on engine f909929be1cbc03c, measured 1 min ago.


| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **78 of 243** |
## Measured

| | |
|:--|--:|
| scored | **243** |
| refused on page count | **1** |
| clean in Google | **28** |
| of those, clean against the full current set | **28** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **75** of 243 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **207** | 147 |
| `04\_chars\_missing` | **60** | 9 |
| `45\_char\_accuracy` | **44** | 2 |
| `17\_matched\_runs` | **55** | 17 |
| `23\_line\_pitch` | **53** | 17 |
| `13\_text\_colours` | **33** | 1 |
| `59\_shape\_anchor` | **75** | 50 |
| `60\_text\_column\_right\_edge` | **55** | 34 |

The first row is the class to take: `18\_displacement`, 207 documents in Google against 147 in LibreOffice.

