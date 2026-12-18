**The Google side is complete: 244 of 244 measured.** The one document this run had left, `352\_certificate\_ornate\_border`, was rendered by Google, collected and scored; with it `stage.py` moved from `measure-google` to `classify`.

## This run

| | |
|---|---:|
| corpus | 244 |
| measured through Google | 244 |
| scored | 240 |
| refused, page count | 4 |
| failing at least one check | 227 |
| pass every check offered | 13 |

The four refusals are unchanged and are not passes: `041122-Account_Opening_Form` and its `Fillable` twin render 11 pages for 9, `Prakashan_Print_Fidelity_Handbook` 11 for 10, `eq-matrix-05` 2 for 1.

## What Google fails, the five heaviest checks

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18\_displacement` | 213 | 137 |
| `59\_shape\_anchor` | 76 | 47 |
| `23\_line\_pitch` | 60 | 14 |
| `04\_chars\_missing` | 57 | 6 |
| `60\_text\_column\_right\_edge` | 50 | 25 |

Every one of those is a construct LibreOffice honours and Google drops, which is the pair the fixer acts on.

## The capability table, both renderers, 240 documents

| | passes every check offered |
|---|---:|
| LibreOffice | 67 |
| Google Docs | 13 |

Both halves now sit on the engine in the tree: Google 240 of 240 pairs, LibreOffice 240 of 240 pairs. The table is written to `benchmarks/GOOGLE-VS-LIBREOFFICE.md` and committed.

## Stage

`classify`. The Google measurement is finished and the class table is older than the results: 227 documents fail at least one check and the classifier cron groups those failures from here. This cron's measuring is done and no engine code was touched.
