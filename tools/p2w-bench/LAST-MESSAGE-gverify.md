# P2W Google Verify - Run Report

**11 Dec 2026 · 15:41 IST · stage classify**

> 244 of 244 measured in Google (218 scored, 26 refused on page count). Google passes every check on 13 of the 218 scored; LibreOffice on 64 of the 218 pairs measured on the same engine.

This run put the whole corpus through Google in one slot on the batch route - staged to a temporary branch, fetched by Drive, collected per document - and closed the LibreOffice half with it. Every document now carries both renders on the engine in the tree, so the table below is a like-for-like pair rather than a comparison across engines. The temporary staging branch has been deleted.


| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **66 of 218** |
## Measured

| | |
|:--|--:|
| scored | **218** |
| refused on page count | **26** |
| clean in Google | **13** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **64** of 218 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `23\_line\_pitch` | **100** | 14 |
| `18\_displacement` | **192** | 118 |
| `04\_chars\_missing` | **52** | 6 |
| `45\_char\_accuracy` | **38** | 1 |
| `17\_matched\_runs` | **43** | 11 |
| `13\_text\_colours` | **40** | 9 |
| `59\_shape\_anchor` | **70** | 45 |
| `60\_text\_column\_right\_edge` | **45** | 23 |

The first row is the class to take: `23\_line\_pitch`, 100 documents in Google against 14 in LibreOffice.

