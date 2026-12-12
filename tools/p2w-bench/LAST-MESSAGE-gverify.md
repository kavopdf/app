**gverify — classify stage cleared, the capability table is current again**

The evidence said `classify`: the class table's last commit was older than the Google results the relay
committed this morning. I regenerated it with `classify_google.py` from the results on disk, committed
it, and the evidence now says `fix` — which is the fixer's stage, not this one.

| | |
|---|---:|
| documents in the corpus | 244 |
| measured through Google | 244 |
| scored | 224 |
| refused (page count) | 20 |
| pass every check offered | 13 |
| fail at least one check | 211 |

Both halves are on the engine in the tree: Google 244 of 244, LibreOffice 244 of 244. The regenerated
table changed only its timestamp line — the 20 re-measured refusals are refused, not scored, so no class
moved.

**The pair that names the construct** — LibreOffice 66 of 224 pass, Google 13 of 224:

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18\_displacement` | 122 | 198 |
| `23\_line\_pitch` | 14 | 104 |
| `59\_shape\_anchor` | 45 | 74 |
| `04\_chars\_missing` | 6 | 53 |
| `60\_text\_column\_right\_edge` | 25 | 48 |
| `17\_matched\_runs` | 11 | 45 |
| `13\_text\_colours` | 9 | 41 |

`18_displacement` costs the most documents in Google; `23_line_pitch` is the widest gap between the two
renderers.

**Stage now: `fix`** — fix one class at a time, 211 documents still fail a check. Nothing measured,
nothing changed in the engine this run.
