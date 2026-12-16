# Google verify - run report

**Stage `classify`, and this cron's measuring work is done.** `stage.py` reads: corpus 244 documents,
measured 244 through Google (235 scored, 9 refused), 222 failing. Nothing is left to measure through
either renderer.

| what the tools read | count |
|---|---:|
| corpus | 244 |
| measured through Google | 244 |
| scored | 235 |
| refused (page count) - not passes | 9 |
| pass every check offered | 13 |
| fail at least one check | 222 |
| LibreOffice pass every check offered | 68 of 235 |
| Google pass every check offered | 13 of 235 |
| stale LibreOffice results | 0 of 0 |

**What this run did.** Ran `--lo-stale` first: LibreOffice on the engine in the tree, 244 of 244
documents, 0 stale, so the LibreOffice half needed nothing. Then regenerated
`benchmarks/GOOGLE-VS-LIBREOFFICE.md` from `gverify.py --matrix` and committed it; the gate passes.
The table's numbers did not move - 235 rows, LibreOffice 68, Google 13 - because the results are
current; only the engine line changed.

**Top five checks, by how many documents Google fails them:**

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18\_displacement` | 209 | 131 |
| `59\_shape\_anchor` | 73 | 47 |
| `23\_line\_pitch` | 60 | 14 |
| `04\_chars\_missing` | 55 | 6 |
| `60\_text\_column\_right\_edge` | 50 | 25 |

Every row is a construct LibreOffice honours and Google does not.

**One line in that table a reader must not misread.** The regenerated header prints
`tree now : 19282927258e6ed6  <- MOVED: this table is stale, re-run --matrix` directly above
`Google on the tree engine : 235 of 235 pairs` and `LibreOffice on the tree engine : 235 of 235 pairs`.
The banner is wrong and the coverage lines are the measurement: `--report` reads `on the engine in the
tree (19282927258e6ed6): google 244 of 244, libreoffice 244 of 244`. Currency is now decided by a
`word/document.xml` hash, and the banner still compares engine hashes, so it fires over a table whose
every row is current. Written up in `BLOCKERS.md` with the measurement; the fix is one line in
`gverify.py` and this cron does not edit the instrument.

**Next.** `classify` - the classifier cron groups the 222 failing documents into classes, and this cron
stops here. No engine code was changed and nothing was measured against one.
