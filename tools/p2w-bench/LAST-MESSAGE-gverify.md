**gverify — stage `classify`: capability table regenerated and committed**

Stage is `classify`. The Google side is complete: 214 documents, 214 measured, 206 scored, 8 refused on page count, 49 pass every check offered, 157 fail at least one.

Both halves sit on the engine in the tree, `a05b20eb05fe0fc8` — Google on 206 of 206 pairs, LibreOffice on 206 of 206 — so there was nothing left to measure this run.

**The pair, same 206 documents:**

| renderer | pass every check |
|---|---:|
| LibreOffice | 86 |
| Google Docs | 49 |

**Checks where Google is stricter — documents failing, LibreOffice vs Google:**

| check | LO | Google |
|---|---:|---:|
| `18\_displacement` | 89 | 108 |
| `60\_text\_column\_right\_edge` | 18 | 59 |
| `04\_chars\_missing` | 2 | 54 |
| `59\_shape\_anchor` | 39 | 50 |
| `45\_char\_accuracy` | 2 | 33 |
| `13\_text\_colours` | 1 | 32 |
| `17\_matched\_runs` | 5 | 30 |
| `47\_margins` | 15 | 27 |
| `44\_header\_footer` | 0 | 19 |
| `26\_text\_overlap` | 3 | 19 |
| `27\_text\_off\_page` | 2 | 17 |
| `43\_within\_10pt\_x` | 7 | 13 |

**Constructs LibreOffice honours and Google drops:** `44\_header\_footer` 19 documents, `10\_font\_sizes` 6, `46\_text\_crossing\_rule` 6, `23\_line\_pitch` 4, `32\_stroke\_lines` 4, `31\_pages\_lost\_their\_text` 1, `42\_justification\_edges` 1. **The reverse direction:** `14\_filled\_shapes`, 3 documents.

**Done this run:** regenerated `benchmarks/GOOGLE-VS-LIBREOFFICE.md` from `gverify.py --matrix` and committed it. The committed copy had drifted from the results it summarises. No engine code touched.

**Next:** the classifier cron groups the 157 failing documents into `DEFECT-CLASSES-GOOGLE.md`, which is what moves the stage to `fix`. Not my stage after that.
