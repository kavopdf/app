**gverify — Google measurement complete, stage has moved to fix**

244 of 244 documents now carry a Google result (244 scored, 0 refused). This run added the last one, `very-long-single-column-table`, which scores Google 45/47 and LibreOffice 45/47, failing `18_displacement` and `44_header_footer` on both.

Both halves are on the engine in the tree, a252139c6eb989ca: Google 244 of 244 pairs, LibreOffice 244 of 244 pairs. The LibreOffice backlog is empty (0 of 0 stale). Committed and pushed as 86cc66b9f.

| | documents |
|---|---:|
| measured through Google | 244 |
| pass every check offered (Google) | 13 |
| fail at least one (Google) | 231 |
| pass every check offered (LibreOffice) | 62 |
| refused on page count | 0 |

Top five failing checks, Google side:

| check | docs |
|---|---:|
| `18\_displacement` | 217 |
| `59\_shape\_anchor` | 77 |
| `04\_chars\_missing` | 61 |
| `23\_line\_pitch` | 60 |
| `60\_text\_column\_right\_edge` | 56 |

Stage is now **fix**, not mine — `not my stage - fix`. Nothing further measured this slot.
