**Google verification — the corpus is now measured on both renderers**

244 of 244 documents carry a Google result: 244 scored, 0 refused on page count. The LibreOffice half was the backlog and it is closed — LibreOffice is now 244 of 244 on the engine in the tree, so every document finally has the pair that names a construct.

| | documents |
|---|---:|
| measured through Google | 244 |
| pass every check offered | 21 |
| fail at least one check | 223 |
| refused (page count) | 0 |
| Google, current on this engine | 244 of 244 |
| LibreOffice, current on this engine | 244 of 244 |

The five checks that cost the most documents, and what LibreOffice does with the same construct:

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18_displacement` | 217 | 147 |
| `59_shape_anchor` | 77 | 50 |
| `04_chars_missing` | 61 | 9 |
| `23_line_pitch` | 60 | 17 |
| `60_text_column_right_edge` | 56 | 36 |

Every one of the five is stricter in Google, and the gap on `04_chars_missing` (61 against 9) and `23_line_pitch` (60 against 17) is the same story the brief already records: Google drops what the engine emits as absolute placement and keeps the flow.

The capability table `benchmarks/GOOGLE-VS-LIBREOFFICE.md` was regenerated from the complete pair set and committed with the results.

**Stage: fix.** Not my stage — measuring is finished, and 223 documents still fail a check. The classifier and the fixer take it from here; the class to start with is `18_displacement`.
