# P2W Google Verify - Run Report

**15 Dec 2026 · 08:26 IST · stage classify**

> 244 of 244 measured in Google (231 scored, 13 refused on page count). Google passes every check on 13 of the 231 scored; LibreOffice on 68 of the 231 pairs measured on the same engine.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **72 of 231** |
## Measured

| | |
|:--|--:|
| scored | **231** |
| refused on page count | **13** |
| clean in Google | **13** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **68** of 231 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `23\_line\_pitch` | **109** | 12 |
| `18\_displacement` | **205** | 126 |
| `04\_chars\_missing` | **55** | 6 |
| `45\_char\_accuracy` | **40** | 1 |
| `17\_matched\_runs` | **46** | 12 |
| `13\_text\_colours` | **41** | 9 |
| `59\_shape\_anchor` | **75** | 47 |
| `60\_text\_column\_right\_edge` | **49** | 25 |

The first row is the class to take: `23\_line\_pitch`, 109 documents in Google against 12 in LibreOffice.


## Stage and what this run did

`stage.py` reads **classify**: the Google side is complete at 244 of 244 and the capability table was older than the results it summarises. This run regenerated `benchmarks/GOOGLE-VS-LIBREOFFICE.md` from the committed JSON - both halves now read **231 of 231** pairs on the engine in the tree, so the table is no longer a snapshot of an earlier engine.

It measured no new documents and changed no engine code. **218 documents still fail at least one check**, and classifying them is the next cron's work.

| stage | next |
|:--|:--|
| `classify` | classify **218** failing documents - the table is older than the results |
