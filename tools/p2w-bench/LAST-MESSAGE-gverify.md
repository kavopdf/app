# P2W Google Verify - Run Report

**04 Dec 2026 · 12:15 IST · stage measure-google**

> 226 of 244 measured in Google (218 scored, 8 refused on page count). Google passes every check on 66 of the 218 scored; LibreOffice on 72 of the 159 pairs measured on the same engine.

This run finished the corpus build that a killed prep left half-done, measured the documents that the build had been hiding, and closed the LibreOffice backlog those new documents opened. Results and the LibreOffice half were committed and pushed in this pass.

| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **67 of 218** |
## Measured

| | |
|:--|--:|
| scored | **218** |
| refused on page count | **8** |
| clean in Google | **66** |
| of those, clean against the full current set | **10** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **72** of 159 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `04\_chars\_missing` | **57** | 3 |
| `18\_displacement` | **108** | 65 |
| `45\_char\_accuracy` | **37** | 1 |
| `13\_text\_colours` | **31** | 0 |
| `17\_matched\_runs` | **33** | 2 |
| `60\_text\_column\_right\_edge` | **34** | 11 |
| `26\_text\_overlap` | **25** | 5 |
| `47\_margins` | **32** | 12 |

The first row is the class to take: `04\_chars\_missing`, 57 documents in Google against 3 in LibreOffice.

