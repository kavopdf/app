# P2W Google Verify - Run Report

**02 Jan 2027 · 15:30 IST · stage fix**

> 244 of 244 measured in Google (244 scored, 0 refused on page count). Google passes every check on 49 of the 244 scored; LibreOffice on 81 of the 244 pairs measured on the same engine.

This run measured the remaining scan and hand-note documents through Google, the last rows not on the tree's engine, and committed them; the measurement stage is complete and the pipeline now sits at fix.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **79 of 244** |
## Measured

| | |
|:--|--:|
| scored | **244** |
| refused on page count | **0** |
| clean in Google | **49** |
| of those, clean against the full current set | **49** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **81** of 244 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `04\_chars\_missing` | **61** | 10 |
| `18\_displacement` | **186** | 139 |
| `45\_char\_accuracy` | **45** | 2 |
| `17\_matched\_runs` | **50** | 17 |
| `13\_text\_colours` | **32** | 0 |
| `59\_shape\_anchor` | **73** | 50 |
| `44\_header\_footer` | **29** | 12 |
| `23\_line\_pitch` | **32** | 16 |

The first row is the class to take: `04\_chars\_missing`, 61 documents in Google against 10 in LibreOffice.

