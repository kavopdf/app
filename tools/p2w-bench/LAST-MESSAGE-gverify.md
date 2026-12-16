# Google verify - run report

**Stage `classify`, and this cron's measuring work is finished.** Nothing is left to measure through
either renderer, so this run measured nothing and verified that first.

| what the tools read | count |
|---|---:|
| corpus | 244 |
| measured through Google | 244 |
| scored | 235 |
| refused on page count - not passes | 9 |
| pass every check offered | 13 |
| fail at least one check | 222 |
| LibreOffice pass every check offered | 68 of 235 |
| Google pass every check offered | 13 of 235 |
| stale LibreOffice results | 0 of 0 |

**What this run did, in three tool reads.**

- `gverify.py --lo-stale` - engine in tree `19282927258e6ed6`, `LibreOffice on it : 244 of 244
  documents`, `re-measuring 0 of 0 stale`. The LibreOffice half is not behind, so the pair that names
  a construct exists for every document that can be scored.
- `gverify.py --plan` - `244 of 244 documents have a Google result; 0 to go`, and all corpus documents
  are built. A file on disk is not a measurement, so this is the stamp test, not a directory listing.
- `gverify.py --matrix > benchmarks/GOOGLE-VS-LIBREOFFICE.md` - the regenerated table is byte-identical
  to the committed one, so the table is current and this run had no new table to commit. Currency is
  now decided by the `word/document.xml` hash this build emits, and every row matches it.

**Top five checks, by how many documents Google fails them.**

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18\_displacement` | 209 | 131 |
| `59\_shape\_anchor` | 73 | 47 |
| `23\_line\_pitch` | 60 | 14 |
| `04\_chars\_missing` | 55 | 6 |
| `60\_text\_column\_right\_edge` | 50 | 25 |

Every row is a construct LibreOffice honours and Google does not. The table's header still prints
`<- MOVED: this table is stale` directly above `Google on the tree engine : 235 of 235 pairs` and
`LibreOffice on the tree engine : 235 of 235 pairs`; the coverage lines are the measurement and the
banner is a header defect already written up in `BLOCKERS.md` by the previous pass.

**One defect found this run, recorded and not fixed.** The report generator disagrees with the
instrument about the same store: `cronreport.py --for gverify` reads `8 of 244 measured in Google` and
offers `05\_chars\_extra` as "the class to take" on those rows, while `gverify.py --report` reads
`on the engine in the tree (19282927258e6ed6): google 244 of 244, libreoffice 244 of 244`. The
generator's currency test is still the engine stamp that `gverify.py` replaced on 16 Dec with the
`word/document.xml` hash, so it counts only the records whose engine id matches and drops the rest. Its
own docstring forbids two counters of one store disagreeing. Written up in `BLOCKERS.md` with the
measurement; this cron measures and does not edit the instrument, so this report's numbers are
`gverify.py`'s.

**Next.** `classify` - the classifier cron groups the 222 failing documents into classes, and
`DEFECT-CLASSES-GOOGLE.md` being older than the results is what holds the stage here. No engine code
was changed and nothing was measured against one.
