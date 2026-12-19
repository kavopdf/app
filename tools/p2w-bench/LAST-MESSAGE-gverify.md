# gverify - the Google side is complete

**Measured: 244 of 244 through Google Docs, 0 refused.** This run took the last document,
`very-long-single-column-table`, through upload, convert, export and `--collect`. Both halves now
stand on the tree engine `76ea28c21e01ef34`: Google 244 of 244 pairs, LibreOffice 244 of 244 pairs,
and `--lo-stale` reports 0 stale left to re-measure. Nothing is pending on either renderer.

**Stage: classify.** 231 documents fail at least one check; 13 pass every check offered. The next
action belongs to the classifier: `DEFECT-CLASSES-GOOGLE.md` is older than the results commit, so
`stage.py` holds at classify until the :40 cron rewrites it. This run regenerated
`benchmarks/GOOGLE-VS-LIBREOFFICE.md` from the committed JSON, committed both result sets, and stops
there.

## The table - where the two renderers disagree

LibreOffice passes every check on 62 of 244; Google Docs passes every check on 13 of 244.

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 147 | 217 |
| `59_shape_anchor` | 50 | 78 |
| `04_chars_missing` | 9 | 61 |
| `23_line_pitch` | 17 | 61 |
| `60_text_column_right_edge` | 36 | 57 |
| `17_matched_runs` | 18 | 53 |
| `47_margins` | 40 | 46 |
| `45_char_accuracy` | 2 | 45 |
| `13_text_colours` | 9 | 41 |
| `44_header_footer` | 12 | 31 |

Every check in that list is one LibreOffice honours and Google does not - absolute placement in a
flowing-text format. The full pair, all checks, is in `benchmarks/GOOGLE-VS-LIBREOFFICE.md`.

Refusals: 0 on Google, 0 on LibreOffice. No document was counted as a pass for being refused.
