**gverify — Google measurement is complete: 244 of 244**

This run closed the last two documents, `table-across-page-break-repeated-header` and
`very-long-single-column-table`. Both scored, neither refused: Google 45/47 each, LibreOffice 45/47
each, failing `18_displacement` and `44_header_footer` on both renderers — so neither is a
Google-specific defect.

| measure | count |
|---|---:|
| verified through Google | 244 |
| pass every check offered | 21 |
| fail at least one check | 223 |
| refused (page count) | 0 |

Both halves are on the tree engine `52aee07e3fb0f26f`: Google 244 of 244 pairs, LibreOffice 244 of
244. The LibreOffice backlog was already clear — `--lo-stale` found 0 of 0 stale, so no re-measure was
owed.

**Top failing checks**

| check | docs failing |
|---|---:|
| `18_displacement` | 217 |
| `59_shape_anchor` | 77 |
| `04_chars_missing` | 61 |
| `23_line_pitch` | 60 |
| `60_text_column_right_edge` | 56 |

**The pair, which is what a fixer acts on.** LibreOffice passes every check on 70 of 244 documents,
Google on 21 of 244. The widest gaps are the ones Google alone fails:

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 147 | 217 |
| `04_chars_missing` | 9 | 61 |
| `23_line_pitch` | 17 | 60 |
| `45_char_accuracy` | 2 | 45 |
| `17_matched_runs` | 18 | 53 |

**Stage: `fix`.** Not mine — the measurement is finished and `stage.py` has moved past
`measure-google`. I regenerated `benchmarks/GOOGLE-VS-LIBREOFFICE.md` against the completed results,
which corrected the `59_shape_anchor` count in Google against the completed results, and committed
it with both result stores (`benchmarks/gverify/`, `benchmarks/gverify-lo/`) in `6f61bc319`. Next action belongs to the
fixer: one class at a time, 223 documents still failing.

The staging branch `gverify-stage-2026-12-21` is left in place — nothing gets deleted.
