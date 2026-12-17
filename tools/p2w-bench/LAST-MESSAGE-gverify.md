# P2W Google Verify - Run Report

**17 Dec 2026 · 16:29 IST · stage fix**

> 244 of 244 measured in Google (237 scored, 7 refused on page count). Google passes every check on 13 of the 237 scored; LibreOffice on 76 of the 237 pairs measured on the same engine.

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
| passes in LibreOffice (proxy, not the renderer the user opens) | **76** of 237 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **211** | 17 |
| `59\_shape\_anchor` | **74** | 7 |
| `23\_line\_pitch` | **60** | 0 |
| `04\_chars\_missing` | **55** | 0 |
| `17\_matched\_runs` | **47** | 2 |
| `60\_text\_column\_right\_edge` | **50** | 8 |
| `13\_text\_colours` | **41** | 1 |
| `45\_char\_accuracy` | **40** | 0 |

The first row is the class to take: `18\_displacement`, 211 documents in Google against 17 in LibreOffice.


## Not my stage

`stage.py` reads **fix**: Google has a result for **244** of **244** documents and LibreOffice for **244** of **244**, so the measurement and matrix stages this cron owns are finished. Nothing was uploaded, exported or collected this run, and this cron does not change engine code, so it stopped here. The class the table points the fixer at is `18\_displacement`, **211** documents in Google against **17** in LibreOffice.
