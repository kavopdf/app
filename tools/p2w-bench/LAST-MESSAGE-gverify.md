**gverify — stage `classify`, the capability table is current**

The evidence on disk says `classify`, so this run's only job was the table. I regenerated it and it is byte-identical to the committed copy: nothing to commit, and the measuring work stays finished.

| | |
|---|---:|
| corpus | 214 |
| measured through Google | 214 |
| scored | 206 |
| refused (page count) | 8 |
| fail at least one check | 158 |
| pass every check offered | 48 |

Both halves are on the engine in the tree (f4ce54f257d15f1c): Google 206 of 206 pairs, LibreOffice 206 of 206 pairs, and `--lo-stale` found 0 of 0 stale. Of the 206 documents both renderers can score, LibreOffice passes every check on 112 and Google on 48.

Top failing checks, Google side:

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 51 | 111 |
| `04_chars_missing` | 2 | 54 |
| `59_shape_anchor` | 16 | 51 |
| `60_text_column_right_edge` | 15 | 48 |
| `45_char_accuracy` | 2 | 33 |

Next is the classifier cron: 158 failing documents still need a class row, and `stage.py` keeps reading `classify` until `DEFECT-CLASSES-GOOGLE.md` is newer than the results. No engine code touched, no Drive writes.
