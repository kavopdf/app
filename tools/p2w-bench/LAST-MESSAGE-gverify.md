**gverify, stage `classify`: the Google measurement is complete, and nothing was measured this run because nothing needed to be.**

The store already holds a current verdict for every corpus document. The stage only said `measure-google` at the start because this pod had no built `.docx` to hash; once the corpus was built the same results read as complete. Numbers below are from `gverify.py --report`, `stage.py` and `gverify.py --matrix`.

| what | count |
|---|---:|
| corpus documents | 244 |
| measured through Google | 244 |
| scored | 235 |
| refused on page count | 9 |
| pass every check offered | 13 |
| fail at least one check | 222 |
| LibreOffice current on the tree engine | 244 |

8 of the 244 carry the engine stamp itself. The rest are current because their `word/document.xml` is the hash this build emits: the same document, not the same code. No re-measure was owed, so none was taken.

## Which check fails how many documents

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18\_displacement` | 209 | 131 |
| `59\_shape\_anchor` | 73 | 47 |
| `23\_line\_pitch` | 60 | 14 |
| `04\_chars\_missing` | 55 | 6 |
| `60\_text\_column\_right\_edge` | 50 | 25 |
| `17\_matched\_runs` | 46 | 11 |
| `13\_text\_colours` | 41 | 9 |
| `45\_char\_accuracy` | 40 | 1 |
| `47\_margins` | 36 | 29 |
| `44\_header\_footer` | 27 | 9 |
| `43\_within\_10pt\_x` | 22 | 17 |

## The capability table

`benchmarks/GOOGLE-VS-LIBREOFFICE.md` is committed and is byte-identical to what `--matrix` prints now: 235 documents, LibreOffice 68 of 235 pass every check, Google 13 of 235 pass every check, both halves 235 of 235 pairs current. It is generated, not written, and this run changed nothing in it.

Its header still carries `MOVED: this table is stale, re-run --matrix` above rows that are current, because the banner tests currency by engine hash while `_record_current()` now tests it by `word/document.xml`. That is a recorded tool defect in `BLOCKERS.md` from the earlier pass today, not a measurement, and this cron does not edit the instrument.

## What this run did, and what is next

Fetched the corpus (244 PDFs, 0 missing), installed the engine, and built 244 `.docx` on engine `19282927258e6ed6`. That build is what turned the stage from `measure-google` into `classify`, and it is now recorded in `BLOCKERS.md`: on a cold pod `stage.py` reads `measure-google` and `--plan` would hand out 60 documents that already carry a current verdict.

Next, and not this cron's slot: classify the 222 failing documents. The stage is `classify` and that is where this run stops.
