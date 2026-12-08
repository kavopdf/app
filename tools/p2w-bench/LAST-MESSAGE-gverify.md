# P2W Google Verify - Run Report

**08 Dec 2026 · 21:37 IST · stage classify**

> 244 of 244 measured in Google (54 scored, 190 refused on page count). Google passes every check on 0 of the 54 scored; LibreOffice on 0 of the 0 pairs measured on the same engine.

This run finished the measurement pass: the documents that had no Google result at all were staged from a branch, exported, collected and committed, and every one of them scored rather than refused. The capability table was then regenerated from those results. It also found the corpus is not one engine: the refusals already on file were recorded before the engine in the tree moved, and the instrument counts a refusal as done without asking which engine made it, so the pipeline left the measurement stage on verdicts about older builds. The LibreOffice leg shares none of that engine either, which is why its column reads empty rather than clean. Both are written up in BLOCKERS.md with the measurement; the instrument is not mine to change.

| | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **12 of 54** |
## Measured

| | |
|:--|--:|
| scored | **54** |
| refused on page count | **190** |
| clean in Google | **0** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **0** of 0 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **45** | 0 |
| `23\_line\_pitch` | **33** | 0 |
| `04\_chars\_missing` | **20** | 0 |
| `17\_matched\_runs` | **19** | 0 |
| `13\_text\_colours` | **18** | 0 |
| `45\_char\_accuracy` | **16** | 0 |
| `60\_text\_column\_right\_edge` | **15** | 0 |
| `44\_header\_footer` | **14** | 0 |

The first row is the class to take: `18\_displacement`, 45 documents in Google against 0 in LibreOffice.

