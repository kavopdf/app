**Stage `classify` — the LibreOffice half is now on the same engine as the Google half, and the capability table is committed.**

`stage.py` puts this run in `classify`: the Google measurement is complete at 244 of 244 and the table was older than the results. So this run did the one thing `classify` still owes — `gverify.py --lo-stale` until nothing was stale, then `--matrix`, then commit.

**Both renderers, same engine**

| | before this run | now |
|---|---:|---:|
| pairs on the tree engine | 0 of 54 | 54 of 54 |

The tree engine is `a0b1b9d305c45a43`. Every one of the 54 scored documents now carries a LibreOffice result measured on it, so every row of the table is a pair and not two engines read as one.

**Where the corpus stands**

| | count |
|---|---:|
| documents in the corpus | 244 |
| measured through Google | 244 |
| scored | 54 |
| refused, page count did not match | 190 |
| fail at least one check | 54 |
| pass every check offered | 0 |

LibreOffice passes every check offered on 25 of the 54 scored documents. Google passes every check offered on 0 of them. A refusal is still not a pass.

**Top five failing checks in Google** (documents, of 54)

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18\_displacement` | 6 | 45 |
| `23\_line\_pitch` | 0 | 33 |
| `04\_chars\_missing` | 1 | 20 |
| `17\_matched\_runs` | 2 | 19 |
| `13\_text\_colours` | 8 | 18 |

Five checks Google fails and LibreOffice does not: `23\_line\_pitch` 33 documents, `25\_invisible\_text` 8, `10\_font\_sizes` 6, `31\_pages\_lost\_their\_text` 1, `38\_list\_markers` 1. Those are constructs LibreOffice honours and Google drops, and they are the fixer's list.

**One tool defect found and fixed, no engine code touched**

The regenerated table printed `measured on : 8f71d2d3e9039904` above `Google on the tree engine : 54 of 54 pairs` — a header calling a fresh table stale. The `measured on` line counted every result on disk, and a `page_count_refused` result is not a row of the table: the 190 refusals carry the engine that was in the tree when Google refused each one. The counter now iterates the rows. `measured on` and `tree now` agree. Recorded in `BLOCKERS.md`; no check, verdict or engine source changed.

**Next**

The table is committed for the classifier cron. This run stops here — it does not classify and does not fix.
