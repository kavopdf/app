**gverify — Google measurement pass**

Stage moved from `classify` to `fix`. The Google side is complete: 244 verified through Google, 236 scored, 8 refused on page count. This run added no new Google measurement; it regenerated the class table from the 244 committed pairs and committed it.

| | documents |
|---|---:|
| verified through Google | 244 |
| pass every check | 54 |
| fail at least one | 182 |
| refused (page count) | 8 |

Top five failing checks in Google:

| check | documents |
|---|---:|
| `18_displacement` | 122 |
| `04_chars_missing` | 67 |
| `60_text_column_right_edge` | 58 |
| `59_shape_anchor` | 54 |
| `45_char_accuracy` | 48 |

The pair, same renderers on the same documents: LibreOffice 94 of 236 pass every check, Google 54 of 236. Google covers 236 of 236 pairs on the engine in the tree, LibreOffice 235 of 236.

Next: fix one class at a time; 182 documents still fail a check.
