# P2W Google Verify - Run Report

**01 Dec 2026 · 08:04 IST · stage measure-google**

> 210 of 214 measured in Google (202 scored, 8 refused on page count). Google passes every check on 52 of the 202 scored; LibreOffice on 84 of the 179 pairs measured on the same engine.

This run measured a fresh batch of documents through Google and committed them, so the backlog that was left over from an older engine is now down to a handful. Four of the documents measured this run fail more of Google's checks than the committed record, and the commit gate held those four back rather than let the record absorb the regression; they are named below. The rest of the run went to the LibreOffice half, which had fallen behind the engine in the tree.

Held back by the gate: `383\_api\_docs\_page`, `80\_gstin\_pan\_cin\_ifsc\_table`, `marksheet\_subject\_left\_marks\_right`, `payslip\_label\_left\_amount\_right`.


| the run | |
|:--|--:|
| checks applied | **42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **69 of 202** |

## Measured

| | |
|:--|--:|
| scored | **202** |
| refused on page count | **8** |
| clean in Google | **52** |
| of those, clean against the full current set | **7** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **84** of 179 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `04\_chars\_missing` | **52** | 2 |
| `60\_text\_column\_right\_edge` | **47** | 12 |
| `18\_displacement` | **103** | 70 |
| `13\_text\_colours` | **32** | 0 |
| `45\_char\_accuracy` | **32** | 2 |
| `17\_matched\_runs` | **25** | 2 |
| `44\_header\_footer` | **18** | 0 |
| `26\_text\_overlap` | **19** | 2 |

The first row is the class to take: `04\_chars\_missing`, 52 documents in Google against 2 in LibreOffice.

