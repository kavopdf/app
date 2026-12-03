**Stage: `classify`** - the Google measurement is complete, so this run regenerated the capability table and committed it.

244 documents measured through Google: 236 scored, 8 refused on page count. 60 pass every check offered, 176 fail at least one.

**What this run changed.** The LibreOffice half was one document short: a single pair still carried a LibreOffice result from an older engine, so the two halves were not both on the engine in the tree. That document was reconverted on engine `e2e92d44fae74de4` and re-measured. Both halves now read 236 of 236 pairs.

Top five failing checks, Google side:

| check | documents |
|---|---:|
| `18_displacement` | 122 |
| `04_chars_missing` | 67 |
| `60_text_column_right_edge` | 58 |
| `59_shape_anchor` | 54 |
| `45_char_accuracy` | 42 |

Pass every check offered: LibreOffice 94 of 236, Google 60 of 236.

**Next:** the classifier cron groups the 176 failing documents into classes. This cron stops here - it does not classify and does not touch engine code.
