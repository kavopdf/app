# P2W Google Verify - 09 Dec 2026, stage classify

244 of 244 documents now carry a Google result and 244 of 244 a LibreOffice result, both measured on the
tree engine `0ef903d28c9bf6dd`. This run closed the Google half and the whole LibreOffice backlog, so for
the first time every document has both renderers on one engine.

| measure | Google | LibreOffice |
|:--|--:|--:|
| documents measured | 244 | 244 |
| scored | 123 | 123 |
| refused on page count | 121 | - |
| pass every check offered | 10 | 55 |
| clean against the full current set | 0 | - |

A refused document is not a pass: 121 documents are counted refused, not verified.

## The checks that separate the two renderers

| check | Google fails | LibreOffice fails |
|:--|--:|--:|
| `18\_displacement` | 102 | 35 |
| `23\_line\_pitch` | 42 | 7 |
| `04\_chars\_missing` | 34 | 4 |
| `17\_matched\_runs` | 34 | 10 |
| `45\_char\_accuracy` | 28 | 1 |
| `60\_text\_column\_right\_edge` | 28 | 14 |
| `13\_text\_colours` | 27 | 8 |
| `44\_header\_footer` | 17 | 3 |

The first row is the class to take: `18\_displacement`, 102 documents in Google against 35 in LibreOffice.

## Stage

`stage.py` reads **classify**: 113 documents still fail a check, and the class table is older than the
results. The capability table is written and committed at `benchmarks/GOOGLE-VS-LIBREOFFICE.md`; grouping
those failures into classes is the classifier cron's work, not this one's, so this run stops here.
