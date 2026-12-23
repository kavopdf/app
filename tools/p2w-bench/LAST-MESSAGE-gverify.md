**Google measurement complete — 244 of 244, both renderers on the tree engine**

This run measured the one remaining document, `table-across-page-break-repeated-header`, through Google Docs (Google 44/47, LibreOffice 45/47 on it). `gverify.py --plan 0` now prints 244 of 244, 0 to go. The LibreOffice half had no backlog to clear: `--matrix` reports both halves at 244 of 244 pairs on engine `64b0ff96fafdab9b`.

| measure | value |
|---|---:|
| corpus | 244 |
| Google results | 244 |
| scored | 244 |
| refused (page count) | 0 |
| pass every check — Google | 27 |
| pass every check — LibreOffice | 70 |
| fail at least one check | 217 |

**Top five failing checks** (documents, Google side)

| check | docs |
|---|---:|
| 18\_displacement | 208 |
| 59\_shape\_anchor | 75 |
| 04\_chars\_missing | 61 |
| 17\_matched\_runs | 57 |
| 60\_text\_column\_right\_edge | 55 |

**Committed** `benchmarks/gverify/` and `benchmarks/gverify-lo/` (244 results each) plus the regenerated `benchmarks/GOOGLE-VS-LIBREOFFICE.md`, so the table now reads 27 rather than 26.

**Next stage: `fix` — not this cron's stage.** `stage.py` moved from `measure-google` to `fix` the moment the last result landed; 217 documents still fail a check and the fixer owns them, one class at a time. No engine code was touched.
