# P2W Google Verify - Run Report

**15 Dec 2026 · 00:31 IST · stage classify**

> 244 of 244 measured in Google (229 scored, 15 refused on page count). Google passes every check on 13 of the 229 scored; LibreOffice on 68 of the 229 pairs measured on the same engine.

This run measured its planned batch of documents through Google live, pushing the staged .docx files to a branch so Drive could fetch them rather than using one platform upload per document. A rebase on pull brought the restamped results from the other runs into the tree, which completed the Google side, so the slot moved on to the table: the capability matrix is regenerated from the current results and committed. Nothing in the engine was touched.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **72 of 229** |
## Measured

| | |
|:--|--:|
| scored | **229** |
| refused on page count | **15** |
| clean in Google | **13** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **68** of 229 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `23\_line\_pitch` | **108** | 12 |
| `18\_displacement` | **203** | 124 |
| `04\_chars\_missing` | **53** | 6 |
| `45\_char\_accuracy` | **38** | 1 |
| `17\_matched\_runs` | **45** | 12 |
| `13\_text\_colours` | **41** | 9 |
| `59\_shape\_anchor` | **74** | 47 |
| `60\_text\_column\_right\_edge` | **48** | 25 |

The first row is the class to take: `23\_line\_pitch`, 108 documents in Google against 12 in LibreOffice.

