# P2W Google Verify - Run Report

**24 Dec 2026 · stage `fix`**

This run closed the Google measurement: the last remaining documents were rendered through Google Docs, scored and committed with their LibreOffice halves. `stage.py` now reads `fix`, which is the fixer's stage - the measuring pass stops here.

| | |
|:--|--:|
| corpus | 244 |
| measured through Google | 244 |
| scored | 244 |
| refused on page count | 0 |
| clean in Google | 28 |
| clean in LibreOffice | 74 |

**Clean count, from truthnow.py:** TRUTH clean 28 of 244, engine f909929be1cbc03c, measured 4 min ago.

**Stage:** `fix` - 216 documents still fail a check; next is to fix one class at a time.

**Added this run:** 305\_vaccination\_certificate, 311\_fir\_police\_form, gst-invoice-horizontal-rules-only.

## Top failing checks (Google)

| check | docs |
|---|---:|
| `18\_displacement` | 208 |
| `59\_shape\_anchor` | 75 |
| `04\_chars\_missing` | 61 |
| `17\_matched\_runs` | 57 |
| `60\_text\_column\_right\_edge` | 55 |

## Capability table (both renderers)

Both halves are 244 of 244 pairs on the tree engine f909929be1cbc03c. Where they disagree most:

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18\_displacement` | 148 | 208 |
| `04\_chars\_missing` | 9 | 61 |
| `45\_char\_accuracy` | 2 | 45 |
| `17\_matched\_runs` | 18 | 57 |
| `23\_line\_pitch` | 17 | 53 |
