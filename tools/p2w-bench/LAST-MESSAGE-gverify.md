# P2W Google Verify - Run Report

**14 Dec 2026 · 10:30 IST · stage classify**

> 244 of 244 measured in Google (229 scored, 15 refused on page count). Google passes every check on 13 of the 229 scored; LibreOffice on 66 of the 229 pairs measured on the same engine.

This run finished the measuring side and wrote the capability table: the Google half was already complete, so nothing new was uploaded, and both halves sit on the engine in the tree with no stale LibreOffice result left behind. The matrix was regenerated from the results on disk, committed with `benchmarks/` and pushed. No engine code was touched.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **72 of 229** |
## Measured

| | |
|:--|--:|
| scored | **229** |
| refused on page count | **15** |
| clean in Google | **13** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **66** of 229 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `23\_line\_pitch` | **108** | 14 |
| `18\_displacement` | **203** | 127 |
| `04\_chars\_missing` | **53** | 6 |
| `45\_char\_accuracy` | **38** | 1 |
| `17\_matched\_runs` | **45** | 12 |
| `13\_text\_colours` | **41** | 9 |
| `59\_shape\_anchor` | **74** | 47 |
| `60\_text\_column\_right\_edge` | **48** | 25 |

The first row is the class to take: `23\_line\_pitch`, 108 documents in Google against 14 in LibreOffice.

