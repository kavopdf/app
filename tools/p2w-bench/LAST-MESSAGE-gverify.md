# Gverify - measurement finished, table current, stage classify

The Google side is complete on the engine in the tree, and the capability table already matches it.
This slot had no measuring left to do.

## Where the corpus stands

| | |
|---|---:|
| Corpus | 244 |
| Measured through Google | 244 |
| Scored | 231 |
| Refused, page count did not match | 13 |
| Pass every check offered | 13 |
| Fail at least one check | 218 |

Both halves carry engine `514ec5c664d0e998`: Google 244 of 244, LibreOffice 244 of 244. `--lo-stale`
found 0 stale results, so there is no LibreOffice backlog behind the Google column.

## Capability table - `benchmarks/GOOGLE-VS-LIBREOFFICE.md`

Regenerated from `gverify.py --matrix` and byte-identical to the committed copy, so this run committed
nothing: the table is not stale, it was already rebuilt after the last Google result landed.

| | |
|---|---:|
| LibreOffice passes every check | 66 of 231 |
| Google passes every check | 13 of 231 |

Top failing checks, documents each:

| check | Google | LibreOffice |
|---|---:|---:|
| `18_displacement` | 205 | 129 |
| `23_line_pitch` | 109 | 14 |
| `59_shape_anchor` | 75 | 47 |
| `04_chars_missing` | 55 | 6 |
| `60_text_column_right_edge` | 49 | 25 |

## What is next

`stage.py` reads `classify` for one reason: `benchmarks/DEFECT-CLASSES-GOOGLE.md` was last committed
before the last Google result, so the class table owes a row for each of the 218 failing documents.
That is the classifier cron's work. No engine change, nothing deleted, no document re-measured.
