Google verify - run report

The Google side is complete: 244 of 244 documents now carry a Google result, and both halves sit on the engine in the tree. `stage.py` moved from `measure-google` to `classify`, so the capability table was written and committed, and this run stops there.

| measurement | count |
|---|---:|
| measured through Google | 244 |
| scored | 221 |
| refused - page count | 23 |
| pass every check | 13 |
| fail at least one | 208 |

Top failing checks in Google, from `gverify.py --report`:

| check | documents |
|---|---:|
| `18\_displacement` | 195 |
| `23\_line\_pitch` | 102 |
| `59\_shape\_anchor` | 72 |
| `04\_chars\_missing` | 53 |
| `60\_text\_column\_right\_edge` | 46 |

The pair, from `gverify.py --matrix` on 221 documents with both renders: LibreOffice 66 pass every check offered, Google 13. Every check Google fails and LibreOffice passes is a construct LibreOffice honours and Google does not. The table is committed as `benchmarks/GOOGLE-VS-LIBREOFFICE.md`, and the LibreOffice half is complete too - 244 of 244 on the same engine.

Next stage, from `stage.py`: classify 208 failing documents - the table is older than the results. That is the classifier cron's work, not this one's.
