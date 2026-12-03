# gverify — stage `classify`, capability table written and committed

**Stage.** `classify` — corpus 244 documents, 244 measured through Google (236 scored, 8 refused), 176 failing at least one check. The Google side is complete, so this run did no new measurement; its job was the table.

**What this run did.** Regenerated `benchmarks/GOOGLE-VS-LIBREOFFICE.md` from the committed JSON, re-measured the stale LibreOffice pair (`Prakashan_Print_Fidelity_Handbook`) onto engine `e2e92d44fae74de4`, and committed both.

**The pair.** LibreOffice 94 of 236 pass every check offered; Google Docs 60 of 236. Both halves carry the engine in the tree for 236 of 236 Google and 235 of 236 LibreOffice. The missing pair is `416_many_tiny_pages`, whose .docx the corpus conversion does not produce, so it cannot be re-rendered — the matrix header says so and its rows are read against the pairs that are on one engine.

**Top failing checks:**

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 95 | 122 |
| `04_chars_missing` | 7 | 67 |
| `60_text_column_right_edge` | 23 | 58 |
| `59_shape_anchor` | 41 | 54 |
| `45_char_accuracy` | 10 | 42 |

**Push.** The first attempts were refused while GitHub access was temporarily unavailable; the rebase and push then landed, so the table and both LibreOffice results are committed on `main`.

**Next.** The classifier cron takes the 176 failing documents and the table; this cron's measuring work is done until the corpus changes.
