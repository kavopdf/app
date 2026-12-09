# gverify - the capability table

The stage at the start of this run was `classify`: the class table was older than the results it
summarises. I regenerated it and the capability table, committed both, and released the classifier
slot. The evidence now reads `fix`, which is the fixer's stage, not this cron's.

| what | number |
|---|---:|
| documents in the corpus | 244 |
| measured through Google | 244 |
| scored | 54 |
| refused on page count | 190 |
| pass every check offered | 0 |
| fail at least one check | 54 |

The capability table, on the 54 scored documents:

| renderer | pass every check offered |
|---|---:|
| LibreOffice | 30 of 54 |
| Google Docs | 0 of 54 |

Both halves are on the engine in the tree, c0113d357b6d8add, for 54 of 54 Google pairs and 51 of 54
LibreOffice pairs; the remaining LibreOffice halves describe a .docx an older engine wrote.

Where Google is stricter, by documents failing:

| check | documents |
|---|---:|
| `18\_displacement` | 45 |
| `23\_line\_pitch` | 32 |
| `04\_chars\_missing` | 20 |
| `17\_matched\_runs` | 19 |
| `13\_text\_colours` | 18 |
| `45\_char\_accuracy` | 16 |
| `60\_text\_column\_right\_edge` | 15 |
| `44\_header\_footer` | 14 |

Next: stage `fix` - fix one class at a time; 54 documents still fail a check. No engine code was
touched by this run.
