# P2W Google Verify - Run Report

**04 Dec 2026 · 23:13 IST · stage measure-google**

> 68 of 244 measured in Google (60 scored, 8 refused on page count). Google passes every check on 18 of the 60 scored; LibreOffice on 0 of the 13 pairs measured on the same engine.

This run measured a fresh batch through Google after rebuilding the converted corpus on the engine the fixer committed earlier in the hour - the engine moved mid-run and invalidated the first batch's stamp, so it was measured again on the new one. Two costs are written into BLOCKERS.md with their measurements: the engine move, and a corpus cache that was short of the manifest until the converter rebuilt it. `hand-note-stamp-04` is left unmeasured - Drive and soffice both refuse the same file.


| checks applied | **42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **20 of 60** |
## Measured

| | |
|:--|--:|
| scored | **60** |
| refused on page count | **8** |
| clean in Google | **18** |
| of those, clean against the full current set | **3** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **0** of 13 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `04\_chars\_missing` | **22** | 0 |
| `13\_text\_colours` | **18** | 0 |
| `18\_displacement` | **26** | 9 |
| `45\_char\_accuracy` | **14** | 0 |
| `59\_shape\_anchor` | **18** | 7 |
| `17\_matched\_runs` | **11** | 0 |
| `60\_text\_column\_right\_edge` | **10** | 1 |
| `47\_margins` | **9** | 1 |

The first row is the class to take: `04\_chars\_missing`, 22 documents in Google against 0 in LibreOffice.

