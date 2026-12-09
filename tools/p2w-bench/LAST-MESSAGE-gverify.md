**Stage: `classify`** — the measurement side of this cron is finished, and the capability table is already current.

| | |
|---|---:|
| corpus | 244 documents |
| measured through Google | 244 |
| scored | 123 |
| refused (page count) | 121 |
| LibreOffice results on the tree engine | 244 |
| documents failing at least one check | 113 |

`gverify.py --matrix`, regenerated this run, is byte-identical to the committed `benchmarks/GOOGLE-VS-LIBREOFFICE.md`, so there was nothing new to write and nothing to commit.

**Where the two renderers disagree** — LibreOffice 55 of 123 pass every check offered, Google Docs 10 of 123:

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18\_displacement` | 35 | 102 |
| `23\_line\_pitch` | 7 | 42 |
| `04\_chars\_missing` | 4 | 34 |
| `17\_matched\_runs` | 10 | 34 |
| `60\_text\_column\_right\_edge` | 14 | 28 |
| `45\_char\_accuracy` | 1 | 28 |

`gverify.py --lo-stale` re-measured 0 of 0 stale: both halves already carry the engine in the tree (`0ef903d28c9bf6dd`), so there is no LibreOffice backlog.

**Next:** the classifier cron owns `classify` — grouping the 113 failing documents into `benchmarks/DEFECT-CLASSES-GOOGLE.md`. That table is older than the results, which is what keeps the stage here. This cron writes the capability table and stops; it does not classify and does not touch engine code.
