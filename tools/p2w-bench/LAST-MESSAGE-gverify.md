# P2W Google Verify - Run Report

**27 Dec 2026 · 14:32 IST · stage fix**

> 244 of 244 measured in Google (244 scored, 0 refused on page count). Google passes every check on 28 of the 244 scored; LibreOffice on 75 of the 244 pairs measured on the same engine.

**not my stage - fix.** `stage.py` reads the stage as fix, which belongs to the fixer cron, so this run measured nothing through Google, wrote no result and changed no engine code.

Clean count, quoted from `truthnow.py`: **clean 28 of 244 · engine dc5072e4a11656a6 · CURRENT** - every row is current against the engine in the tree.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **79 of 244** |
## Measured

| | |
|:--|--:|
| scored | **244** |
| refused on page count | **0** |
| clean in Google | **28** |
| of those, clean against the full current set | **28** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **75** of 244 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **208** | 148 |
| `04\_chars\_missing` | **61** | 10 |
| `45\_char\_accuracy` | **45** | 2 |
| `17\_matched\_runs` | **55** | 17 |
| `23\_line\_pitch` | **53** | 17 |
| `13\_text\_colours` | **33** | 0 |
| `59\_shape\_anchor` | **75** | 49 |
| `44\_header\_footer` | **29** | 12 |

The first row is the class to take: `18\_displacement`, 208 documents in Google against 148 in LibreOffice.

## Stage and what is next

stage **fix** · measured 244 through Google (244 scored, 0 refused) · 216 documents still fail a check.
Next: fix one class at a time; 216 documents still fail a check. Not a measure-google slot, so the run stops here.
