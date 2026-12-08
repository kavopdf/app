# P2W Google Verify - Run Report

**08 Dec 2026 · 11:39 IST · stage classify**

> 244 of 244 measured in Google (53 scored, 191 refused on page count). Google passes every check on 0 of the 53 scored; LibreOffice on 23 of the 53 pairs measured on the same engine.

| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **11 of 53** |

This run closed both halves. It measured the remaining documents through Google and then
restamped the LibreOffice side of the whole corpus on the engine in the tree, so the pair is now
one engine on both sides and the capability table has been regenerated from it and committed.
The refusal count is not a layout verdict: those documents rendered onto a different number of
pages, and each refused export is kept beside its record so the next run can see what landed on
the extra sheet. Nothing was fixed and no engine code was touched.
## Measured

| | |
|:--|--:|
| scored | **53** |
| refused on page count | **191** |
| clean in Google | **0** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **23** of 53 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **44** | 8 |
| `23\_line\_pitch` | **32** | 0 |
| `04\_chars\_missing` | **19** | 1 |
| `17\_matched\_runs` | **18** | 2 |
| `45\_char\_accuracy` | **15** | 1 |
| `44\_header\_footer` | **14** | 1 |
| `13\_text\_colours` | **18** | 8 |
| `60\_text\_column\_right\_edge` | **14** | 4 |

The first row is the class to take: `18\_displacement`, 44 documents in Google against 8 in LibreOffice.

