# P2W Google Verify — 16 Dec 2026

**The Google side is complete: 244 of 244 documents measured. Stage moved `measure-google` → `classify`.**

This run took the last 8 documents — four `hand-note-*` and four `scan-*` pages, 4 to 9 MB each, above the 5 MB staging ceiling — through the git-branch + `GOOGLEDRIVE_UPLOAD_FROM_URL` route, then re-measured the LibreOffice half of the same 8 with `--lo-stale`. Both legs now read 244 of 244 on the tree engine, so no pair in the table is half-collected.

| this run | |
|:--|--:|
| documents measured | **8** |
| scored | **8** |
| refused on page count | **0** |
| checks offered | **41** |
| LibreOffice halves re-measured | **8** |

## Corpus, both renderers

| | |
|:--|--:|
| corpus | **244** |
| scored | **235** |
| refused on page count | **9** |
| pass every check offered | **13** |
| fail at least one check | **222** |

## The capability table — 235 documents with both renders

| | LibreOffice | Google Docs |
|:--|--:|--:|
| pass every check offered | **68** | **13** |
| documents in the table | 235 | 235 |
| pairs on the tree engine | 235 | 235 |

## Where they disagree

| check | LibreOffice fails | Google fails |
|:--|--:|--:|
| `18\_displacement` | 131 | 209 |
| `59\_shape\_anchor` | 47 | 73 |
| `23\_line\_pitch` | 14 | 60 |
| `04\_chars\_missing` | 6 | 55 |
| `60\_text\_column\_right\_edge` | 25 | 50 |
| `17\_matched\_runs` | 11 | 46 |
| `13\_text\_colours` | 9 | 41 |
| `45\_char\_accuracy` | 1 | 40 |

## The 8 measured this run

All 8 scored the same and failed the same three checks — `05\_chars\_extra`, `13\_text\_colours`, `28\_clipped\_at_edge` — and LibreOffice fails `05\_chars\_extra` on all 8 as well. That is the one class in this batch where the two renderers agree, so it does not name a construct Google drops: it points at the source pages, not the layout.

## Next

`stage.py` now reads **classify** — 222 failing documents, table older than the results. That is the classifier's stage, not mine; this run stops here.

One display defect, no code changed: `gverify.py --matrix` prints `measured on 7cef7b3b4a2da27c / tree now 19282927258e6ed6 <- MOVED: this table is stale` above a table whose own pair lines read 235 of 235 on the tree engine. The header takes the most common engine stamp; the pair lines use the `word/document.xml` hash. Both cannot be right, and the pair lines are the measured ones.
