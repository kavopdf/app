**Stage: classify.** Corpus 244 documents; measured 244 through Google, of which 53 were scored and 191 refused on page count. 53 documents fail at least one check. Next: classify those 53.

## What this run changed

The capability table was two engines wearing one header: the Google column moved with every engine commit while the LibreOffice column stayed frozen at whichever engine first converted each document. It now reads as a pair. Both halves of all 53 Google-scored documents were measured on the engine in the tree, 08755fe5a1d35dd9, and `--matrix` reports 53 of 53 pairs on each side.

| renderer | pass every check offered |
|---|---:|
| LibreOffice | 24 of 53 |
| Google Docs | 0 of 53 |

## Failures by check, Google Docs

| check | documents |
|---|---:|
| `18_displacement` | 44 |
| `23_line_pitch` | 32 |
| `04_chars_missing` | 19 |
| `13_text_colours` | 18 |
| `17_matched_runs` | 18 |
| `45_char_accuracy` | 15 |
| `44_header_footer` | 14 |
| `60_text_column_right_edge` | 14 |
| `47_margins` | 13 |
| `05_chars_extra` | 13 |
| `59_shape_anchor` | 10 |

## Where the pair names a construct

These five checks Google fails and LibreOffice passes outright on the same documents - the LibreOffice column is 0 for each, so the construct is one LibreOffice honours and Google drops.

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `23_line_pitch` | 0 | 32 |
| `25_invisible_text` | 0 | 8 |
| `10_font_sizes` | 0 | 6 |
| `31_pages_lost_their_text` | 0 | 1 |
| `38_list_markers` | 0 | 1 |

The fixer's table is `benchmarks/GOOGLE-VS-LIBREOFFICE.md`, committed and pushed as eb1e652d.

## Two things the next run should know

The 191 refusals are not passes and are not scored - they contribute no row to the table, and the table says so in its own header rather than implying the pair covers the corpus.

The commit gate was red at HEAD before this run and is green now. Getting there needed the corpus re-converted on the engine in the tree, the whole corpus scored, and `RANKING.csv` republished before the docx stamp could be earned. The google-safe census was re-marked with a written reason, because re-converting the whole corpus moved per-document before-gap counts in both directions - up on some documents, down on others - which is a mark recorded over a mixed store, not a measurement of this engine's output.
