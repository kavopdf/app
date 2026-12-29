# P2W Google Verify - Run Report

**29 Dec 2026 · 20:28 IST · stage fix**

**not my stage - fix.** `stage.py` reads the stage as fix, which belongs to the fixer cron, so this run measured nothing through Google, wrote no result and changed no engine code. The Google side is already complete: 244 of 244 measured, 244 scored, 0 refused on page count.

Clean count, quoted from `truthnow.py`: **clean 36 of 244 · engine b473a827dfc723e7 · CURRENT** - every row is current against the engine in the tree. `gverify.py --report` adds the detail: CLEAN on google 0 measured on THIS engine + 36 carried from older engines = 36.

## Measured

| | |
|:--|--:|
| corpus | 244 documents |
| measured through Google | 244 |
| scored | 244 |
| refused (page count) | 0 |
| clean in Google | **36** |
| passing every check offered in LibreOffice | 77 of 244 |
| failing at least one check | 208 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **200** | 144 |
| `04\_chars\_missing` | **61** | 10 |
| `45\_char\_accuracy` | **45** | 2 |
| `17\_matched\_runs` | **51** | 17 |
| `23\_line\_pitch` | **49** | 17 |
| `13\_text\_colours` | **32** | 0 |
| `59\_shape\_anchor` | **74** | 49 |
| `44\_header\_footer` | **29** | 12 |

The first row is the class to take: `18\_displacement`, 200 documents in Google against 144 in LibreOffice.

Next, from `stage.py`: fix one class at a time; 208 documents still fail a check. That is the fixer's slot, not this one. Nothing committed by this run except this message.
