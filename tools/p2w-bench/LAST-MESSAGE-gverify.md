gverify run — 08 Dec 2026

Stage: **classify**. 244 verified, 0 pass every check offered, 54 fail at least one, 190 refused on page count. Nothing left to measure through Google.

The capability table is regenerated from the results on disk and matches what was already committed, so there is no new table to land — the classifier is next in line, not this cron.

| | LibreOffice | Google Docs |
|---|---:|---:|
| documents passing every check offered | 25 of 54 | 0 of 54 |

Where the two renderers disagree most, Google failures against LibreOffice failures on the same 54 documents:

| check | Google | LibreOffice |
|---|---:|---:|
| 18\_displacement | 45 | 7 |
| 23\_line\_pitch | 33 | 0 |
| 04\_chars\_missing | 20 | 1 |
| 17\_matched\_runs | 19 | 2 |
| 13\_text\_colours | 18 | 8 |
| 45\_char\_accuracy | 16 | 1 |
| 60\_text\_column\_right\_edge | 15 | 4 |
| 44\_header\_footer | 14 | 1 |
| 47\_margins | 14 | 9 |
| 05\_chars\_extra | 13 | 11 |

`23_line_pitch`, `25_invisible_text`, `10_font_sizes`, `31_pages_lost_their_text` and `38_list_markers` fail in Google and pass in LibreOffice on every document they touch — constructs LibreOffice honours and Google drops.

Two things a reader should know about this table. First, all 54 scored pairs have both halves measured on the tree engine, so every row is a statement about the code at HEAD. Second, the header's "measured on" line names an earlier engine because the 190 page-count refusals still carry that stamp; a refusal is a document Google will not convert, not a measurement of layout, and it is counted separately everywhere above.

LibreOffice backlog: 244 of 244 documents are on the tree engine, so `--lo-stale` had nothing to re-measure.

Next: classify — 54 failing documents are waiting on the classifier.
