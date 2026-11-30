# P2W Google Verify - Run Report

**30 Nov 2026 · 19:36 IST · stage classify**

> 206 of 214 measured in Google, 8 refused on page count. Google passes every check on 48; LibreOffice on 112 of the same 206.

This run found the measuring already finished and the capability table current: it was regenerated from the committed results and came out identical to the committed copy, and the LibreOffice half sits on the same engine as the tree for every scored document, so no pair was stale. Nothing was re-measured, and the table needed no change. The stage stays classify because the classifier's own table is older than the results it summarises, which is the classifier cron's file to write, not this one's.


| checks applied | **42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **71 of 206** |
## Measured

| | |
|:--|--:|
| scored | **206** |
| refused on page count | **8** |
| clean in Google | **48** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **112** |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **111** | 51 |
| `04\_chars\_missing` | **54** | 2 |
| `59\_shape\_anchor` | **51** | 16 |
| `60\_text\_column\_right\_edge` | **48** | 15 |
| `13\_text\_colours` | **32** | 1 |
| `45\_char\_accuracy` | **33** | 2 |
| `17\_matched\_runs` | **26** | 2 |
| `44\_header\_footer` | **19** | 0 |

The first row is the class to take: `18\_displacement`, 111 documents in Google against 51 in LibreOffice.

