# P2W Google Verify - Run Report

**25 Dec 2026 · 01:41 IST · stage fix**

> 244 of 244 measured in Google (244 scored, 0 refused on page count). Google passes every check on 28 of the 244 scored; LibreOffice on 74 of the 244 pairs measured on the same engine.

This run re-measured the documents whose stored Google verdict described bytes this tree does not build - the release the previous run measured from carried a skeleton document.xml. They were re-measured from the tree's own build, the results committed, and the Google side is now complete on the whole corpus; the stage has moved off measure-google.

truthnow.py: clean 28 of 244, engine f909929be1cbc03c, measured 0 min ago.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **79 of 244** |
## Measured

| | |
|:--|--:|
| scored | **244** |
| refused on page count | **0** |
| clean in Google | **28** |
| of those, clean against the full current set | **28** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **74** of 244 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **208** | 148 |
| `04\_chars\_missing` | **61** | 9 |
| `45\_char\_accuracy` | **45** | 2 |
| `17\_matched\_runs` | **57** | 18 |
| `23\_line\_pitch` | **53** | 17 |
| `13\_text\_colours` | **34** | 1 |
| `59\_shape\_anchor` | **75** | 51 |
| `60\_text\_column\_right\_edge` | **55** | 36 |

The first row is the class to take: `18\_displacement`, 208 documents in Google against 148 in LibreOffice.

