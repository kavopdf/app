# gverify — Google measurement finished

The corpus is measured through Google end to end. The run took the remaining documents in three
batches, committing each one, and had time to spare at the end — so the next run can start from
`classify` rather than from a partial measurement.

| what | count |
|---|---:|
| corpus documents | 244 |
| measured through Google | 244 |
| scored | 54 |
| refused (page count) | 190 |
| pass every check offered | 0 |

A refused document is not a pass: the 190 are counted separately, and each keeps its export on disk
so the extra page can be inspected.

## Which check costs the most documents

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18_displacement` | 45 | 3 |
| `23_line_pitch` | 32 | 0 |
| `04_chars_missing` | 20 | 1 |
| `17_matched_runs` | 19 | 2 |
| `13_text_colours` | 18 | 8 |
| `45_char_accuracy` | 16 | 1 |
| `60_text_column_right_edge` | 15 | 4 |
| `44_header_footer` | 14 | 1 |
| `47_margins` | 13 | 8 |
| `59_shape_anchor` | 11 | 1 |
| `05_chars_extra` | 11 | 10 |

`23_line_pitch`, `25_invisible_text` and `10_font_sizes` are constructs LibreOffice honours and
Google does not — every one of those documents is a LibreOffice pass that the reader's renderer
fails.

## The capability table

`benchmarks/GOOGLE-VS-LIBREOFFICE.md` is regenerated from the committed results and committed with
them. Both halves of it were measured on the engine in the tree, so the comparison is not across
engines:

| renderer | pass every check offered |
|---|---:|
| LibreOffice | 27 of 54 |
| Google Docs | 0 of 54 |

## Stage

    stage   : classify
    next    : classify 54 failing documents

The class table is the classifier cron's work, not this one's — this cron measured, wrote the table
the fixer reads, and stopped there. No engine code was touched.
