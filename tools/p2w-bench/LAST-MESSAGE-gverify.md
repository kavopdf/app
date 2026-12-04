# P2W Google Verify - Run Report

**04 Dec 2026 · 12:47 IST · stage classify**

> 244 of 244 measured in Google (236 scored, 8 refused on page count). Google passes every check on 67 of the 236 scored; LibreOffice on 96 of the 236 pairs measured on the same engine.

This run finished the Google side: it converted the eighteen documents that had no measurement, uploaded each to Drive as a Doc, exported the render and collected it, then regenerated the capability table and committed both halves. It also closed part of the LibreOffice backlog so more of the pairs describe the same engine. The Google measurement is now complete and the table is committed - the classifier cron picks it up from here.

| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **75 of 236** |
## Measured

| | |
|:--|--:|
| scored | **236** |
| refused on page count | **8** |
| clean in Google | **67** |
| of those, clean against the full current set | **10** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **96** of 236 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `04\_chars\_missing` | **67** | 7 |
| `17\_matched\_runs` | **41** | 7 |
| `45\_char\_accuracy` | **40** | 8 |
| `13\_text\_colours` | **32** | 1 |
| `18\_displacement` | **119** | 95 |
| `44\_header\_footer` | **22** | 1 |
| `60\_text\_column\_right\_edge` | **42** | 23 |
| `26\_text\_overlap` | **27** | 10 |

The first row is the class to take: `04\_chars\_missing`, 67 documents in Google against 7 in LibreOffice.

