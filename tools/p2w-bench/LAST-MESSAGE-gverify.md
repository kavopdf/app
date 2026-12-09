**gverify — stage `measure-google`.** 66 of 244 documents now carry a Google result on the engine in the tree (8b03cf425af2d7f3): 11 scored, 55 refused on page count, 0 pass every check offered. Next action: measure 20 more through Google.

This run took its whole planned batch — staged, uploaded, converted to Docs, exported, collected — and committed it to `benchmarks/gverify/`. Refusals are recorded as refusals, never as passes.

**Top failing checks**

| check | documents Google fails |
|---|---:|
| `18\_displacement` | 10 |
| `23\_line\_pitch` | 9 |
| `04\_chars\_missing` | 6 |
| `45\_char\_accuracy` | 6 |
| `17\_matched\_runs` | 5 |

Also at 5 documents: `44\_header\_footer`, `25\_invisible\_text`, `60\_text\_column\_right\_edge`.

**Both halves.** LibreOffice is complete on the tree engine: 244 of 244 documents, and `--lo-stale` found 0 stale. 178 records in the store still sit on an older engine (ok 43, page_count_refused 135) and are queued for re-measure.

**Capability table.** Not due at this stage. It currently reads 54 documents and is stale — measured on 8ed6314ca0c29f8c against tree 8b03cf425af2d7f3, with Google on the tree engine 11 of 54 pairs.
