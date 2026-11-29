# P2W Google Verify - Run Report

**29 Nov 2026 · 12:47 IST · stage classify**

> 206 of 214 measured in Google, 8 refused on page count. Google passes every check on 48; LibreOffice on 112 of the same 206.

This run was the classify stage: I rebuilt the converted corpus on the engine in the tree, re-measured every LibreOffice half that was still stamped with an older engine so both columns of the table finally describe the same engine, regenerated the capability table, and committed it. I did not classify, fix, or touch engine code.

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

