# P2W Google Verify - Run Report

**17 Dec 2026 · 02:31 IST · stage classify**

> 244 of 244 measured in Google (237 scored, 7 refused on page count). Google passes every check on 13 of the 237 scored; LibreOffice on 68 of the 237 pairs measured on the same engine.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **73 of 237** |
## Measured

| | |
|:--|--:|
| scored | **237** |
| refused on page count | **7** |
| clean in Google | **13** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **68** of 237 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **211** | 8 |
| `59\_shape\_anchor` | **74** | 3 |
| `23\_line\_pitch` | **60** | 0 |
| `04\_chars\_missing` | **55** | 0 |
| `60\_text\_column\_right\_edge` | **50** | 3 |
| `17\_matched\_runs` | **47** | 0 |
| `45\_char\_accuracy` | **40** | 0 |
| `47\_margins` | **36** | 1 |

The first row is the class to take: `18\_displacement`, 211 documents in Google against 8 in LibreOffice.


**What this run did.** Regenerated the capability table from the committed results into
`benchmarks/GOOGLE-VS-LIBREOFFICE.md`. The output is byte-identical to the table already committed,
so no row moved. No document was measured in this slot: `gverify.py --plan` reads 0 to go, and
`--lo-stale` finds 0 of 244 stale on either half.

**One instrument defect fixed, on a measurement.** `cronreport.py` asked whether a LibreOffice record
is current with `j.get("name") or ""`, and the LO half carries no `name` field - its document is keyed
by file name only. The docx-bytes branch was therefore dead for every LO record and the test fell back
to the engine stamp alone. So this generator printed a LibreOffice pair count of the records that carry
the engine stamp - 20 of 244 - while `gverify.py --matrix` read 68 of 237 passing over 237 of 237 pairs
on the tree engine. It now passes the file stem, and the two tools agree.

**Next: the classifier.** `stage.py` reads `classify` because the class table is older than the newest
result in `benchmarks/gverify` - the fixer's engine commit landed after it. Grouping the failures into
classes is the classifier cron's work, not this one's. This cron stops here.
