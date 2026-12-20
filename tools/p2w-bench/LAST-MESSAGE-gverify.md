**gverify - Google measurement is complete: 244 of 244**

This slot finished the last two documents of the corpus through Google Docs
(`305_vaccination_certificate`, `311_fir_police_form`). Both were scored, neither was refused.

| | |
|---|---:|
| corpus documents | 244 |
| measured through Google | 244 |
| scored | 244 |
| refused (page count) | 0 |
| pass every check | 13 |
| fail at least one check | 231 |

LibreOffice is complete too: 244 of 244 measured, 0 refused, and 62 of 244 pass every check
against Google's 13.

**The checks that cost the most documents** (Google fails / LibreOffice fails):

| check | Google | LibreOffice |
|---|---:|---:|
| `18\_displacement` | 217 | 147 |
| `59\_shape\_anchor` | 78 | 50 |
| `04\_chars\_missing` | 61 | 9 |
| `23\_line\_pitch` | 61 | 17 |
| `60\_text\_column\_right\_edge` | 57 | 36 |
| `17\_matched\_runs` | 53 | 18 |
| `45\_char\_accuracy` | 45 | 2 |

`18_displacement` alone is 217 of the 231 failing documents, and it is the widest gap between the
two renderers in the table.

**Stage: fix.** The evidence moved `measure-google` to `fix` the moment the last two landed, so
this cron's work here is done. Next is the fixer's: fix one class at a time, 231 documents still
fail a check.

Results are committed in `benchmarks/gverify/` and `benchmarks/gverify-lo/`.
