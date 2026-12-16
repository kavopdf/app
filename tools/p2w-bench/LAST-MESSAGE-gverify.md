# Google verify - run report

**Stage `classify`: the measuring work is finished, and this run found nothing left to measure.**

| what the tool read | value |
|---|---:|
| corpus | 244 |
| measured through Google | 244 |
| scored | 235 |
| refused on page count, not passes | 9 |
| pass every check offered | 13 |
| fail at least one check | 222 |
| LibreOffice pass every check offered | 68 of 235 |
| Google pass every check offered | 13 of 235 |
| stale LibreOffice results | 0 of 0 |

**Three reads, and each says the same thing.**

- `gverify.py --plan` - `244 of 244 documents have a Google result; 0 to go`.
- `gverify.py --lo-stale 40` - `LibreOffice on it : 244 of 244 documents`, `re-measuring 0 of 0 stale`.
- `gverify.py --matrix` - regenerated and diffed against the committed `benchmarks/GOOGLE-VS-LIBREOFFICE.md`: byte-identical. The table is current, so this run had no table to commit and committed none.

**Top five checks, Google fails against LibreOffice fails.**

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18\_displacement` | 209 | 131 |
| `59\_shape\_anchor` | 73 | 47 |
| `23\_line\_pitch` | 60 | 14 |
| `04\_chars\_missing` | 55 | 6 |
| `60\_text\_column\_right\_edge` | 50 | 25 |

**One thing the table prints that is not a measurement.** The header carries `<- MOVED: this table is stale` directly above `Google on the tree engine : 235 of 235 pairs` and `LibreOffice on the tree engine : 235 of 235 pairs`. The two coverage lines are the measurement; the banner is a header defect recorded in `BLOCKERS.md` on 16 Dec and not fixed here, because this cron measures and does not edit the instrument.

**Next.** `classify` - the classifier cron groups the 222 failing documents, and `DEFECT-CLASSES-GOOGLE.md` being older than the results is what holds the stage. No engine code changed, and nothing was measured against one.
