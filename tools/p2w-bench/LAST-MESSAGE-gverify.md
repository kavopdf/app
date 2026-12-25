# P2W Google Verify - Run Report

**25 Dec 2026 · 09:36 IST · stage fix**

> 244 of 244 measured in Google (244 scored, 0 refused on page count). Google passes every check on 28 of the 244 scored; LibreOffice on 74 of the 244 pairs measured on the same engine.

This run closed the last hole in the Google column: the one document whose result still sat on an older engine was rebuilt, pushed to the staging branch, converted in Drive and scored through both renderers, and its pair committed. Google is now complete on the engine in the tree and the LibreOffice half already matched it. Stage has moved on to fix - the next move belongs to the fixer, not this cron.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **79 of 244** |
## Measured

| | |
|:--|--:|
| scored | **244** |
| refused on page count | **0** |
| clean in Google | **28** |
| of those, clean against the full current set | **28** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **74** of 244 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **208** | 148 |
| `04\_chars\_missing` | **61** | 9 |
| `45\_char\_accuracy` | **45** | 2 |
| `17\_matched\_runs` | **57** | 18 |
| `23\_line\_pitch` | **53** | 17 |
| `13\_text\_colours` | **34** | 1 |
| `59\_shape\_anchor` | **75** | 51 |
| `60\_text\_column\_right\_edge` | **55** | 36 |

The first row is the class to take: `18\_displacement`, 208 documents in Google against 148 in LibreOffice.

