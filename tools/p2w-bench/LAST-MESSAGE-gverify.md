# gverify - every document measured through both renderers

**Stage: fix.** This run opened on `measure-google`, measured the one document still outstanding, and the evidence now says `fix` - so the measuring side of this corpus is complete and the fixer takes over.

| what | count |
|---|---:|
| corpus documents | 244 |
| measured through Google | 244 |
| scored | 244 |
| refused (page count) | 0 |
| pass every check offered | 27 |
| fail at least one check | 217 |

Both halves now sit on the engine in the tree (64b0ff96fafdab9b): Google 244 of 244 pairs, LibreOffice 244 of 244 pairs. `--lo-stale` found 0 of 0 stale, so the LibreOffice half is not behind.

This run added 1 document, `very-long-single-column-table`, which had a result from an older engine. It scores 45/47 on both renderers and fails `18_displacement` and `44_header_footer` on each.

Where the renderers stand on the same corpus:

| renderer | pairs passing every check |
|---|---:|
| LibreOffice | 70 of 244 |
| Google Docs | 27 of 244 |

The five checks costing the most documents:

| check | docs failing |
|---|---:|
| `18_displacement` | 208 |
| `59_shape_anchor` | 75 |
| `04_chars_missing` | 61 |
| `17_matched_runs` | 57 |
| `60_text_column_right_edge` | 55 |

Next: `fix` - not this cron's stage. `benchmarks/GOOGLE-VS-LIBREOFFICE.md` is regenerated and identical to the committed table, and the engine is untouched.
