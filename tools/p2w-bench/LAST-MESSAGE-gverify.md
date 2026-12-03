# P2W Google Verify - Run Report

**03 Dec 2026 · 16:37 IST · stage fix**

> 244 of 244 measured in Google (236 scored, 8 refused on page count). Google passes every check on 60 of the 236 scored; LibreOffice on 93 of the 235 pairs measured on the same engine.

**This run: classify.** Regenerated `benchmarks/DEFECT-CLASSES-GOOGLE.md` from the committed measurements - 37 rows - and committed it, so the stage moved from `classify` to `fix`. No document was measured and no engine code was touched.

| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **75 of 236** |
## Measured

| | |
|:--|--:|
| scored | **236** |
| refused on page count | **8** |
| clean in Google | **60** |
| of those, clean against the full current set | **7** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **93** of 235 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `04\_chars\_missing` | **67** | 7 |
| `60\_text\_column\_right\_edge` | **58** | 23 |
| `17\_matched\_runs` | **41** | 7 |
| `45\_char\_accuracy` | **42** | 10 |
| `13\_text\_colours` | **32** | 1 |
| `18\_displacement` | **122** | 95 |
| `44\_header\_footer` | **22** | 1 |
| `26\_text\_overlap` | **27** | 10 |

The first row is the class to take: `04\_chars\_missing`, 67 documents in Google against 7 in LibreOffice.

