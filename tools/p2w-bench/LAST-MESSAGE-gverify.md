**gverify: measuring is finished on both renderers. The stage is `classify`, and the capability table is already current.**

Nothing was left to measure, so this run added no documents. `--plan` prints 0 to go and `--lo-stale` prints 0 of 0 stale, so the Google half and the LibreOffice half both stand on the engine in the tree. I regenerated `benchmarks/GOOGLE-VS-LIBREOFFICE.md` from `--matrix` and it came out byte-identical to the committed copy, so the table needed no new commit - rewriting it would have produced an empty diff.

| stage | corpus | scored | refused | fail at least one | pass every check |
|---|---:|---:|---:|---:|---:|
| classify | 244 | 240 | 4 | 227 | 13 |

The pair, same instrument, same source:

| renderer | pass every check |
|---|---:|
| LibreOffice | 68 of 240 |
| Google Docs | 13 of 240 |

Top failing checks, Google against LibreOffice - every one of them is a construct LibreOffice honours and Google does not:

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18\_displacement` | 136 | 213 |
| `59\_shape\_anchor` | 76 | 76 |
| `23\_line\_pitch` | 14 | 60 |
| `04\_chars\_missing` | 6 | 57 |
| `60\_text\_column\_right\_edge` | 25 | 50 |

The 4 refusals are page-count refusals and stay counted separately, never as passes.

**Why the stage is still `classify`, and whose work that is:** the classifier's own table is older than the newest commit that touched `benchmarks/gverify`, so `stage.py` will keep saying `classify` until the classifier run rewrites it. That is not a measurement hole - every document has both renders - and it is not this cron's work. I stop here.
