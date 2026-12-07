# gverify — stage `classify`

**stage** `classify` · **next** classify 53 failing documents - the table is older than the results

The Google leg is complete: 244 documents measured, 53 scored, 191 refused on page count. A refused
document is not a pass, so the pair table rests on the 53 documents both renderers could score.

## The capability table, regenerated this run

Same source PDF, same instrument, only the renderer differs.

| renderer | pass every check offered |
|---|---:|
| LibreOffice | 24 of 53 |
| Google Docs | 0 of 53 |

Both halves sit on the engine in the tree, `08755fe5a1d35dd9`: Google 53 of 53 pairs, LibreOffice
53 of 53 pairs. No LibreOffice backlog to clear.

## Where the renderers disagree — the top of the table

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18\_displacement` | 7 | 44 |
| `23\_line\_pitch` | 0 | 32 |
| `04\_chars\_missing` | 1 | 19 |
| `13\_text\_colours` | 8 | 18 |
| `17\_matched\_runs` | 2 | 18 |
| `45\_char\_accuracy` | 1 | 15 |
| `44\_header\_footer` | 1 | 14 |
| `60\_text\_column\_right\_edge` | 4 | 14 |

Each row is a construct LibreOffice honours and Google does not. The table names five of them
outright as LibreOffice-only: `23_line_pitch` at 32 documents, `25_invisible_text` at 8,
`10_font_sizes` at 6, `31_pages_lost_their_text` at 1 and `38_list_markers` at 1.

## What this run did

Regenerated `benchmarks/GOOGLE-VS-LIBREOFFICE.md` from `gverify.py --matrix`, kept its coverage note,
and committed and pushed it. No engine code touched, no document uploaded, no result rewritten.

## What comes next

Classifying the 53 failing documents is the classifier cron's stage. This cron stops here.
