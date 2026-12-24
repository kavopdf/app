# P2W Google Verify — run report

**stage: fix** — the Google measurement is complete, and measure-google is no longer this cron's stage.

> 244 of 244 documents measured through Google on engine f909929be1cbc03c: 244 scored, 0 refused. Google passes every check offered on 28 of 244; LibreOffice on 74 of 244 pairs on the same engine.

| | |
|:--|--:|
| documents measured through Google | 244 |
| scored | 244 |
| refused (page count) | 0 |
| clean in Google (every check offered) | 28 |
| fail at least one check | 216 |
| clean in LibreOffice, same engine | 74 |
| Google results carrying the engine stamp itself | 212 of 244 |

This run re-measured the remaining documents, whose stored Google results did not describe the engine in the tree: staged, converted in Google Drive, exported, collected on both renderers and committed.

## Checks failing most in Google (gverify.py --report)

| check | Google fails | LibreOffice fails |
|:--|--:|--:|
| `18\_displacement` | 208 | 148 |
| `59\_shape\_anchor` | 75 | 51 |
| `04\_chars\_missing` | 61 | 9 |
| `17\_matched\_runs` | 57 | 18 |
| `60\_text\_column\_right\_edge` | 55 | 36 |
| `23\_line\_pitch` | 53 | 17 |
| `45\_char\_accuracy` | 45 | 2 |
| `47\_margins` | 44 | 40 |

## The capability table (gverify.py --matrix)

Both halves are measured on the bytes this tree builds: Google 244 of 244 pairs, LibreOffice 244 of 244 pairs. On the engine in the tree, LibreOffice passes every check offered on 74 of 244 pairs and Google on 28 of 244.

## Next

stage.py: **fix** — fix one class at a time; 216 documents still fail a check.
