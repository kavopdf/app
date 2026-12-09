# P2W Google Verify - Run Report

**09 Dec 2026 · 05:48 IST · stage measure-google**

> 80 of 244 measured in Google (12 scored, 68 refused on page count). Google passes every check on 0 of the 12 scored; LibreOffice on 9 of the 12 pairs measured on the same engine.

This run took the next batch through Google and closed the LibreOffice half in the same slot. The batch was the larger one, because the smaller finished with room to spare in the slot and the LibreOffice backlog cleared without using it up. Every document in the corpus now carries a LibreOffice verdict taken on the engine in the tree, so each new Google row has a partner to be read against. Most of the new Google verdicts are page-count refusals rather than scores: Google reflows a single-sheet document onto a second sheet, which is a recorded outcome and never a pass. The generator was also over-counting refusals taken on older engines, and now counts them the way the planner does.


| checks applied | **42, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **6 of 12** |
## Measured

| | |
|:--|--:|
| scored | **12** |
| refused on page count | **68** |
| clean in Google | **0** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **9** of 12 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **11** | 1 |
| `23\_line\_pitch` | **10** | 0 |
| `04\_chars\_missing` | **7** | 0 |
| `45\_char\_accuracy` | **7** | 0 |
| `17\_matched\_runs` | **5** | 0 |
| `44\_header\_footer` | **5** | 0 |
| `59\_shape\_anchor` | **5** | 0 |
| `25\_invisible\_text` | **5** | 0 |

The first row is the class to take: `18\_displacement`, 11 documents in Google against 1 in LibreOffice.

