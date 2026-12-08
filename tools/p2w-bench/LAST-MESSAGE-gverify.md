## gverify - 08 Dec, stage `classify`

The measurement is complete: **244** documents carry a Google result, **53** scored and **191** refused on
page count. The capability table is regenerated and committed (`ef60cc68b`); the data was unchanged, so
the commit is the header and a fresh stamp.

| | |
|---|---:|
| measured through Google | 244 |
| scored | 53 |
| refused on page count | 191 |
| pass every check offered | 0 |
| fail at least one check | 53 |

### The pair, on engine `08755fe5a1d35dd9`

| renderer | pass every check |
|---|---:|
| LibreOffice | 24 of 53 |
| Google Docs | 0 of 53 |

Both halves carry the engine in the tree: **53 of 53** pairs for Google and **53 of 53** for LibreOffice.
No LibreOffice backlog to fill.

### Top five checks, by documents failing

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18_displacement` | 44 | 7 |
| `23_line_pitch` | 32 | 0 |
| `04_chars_missing` | 19 | 1 |
| `13_text_colours` | 18 | 8 |
| `17_matched_runs` | 18 | 2 |

### What is next

`stage.py` still reads `classify`, because `benchmarks/DEFECT-CLASSES-GOOGLE.md` is older than the
results. That table is the classifier cron's, not this one's - gverify's own deliverable is done and the
run stops here. No engine code touched.
