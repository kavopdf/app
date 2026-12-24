# P2W Google Verify - Run Report

**24 Dec 2026 · stage `fix`**

This run measured the last outstanding document through Google and committed both result halves. The Google measurement is now complete for the whole corpus.

| | |
|:--|--:|
| corpus | 244 |
| measured through Google | 244 |
| scored | 244 |
| refused on page count | 0 |
| clean in Google | 28 |
| clean in LibreOffice | 74 |

**Clean count, from truthnow.py:** TRUTH clean 28 of 244, engine f909929be1cbc03c, measured 0 min ago (not stale).

**Stage:** `fix` - 216 documents still fail a check; next is to fix one class at a time. That is the fixer's stage, not this cron's, so the measuring pass stops here.

## Top failing checks (Google)

| check | docs |
|---|---:|
| `18\_displacement` | 208 |
| `59\_shape\_anchor` | 75 |
| `04\_chars\_missing` | 61 |
| `17\_matched\_runs` | 57 |
| `60\_text\_column\_right\_edge` | 55 |

## Capability table (both renderers)

Both halves are 244 of 244 on the tree engine f909929be1cbc03c. Where they disagree most:

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18\_displacement` | 148 | 208 |
| `04\_chars\_missing` | 9 | 61 |
| `45\_char\_accuracy` | 2 | 45 |
| `17\_matched\_runs` | 18 | 57 |
| `23\_line\_pitch` | 17 | 53 |
