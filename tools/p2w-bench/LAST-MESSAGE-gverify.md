# P2W Google Verify - Run Report

**28 Dec 2026 · 12:33 IST · stage fix**

> 244 of 244 measured in Google (244 scored, 0 refused on page count). Google passes every check on 30 of the 244 scored; LibreOffice on 75 of the 244 pairs measured on the same engine.

**not my stage - fix.** `stage.py` reads the stage as fix, which belongs to the fixer cron, so this run measured nothing through Google, wrote no result and changed no engine code.

Clean count, quoted from `truthnow.py`: **clean 30 of 244 · engine 2adf93eb9e144e04 · CURRENT** - newest measurement is 439 min old; every row is current against the engine in the tree.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **79 of 244** |
## Measured

| | |
|:--|--:|
| scored | **244** |
| refused on page count | **0** |
| clean in Google | **30** |
| of those, clean against the full current set | **30** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **75** of 244 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **206** | 148 |
| `04\_chars\_missing` | **61** | 10 |
| `45\_char\_accuracy` | **45** | 2 |
| `23\_line\_pitch` | **52** | 17 |
| `17\_matched\_runs` | **51** | 16 |
| `13\_text\_colours` | **33** | 0 |
| `59\_shape\_anchor` | **75** | 49 |
| `44\_header\_footer` | **29** | 12 |

The first row is the class to take: `18\_displacement`, 206 documents in Google against 148 in LibreOffice.

## Stage and what is next

stage **fix** · measured 244 through Google (244 scored, 0 refused) · 214 documents still fail a check.
Next: fix one class at a time; 214 documents still fail a check. Not a measure-google slot, so the run stops here.
