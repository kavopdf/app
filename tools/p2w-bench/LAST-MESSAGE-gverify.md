# P2W Google Verify - Run Report

**30 Dec 2026 · 21:30 IST · stage fix**

**not my stage - fix.** `stage.py` reads the stage as fix, which belongs to the fixer cron, so this run measured nothing through Google, wrote no result and changed no engine code. The Google side is already complete: 244 of 244 measured, 244 scored, 0 refused on page count.

Clean count, quoted from `truthnow.py`: **clean 40 of 244 · engine 617f6a1e08ffe11c · CURRENT** - measured 374 min ago; every row is current against the engine in the tree by `gverify._record_current()`. `gverify.py --report` adds the detail: CLEAN on google 1 measured on THIS engine + 39 carried from older engines = 40.

## Measured

| | |
|:--|--:|
| corpus | 244 documents |
| measured through Google | 244 |
| scored | 244 |
| refused (page count) | 0 |
| clean in Google | **40** |
| failing at least one check | 204 |
| LibreOffice pairs current on the engine in the tree | 238 of 244 |

The two halves are not on one engine: 6 of 244 pairs are not on the tree engine, so the LibreOffice column describes the .docx an older engine wrote and cannot be read against the Google column. 76 of 238 current pairs pass every check offered in LibreOffice.

## Checks Google fails

| check | Google fails |
|:--|--:|
| `18\_displacement` | **195** |
| `59\_shape\_anchor` | **73** |
| `04\_chars\_missing` | **61** |
| `17\_matched\_runs` | **51** |
| `45\_char\_accuracy` | **45** |
| `47\_margins` | **36** |
| `60\_text\_column\_right\_edge` | **36** |
| `23\_line\_pitch` | **34** |
| `13\_text\_colours` | **32** |
| `44\_header\_footer` | **29** |

Next, from `stage.py`: fix one class at a time; 204 documents still fail a check. That is the fixer's slot, not this one. Nothing committed by this run except this message.
