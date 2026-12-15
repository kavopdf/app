**gverify — the Google side is complete**

244 of 244 documents now carry a Google result on the engine in the tree (cfc62ded2403cb34): 235 scored, 9 refused on page count. This run measured the whole remaining backlog — 60 in the first pass, the rest in the second, both by the git-branch and `GOOGLEDRIVE_UPLOAD_FROM_URL` route at concurrency 4, and 3 of them were refused on page count, not lost. The LibreOffice half was already complete on the same engine (244 of 244), and `--lo-stale` found 0 of 0 stale, so no pair is missing.

Google passes every check offered on 13 of the 244; LibreOffice passes on 68 of the 235 documents that carry both numbers. Every check below fails in Google on more documents than it fails in LibreOffice.

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 131 | 209 |
| `59_shape_anchor` | 47 | 73 |
| `23_line_pitch` | 14 | 60 |
| `04_chars_missing` | 6 | 55 |
| `60_text_column_right_edge` | 25 | 50 |
| `17_matched_runs` | 11 | 46 |
| `13_text_colours` | 9 | 41 |
| `45_char_accuracy` | 1 | 40 |
| `47_margins` | 29 | 36 |
| `44_header_footer` | 9 | 27 |

Stage is now **classify**: 222 documents fail at least one check, and the capability table has been regenerated from the committed results into `benchmarks/GOOGLE-VS-LIBREOFFICE.md` and committed, with `benchmarks/gverify/` and `benchmarks/gverify-lo/` alongside it. That was this cron's last deliverable — classifying the 222 is the classifier cron's work, and nothing here touched engine code.

Two things worth the next run's attention, both from the tool's own output. The page-count gate is now the only thing standing between 9 documents and a verdict: Google refuses 9 of 244 on page count, LibreOffice refuses 3 of 244, and Stage A says both must read 0 before any other row may be taken. And the three staged branches from today (`gverify-stage-15dec-g` and `gverify-stage-15dec-h` from this run) are left in place, as `OWNERSHIP.md` requires — nothing was deleted.
