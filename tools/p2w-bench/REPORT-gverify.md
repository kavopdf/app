# P2W Google Verify - Run Report

**07 Dec 2026 · 21:12 IST · stage measure-google**

> 147 of 244 measured in Google (31 scored, 116 refused on page count). Google passes every check on 0 of the 31 scored; LibreOffice on 8 of the 11 pairs measured on the same engine.

| checks applied | **42, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **10 of 31** |
## Measured

| | |
|:--|--:|
| scored | **31** |
| refused on page count | **116** |
| clean in Google | **0** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **8** of 11 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **30** | 1 |
| `23\_line\_pitch` | **22** | 0 |
| `04\_chars\_missing` | **11** | 0 |
| `45\_char\_accuracy` | **10** | 0 |
| `17\_matched\_runs` | **9** | 0 |
| `44\_header\_footer` | **9** | 0 |
| `25\_invisible\_text` | **8** | 0 |
| `13\_text\_colours` | **7** | 0 |

The first row is the class to take: `18\_displacement`, 30 documents in Google against 1 in LibreOffice.


## This run

Measured a fresh batch through Google using the staged branch and the upload-from-URL route, and re-measured the LibreOffice side on the engine in the tree. Every refusal was checked against soffice before it was recorded: LibreOffice keeps those documents on one page and Google pushes them onto a second, so the refusal is a real page overflow, not an instrument fault. The LibreOffice column still trails, because a soffice launch is slow and only a small slice lands per pass, so the pairs are few and the matrix cannot yet be read as a table. Next run continues the Google measurement.
