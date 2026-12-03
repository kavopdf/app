**gverify — Google measurement complete**

`gverify.py --report`: 244 verified | 54 pass every check offered | 182 fail at least one | 8 refused (page count).

`stage.py`: stage `classify` (changed from measure-google) — corpus 244 documents, measured 244 through Google (236 scored, 8 refused), failing 182 documents. Next: classify 182 failing documents.

This run converted the corpus PDFs that had no .docx yet and then measured them, so the corpus and the measurement now agree at 244. Google has a result for all of them; the LibreOffice half is 207 of 236 pairs, the rest blocked by two documents soffice will not load.

Top failing checks, from `gverify.py --report`:

| check | documents |
|---|---:|
| `18\_displacement` | 122 |
| `04\_chars\_missing` | 67 |
| `60\_text\_column\_right\_edge` | 58 |
| `59\_shape\_anchor` | 54 |
| `45\_char\_accuracy` | 48 |

Capability table written to `benchmarks/GOOGLE-VS-LIBREOFFICE.md`, from `gverify.py --matrix`: LibreOffice 94 of 236 pass every check offered, Google Docs 54 of 236. Engine in the tree `e2e92d44fae74de4`; Google on it 236 of 236 pairs, LibreOffice on it 207 of 236 pairs.

Not my stage after the table: the classifier cron owns `classify`.
