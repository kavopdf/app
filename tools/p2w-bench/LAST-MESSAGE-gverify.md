# P2W Google Verify - Run Report

**01 Dec 2026 · 12:27 IST · stage measure-google**

> 89 of 214 measured in Google (81 scored, 8 refused on page count). Google passes every check on 17 of the 81 scored; LibreOffice on 38 of the 81 pairs measured on the same engine.

| checks applied | **42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **24 of 81** |
## Measured

| | |
|:--|--:|
| scored | **81** |
| refused on page count | **8** |
| clean in Google | **17** |
| of those, clean against the full current set | **1** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **38** of 81 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `60\_text\_column\_right\_edge` | **25** | 2 |
| `04\_chars\_missing` | **22** | 1 |
| `13\_text\_colours` | **14** | 0 |
| `45\_char\_accuracy` | **12** | 1 |
| `47\_margins` | **13** | 4 |
| `46\_text\_crossing\_rule` | **8** | 0 |
| `17\_matched\_runs` | **9** | 2 |
| `26\_text\_overlap` | **6** | 1 |

The first row is the class to take: `60\_text\_column\_right\_edge`, 25 documents in Google against 2 in LibreOffice.

