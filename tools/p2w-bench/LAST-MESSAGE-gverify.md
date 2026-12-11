# P2W Google Verify - Run Report

**11 Dec 2026 · 22:49 IST · stage measure-google**

> 124 of 244 measured in Google (117 scored, 7 refused on page count). Google passes every check on 5 of the 117 scored; LibreOffice on 44 of the 117 pairs measured on the same engine.

This run took the sixty-document batch the brief asks for and kept going while the clock allowed: the documents went through the git-branch and upload-from-url route in batches, and a corpus rebuild that landed mid-run re-stamped the earlier batches on the engine now in the tree. One document's Google verdict rose while it was re-measured; that is written up in BLOCKERS.md and left for the fixer.

| check set | |
|:--|--:|
| checks applied | **42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **26 of 117** |
## Measured

| | |
|:--|--:|
| scored | **117** |
| refused on page count | **7** |
| clean in Google | **5** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **44** of 117 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `23\_line\_pitch` | **64** | 3 |
| `18\_displacement` | **107** | 54 |
| `04\_chars\_missing` | **31** | 1 |
| `13\_text\_colours` | **25** | 0 |
| `17\_matched\_runs` | **25** | 2 |
| `45\_char\_accuracy` | **24** | 1 |
| `59\_shape\_anchor` | **40** | 24 |
| `44\_header\_footer` | **16** | 2 |

The first row is the class to take: `23\_line\_pitch`, 64 documents in Google against 3 in LibreOffice.

