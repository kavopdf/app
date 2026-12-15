# gverify - stage `classify`, capability table regenerated

Stage is `classify`. Both halves of every document now sit on the engine in the tree
(1f222952ba07cfbe): Google 244 of 244, LibreOffice 244 of 244. `--lo-stale` found 0 stale
LibreOffice results, so nothing was left behind on the other renderer. I regenerated the
capability table, committed `benchmarks/` and pushed. Stopped there - I do not classify or fix.

## Where the measurement stands

| | documents |
|---|---:|
| measured through Google | 244 |
| scored | 230 |
| refused (page count) | 14 |
| pass every check offered | 13 |
| fail at least one check | 217 |

A refused document is not a pass; it is counted on its own row above.

## The capability table - `benchmarks/GOOGLE-VS-LIBREOFFICE.md`

Same source PDF, same instrument, only the renderer differs, 230 documents:

| renderer | pass every check |
|---|---:|
| LibreOffice | 68 |
| Google Docs | 13 |

## Which checks cost the most documents

| check | Google fails |
|---|---:|
| `18_displacement` | 204 |
| `23_line_pitch` | 109 |
| `59_shape_anchor` | 75 |
| `04_chars_missing` | 54 |
| `60_text_column_right_edge` | 49 |

Every row here is Google failing a check LibreOffice largely honours - the construct is in the
.docx and Google drops it. That table is what the fixer reads.

## Next

`classify` 217 failing documents - the class table is older than the results it summarises.
That is the classifier cron's slot, not this one.
