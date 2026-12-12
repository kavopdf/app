**gverify — the Google side is complete, and both halves are on one engine**

244 documents verified through Google, 13 pass every check, 211 fail at least one, 20 refused on page count. Both halves now carry the engine in the tree: google 244 of 244, libreoffice 244 of 244.

The capability table, regenerated: 224 documents have both renders. LibreOffice passes 66 of 224, Google 13 of 224.

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 122 | 198 |
| `23_line_pitch` | 14 | 104 |
| `59_shape_anchor` | 45 | 74 |
| `04_chars_missing` | 6 | 53 |
| `60_text_column_right_edge` | 25 | 48 |

Every one of those is a construct LibreOffice honours and Google drops, which is the pair the fixer needs and the reason the LibreOffice backlog was cleared in the same slot.

Stage: fix. Next: fix one class at a time; 211 documents still fail a check. Not my stage after that.

Committed: `benchmarks/gverify/`, `benchmarks/gverify-lo/`, `benchmarks/GOOGLE-VS-LIBREOFFICE.md`.
