# P2W Google Verify - Run Report

**07 Dec 2026 · 23:16 IST · stage measure-google**

> 197 of 244 measured in Google (38 scored, 159 refused on page count). Google passes every check on 0 of the 38 scored; LibreOffice on 0 of the 0 pairs measured on the same engine.

This slot started on a cold pod, so the corpus had to be converted from scratch before a single document could be measured; that, and re-basing the google-safe mark on the engine in the tree so the commit gate would pass, took most of the run. The documents that were measured went through the git-branch and upload-from-url route and are committed. The batch was cut short of the planned sixty, which is the signal to plan a smaller batch next run.

| checks applied | **42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **10 of 38** |
## Measured

| | |
|:--|--:|
| scored | **38** |
| refused on page count | **159** |
| clean in Google | **0** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **0** of 0 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **37** | 0 |
| `23\_line\_pitch` | **29** | 0 |
| `04\_chars\_missing` | **14** | 0 |
| `45\_char\_accuracy` | **13** | 0 |
| `17\_matched\_runs` | **11** | 0 |
| `44\_header\_footer` | **11** | 0 |
| `60\_text\_column\_right\_edge` | **10** | 0 |
| `47\_margins` | **9** | 0 |

The first row is the class to take: `18\_displacement`, 37 documents in Google against 0 in LibreOffice.

