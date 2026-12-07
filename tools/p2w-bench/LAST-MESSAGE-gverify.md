## gverify — the LibreOffice half of the matrix

**Stage: `fix`.** The Google side is complete and this cron's measuring stage is done; what happens next belongs to the fixer.

| measure | value |
|---|---|
| corpus | 244 documents |
| measured through Google | 244 (236 scored, 8 refused) |
| pass every check offered | 64 |
| fail at least one check | 172 |
| Google pairs on the engine in the tree | 236 of 236 |
| LibreOffice pairs on the engine in the tree | 189 of 236 |
| LibreOffice passes every check | 98 of 236 |
| Google passes every check | 64 of 236 |

**What this run did.** Re-measured the LibreOffice half on engine `fcd536d1c5423b13` with `gverify.py --lo-stale`, committed every result as it landed, and regenerated `benchmarks/GOOGLE-VS-LIBREOFFICE.md`. Both commits are pushed.

**Where the renderers disagree** — LibreOffice fails / Google fails:

| check | LibreOffice | Google |
|---|---:|---:|
| `18_displacement` | 95 | 119 |
| `04_chars_missing` | 5 | 66 |
| `59_shape_anchor` | 36 | 55 |
| `45_char_accuracy` | 2 | 42 |
| `60_text_column_right_edge` | 23 | 42 |
| `17_matched_runs` | 9 | 41 |
| `13_text_colours` | 6 | 40 |

**What is left.** The LibreOffice column is not yet complete: 189 of 236 pairs carry the engine in the tree, so the remaining rows still describe a `.docx` an older engine wrote. `gverify.py --lo-stale` is resumable and re-measures only what is stale; run it again before the fixer acts on the table.
