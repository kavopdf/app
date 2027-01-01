# P2W Google Verify - Run Report

**1 Jan 2027 · 15:25 IST · stage fix**

> 244 of 244 measured in Google (244 scored, 0 refused on page count). Google passes every check on 47 of the 244 scored; LibreOffice on 81 of the 244 pairs measured on the same engine.

**not my stage - fix.** `stage.py` reads the stage as fix, which belongs to the fixer cron, so this run measured nothing through Google, wrote no result and changed no engine code. The Google side is already complete: 244 of 244 measured, 244 scored, 0 refused on page count.

Clean count, quoted from `truthnow.py`: **clean 47 of 244 · engine 84eaae32edcc7944 · CURRENT** - measured 252 min ago; every row is current against the engine in the tree by `gverify._record_current()`.

## Measured

| | |
|:--|--:|
| scored | **244** |
| refused on page count | **0** |
| clean in Google | **47** |
| clean in LibreOffice (proxy, not the renderer the user opens) | **81** |
| current against the engine in the tree | google 244 of 244, libreoffice 244 of 244 |
| carrying the engine stamp itself | google 2 of 244 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `04\_chars\_missing` | **61** | 10 |
| `18\_displacement` | **188** | 139 |
| `45\_char\_accuracy` | **45** | 2 |
| `17\_matched\_runs` | **50** | 17 |
| `13\_text\_colours` | **32** | 0 |
| `59\_shape\_anchor` | **73** | 50 |
| `44\_header\_footer` | **29** | 12 |
| `23\_line\_pitch` | **32** | 16 |
| `60\_text\_column\_right\_edge` | **36** | 29 |
| `25\_invisible\_text` | **10** | 5 |

The first row is the class to take: `04\_chars\_missing`, 61 documents in Google against 10 in LibreOffice.
