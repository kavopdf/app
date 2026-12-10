# P2W Google Verify - Run Report

**10 Dec 2026 · 10:53 IST · stage fix**

> 244 of 244 measured in Google (184 scored, 60 refused on page count). Google passes every check on 10 of the 184 scored; LibreOffice on 50 of the 184 pairs measured on the same engine.

This run measured the remaining documents through Google and closed the LibreOffice backlog in the same slot, so both halves of the table are now measured on the engine in the tree. The capability table was regenerated and committed. The staging branches used to feed Drive were deleted after collection; nothing was removed from the Drive folder.

| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **58 of 184** |
## Measured

| | |
|:--|--:|
| scored | **184** |
| refused on page count | **60** |
| clean in Google | **10** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **50** of 184 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **163** | 101 |
| `23\_line\_pitch` | **72** | 13 |
| `04\_chars\_missing` | **43** | 4 |
| `45\_char\_accuracy` | **30** | 1 |
| `13\_text\_colours` | **34** | 8 |
| `17\_matched\_runs` | **37** | 11 |
| `60\_text\_column\_right\_edge` | **38** | 19 |
| `59\_shape\_anchor` | **52** | 36 |

The first row is the class to take: `18\_displacement`, 163 documents in Google against 101 in LibreOffice.

