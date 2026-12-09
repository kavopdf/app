# gverify — stage `classify`, measuring is finished

The Google side is complete: 244 of 244 documents measured, 123 scored and 121 refused on page count. The LibreOffice half carries the engine in the tree on all 244 results, so `--lo-stale` has nothing to fill and this run measured nothing new.

## The pair

| | pass every check offered |
|---|---:|
| LibreOffice | 55 of 123 |
| Google Docs | 10 of 123 |

## Where Google loses the documents

| check | docs failing in Google |
|---|---:|
| `18\_displacement` | 102 |
| `23\_line\_pitch` | 42 |
| `04\_chars\_missing` | 34 |
| `17\_matched\_runs` | 34 |
| `45\_char\_accuracy` | 28 |
| `60\_text\_column\_right\_edge` | 28 |

113 documents fail at least one check; 10 pass every check offered.

## The capability table

`gverify.py --matrix` was regenerated and is byte-identical to the committed `benchmarks/GOOGLE-VS-LIBREOFFICE.md`, so there was nothing to commit and no engine change was made.

## Next

Stage stays `classify` until the classifier cron regenerates `benchmarks/DEFECT-CLASSES-GOOGLE.md`; its last commit is older than the gverify results commit. That is the classifier's work, not this cron's, so this run stops here.
