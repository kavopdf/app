# gverify - the Google side is complete

The last two documents in the corpus were uploaded to Drive, converted to Google Docs, exported and
collected this run. `gverify.py --plan` now prints `0 to go`, and `stage.py` has moved off
`measure-google`.

| item | value |
|---|---:|
| corpus | 244 |
| measured through Google | 244 |
| scored | 244 |
| refused (page count) | 0 |
| pass every check offered | 13 |
| fail at least one check | 231 |

## Top five failing checks

| check | documents failing |
|---|---:|
| `18_displacement` | 217 |
| `59_shape_anchor` | 78 |
| `04_chars_missing` | 61 |
| `23_line_pitch` | 61 |
| `60_text_column_right_edge` | 57 |

## Both renderers, same corpus

| renderer | pass every check offered |
|---|---:|
| LibreOffice | 62 |
| Google Docs | 13 |

Both halves were measured on the bytes this tree builds: LibreOffice on 244 of 244 pairs, Google on
244 of 244 pairs. Nothing is stale, so `--lo-stale` had no work.

## Stage

`stage.py` now reads **fix**, and the next action it prints is the fixer's: fix one class at a time,
231 documents still fail a check. The capability table (`benchmarks/GOOGLE-VS-LIBREOFFICE.md`) already
carries this engine and these counts, so nothing in the matrix needed regenerating.

not my stage - fix
