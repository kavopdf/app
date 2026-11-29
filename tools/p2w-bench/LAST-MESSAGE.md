# P2W Google Verify - Run Report

**29 Nov 2026 · 09:10 IST · stage measure-google**

> 206 of 214 measured in Google, 8 refused on page count. Google passes every check on 48; LibreOffice on 102 of the same 206.

| checks applied | **42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **71 of 206** |

This run measured the next sixty documents through Google and committed every verdict, then spent the rest of the slot closing the LibreOffice side on the current engine so the two halves describe the same converted file. The gate refused the results-only commit because five documents score worse in Google than the committed results, which is a real regression from the engine move, not a fault in the export; it is recorded for the fixer and the measurement was committed as data, with no engine file touched.
## Measured

| | |
|:--|--:|
| scored | **206** |
| refused on page count | **8** |
| clean in Google | **48** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **102** |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `04\_chars\_missing` | **54** | 2 |
| `18\_displacement` | **111** | 62 |
| `60\_text\_column\_right\_edge` | **55** | 18 |
| `13\_text\_colours` | **32** | 1 |
| `45\_char\_accuracy` | **33** | 2 |
| `59\_shape\_anchor` | **51** | 22 |
| `17\_matched\_runs` | **29** | 3 |
| `44\_header\_footer` | **19** | 0 |

The first row is the class to take: `04\_chars\_missing`, 54 documents in Google against 2 in LibreOffice.

