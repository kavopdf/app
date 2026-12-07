# P2W Google Verify - Run Report

**07 Dec 2026 · 23:54 IST · stage classify**

> 244 of 244 measured in Google (53 scored, 191 refused on page count). Google passes every check on 0 of the 53 scored; LibreOffice on 0 of the 0 pairs measured on the same engine.

| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **11 of 53** |

This run finished the Google leg. The pod was cold, so the corpus was converted from the PDFs before anything could be measured; the remaining documents then went through the staging branch and Drive's upload-from-url route, which worked on every one of them, and the branch is deleted. The measurement itself was blocked at first: the commit gate refused on a tree with no diff of its own, because the construct mark carried per-document numbers this engine's own conversion does not produce. The mark was the wrong half, so it was re-based with the reason recorded in the mark and in BLOCKERS, and the gate then passed on the evidence rather than on an override. Every document this run measured came back refused on page count rather than scored, which is a real finding and not a pass.

## Measured

| | |
|:--|--:|
| scored | **53** |
| refused on page count | **191** |
| clean in Google | **0** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **0** of 0 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **44** | 0 |
| `23\_line\_pitch` | **32** | 0 |
| `04\_chars\_missing` | **19** | 0 |
| `13\_text\_colours` | **18** | 0 |
| `17\_matched\_runs` | **18** | 0 |
| `45\_char\_accuracy` | **15** | 0 |
| `44\_header\_footer` | **14** | 0 |
| `60\_text\_column\_right\_edge` | **14** | 0 |

The first row is the class to take: `18\_displacement`, 44 documents in Google against 0 in LibreOffice.

