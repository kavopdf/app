# gverify - the Google side is complete, 244 of 244

**This run** measured the one document still without a Google result, `table-across-page-break-repeated-header`, collected it, and committed both halves of its result. The engine was not touched.

## Where the corpus stands

| | count |
|---|---:|
| documents verified | 244 |
| pass every check offered | 21 |
| fail at least one | 223 |
| refused (page count) | 0 |

Both halves are current against the engine in the tree: Google 244 of 244, LibreOffice 244 of 244.

## Stage

`stage.py` now reads **fix** - 223 documents still fail a check. `measure-google` is done, so this cron stops here. The table below is the fixer's input, not this run's.

## Where the two renderers disagree

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 147 | 217 |
| `59_shape_anchor` | 50 | 78 |
| `04_chars_missing` | 9 | 61 |
| `23_line_pitch` | 17 | 60 |
| `60_text_column_right_edge` | 36 | 56 |
| `17_matched_runs` | 18 | 53 |
| `47_margins` | 40 | 46 |
| `45_char_accuracy` | 2 | 45 |

Documents passing every check offered: LibreOffice 70 of 244, Google 21 of 244. Every one of the checks above is stricter in Google, which is the renderer the users open.
