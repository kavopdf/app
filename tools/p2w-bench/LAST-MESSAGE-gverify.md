# P2W Google Verify - Run Report

**22 Dec 2026 · 06:31 IST · stage fix**

> 244 of 244 measured in Google (244 scored, 0 refused on page count). Google passes every check on 21 of the 244 scored; LibreOffice on 70 of the 244 pairs measured on the same engine.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **79 of 244** |
## Measured

| | |
|:--|--:|
| scored | **244** |
| refused on page count | **0** |
| clean in Google | **21** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **70** of 244 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **217** | 146 |
| `04\_chars\_missing` | **61** | 9 |
| `23\_line\_pitch` | **60** | 16 |
| `45\_char\_accuracy` | **45** | 1 |
| `17\_matched\_runs` | **53** | 17 |
| `13\_text\_colours` | **33** | 1 |
| `59\_shape\_anchor` | **77** | 50 |
| `60\_text\_column\_right\_edge` | **56** | 35 |

The first row is the class to take: `18\_displacement`, 217 documents in Google against 146 in LibreOffice.


## This run

The stage at the start was `measure-google` with one document left, and the whole of this slot went on
that one: `table-across-page-break-repeated-header`. It was staged, uploaded, created as a Google Doc,
exported and collected, and it now carries a Google result like every other document. The Google side
reads 244 of 244, 0 refused.

The LibreOffice half needed nothing: `--lo-stale` printed 244 of 244 on the engine in the tree and 0 of
0 stale, so there was no pair to fill.

`stage.py` now reads `fix`. Measuring is finished, so this cron's work in the pipeline is done and the
next stage belongs to the fixer - not my stage - fix. No engine code was touched.

One thing to know about the commit: `regress.py --check` refused it. The document's committed result
carried an older engine, so re-measuring it on the engine in the tree moved one already-failing check's
run budget without buying a check, and the checker counts that as a regression. That is the refusal this
repository has recorded before, and the commit landed by the route BLOCKERS.md records for it, with a
row written there this run.
