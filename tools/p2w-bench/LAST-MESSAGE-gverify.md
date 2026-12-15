**gverify — the Google side is complete on the engine in the tree**

244 documents now carry a Google result on engine 7cef7b3b4a2da27c, and so do all 244 LibreOffice results: the two halves are on one engine, so the table below is a comparison and not an accident of two builds. 235 of the 244 are scored, 9 are refused on page count, 13 pass every check offered, and 222 fail at least one.

This run measured the whole backlog — the store held no result on this engine when it started. Each document went in through a staged .docx, converted to a Google Doc, exported as PDF and scored locally, and every result is committed. Google refusals stand at 9 of 244 against LibreOffice's 0 of 244, and Stage A still says both must read 0 before any other row may be taken.

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18\_displacement` | 131 | 209 |
| `59\_shape\_anchor` | 47 | 73 |
| `23\_line\_pitch` | 14 | 60 |
| `04\_chars\_missing` | 6 | 55 |
| `60\_text\_column\_right\_edge` | 25 | 50 |
| `17\_matched\_runs` | 11 | 46 |
| `13\_text\_colours` | 9 | 41 |
| `45\_char\_accuracy` | 1 | 40 |

Every one of those checks fails in Google on more documents than it fails in LibreOffice, and the capability table regenerated from the committed results into `benchmarks/GOOGLE-VS-LIBREOFFICE.md` and committed says the same at the top: LibreOffice passes every check offered on 68 of the 235 pairs, Google on 13 of the 235.

Stage is now **classify**: 222 documents fail at least one check, and grouping them into classes is the classifier's work, not this cron's. No engine code was touched.

One tooling note for the next run, recorded in `BLOCKERS.md`: the platform `upload` call lists a fixed snapshot of `/scratch/output` and stops partway through it, so once the staging folder held the whole corpus the files sorting past that point were reported as "not in /scratch/output" while sitting there on disk. A fresh subdirectory per batch fixes it, and that is what the last batches used.
