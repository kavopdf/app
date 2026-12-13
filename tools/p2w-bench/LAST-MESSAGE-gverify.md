**gverify — stage `classify`: LibreOffice backlog cleared, capability table regenerated and pushed**

Both halves now sit on one engine, `a8562a56bb5e7cb3`. `--report` reads google 244 of 244 and libreoffice 244 of 244; the matrix reads 228 of 228 pairs on the tree engine in both columns, up from 0 pairs when this run started. Every row in the table now names a construct rather than a stale conversion.

**Where the corpus stands**

| | number |
|---|---:|
| documents verified through Google | 244 |
| pass every check offered | 13 |
| fail at least one check | 215 |
| refused on page count (not a pass) | 16 |

**What Google drops, by check**

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18\_displacement` | 126 | 202 |
| `23\_line\_pitch` | 14 | 108 |
| `59\_shape\_anchor` | 46 | 74 |
| `04\_chars\_missing` | 6 | 53 |
| `60\_text\_column\_right\_edge` | 25 | 48 |
| `17\_matched\_runs` | 12 | 45 |
| `13\_text\_colours` | 9 | 41 |

Of the 228 documents both renderers can score, LibreOffice passes 66 and Google 13. Google is the stricter column on every check above, which is the flowing-text model showing up where the users see it.

**Stage**

`stage.py` says `classify`, next: classify 215 failing documents. That is not this cron's stage after this run — the table is written and committed, and the classifier cron takes it from here.

Commit `43d90ee72`.
