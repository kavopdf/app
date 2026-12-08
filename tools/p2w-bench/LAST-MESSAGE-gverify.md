# P2W Google Verify - Run Report

**08 Dec 2026 · 05:36 IST · stage fix**

> 244 of 244 measured in Google (53 scored, 191 refused on page count). Google passes every check on 0 of the 53 scored; LibreOffice on 24 of the 53 pairs measured on the same engine.

| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **11 of 53** |
## Measured

| | |
|:--|--:|
| scored | **53** |
| refused on page count | **191** |
| clean in Google | **0** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **24** of 53 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **44** | 7 |
| `23\_line\_pitch` | **32** | 0 |
| `04\_chars\_missing` | **19** | 1 |
| `17\_matched\_runs` | **18** | 2 |
| `45\_char\_accuracy` | **15** | 1 |
| `44\_header\_footer` | **14** | 1 |
| `13\_text\_colours` | **18** | 8 |
| `60\_text\_column\_right\_edge` | **14** | 4 |

The first row is the class to take: `18\_displacement`, 44 documents in Google against 7 in LibreOffice.


## This run

The stage at the start was `classify`: the class table was older than the Google results, so
`classify_google.py` regenerated `benchmarks/DEFECT-CLASSES-GOOGLE.md` from `benchmarks/gverify/` and
`benchmarks/gverify-lo/`. The capability table was re-derived from `gverify.py --matrix` and matches
what is committed. Both are pushed, and the evidence now reads `fix`.

The refused documents are not passes: `00_page_count` holds 191 of them OPEN, and the pair table above
rests on the 53 that Google scored at the same page count. The fixer's first class is
`18\_displacement`.
