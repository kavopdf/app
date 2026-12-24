# P2W Google Verify — run report

**24 Dec 2026 · stage: fix** — the Google measurement is complete, and measure-google is no longer this cron's stage.

> 244 of 244 documents measured through Google on engine f909929be1cbc03c: 243 scored, 1 refused on page count. This run measured the last documents in the plan — 2 scored, 1 refused.

| | |
|:--|--:|
| documents measured through Google | 244 |
| scored | 243 |
| refused (page count) | 1 |
| pass every check offered, Google | 28 |
| fail at least one check | 215 |
| pass every check offered, LibreOffice, same engine | 75 |
| Google results carrying the engine stamp itself | 212 of 244 |

The clean count, from the tool that owns it:

    truthnow.py: clean 29 of 244, engine f909929be1cbc03c, measured 0 min ago

## What this run did

The plan was the last documents without a current Google result. Each was staged, converted to a Google Doc, exported to PDF and collected; the LibreOffice half was measured in the same collect. `gst-invoice-horizontal-rules-only` and `script-gujarati-04` scored; `305_vaccination_certificate` was refused — Google rendered it to 2 pages where the source has 1 — and a refusal is not a pass.

## Checks failing most in Google (gverify.py --report)

| check | Google fails | LibreOffice fails |
|:--|--:|--:|
| `18\_displacement` | 207 | 147 |
| `59\_shape\_anchor` | 75 | 50 |
| `04\_chars\_missing` | 60 | 9 |
| `17\_matched\_runs` | 55 | 17 |
| `60\_text\_column\_right\_edge` | 55 | 34 |
| `23\_line\_pitch` | 53 | 17 |
| `45\_char\_accuracy` | 44 | 2 |
| `47\_margins` | 43 | 39 |

## The capability table (gverify.py --matrix)

Both halves are measured on the bytes this tree builds: Google 243 of 243 pairs, LibreOffice 243 of 243 pairs. On the engine in the tree, LibreOffice passes every check offered on 75 of 243 pairs and Google on 28 of 243.

## Next

stage.py: **fix** — fix one class at a time; 215 documents still fail a check.
