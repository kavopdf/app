**gverify — stage: classify. The measuring is finished and the table is current.**

Both halves are complete and both are on the engine in this tree: 240 of 240 pairs, LibreOffice 244 of 244 and Google 244 of 244 current. `--lo-stale` found 0 of 0 stale. Regenerating `benchmarks/GOOGLE-VS-LIBREOFFICE.md` produced bytes identical to the committed file, so this run added no measurement and made no empty commit.

| | count |
|---|---:|
| documents in the corpus | 244 |
| measured through Google | 244 |
| scored | 240 |
| refused (page count) | 4 |
| pass every check offered — Google | 13 |
| pass every check offered — LibreOffice | 68 |
| fail at least one check | 227 |
| pairs on the tree engine | 240 |

Top five failing checks, Google side:

| check | documents |
|---|---:|
| `18\_displacement` | 213 |
| `59\_shape\_anchor` | 76 |
| `23\_line\_pitch` | 60 |
| `04\_chars\_missing` | 57 |
| `60\_text\_column\_right\_edge` | 50 |

The four refusals stay refusals, never passes: `041122-Account\_Opening\_Form`, `Account\_Opening\_Form\_Fillable\_filled`, `Prakashan\_Print\_Fidelity\_Handbook`, `eq-matrix-05`.

Next is the classifier cron, not this one: `stage.py` reads `classify` because `benchmarks/DEFECT-CLASSES-GOOGLE.md` is older than the results. I did not classify, did not fix, and did not touch engine code.
