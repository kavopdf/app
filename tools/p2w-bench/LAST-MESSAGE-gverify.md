**gverify — stage `classify`**

The Google measurement is complete: 244 of 244 documents measured, 236 scored, 8 refused on page count. 67 pass every check offered; 169 fail at least one. The capability table is regenerated from the committed results and pushed.

**Google, the five checks that cost the most documents**

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18_displacement` | 119 | 95 |
| `04_chars_missing` | 67 | 7 |
| `59_shape_anchor` | 54 | 41 |
| `60_text_column_right_edge` | 42 | 23 |
| `47_margins` | 41 | 28 |

**Both renderers, same engine `ffc0602ac3221d26`**

LibreOffice passes 98 of 236, Google 67 of 236. Engine coverage is 236 of 236 pairs for Google and 192 of 236 for LibreOffice, so the table states its own limit: read a row as a construct Google drops only over the 192 pairs where both halves are on the engine in the tree.

**What this run did**

Filled the LibreOffice backlog with `--lo-stale`: 3 stale documents re-measured, 0 left stale. Committed `benchmarks/gverify-lo/` and `benchmarks/GOOGLE-VS-LIBREOFFICE.md`.

**Next**

`classify` — the classifier cron groups the 169 failing documents into classes. No engine code touched.
