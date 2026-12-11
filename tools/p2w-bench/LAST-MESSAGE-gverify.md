# P2W Google Verify - Run Report

**11 Dec 2026 · 13:49 IST · stage classify**

> 244 of 244 measured in Google (217 scored, 27 refused on page count). Google passes every check on 13 of the 217 scored; LibreOffice on 64 of the 217 pairs measured on the same engine.

This run finished the Google side. The remaining documents were staged on a branch and pushed through Drive in batches, every export was collected as it landed, and each batch was committed before the next one started. With the measurement complete the pipeline has moved to classify, and the capability table is written and committed.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **66 of 217** |
## Measured

| | |
|:--|--:|
| scored | **217** |
| refused on page count | **27** |
| clean in Google | **13** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **64** of 217 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `23\_line\_pitch` | **99** | 14 |
| `18\_displacement` | **191** | 117 |
| `04\_chars\_missing` | **51** | 6 |
| `45\_char\_accuracy` | **37** | 1 |
| `13\_text\_colours` | **40** | 9 |
| `17\_matched\_runs` | **42** | 11 |
| `59\_shape\_anchor` | **69** | 44 |
| `60\_text\_column\_right\_edge` | **45** | 23 |

The first row is the class to take: `23\_line\_pitch`, 99 documents in Google against 14 in LibreOffice.

