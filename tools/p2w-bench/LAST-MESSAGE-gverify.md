# gverify - the Google side of the corpus is complete

This run started in `measure-google` and finished it. `stage.py` now reads **`fix`**, which is not
this cron's stage: the fixer takes it from here.

| what | number |
|---|---:|
| documents measured through Google | 244 of 244 |
| scored | 244 |
| refused (page count) | 0 |
| pass every check - Google Docs | 21 |
| pass every check - LibreOffice | 70 |
| fail at least one check | 223 |

Both halves are now on the engine in the tree: Google 244 of 244 pairs, LibreOffice 244 of 244 pairs.
The one document this run added was `table-across-page-break-repeated-header`; nothing was refused on
either renderer.

## Top failing checks, both renderers

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 147 | 217 |
| `59_shape_anchor` | 50 | 77 |
| `04_chars_missing` | 9 | 61 |
| `23_line_pitch` | 17 | 60 |
| `60_text_column_right_edge` | 36 | 56 |

Every check in that table is one Google fails more often than LibreOffice - a construct LibreOffice
honours and Google does not. The full 42-check table is `benchmarks/GOOGLE-VS-LIBREOFFICE.md`; the
committed results are `benchmarks/gverify/` and `benchmarks/gverify-lo/`, committed and pushed this run.

Engine code was not touched. The next action is the fixer's: one class, one measurement.
