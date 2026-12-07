gverify run — 8 Dec 2026

Stage: classify. The Google side is complete: 244 measured, 53 scored, 191 refused on page count. The measuring work of this cron is finished, so the capability table was regenerated and committed; the classifier cron owns the next step.

LibreOffice passes all 42 checks on 24 of the 53. Google passes all 42 on 0 of the 53.

## Where the two renderers disagree

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| 18\_displacement | 44 | 7 |
| 23\_line\_pitch | 32 | 0 |
| 04\_chars\_missing | 19 | 1 |
| 13\_text\_colours | 18 | 8 |
| 17\_matched\_runs | 18 | 2 |
| 45\_char\_accuracy | 15 | 1 |
| 44\_header\_footer | 14 | 1 |
| 60\_text\_column\_right\_edge | 14 | 4 |
| 47\_margins | 13 | 9 |
| 05\_chars\_extra | 13 | 11 |

## Constructs LibreOffice honours and Google does not

* 23\_line\_pitch — 32 documents
* 25\_invisible\_text — 8 documents
* 10\_font\_sizes — 6 documents
* 31\_pages\_lost\_their\_text — 1 documents
* 38\_list\_markers — 1 documents

## Constructs Google honours and LibreOffice does not

* 14\_filled\_shapes — 3 documents
* 26\_text\_overlap — 1 documents
* 27\_text\_off\_page — 1 documents
* 34a\_span\_size\_match — 1 documents

## What this run did

Both halves were already on the engine in the tree, 53 of 53 pairs, so no LibreOffice backlog needed clearing. The table in benchmarks/GOOGLE-VS-LIBREOFFICE.md was regenerated from the matrix and committed.

Next: classify — 53 documents fail at least one check.
