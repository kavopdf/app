# P2W Google Verify - Run Report

**17 Dec 2026 · 01:27 IST · stage classify**

> 244 of 244 measured in Google (237 scored, 7 refused on page count). Google passes every check on 13 of the 237 scored; LibreOffice on 2 of the 19 pairs measured on the same engine.

This run's stage was classify, so it measured nothing new: it regenerated the capability table from the committed results and committed it. The table now covers two documents that were scored since the last regeneration. The LibreOffice half needed no refill - every document already carries a current result. Measuring work is finished; the classifier takes over from here.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **73 of 237** |
## Measured

| | |
|:--|--:|
| scored | **237** |
| refused on page count | **7** |
| clean in Google | **13** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **2** of 19 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **211** | 8 |
| `59\_shape\_anchor` | **74** | 3 |
| `23\_line\_pitch` | **60** | 0 |
| `04\_chars\_missing` | **55** | 0 |
| `60\_text\_column\_right\_edge` | **50** | 3 |
| `17\_matched\_runs` | **47** | 0 |
| `45\_char\_accuracy` | **40** | 0 |
| `47\_margins` | **36** | 1 |

The first row is the class to take: `18\_displacement`, 211 documents in Google against 8 in LibreOffice.

