# P2W Google Verify - Run Report

**30 Dec 2026 · 11:32 IST · stage fix**

**not my stage - fix.** `stage.py` reads the stage as fix, which belongs to the fixer cron, so this run measured nothing through Google, wrote no result and changed no engine code. The Google side is already complete: 244 of 244 measured, 244 scored, 0 refused on page count.

Clean count, quoted from `truthnow.py`: **clean 39 of 244 · engine 5ff76e96bfc1f1db · CURRENT** - measured 357 min ago; every row is current against the engine in the tree by `gverify._record_current()`. `gverify.py --report` adds the detail: CLEAN on google 0 measured on THIS engine + 39 carried from older engines = 39.

## Measured

| | |
|:--|--:|
| corpus | 244 documents |
| measured through Google | 244 |
| scored | 244 |
| refused (page count) | 0 |
| clean in Google | **39** |
| failing at least one check | 205 |
| LibreOffice pairs on the engine in the tree | 0 of 244 |

The LibreOffice half is on an older engine: 0 of 244 pairs are on the engine in the tree, and the 244 pairs are counted only in the across-all row, where 76 of 244 pass every check offered in LibreOffice. That column describes the .docx an older engine wrote, so it cannot be read against the Google column.

## Checks Google fails

| check | Google fails |
|:--|--:|
| `18\_displacement` | **196** |
| `59\_shape\_anchor` | **73** |
| `04\_chars\_missing` | **61** |
| `17\_matched\_runs` | **51** |
| `45\_char\_accuracy` | **45** |
| `47\_margins` | **36** |
| `60\_text\_column\_right\_edge` | **36** |
| `23\_line\_pitch` | **34** |
| `13\_text\_colours` | **32** |
| `44\_header\_footer` | **29** |

Next, from `stage.py`: fix one class at a time; 205 documents still fail a check. That is the fixer's slot, not this one. Nothing committed by this run except this message.
