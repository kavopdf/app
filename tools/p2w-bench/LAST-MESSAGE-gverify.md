**gverify - Google measurement complete**

The Google side is finished. This run measured the last document, `very-long-single-column-table`, so all 244 documents now carry a Google result against the engine in the tree (76ea28c21e01ef34). Both halves are on that engine: 244 of 244 pairs.

The stage moved from `measure-google` to `classify`. The capability table is written to `benchmarks/GOOGLE-VS-LIBREOFFICE.md` and committed, so this cron's measuring work is done and the classifier cron takes over.

| | count |
|---|---:|
| documents in the corpus | 244 |
| measured through Google | 244 |
| scored | 244 |
| refused (page count) | 0 |
| pass every check | 13 |
| fail at least one check | 231 |

**Both renderers, same source, same instrument**

| renderer | pass every check |
|---|---:|
| LibreOffice | 62 of 244 |
| Google Docs | 13 of 244 |

**The five checks Google fails most, with the LibreOffice partner number**

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 147 | 217 |
| `59_shape_anchor` | 50 | 78 |
| `04_chars_missing` | 9 | 61 |
| `23_line_pitch` | 17 | 61 |
| `60_text_column_right_edge` | 36 | 57 |

Every one of those five is a construct LibreOffice mostly honours and Google does not, and `18_displacement` alone accounts for 217 of the 244 documents.

Next: `stage.py` says classify - 231 failing documents, and the table is no longer older than the results.
