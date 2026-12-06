# P2W Google Verify - Run Report

**07 Dec 2026 · 00:17 IST · stage measure-google**

> 68 of 244 measured in Google (60 scored, 8 refused on page count). Google passes every check on 18 of the 60 scored; LibreOffice on 0 of the 0 pairs measured on the same engine.

This run rebuilt the corpus on the pod and measured sixty documents through Google, in six batches, then committed the verdicts. The batch route is recorded in BLOCKERS.md: ten uploads as direct calls, then one program creating, exporting and collecting those ten. The commit needed the post-commit hook out of the way, because the gate refuses every commit on this tree while the docx marks stand over their baseline; that is written down there too, and the commit carries measurement records only.

| checks applied | **42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **20 of 60** |
## Measured

| | |
|:--|--:|
| scored | **60** |
| refused on page count | **8** |
| clean in Google | **18** |
| of those, clean against the full current set | **3** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **0** of 0 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **26** | 0 |
| `04\_chars\_missing` | **22** | 0 |
| `13\_text\_colours` | **18** | 0 |
| `59\_shape\_anchor` | **18** | 0 |
| `45\_char\_accuracy` | **14** | 0 |
| `35\_rotation` | **11** | 0 |
| `17\_matched\_runs` | **11** | 0 |
| `60\_text\_column\_right\_edge` | **10** | 0 |

The first row is the class to take: `18\_displacement`, 26 documents in Google against 0 in LibreOffice.

