# P2W Google Verify - Run Report

**01 Dec 2026 · 18:31 IST · stage classify**

> 214 of 214 measured in Google (206 scored, 8 refused on page count). Google passes every check on 52 of the 206 scored; LibreOffice on 88 of the 206 pairs measured on the same engine.

This run found the Google side already complete on the current engine and the LibreOffice half with no stale document left, so the capability table was regenerated rather than extended. It came out identical to the committed copy: the measurement behind the table has not moved. The table was written and committed, and this cron stops here - grouping the failures into classes belongs to the classifier cron, and the fixer acts after that. One tool change went in with it: the report's corpus denominator now takes the largest of the local build, the corpus and the committed ranking, because a fresh pod holds only part of the build and the line above read a denominator smaller than its own numerator.


| checks applied | **42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **71 of 206** |
## Measured

| | |
|:--|--:|
| scored | **206** |
| refused on page count | **8** |
| clean in Google | **52** |
| of those, clean against the full current set | **7** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **88** of 206 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `04\_chars\_missing` | **54** | 2 |
| `60\_text\_column\_right\_edge` | **47** | 15 |
| `13\_text\_colours` | **32** | 1 |
| `45\_char\_accuracy` | **32** | 1 |
| `17\_matched\_runs` | **26** | 2 |
| `44\_header\_footer` | **19** | 0 |
| `18\_displacement` | **107** | 89 |
| `26\_text\_overlap` | **19** | 3 |

The first row is the class to take: `04\_chars\_missing`, 54 documents in Google against 2 in LibreOffice.

