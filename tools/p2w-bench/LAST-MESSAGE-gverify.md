# P2W Google Verify - Run Report

**23 Dec 2026 · 20:58 IST · stage fix**

> 244 of 244 measured in Google (244 scored, 0 refused on page count). Google passes every check on 28 of the 244 scored; LibreOffice on 74 of the 244 pairs measured on the same engine.

This run measured the last documents the Google side was missing, one Drive round trip each, and every one of them scored rather than refused. One row could not be written: the gate refuses a Google verdict that reads as a rise against a record taken on older bytes, so that document is named in BLOCKERS.md with its evidence instead of being typed into the store.

**Clean count, from truthnow.py (the only tool that owns it):** clean 0 of 244, engine ded5e02b6021dfbd, measured 3 min ago. NOT COUNTED 28 rows pass every check but were measured on another engine. STALE 28 rows carry a different engine. Do not quote this as the current count.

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
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **74** of 244 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **208** | 148 |
| `04\_chars\_missing` | **61** | 9 |
| `45\_char\_accuracy` | **45** | 1 |
| `17\_matched\_runs` | **57** | 18 |
| `23\_line\_pitch` | **53** | 17 |
| `13\_text\_colours` | **34** | 1 |
| `59\_shape\_anchor` | **75** | 51 |
| `60\_text\_column\_right\_edge` | **55** | 36 |

The first row is the class to take: `18\_displacement`, 208 documents in Google against 148 in LibreOffice.

