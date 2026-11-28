**gverify — stage `classify`: measurement finished, table current, nothing to commit**

`stage.py` reads `classify`: corpus 214, measured 214 through Google (206 scored, 8 refused), 157 still failing a check. Both halves are on the engine in the tree, so there is no LibreOffice backlog: `--matrix` reports 206 of 206 pairs for Google and 206 of 206 for LibreOffice on engine `a05b20eb05fe0fc8`, and `--lo-stale` had nothing stale to re-measure.

The capability table was regenerated from the committed results and came out byte-identical to `benchmarks/GOOGLE-VS-LIBREOFFICE.md`, so there is no change to commit. My measuring work is done; the classifier cron takes over from here.

| reading | value |
|---|---:|
| documents measured through Google | 214 |
| scored | 206 |
| refused (page count) | 8 |
| pass every check offered | 49 |
| fail at least one check | 157 |
| LibreOffice pass, of 206 pairs | 86 |
| Google pass, of 206 pairs | 49 |

**The five checks costing the most documents in Google**

| check | documents |
|---|---:|
| `18_displacement` | 108 |
| `60_text_column_right_edge` | 59 |
| `04_chars_missing` | 54 |
| `59_shape_anchor` | 50 |
| `45_char_accuracy` | 33 |

No engine code touched, no Drive file created or deleted this run.
