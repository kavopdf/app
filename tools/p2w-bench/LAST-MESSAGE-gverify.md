# P2W Google Verify - Run Report

**09 Dec 2026 · 09:29 IST · stage measure-google**

> 80 of 244 measured in Google (12 scored, 68 refused on page count). Google passes every check on 0 of the 12 scored; LibreOffice on 0 of the 0 pairs measured on the same engine.

This run moved the Google half from a stale store to a measured one: the engine in the tree had moved, so every committed row had to be re-measured, and this run cleared the first block of them through Drive by the branch-and-URL route, committing as it went. Nothing was fixed and no engine code was touched - the rest of the corpus is queued behind this block.

| checks applied | **42, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **6 of 12** |
## Measured

| | |
|:--|--:|
| scored | **12** |
| refused on page count | **68** |
| clean in Google | **0** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **0** of 0 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **11** | 0 |
| `23\_line\_pitch` | **10** | 0 |
| `04\_chars\_missing` | **7** | 0 |
| `45\_char\_accuracy` | **7** | 0 |
| `17\_matched\_runs` | **5** | 0 |
| `44\_header\_footer` | **5** | 0 |
| `59\_shape\_anchor` | **5** | 0 |
| `25\_invisible\_text` | **5** | 0 |

The first row is the class to take: `18\_displacement`, 11 documents in Google against 0 in LibreOffice.

