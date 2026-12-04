# P2W Google Verify - Run Report

**05 Dec 2026 · 04:32 IST · stage fix**

> 244 of 244 measured in Google (236 scored, 8 refused on page count). Google passes every check on 71 of the 236 scored; LibreOffice on 103 of the 236 pairs measured on the same engine.

| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **75 of 236** |

## Measured

| | |
|:--|--:|
| scored | **236** |
| refused on page count | **8** |
| clean in Google | **71** |
| of those, clean against the full current set | **14** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **103** of 236 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `04\_chars\_missing` | **66** | 5 |
| `45\_char\_accuracy` | **41** | 2 |
| `17\_matched\_runs` | **41** | 9 |
| `13\_text\_colours` | **32** | 1 |
| `18\_displacement` | **119** | 95 |
| `44\_header\_footer` | **22** | 1 |
| `59\_shape\_anchor` | **55** | 36 |
| `60\_text\_column\_right\_edge` | **42** | 23 |

The first row is the class to take: `04\_chars\_missing`, 66 documents in Google against 5 in LibreOffice.

## The capability table - every check, both renderers

Same source PDF, same instrument, only the renderer differs. LibreOffice passes every check on **103** of the **236** pairs; Google Docs on **71**.

| check | LibreOffice fails | Google fails | who is stricter |
|---|---:|---:|---|
| `04\_chars\_missing` | 5 | 66 | **Google** |
| `45\_char\_accuracy` | 2 | 41 | **Google** |
| `17\_matched\_runs` | 9 | 41 | **Google** |
| `13\_text\_colours` | 1 | 32 | **Google** |
| `18\_displacement` | 95 | 119 | **Google** |
| `44\_header\_footer` | 1 | 22 | **Google** |
| `59\_shape\_anchor` | 36 | 55 | **Google** |
| `60\_text\_column\_right\_edge` | 23 | 42 | **Google** |
| `27\_text\_off\_page` | 2 | 19 | **Google** |
| `47\_margins` | 28 | 41 | **Google** |
| `26\_text\_overlap` | 9 | 16 | **Google** |
| `43\_within\_10pt\_x` | 17 | 23 | **Google** |
| `10\_font\_sizes` | 2 | 8 | **Google** |
| `23\_line\_pitch` | 1 | 6 | **Google** |
| `46\_text\_crossing\_rule` | 1 | 6 | **Google** |
| `05\_chars\_extra` | 8 | 12 | **Google** |
| `25\_invisible\_text` | 1 | 4 | **Google** |
| `38\_list\_markers` | 2 | 4 | **Google** |
| `31\_pages\_lost\_their\_text` | 0 | 1 | **Google** |
| `35\_rotation` | 12 | 12 | same |
| `34c\_span\_weight\_match` | 6 | 6 | same |
| `37\_super\_subscript` | 6 | 6 | same |
| `66\_table\_cell\_width` | 6 | 6 | same |
| `53\_embedded\_faces` | 4 | 4 | same |
| `63\_table\_rows` | 4 | 4 | same |
| `34a\_span\_size\_match` | 3 | 3 | same |
| `62\_table\_columns` | 3 | 3 | same |
| `51\_field\_values` | 2 | 2 | same |
| `36\_underline\_rules` | 1 | 1 | same |
| `40\_link\_targets` | 1 | 1 | same |
| `50\_annotation\_text` | 1 | 1 | same |
| `52\_outline` | 1 | 1 | same |
| `64\_table\_span\_across` | 1 | 1 | same |
| `65\_table\_span\_down` | 1 | 1 | same |
| `42\_justification\_edges` | 5 | 2 | LibreOffice |
| `14\_filled\_shapes` | 4 | 0 | LibreOffice |

## Where this leaves the pipeline

`stage.py` reads **fix** on **244** documents: **244** measured, **236** scored, **8** refused on page count, **165** still failing a check. The table committed this run is `benchmarks/DEFECT-CLASSES-GOOGLE.md`, **36** classes, regenerated from the results on the engine in the tree.

Next: fix one class at a time; **165** documents still fail a check.
