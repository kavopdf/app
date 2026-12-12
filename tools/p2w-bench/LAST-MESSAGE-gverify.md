# Google verify - run report

**Stage: classify.** This run measured its Google batch, and the store now holds every corpus document on the engine in the tree (`73963ce9cfcf57b9`) on both halves: google 244 of 244, libreoffice 244 of 244.

| what | count |
|---|---:|
| verified | 244 |
| pass every check offered | 13 |
| fail at least one | 210 |
| refused - page count did not match | 21 |
| scored | 223 |

**What is next:** classify 210 failing documents - the table is older than the results. Not this cron's stage after that.

## Where the two renderers disagree, same engine, 223 scored documents

LibreOffice passes 66 of 223. Google passes 13 of 223. The rows that name a construct Google drops:

| check | LibreOffice fails | Google fails | stricter |
|---|---:|---:|---|
| `23\_line\_pitch` | 14 | 104 | Google |
| `18\_displacement` | 121 | 197 | Google |
| `04\_chars\_missing` | 6 | 53 | Google |
| `45\_char\_accuracy` | 1 | 38 | Google |
| `17\_matched\_runs` | 11 | 44 | Google |
| `13\_text\_colours` | 9 | 41 | Google |
| `59\_shape\_anchor` | 45 | 73 | Google |
| `60\_text\_column\_right\_edge` | 24 | 47 | Google |

Google is stricter on every construct in that table; LibreOffice is stricter on `32\_stroke\_lines`, `14\_filled\_shapes` and `01\_page\_count`, where Google's renderer draws nothing to compare.
