**gverify — nothing left to measure; the capability table is already current**

Both halves of the corpus are complete on the engine in the tree, 7cef7b3b4a2da27c: 244 of 244 documents carry a Google result and 244 of 244 carry a LibreOffice result. So this slot measured nothing — there is no backlog on either side to fill, and `--lo-stale` confirms it by planning 0 of 0 documents to re-measure.

I regenerated the capability table from the committed results into `benchmarks/GOOGLE-VS-LIBREOFFICE.md` and it came out byte-identical to the committed copy, so there was nothing to commit. Its top line stands: LibreOffice passes every check offered on 68 of the 235 scored pairs, Google on 13.

The corpus reads 235 scored, 9 refused on page count, 13 passing every check offered and 222 failing at least one. Refusals are 9 of 244 in Google against 0 of 244 in LibreOffice, and Stage A still says both must read 0 before any other row may be taken.

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18\_displacement` | 131 | 209 |
| `59\_shape\_anchor` | 47 | 73 |
| `23\_line\_pitch` | 14 | 60 |
| `04\_chars\_missing` | 6 | 55 |
| `60\_text\_column\_right\_edge` | 25 | 50 |

Every one of those fails in Google on more documents than in LibreOffice, which is the pair the fixer needs: the construct is honoured by one renderer and dropped by the other.

Stage is **classify**, and the reason is the class table, not the measurements — the Google results were committed after the last regeneration of `DEFECT-CLASSES-GOOGLE.md`. Grouping the 222 failing documents into classes is the classifier's work and the fixer's turn after that, so this cron stops here. No engine code was touched and nothing in Drive was deleted.
