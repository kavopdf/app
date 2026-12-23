# P2W Google Verify - Run Report

**23 Dec 2026 · 14:40 IST · stage fix**

> The Google pass is finished: every document in the corpus now has a Google result measured on the engine in the tree. The stage has moved from measure-google to fix, which is the fixer cron's stage, so this run stops at the table.

**Clean count, as `truthnow.py` prints it:** clean 27 of 244, engine 64b0ff96fafdab9b, measured 0 min ago.

| | |
|:--|--:|
| corpus documents | **244** |
| measured through Google | **244** |
| scored | **244** |
| refused on page count | **0** |
| clean in Google | **27** |
| clean in LibreOffice | **70** |
| still failing a check | **217** |

## What this run did

It measured the last documents that had no Google result: staged each one, converted it in the Drive folder set aside for Google Docs, exported Google's own PDF, and collected the verdicts. Both halves were written, so Google and LibreOffice now cover the same corpus on the same engine. Nothing in the engine was touched.

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **208** | 148 |
| `59\_shape\_anchor` | **75** | 50 |
| `04\_chars\_missing` | **61** | 9 |
| `17\_matched\_runs` | **57** | 18 |
| `60\_text\_column\_right\_edge` | **55** | 36 |
| `23\_line\_pitch` | **53** | 17 |
| `45\_char\_accuracy` | **45** | 1 |
| `13\_text\_colours` | **34** | 1 |

The first row is the class to take: `18\_displacement`, 208 documents in Google against 148 in LibreOffice.

## Next

not my stage - fix. The fixer cron takes one construct at a time from this table; this run changes no engine code and claims no fixer slot.
