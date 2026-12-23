# P2W Google Verify - Run Report

**23 Dec 2026 · 23:35 IST · stage fix**

> 244 of 244 measured in Google (244 scored, 0 refused on page count). Google passes every check on 28 of the 244 scored; LibreOffice on 75 of the 244 pairs measured on the same engine.

**Truth, from truthnow.py:** clean 0 of 244 on engine ded5e02b6021dfbd, measured 0 min ago - and it says STALE. The 28 above pass every check but carry a different engine, so they are carried, not measured, and the clean figure is not a current count.

This run took the last four documents still sitting on an older engine through Google - staged to a branch, converted, exported and collected - and committed both halves of every result. The Google column is now complete and the LibreOffice column was already current. Nothing was fixed and no engine code was touched. stage.py moved from measure-google to fix, so this slot's measuring work is done and the fixer owns the next step.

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
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **75** of 244 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **208** | 147 |
| `04\_chars\_missing` | **61** | 9 |
| `45\_char\_accuracy` | **45** | 1 |
| `17\_matched\_runs` | **57** | 17 |
| `23\_line\_pitch` | **53** | 17 |
| `13\_text\_colours` | **33** | 1 |
| `59\_shape\_anchor` | **75** | 51 |
| `60\_text\_column\_right\_edge` | **55** | 35 |

The first row is the class to take: `18\_displacement`, 208 documents in Google against 147 in LibreOffice.

