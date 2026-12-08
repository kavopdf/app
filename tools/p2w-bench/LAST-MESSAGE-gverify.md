# P2W Google Verify - Run Report

**08 Dec 2026 · 15:48 IST · stage classify**

> 244 of 244 measured in Google (102 scored, 142 refused on page count). Google passes every check on 10 of the 102 scored; LibreOffice on 50 of the 102 pairs measured on the same engine.

This run did not plan new documents; it re-measured the ones the store already called refused. Every refusal on disk was written hours before the scoped auto line box landed, so they described an engine that is no longer in the tree. The LibreOffice backlog was cleared in the same pass, which is why the table above is the first one since the fix whose two halves carry the same engine.

| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **20 of 102** |
## Measured

| | |
|:--|--:|
| scored | **102** |
| refused on page count | **142** |
| clean in Google | **10** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **50** of 102 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **81** | 22 |
| `23\_line\_pitch` | **38** | 1 |
| `04\_chars\_missing` | **30** | 1 |
| `17\_matched\_runs` | **28** | 3 |
| `45\_char\_accuracy` | **25** | 1 |
| `13\_text\_colours` | **27** | 8 |
| `44\_header\_footer` | **16** | 1 |
| `60\_text\_column\_right\_edge` | **21** | 7 |

The first row is the class to take: `18\_displacement`, 81 documents in Google against 22 in LibreOffice.

