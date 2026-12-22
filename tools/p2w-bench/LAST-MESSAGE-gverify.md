**gverify — the Google side is complete: 244 of 244 measured**

| | |
|---|---:|
| corpus | 244 documents |
| measured through Google | 244 |
| scored | 244 |
| refused (page count) | 0 |

The whole corpus now carries a Google verdict on the engine in the tree, so `stage.py` reads **fix**, and
measure-google is no longer this cron's stage. Both renderers are on the same build: google 244 of 244,
libreoffice 244 of 244.

What this run added: the last outstanding document, `table-across-page-break-repeated-header`, whose stored
verdict described bytes the current build no longer emits. It was rebuilt, converted in Drive, exported,
and re-collected. Its page count matched the source, so it is a real measurement, not a refusal.

**Top five failing checks (Google), from `gverify.py --report`**

| check | Google fails |
|---|---:|
| `18\_displacement` | 217 docs |
| `59\_shape\_anchor` | 78 docs |
| `04\_chars\_missing` | 61 docs |
| `23\_line\_pitch` | 60 docs |
| `60\_text\_column\_right\_edge` | 56 docs |

**The pair, from `gverify.py --matrix`**

| renderer | pairs passing every check offered |
|---|---:|
| LibreOffice | 70 of 244 |
| Google Docs | 21 of 244 |

223 documents fail at least one check, and 21 pass everything. The gap between the two columns is the
construct list the fixer works from; `18\_displacement` alone costs 217 documents and is the largest single
lever.

Next, from `stage.py`: fix one class at a time, smallest first — that is the fixer's slot, not this one.
The capability table in `benchmarks/GOOGLE-VS-LIBREOFFICE.md` was regenerated and is byte-identical to the
committed copy, so it already describes this engine. Results are committed and pushed.
