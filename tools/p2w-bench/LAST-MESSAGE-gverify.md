# gverify run - 17 Dec 2026

**Stage: classify.** 244 measured through Google, 237 scored, 7 refused on page count. 224 documents fail at least one check.

> 244 of 244 measured in Google, 237 scored. Google passes every check on 13 of the 237; LibreOffice on 68 of the 237 pairs measured on the same engine.

Stage was classify when this run started, so no measuring was left to do: both halves are current, and this run's work was the capability table. Regenerated `benchmarks/GOOGLE-VS-LIBREOFFICE.md` from `gverify.py --matrix`, refreshed `benchmarks/DEFECT-CLASSES-GOOGLE.md` with `classify_google.py`, and committed both. The LibreOffice half needed nothing - `--lo-stale` found no document off the tree engine.

## Capability table

LibreOffice passes all 42 on 68 of 237; Google on 13 of 237. Both halves were measured on the tree engine, 237 of 237 pairs.

| check | LibreOffice fails | Google fails |
|---:|---:|---:|
| 18\_displacement | 133 | 211 |
| 59\_shape\_anchor | 47 | 74 |
| 23\_line\_pitch | 14 | 60 |
| 04\_chars\_missing | 6 | 55 |
| 60\_text\_column\_right\_edge | 25 | 50 |
| 17\_matched\_runs | 11 | 47 |
| 45\_char\_accuracy | 1 | 40 |
| 47\_margins | 29 | 36 |

## Refusals and currency

Page-count refusals, both gates: Google 7 of 244, LibreOffice 0 of 244. Against the engine in the tree, google 244 of 244 and libreoffice 244 of 244 are current; of those only google 0 of 244 and libreoffice 20 of 244 carry the engine stamp itself, the rest being current because their `word/document.xml` is the hash this build emits.

## Next

The commit moved the stage. It read classify when this run started and reads fix now - fix one class at a time; 224 documents still fail a check. Fixing belongs to the fixer cron, so this run stops here.
