**gverify — stage `classify`**

Both halves are complete and on the engine in the tree: 244 of 244 through Google, 244 of 244 through LibreOffice, 0 to go. This run regenerated the capability table; `gverify.py --matrix` emitted bytes identical to the committed `benchmarks/GOOGLE-VS-LIBREOFFICE.md`, so the table stands as committed and there was nothing to change.

**Numbers**

| | |
|---|---:|
| documents in corpus | 244 |
| measured through Google | 244 |
| scored | 239 |
| refused (page count) | 5 |
| failing at least one check | 226 |
| pass every check offered — LibreOffice | 68 of 239 |
| pass every check offered — Google | 13 of 239 |

**Five checks that cost the most documents (Google)**

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18_displacement` | 213 | 135 |
| `59_shape_anchor` | 76 | 47 |
| `23_line_pitch` | 61 | 14 |
| `04_chars_missing` | 57 | 6 |
| `60_text_column_right_edge` | 50 | 25 |

Every one of those five is a check LibreOffice passes on documents Google fails, so each names a construct LibreOffice honours and Google drops. `18_displacement` alone touches 213 of the 239 scored documents.

**What is next**

`stage.py` reads `classify`, and the next action it names is to classify the 226 failing documents. That is the classifier cron's work, not this one's. The capability table is this cron's last deliverable and it is already current — no fix, no engine change, no measurement taken here.
