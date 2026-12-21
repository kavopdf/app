# P2W Google Verify - Run Report

**21 Dec 2026 · 19:33 IST · stage fix**

> 244 of 244 measured in Google (244 scored, 0 refused on page count). Google passes every check on 21 of the 244 scored; LibreOffice on 70 of the 244 pairs measured on the same engine.

This run closed the Google side. One document was still unmeasured, so it was staged, pushed to its own branch, converted by Drive from the raw URL, exported, and collected with both halves in one pass. The LibreOffice side already stood level with it, so the capability table was regenerated from the committed results and committed alongside them.

The commit gate refused the result at first. The document's committed row describes bytes no build emits, and the gate exempts such a row from its check-count comparison but not from the displacement comparison beside it, so a document that gained a check still read as a loss. It was let through by the gate's own named exception for that one document, and the contradiction is written up in BLOCKERS.md with both numbers.

The measurement side of this cron is finished. Every document now carries a Google verdict and a LibreOffice verdict on the same engine, so the next stage belongs to the fixer, and `18\_displacement` is the class it starts from.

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

