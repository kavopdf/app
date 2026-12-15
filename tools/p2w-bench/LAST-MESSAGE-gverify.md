# gverify — Google measurement complete

**Stage: `classify`.** Google now has a result for every corpus document: 244 of 244, 235 scored and 9 refused on page count. LibreOffice is complete on the same engine, 244 of 244, so every pair is measured on the engine in the tree and nothing is behind.

This run measured the last outstanding document, `two-tables-stacked-with-no-gap`, which carried a result from the older engine 514ec5c664d0e998 and was therefore stale rather than done. The capability table is regenerated and committed on engine 574f5e4b1eddaf85.

## The pair

| | documents |
|---|---:|
| pass every check offered | 13 |
| fail at least one check | 222 |
| refused (page count) | 9 |

## Which checks cost the most documents

| check | Google fails |
|---|---:|
| `18_displacement` | 209 |
| `59_shape_anchor` | 73 |
| `23_line_pitch` | 60 |
| `04_chars_missing` | 55 |
| `60_text_column_right_edge` | 50 |

## The matrix

`benchmarks/GOOGLE-VS-LIBREOFFICE.md` is on 235 documents: LibreOffice passes 68 of 235, Google passes 13 of 235. Both halves carry the engine in the tree, 235 of 235 pairs each way.

## Next

This cron's measuring work is finished. The table is committed and the classifier cron groups the 222 failing documents into classes next. Nothing here needs a fixer decision from me, and no engine code was touched.
