**gverify — the Google side is complete**

Stage: **classify** (changed from measure-google). 214 of 214 corpus documents now carry a Google result — 206 scored, 8 refused on page count. `--plan` prints `0 to go`. The measurement pass is finished; this cron's last deliverable is the capability table, and it is written.

**Google alone, 214 measured**

- 52 pass every check offered
- 154 fail at least one

Top five failing checks, by documents failing:

| check | docs |
|---|---:|
| `18\_displacement` | 107 |
| `04\_chars\_missing` | 54 |
| `59\_shape\_anchor` | 49 |
| `60\_text\_column\_right\_edge` | 48 |
| `13\_text\_colours` | 32 |

**Both renderers, 206 documents**

| renderer | pass every check offered |
|---|---:|
| LibreOffice | 88 of 206 |
| Google Docs | 52 of 206 |

Both halves are on the engine in the tree for 206 of 206 pairs, so every pair is a same-engine comparison and the table is safe to act on.

**The capability table** is committed at `benchmarks/GOOGLE-VS-LIBREOFFICE.md`. Where Google is strictly worse, the construct that carries it:

| check | LibreOffice | Google |
|---|---:|---:|
| `04\_chars\_missing` | 2 | 54 |
| `60\_text\_column\_right\_edge` | 15 | 48 |
| `13\_text\_colours` | 1 | 32 |
| `45\_char\_accuracy` | 1 | 32 |
| `44\_header\_footer` | 0 | 19 |
| `46\_text\_crossing\_rule` | 0 | 11 |

`14\_filled\_shapes` is the one check that runs the other way — LibreOffice fails it on 3 documents, Google on 0.

This is my last act on this pass: classify and fix belong to the other crons. Engine code untouched.
