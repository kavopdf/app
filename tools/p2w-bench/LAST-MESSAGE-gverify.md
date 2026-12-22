# P2W Google Verify - Run Report

**22 Dec 2026 · 05:35 IST · stage fix**

The Google measurement is complete. All 244 corpus documents now have a Google result, so this cron's
measuring work is finished and the slot stops there: `fix` is the fixer's stage, not this one.

| measured | |
|:--|--:|
| corpus | **244** |
| scored through Google | **244** |
| refused on page count | **0** |
| fail at least one check | **223** |
| clean in Google | **21** |
| clean in LibreOffice | **70** |

This run added the last three documents (`305_vaccination_certificate`, `311_fir_police_form`,
`table-across-page-break-repeated-header`), each collected with its LibreOffice twin in the same pass.
The LibreOffice side is current on the engine in the tree: `--lo-stale` found no stale document, and
`--matrix` reads LibreOffice on it for 244 of 244 pairs against Google on it for 244 of 244.

## Top five failing checks

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **217** | 146 |
| `59\_shape\_anchor` | **78** | 50 |
| `04\_chars\_missing` | **61** | 9 |
| `23\_line\_pitch` | **60** | 16 |
| `60\_text\_column\_right\_edge` | **56** | 35 |

The capability table is regenerated and committed with the results; its only change this run was
the `59\_shape\_anchor` count, which the table now carries.

## What is next

`stage.py` reads **fix**: 223 documents still fail a check, and the fixer takes one class at a time.
This cron has nothing left to measure, so it stops here rather than touching the engine.
