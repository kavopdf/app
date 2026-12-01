# P2W Google Verify - Run Report

**01 Dec 2026 · 08:54 IST · stage measure-google**

> 210 of 214 measured in Google (202 scored, 8 refused on page count). Google passes every check on 52 of the 202 scored; LibreOffice on 88 of the 202 pairs measured on the same engine.

This run measured the last documents that had no Google result on the engine in the tree, and closed the LibreOffice backlog so both halves now describe the same engine. The four Google results could not be committed: on the engine in the tree each of those documents fails more of Google's checks than the result it would replace, and the commit gate refuses a document that got worse. The gate is right and was not bypassed. The evidence, the two readings of it, and what the fixer has to decide are written up in FINDINGS, and the Google column stays short by those four until that decision is made.


| checks applied | **42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **69 of 202** |
## Measured

| | |
|:--|--:|
| scored | **202** |
| refused on page count | **8** |
| clean in Google | **52** |
| of those, clean against the full current set | **7** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **88** of 202 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `04\_chars\_missing` | **52** | 2 |
| `60\_text\_column\_right\_edge` | **47** | 15 |
| `13\_text\_colours` | **32** | 1 |
| `45\_char\_accuracy` | **32** | 2 |
| `17\_matched\_runs` | **25** | 2 |
| `18\_displacement` | **103** | 85 |
| `44\_header\_footer` | **18** | 0 |
| `26\_text\_overlap` | **19** | 3 |

The first row is the class to take: `04\_chars\_missing`, 52 documents in Google against 2 in LibreOffice.

