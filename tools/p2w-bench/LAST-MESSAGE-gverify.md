# P2W Google Verify - Run Report

**12 Dec 2026 · 00:27 IST · stage fix**

> 244 of 244 measured in Google (221 scored, 23 refused on page count). Google passes every check on 13 of the 221 scored; LibreOffice on 66 of the 221 pairs measured on the same engine.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **68 of 221** |
## Measured

| | |
|:--|--:|
| scored | **221** |
| refused on page count | **23** |
| clean in Google | **13** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **66** of 221 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `23\_line\_pitch` | **102** | 14 |
| `18\_displacement` | **195** | 119 |
| `04\_chars\_missing` | **53** | 6 |
| `45\_char\_accuracy` | **38** | 1 |
| `13\_text\_colours` | **41** | 9 |
| `17\_matched\_runs` | **43** | 11 |
| `59\_shape\_anchor` | **72** | 45 |
| `60\_text\_column\_right\_edge` | **46** | 24 |

The first row is the class to take: `23\_line\_pitch`, 102 documents in Google against 14 in LibreOffice.


**This slot did the classify work, not measurement.** At run start `stage.py` read `classify`: every document already carried a Google result and every pair carried a LibreOffice one, both on the engine in the tree. What was behind was the capability table, whose engine-coverage line still described an older mix of engines. It was regenerated from the results, committed on its own, and the stage now reads `fix` - not this cron's stage, so the run stops there.
