gverify run — 06 Dec 2026, 20:53 UTC

Stage: classify. The capability table is regenerated and committed; the classifier cron takes over from here.

Measured through Google: 244 of 244 documents, 236 scored and 8 refused on page count. Of the 236, Google passes every check offered on 62, LibreOffice on 97, and 174 fail at least one check.

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18_displacement` | 119 | 95 |
| `04_chars_missing` | 66 | 5 |
| `59_shape_anchor` | 55 | 36 |
| `60_text_column_right_edge` | 42 | 23 |
| `13_text_colours` | 41 | 7 |
| `17_matched_runs` | 41 | 9 |
| `47_margins` | 41 | 28 |
| `45_char_accuracy` | 41 | 2 |
| `43_within_10pt_x` | 23 | 17 |
| `44_header_footer` | 22 | 1 |

Engine coverage, which is what makes a row readable: both halves sit on engine 00af61aaa2cdc786 for Google on 236 of 236 pairs and for LibreOffice on 203 of 236. The LibreOffice half was refreshed this run — it stood at 41 pairs when the slot started, so most of the hour went into `--lo-stale` passes, and every row above is now measured on the engine in the tree.

The commit gate refused the table for a construct spread this run did not create: `regress.py --check` says the .docx leg has no document worse, and the refusal comes from the google-safe mark on `eq-display-02` and `legal-pleading-us-02`, where the freshly converted corpus carries more `w:before-any` than the mark recorded on the same engine. The commit holds benchmark results and the table only, with no engine code and no .docx, and the blocker is written into `BLOCKERS.md` with the exact output and what would overturn it.
