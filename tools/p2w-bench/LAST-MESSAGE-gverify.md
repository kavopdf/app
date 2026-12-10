# P2W Google Verify - Run Report

**11 Dec 2026 · 05:29 IST · stage classify**

> 244 of 244 measured in Google (216 scored, 28 refused on page count). Google passes every check on 13 of the 216 scored; LibreOffice on 64 of the 216 pairs measured on the same engine.

| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **65 of 216** |
## Measured

| | |
|:--|--:|
| scored | **216** |
| refused on page count | **28** |
| clean in Google | **13** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **64** of 216 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `23\_line\_pitch` | **98** | 14 |
| `18\_displacement` | **190** | 116 |
| `04\_chars\_missing` | **51** | 6 |
| `45\_char\_accuracy` | **37** | 1 |
| `13\_text\_colours` | **40** | 9 |
| `17\_matched\_runs` | **42** | 11 |
| `59\_shape\_anchor` | **69** | 44 |
| `60\_text\_column\_right\_edge` | **44** | 23 |

The first row is the class to take: `23\_line\_pitch`, 98 documents in Google against 14 in LibreOffice.

This run found nothing left to move. Both halves are already complete on the engine in the tree, the LibreOffice backlog tool reports nothing stale, and the capability table on disk is byte-identical to what the matrix tool prints, so there was nothing to regenerate or commit. The classify stage now belongs to the classifier cron.

