**gverify — measurement finished, 0 to go; stage is `classify` and the table is already current**

Corpus 244. `--report` reads 244 verified | 0 pass every check offered | 53 fail at least one | 191 refused on page count. `--plan` prints 0 to go, and the LibreOffice half has no backlog: `--lo-stale` re-measures 0 of 0 stale on the engine in the tree.

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18\_displacement` | 7 | 44 |
| `23\_line\_pitch` | 0 | 32 |
| `04\_chars\_missing` | 1 | 19 |
| `13\_text\_colours` | 8 | 18 |
| `17\_matched\_runs` | 2 | 18 |

Capability table, from `--matrix`: 53 documents, LibreOffice 24 of 53 pass every check offered, Google 0 of 53; both halves 53 of 53 on engine 08755fe5a1d35dd9. Its body is byte-identical to a fresh `--matrix` run and its commit is newer than the newest `benchmarks/gverify` commit, so it was left as it stands. The committed file also carries a coverage block that `--matrix` does not print, so the brief's redirect would delete it — recorded in BLOCKERS.md.

`classify` belongs to the classifier cron: DEFECT-CLASSES-GOOGLE.md predates the results it summarises. Nothing was measured this run and nothing was regenerated; the only commit is this report and that blocker entry.
