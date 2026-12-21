**gverify 21 Dec — Google side complete, 244 of 244**

| | |
|---|---:|
| corpus documents | 244 |
| measured through Google | 244 |
| scored | 244 |
| refused (page count) | 0 |
| pass every check offered | 21 |
| fail at least one check | 223 |

`gverify.py --report` and `stage.py` agree: the Google half has no document left to measure, and the LibreOffice half is on the same engine (`52aee07e3fb0f26f`, both halves 244 of 244 pairs), so there was no LibreOffice backlog to fill this run.

**What this run added.** The last two documents: `table-across-page-break-repeated-header` and `very-long-single-column-table`. Both collected cleanly through Drive, no page-count refusal, and both were scored on the LibreOffice side by the same `--collect`.

* `table-across-page-break-repeated-header` — Google 44/47, LibreOffice 45/47; Google additionally fails `59\_shape\_anchor`.
* `very-long-single-column-table` — Google 45/47, LibreOffice 45/47; the two renderers agree on both failures, `18\_displacement` and `44\_header\_footer`.

**Top five failing checks (Google, documents):**

| check | docs |
|---|---:|
| `18\_displacement` | 217 |
| `59\_shape\_anchor` | 78 |
| `04\_chars\_missing` | 61 |
| `23\_line\_pitch` | 60 |
| `60\_text\_column\_right\_edge` | 56 |

**Stage and what is next.** `stage.py` now reads `fix` (it read `measure-google` when the run started). That is not this cron's stage, so measuring stops here. The capability table `benchmarks/GOOGLE-VS-LIBREOFFICE.md` was regenerated from the completed pair and committed with both result halves — it is the deliverable the fixer reads. The pipeline is due for the fixer, one class at a time, starting with `18\_displacement`, which costs 217 documents.
