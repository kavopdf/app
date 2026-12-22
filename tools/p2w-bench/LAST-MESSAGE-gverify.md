# Google verification — the corpus is fully measured

**244 of 244 documents now carry a Google result.** The last 3 were measured this run, so the Google leg is complete and the stage has moved on from `measure-google`.

| | |
|---|---:|
| corpus | 244 documents |
| measured through Google | 244 of 244 |
| scored | 244 |
| refused (page count) | 0 |
| pass every check offered | 21 |
| fail at least one check | 223 |
| LibreOffice pairs passing | 70 of 244 |
| Google pairs passing | 21 of 244 |

Both halves sit on the engine in the tree, 244 of 244 pairs each, so the two columns are the same source measured twice and the difference is the renderer.

## What fails, and who is stricter

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 147 | 217 |
| `59_shape_anchor` | 50 | 78 |
| `04_chars_missing` | 9 | 61 |
| `23_line_pitch` | 17 | 60 |
| `60_text_column_right_edge` | 36 | 56 |
| `17_matched_runs` | 18 | 53 |

Google is the stricter renderer on 21 checks; LibreOffice on 5; 13 checks the two agree on. The two constructs LibreOffice honours and Google drops outright are `31_pages_lost_their_text` (1 document) and `34b_span_colour_match` (1 document).

## Stage

`stage.py` reports **fix** (changed from measure-google): 244 documents measured, 223 still fail a check, next is to fix one class at a time.

**Not my stage — fix.** The measurement this cron owns is finished; the results are committed under `benchmarks/gverify/` and `benchmarks/gverify-lo/`, and the fixer cron takes it from here.
