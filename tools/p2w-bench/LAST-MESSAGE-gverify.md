**gverify — Google measurement complete, 244 of 244**

The last document without a current Google result was `very-long-single-column-table`: its stored verdict carried the tree's engine stamp but a `docxml` hash the tree no longer emits, so it was re-measured rather than counted. It now reads GOOGLE 45/47 and LIBRE 45/47, failing `18_displacement` and `44_header_footer` on both renderers.

| what | number |
|---|---:|
| documents in corpus | 244 |
| measured through Google | 244 |
| scored | 244 |
| refused (page count) | 0 |
| pass every check offered | 13 |
| fail at least one | 231 |

Both halves are on the engine in the tree (76ea28c21e01ef34): Google 244 of 244, LibreOffice 244 of 244 pairs.

**Top failing checks in Google** — from `gverify.py --report`:

| check | documents |
|---|---:|
| `18_displacement` | 217 |
| `59_shape_anchor` | 78 |
| `04_chars_missing` | 61 |
| `23_line_pitch` | 61 |
| `60_text_column_right_edge` | 57 |

**Capability table** — `benchmarks/GOOGLE-VS-LIBREOFFICE.md` regenerated and committed. It is unchanged from the committed copy: same engine, same bytes. LibreOffice passes every check offered on 62 of 244; Google on 13 of 244.

**Stage**: `stage.py` now reads `classify` — the measurement half is finished and the table is older than the results. Writing the capability table was this slot's remaining job and it is committed. Classifying the 231 failing documents is the classifier cron's work, not this one's; nothing here touched engine code.
