# gverify — Google measurement, 1 Dec 2026

**Stage: `classify`.** The Google side is complete: 214 verified, 206 scored, 8 refused (page count).
154 documents fail at least one check, 52 pass every check offered. This cron's measuring work is
finished; the table is written and the classifier cron takes over.

## What this run did

One document was left without a Google result. `302_radiology_report` was staged, uploaded, converted
to a Google Doc in folder `1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij`, exported, and collected. It scores
clean apart from `53\_embedded\_faces`. The LibreOffice half was already present, so no backlog work was
needed. `benchmarks/gverify/`, `benchmarks/gverify-lo/` and the capability table are committed and pushed.

## Google failures by check — top of the list

| check | Google fails |
|---|---:|
| `18_displacement` | 107 |
| `04_chars_missing` | 54 |
| `59_shape_anchor` | 49 |
| `60_text_column_right_edge` | 47 |
| `13_text_colours` | 32 |
| `45_char_accuracy` | 32 |
| `47_margins` | 26 |
| `17_matched_runs` | 26 |

## The capability table

Both renderers measured on engine `2d7332b40254490c`, 206 of 206 pairs on each side.

| | pass every check |
|---|---:|
| LibreOffice | 88 of 206 |
| Google Docs | 52 of 206 |

Checks LibreOffice passes and Google fails — each is a construct LibreOffice honours and Google drops:

| check | documents |
|---|---:|
| `44_header_footer` | 19 |
| `46_text_crossing_rule` | 11 |
| `10_font_sizes` | 6 |
| `23_line_pitch` | 4 |
| `32_stroke_lines` | 4 |
| `31_pages_lost_their_text` | 1 |
| `42_justification_edges` | 1 |

The one check that runs the other way: `14_filled_shapes`, Google 0, LibreOffice 3.

## Next

`stage.py` says `classify`: 154 failing documents and the table is older than the results. That is the
classifier cron's slot. No engine code was touched by this run.
