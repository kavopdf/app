# P2W Google Verify - Run Report

**20 Dec 2026 · stage moved from measure-google to fix**

The Google half is complete: 244 of 244 documents measured, 0 refused on page count. This run measured the last 17 documents in the corpus, and re-measured the 50 LibreOffice halves that were still on an older engine, so all 244 pairs now sit on the engine in the tree.

| | count |
|---|---:|
| scored in Google | 244 |
| refused on page count | 0 |
| fail at least one check | 223 |
| clean in Google | 21 |
| clean in LibreOffice | 70 |

## The checks where the two renderers disagree

| check | Google | LibreOffice |
|---|---:|--:|
| `18\_displacement` | 217 | 146 |
| `59\_shape\_anchor` | 78 | 50 |
| `04\_chars\_missing` | 61 | 9 |
| `23\_line\_pitch` | 60 | 16 |
| `60\_text\_column\_right\_edge` | 56 | 35 |

`18\_displacement` is the class to take first: 217 documents in Google against 146 in LibreOffice, so it is the largest gap the pair names.

## Next

`stage.py` now reads **fix** - not this cron's stage. The measurement is done; the fixer takes one class at a time from here.
