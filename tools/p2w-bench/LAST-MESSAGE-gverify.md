**not my stage - fix**

The Google measurement is complete, so this slot has nothing to measure. `stage.py` reports stage `fix`, `244` documents in the corpus, `244` measured through Google (`244` scored, `0` refused), `223` still failing a check, and next: *fix one class at a time*.

The documents outstanding at the start of this run were not missing measurements - they were missing the built `.docx` their stored records are stamped against. `gverify.py --plan` built them; the records then matched the bytes this tree emits, and the Google side closed to `244 of 244`.

Where the two renderers stand, both halves measured on the bytes this tree builds:

| | pass every check | documents |
|---|---:|---:|
| LibreOffice | 70 | 244 |
| Google Docs | 21 | 244 |

The checks where Google is stricter, from `gverify.py --matrix`:

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 147 | 217 |
| `59_shape_anchor` | 50 | 77 |
| `04_chars_missing` | 9 | 61 |
| `23_line_pitch` | 17 | 60 |
| `60_text_column_right_edge` | 36 | 56 |
| `17_matched_runs` | 18 | 53 |
| `47_margins` | 40 | 46 |
| `45_char_accuracy` | 2 | 45 |
| `13_text_colours` | 1 | 33 |
| `43_within_10pt_x` | 25 | 32 |

No engine code touched, nothing measured this slot, and no new result to commit - the store already carries `244` records for the tree's engine.
