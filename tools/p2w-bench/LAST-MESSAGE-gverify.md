# gverify — classify stage

The capability table was stale: it carried an engine older than the tree. Regenerated it with `classify_google.py` against the committed Google and LibreOffice results and committed it. `stage.py` now reads **fix**, which is not this cron's stage, so this run stops here.

| | |
|---|---:|
| documents verified | 244 |
| pass every check offered | 13 |
| fail at least one check | 203 |
| refused on page count | 28 |
| scored | 216 |

Top classes by documents costed:

| class | Google fails | LibreOffice fails |
|---|---:|---:|
| `18_displacement` | 190 | 116 |
| `23_line_pitch` | 98 | 14 |
| `59_shape_anchor` | 69 | 44 |
| `04_chars_missing` | 51 | 6 |
| `60_text_column_right_edge` | 44 | 23 |
| `45_char_accuracy` | 37 | 1 |

Both halves are measured on the engine in the tree: Google 244 of 244, LibreOffice 244 of 244. Google passes 13 of 216 documents; LibreOffice passes 64 of 216.

Next: the fixer takes `18_displacement`, 190 documents.
