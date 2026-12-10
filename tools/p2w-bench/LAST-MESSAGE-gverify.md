**gverify** — measuring is finished, the stage is `classify`

Both renderers are complete on the engine in the tree (6e8d25367905235e): Google 244 of 244, LibreOffice 244 of 244. There is nothing left to upload or measure.

| | count |
|---|---:|
| verified through Google | 244 |
| scored (page count agreed) | 187 |
| refused (page count) | 57 |
| pass every check offered | 10 |
| fail at least one check | 177 |

Refused documents are counted separately, not as passes.

**Which check costs the most documents**

| check | docs |
|---|---:|
| `18\_displacement` | 166 |
| `23\_line\_pitch` | 75 |
| `59\_shape\_anchor` | 54 |
| `04\_chars\_missing` | 44 |
| `60\_text\_column\_right\_edge` | 39 |
| `17\_matched\_runs` | 38 |
| `13\_text\_colours` | 36 |
| `45\_char\_accuracy` | 31 |
| `47\_margins` | 30 |
| `44\_header\_footer` | 26 |

**The capability table, both renderers, 187 documents**

| renderer | pass every check offered |
|---|---:|
| LibreOffice | 50 of 187 |
| Google Docs | 10 of 187 |

`benchmarks/GOOGLE-VS-LIBREOFFICE.md` is regenerated and matches the committed copy exactly, so this run committed no change to it. Google is stricter on `18\_displacement` (166 against 104) and `23\_line\_pitch` (75 against 13); LibreOffice is stricter on `01\_page\_count`, `55\_orientation\_mix`, `14\_filled\_shapes`, `32\_stroke\_lines` and `34a\_span\_size\_match`.

**Next:** `classify` — 177 failing documents, and the class table is older than the results. That is the classifier cron's slot, not this one. No engine code was touched.
