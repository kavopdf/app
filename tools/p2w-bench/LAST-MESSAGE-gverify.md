## gverify — classify stage

`stage.py` read `classify` at the start of this run, and that is my stage. `classify_google.py`
regenerated `benchmarks/DEFECT-CLASSES-GOOGLE.md` from `benchmarks/gverify/` and
`benchmarks/gverify-lo/`, and it is committed. Its own `--check` now exits clean. `stage.py` then
reads `fix`, which belongs to the fixer cron, so this run stops here.

The regenerated table is materially the same as the one it replaced: the last commit to touch the
results only re-measured the five page-count refusals and did not change their verdict, so what moved
was the timestamp, not a row. `benchmarks/GOOGLE-VS-LIBREOFFICE.md` already matches `--matrix` line
for line and was not rewritten.

### The corpus, as the tools count it

| quantity | number | tool |
|---|---:|---|
| corpus | 244 | stage.py |
| measured through Google | 244 | stage.py |
| scored | 239 | stage.py |
| refused (page count) | 5 | stage.py |
| pass every check offered | 13 | gverify.py --report |
| fail at least one check | 226 | gverify.py --report |

### The capability table — the pair that names a construct

`gverify.py --matrix`, over the 239 documents both renderers scored:

| renderer | pass every check offered |
|---|---:|
| LibreOffice | 68 of 239 |
| Google Docs | 13 of 239 |

Checks where Google is stricter, LibreOffice fails first, Google second:

| check | LibreOffice | Google |
|---|---:|---:|
| `18_displacement` | 135 | 213 |
| `59_shape_anchor` | 47 | 76 |
| `23_line_pitch` | 14 | 61 |
| `04_chars_missing` | 6 | 57 |
| `60_text_column_right_edge` | 25 | 50 |
| `17_matched_runs` | 11 | 48 |
| `45_char_accuracy` | 1 | 41 |
| `13_text_colours` | 9 | 41 |

Constructs LibreOffice honours and Google does not: `51_field_values` on 2 documents,
`31_pages_lost_their_text` on 1, `34b_span_colour_match` on 1. The other direction is smaller:
`14_filled_shapes` on 4 and `34a_span_size_match` on 2, where Google is the one that keeps them.

### What is next

Not mine. The stage is `fix`: one class at a time, 226 documents still fail a check.
