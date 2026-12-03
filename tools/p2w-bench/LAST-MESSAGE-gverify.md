# Google verify - run report

**Stage was `classify`. The class table was older than the Google results, so this run regenerated it and stopped. The stage is now `fix`.** No document was measured this run, and no engine code was touched.

## What the evidence said

| | |
|---|---:|
| corpus | 244 documents |
| measured through Google | 244 |
| scored | 236 |
| refused (page count) | 8 |
| pass every check offered | 54 |
| fail at least one check | 182 |

The capability table itself was already current: `gverify.py --matrix` output is byte-identical to the committed `benchmarks/GOOGLE-VS-LIBREOFFICE.md`, so there was nothing to rewrite there. What was stale was `benchmarks/DEFECT-CLASSES-GOOGLE.md` - the file `classpick.py` and `round.py` read - so that is what `classify_google.py` rebuilt from the 244 committed pairs and what was committed.

## The pair, by renderer

| | LibreOffice | Google Docs |
|---|---:|---:|
| pass every check offered | 94 | 54 |
| pairs on the engine in the tree | 235 | 236 |

Both halves are on engine `e2e92d44fae74de4`. Google is stricter on nearly every check that separates them, which is the whole point of measuring through the renderer the users open.

## The checks that cost the most documents in Google

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 95 | 122 |
| `04_chars_missing` | 7 | 67 |
| `60_text_column_right_edge` | 23 | 58 |
| `59_shape_anchor` | 41 | 54 |
| `45_char_accuracy` | 10 | 48 |
| `47_margins` | 28 | 41 |
| `17_matched_runs` | 7 | 41 |
| `13_text_colours` | 1 | 32 |

## Constructs only one renderer honours

LibreOffice honours and Google drops: `32_stroke_lines` (4 documents), `61_blank_not_filled` (2), `31_pages_lost_their_text` (1).
Google honours and LibreOffice drops: `14_filled_shapes` (4).

## Next

The stage is `fix`. One class at a time, smallest first, one construct per measurement. The class table now ranks by the Google gap, so `classpick.py` aims at a corpus that exists rather than yesterday's.
