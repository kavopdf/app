# P2W Google Verify - Run Report

**31 Dec 2026 · 10:25 IST · stage fix**

> 244 of 244 measured in Google (244 scored, 0 refused on page count). Google passes every check on 44 of the 244 scored; LibreOffice on 77 of the 244 pairs measured on the same engine.

**not my stage - fix.** `stage.py` reads the stage as fix, which belongs to the fixer cron, so this run measured nothing through Google, wrote no result and changed no engine code. The Google side is already complete: 244 of 244 measured, 244 scored, 0 refused on page count.

Clean count, quoted from `truthnow.py`: **clean 44 of 244 · engine 9a9320bcf5d05b07 · CURRENT** - measured 43 min ago; every row is current against the engine in the tree by `gverify._record_current()`.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **79 of 244** |
## Measured

| | |
|:--|--:|
| scored | **244** |
| refused on page count | **0** |
| clean in Google | **44** |
| of those, clean against the full current set | **44** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **77** of 244 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `04\_chars\_missing` | **61** | 10 |
| `18\_displacement` | **191** | 144 |
| `45\_char\_accuracy` | **45** | 2 |
| `17\_matched\_runs` | **50** | 17 |
| `13\_text\_colours` | **32** | 0 |
| `59\_shape\_anchor` | **73** | 50 |
| `44\_header\_footer` | **29** | 12 |
| `23\_line\_pitch` | **33** | 17 |

The first row is the class to take: `04\_chars\_missing`, 61 documents in Google against 10 in LibreOffice.

