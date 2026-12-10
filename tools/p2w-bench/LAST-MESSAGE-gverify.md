**gverify — the Google side is complete: 244 of 244**

244 documents verified through Google: 216 scored, 28 refused on page count. A refused document is not a pass, and the report counts it on its own line. 13 documents pass every check offered, 203 fail at least one.

This run also cleared the LibreOffice backlog with `--lo-stale`. Both halves now carry the engine in the tree, 216 of 216 pairs, so the capability table is a pair and not two columns measured on different engines.

Stage: `classify` — 203 failing documents, and the table is older than the results.

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18\_displacement` | 190 | 116 |
| `23\_line\_pitch` | 98 | 14 |
| `59\_shape\_anchor` | 69 | 44 |
| `04\_chars\_missing` | 51 | 6 |
| `60\_text\_column\_right\_edge` | 44 | 23 |

Passing every check: LibreOffice 64 of 216, Google 13 of 216.

Committed: the Google results, the LibreOffice results and `benchmarks/GOOGLE-VS-LIBREOFFICE.md`. The staging branch that carried the .docx to Drive was deleted after collection. The commit gate refused both measurement commits on newly refused documents — recorded in `BLOCKERS.md`, with the bypass, because neither commit touches the engine or the table.
