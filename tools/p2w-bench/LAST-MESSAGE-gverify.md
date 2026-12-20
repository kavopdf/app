# Google verification — measure-google finished, the corpus is complete

The stage at the start of this run was `measure-google` with 2 documents outstanding. Both are now
measured, so the Google side is closed: 244 of 244, 0 refused on page count.

## The last two documents

| document | Google | LibreOffice |
|---|---:|---:|
| `table-across-page-break-repeated-header` | 44/47 | 45/47 |
| `very-long-single-column-table` | 45/47 | 45/47 |

## Where the corpus stands

| measure | count |
|---|---:|
| verified through both renderers | 244 |
| pass every check offered | 21 |
| fail at least one check | 223 |
| refused (page count), google | 0 |

The capability table now covers the whole corpus: LibreOffice passes 70 of 244 documents, Google Docs
passes 21 of 244. Every pair was measured on the same engine, 52aee07e3fb0f26f.

## What the fixer should aim at

Failures by check, largest class first — fix the class, not the document:

| check | Google fails |
|---|---:|
| `18_displacement` | 217 |
| `59_shape_anchor` | 78 |
| `04_chars_missing` | 61 |
| `23_line_pitch` | 60 |
| `60_text_column_right_edge` | 56 |
| `17_matched_runs` | 53 |
| `47_margins` | 46 |
| `45_char_accuracy` | 45 |

## Stage after this run

`stage.py` now reads `fix`, changed from `measure-google`: 223 documents still fail a check. That is
not my stage — the fixer owns it. Results for both halves are committed and pushed.
