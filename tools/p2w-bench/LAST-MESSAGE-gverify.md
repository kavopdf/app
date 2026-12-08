# P2W Google Verify - Run Report

**08 Dec 2026 · 09:34 IST · stage classify**

> 244 of 244 measured in Google (53 scored, 191 refused on page count). Google passes every check on 0 of the 53 scored; LibreOffice on 24 of the 53 pairs measured on the same engine.

## This pass

Stage is classify, so the measuring work is finished: nothing is left unmeasured on either renderer. The capability table was regenerated from the committed results and came out identical to the copy already committed, so there was no change to commit for it.

Next: the class table is older than the results commit, so the classifier cron regenerates it for the 53 failing documents. This cron stops there and touches no engine code.

| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **11 of 53** |
## Measured

| | |
|:--|--:|
| scored | **53** |
| refused on page count | **191** |
| clean in Google | **0** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **24** of 53 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **44** | 7 |
| `23\_line\_pitch` | **32** | 0 |
| `04\_chars\_missing` | **19** | 1 |
| `17\_matched\_runs` | **18** | 2 |
| `45\_char\_accuracy` | **15** | 1 |
| `44\_header\_footer` | **14** | 1 |
| `13\_text\_colours` | **18** | 8 |
| `60\_text\_column\_right\_edge` | **14** | 4 |

The first row is the class to take: `18\_displacement`, 44 documents in Google against 7 in LibreOffice.

