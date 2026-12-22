# P2W Google Verify - Run Report

**23 Dec 2026 · 02:33 IST · stage fix**

> 244 of 244 measured in Google (244 scored, 0 refused on page count). Google passes every check on 26 of the 244 scored; LibreOffice on 70 of the 244 pairs measured on the same engine.

This run closed the Google side. The last four documents with no Google result - a Devanagari-heavy script, a Kannada script, a dot-leader contents page and a long single-column table - were staged, converted in Drive and collected, and the LibreOffice half was measured alongside each of them. Both result sets are committed. The measurement stage is finished; the pipeline now sits in fix, which is not this cron's stage, so nothing else was touched.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **79 of 244** |
## Measured

| | |
|:--|--:|
| scored | **244** |
| refused on page count | **0** |
| clean in Google | **26** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **70** of 244 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **213** | 148 |
| `04\_chars\_missing` | **61** | 9 |
| `23\_line\_pitch` | **62** | 17 |
| `45\_char\_accuracy` | **45** | 1 |
| `17\_matched\_runs` | **57** | 18 |
| `13\_text\_colours` | **34** | 1 |
| `59\_shape\_anchor` | **74** | 50 |
| `60\_text\_column\_right\_edge` | **56** | 36 |

The first row is the class to take: `18\_displacement`, 213 documents in Google against 148 in LibreOffice.

