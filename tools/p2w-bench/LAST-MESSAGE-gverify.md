**gverify — 15 Dec, classify stage**

`stage.py` says **classify**: the Google measurement is complete and the class table is older than the
results (classes last committed 05:13, results 10:01). So the measuring is finished and the capability
table is this run's last deliverable. Nothing was classified and no engine code was touched.

| | |
|---|---:|
| documents in corpus | 244 |
| verified | 244 |
| pass every check offered | 13 |
| fail at least one | 222 |
| refused (page count), Google | 9 |
| refused (page count), LibreOffice | 5 |
| pairs scored on both renderers | 235 |
| pass every check, LibreOffice | 68 |
| pass every check, Google Docs | 13 |

Both halves are on the engine in the tree (574f5e4b1eddaf85): Google 244 of 244, LibreOffice 244 of 244,
and `--lo-stale 40` re-measured 0 of 0, so there is no LibreOffice backlog waiting.

**Where the renderers disagree** (documents failing each check, from `gverify.py --matrix`):

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18\_displacement` | 131 | 209 |
| `59\_shape\_anchor` | 48 | 73 |
| `23\_line\_pitch` | 15 | 60 |
| `04\_chars\_missing` | 6 | 55 |
| `60\_text\_column\_right\_edge` | 25 | 50 |
| `17\_matched\_runs` | 12 | 46 |
| `13\_text\_colours` | 9 | 41 |
| `45\_char\_accuracy` | 1 | 40 |
| `47\_margins` | 29 | 37 |
| `44\_header\_footer` | 9 | 27 |

The Google-side loss is placement and line breaking, not rules: `32\_stroke\_lines` reads LibreOffice 1,
Google 0, and `14\_filled\_shapes`, `01\_page\_count`, `55\_orientation\_mix` and `34a\_span\_size\_match`
all fail more documents in LibreOffice than in Google. That contradicts the brief's "start from
`32\_stroke\_lines`", so I recorded it in `BLOCKERS.md` with the numbers rather than acting on it — the
fixer owns that call.

Committed and pushed as `c28bf1fd3`: `benchmarks/GOOGLE-VS-LIBREOFFICE.md` regenerated, the BLOCKERS note,
and the stage recorded. Next is the classifier cron: group the 222 failing documents into classes.
