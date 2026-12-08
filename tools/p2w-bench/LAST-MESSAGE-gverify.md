# P2W Google Verify - Run Report

**08 Dec 2026 · 23:35 IST · stage measure-google**

> 214 of 244 measured in Google (24 scored, 190 refused on page count). Google passes every check on 0 of the 24 scored; LibreOffice on 14 of the 22 pairs measured on the same engine.

This run measured a new batch through Google - the stamp set, the positioned-text forms and invoices, and the clinical, legal and finance families - and spent the rest of the slot on the LibreOffice backlog, which it took down in four passes of the stale queue. Everything it measured is committed on this engine. The store still holds refusals recorded under earlier engines; stage.py counts only results carrying the engine in the tree, so its figure is the one the pipeline plans against.

| checks applied | **42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **8 of 24** |
## Measured

| | |
|:--|--:|
| scored | **24** |
| refused on page count | **190** |
| clean in Google | **0** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **14** of 22 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **23** | 3 |
| `23\_line\_pitch` | **17** | 0 |
| `04\_chars\_missing` | **8** | 0 |
| `17\_matched\_runs` | **7** | 0 |
| `44\_header\_footer` | **6** | 0 |
| `45\_char\_accuracy` | **7** | 1 |
| `25\_invisible\_text` | **6** | 0 |
| `60\_text\_column\_right\_edge` | **6** | 1 |

The first row is the class to take: `18\_displacement`, 23 documents in Google against 3 in LibreOffice.

