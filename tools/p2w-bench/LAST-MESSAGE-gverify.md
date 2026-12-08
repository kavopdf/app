# P2W Google Verify - Run Report

**08 Dec 2026 · 12:51 IST · stage classify**

> 244 of 244 measured in Google (54 scored, 190 refused on page count). Google passes every check on 0 of the 54 scored; LibreOffice on 25 of the 54 pairs measured on the same engine.

This run finished the Google side of the corpus and closed the LibreOffice half behind it, so both columns of the table now describe the engine in the tree. It also re-measured every Google result that was a page-count refusal recorded on an older engine; the refusals held, which makes them a real Google defect rather than a stale record, and the extra page Google produces is not empty - it carries the drawings and images that were anchored in the body. The capability table is written and committed; the stage has moved on to classify.

| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **12 of 54** |
## Measured

| | |
|:--|--:|
| scored | **54** |
| refused on page count | **190** |
| clean in Google | **0** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **25** of 54 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **45** | 7 |
| `23\_line\_pitch` | **33** | 0 |
| `04\_chars\_missing` | **20** | 1 |
| `17\_matched\_runs` | **19** | 2 |
| `45\_char\_accuracy` | **16** | 1 |
| `44\_header\_footer` | **14** | 1 |
| `60\_text\_column\_right\_edge` | **15** | 4 |
| `13\_text\_colours` | **18** | 8 |

The first row is the class to take: `18\_displacement`, 45 documents in Google against 7 in LibreOffice.

