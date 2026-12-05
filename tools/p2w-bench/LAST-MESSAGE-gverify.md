# P2W Google Verify - Run Report

**05 Dec 2026 · 11:03 IST · stage measure-google**

> 68 of 244 measured in Google (60 scored, 8 refused on page count). Google passes every check on 18 of the 60 scored; LibreOffice on 27 of the 57 pairs measured on the same engine.

This run rebuilt the corpus on the engine in the tree, measured a full batch through Google in one pass, and re-measured part of the LibreOffice half so the pair exists for the documents that now carry a Google verdict. No engine code was touched.

| checks applied | **42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **20 of 60** |
## Measured

| | |
|:--|--:|
| scored | **60** |
| refused on page count | **8** |
| clean in Google | **18** |
| of those, clean against the full current set | **3** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **27** of 57 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `04\_chars\_missing` | **22** | 0 |
| `13\_text\_colours` | **18** | 0 |
| `45\_char\_accuracy` | **14** | 0 |
| `17\_matched\_runs` | **11** | 0 |
| `60\_text\_column\_right\_edge` | **10** | 3 |
| `47\_margins` | **9** | 3 |
| `18\_displacement` | **26** | 21 |
| `59\_shape\_anchor` | **18** | 13 |

The first row is the class to take: `04\_chars\_missing`, 22 documents in Google against 0 in LibreOffice.

