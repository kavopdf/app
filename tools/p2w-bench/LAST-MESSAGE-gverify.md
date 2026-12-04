# P2W Google Verify - Run Report

**04 Dec 2026 · 21:23 IST · stage measure-google**

> 65 of 244 measured in Google (57 scored, 8 refused on page count). Google passes every check on 19 of the 57 scored; LibreOffice on 29 of the 55 pairs measured on the same engine.


The batch this pass measured came out even rather than better: a few documents improved in Google, most did not move, and a handful got worse. The commit gate refused those, so the older instrument was re-run on the same renders to make sure the extra failures were not the check code moving - it convicts the same documents, so they are real. They are named in BLOCKERS.md with their counts and are held back, so the record keeps its last honest measurement of them; the LibreOffice half is being filled behind them.

| checks applied | **42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **20 of 57** |
## Measured

| | |
|:--|--:|
| scored | **57** |
| refused on page count | **8** |
| clean in Google | **19** |
| of those, clean against the full current set | **3** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **29** of 55 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `04\_chars\_missing` | **18** | 0 |
| `13\_text\_colours` | **14** | 0 |
| `45\_char\_accuracy` | **12** | 0 |
| `17\_matched\_runs` | **10** | 0 |
| `60\_text\_column\_right\_edge` | **9** | 3 |
| `47\_margins` | **8** | 2 |
| `18\_displacement` | **22** | 18 |
| `44\_header\_footer` | **4** | 0 |

The first row is the class to take: `04\_chars\_missing`, 18 documents in Google against 0 in LibreOffice.

