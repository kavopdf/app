# gverify - 20 Dec 2026

The Google side of the corpus is complete on the engine in the tree (76ea28c21e01ef34): 244 of 244 documents carry a Google result and 244 of 244 carry a LibreOffice one. This run closed the last Google gap, `very-long-single-column-table`, which scored GOOGLE 45/47 and LIBRE 45/47, failing `18\_displacement` and `44\_header\_footer` on both renderers.

| what | count |
|---|---:|
| documents measured through Google | 244 |
| scored | 244 |
| refused (page count) | 0 |
| pass every check offered | 13 |
| fail at least one check | 231 |

## The five checks that cost the most documents

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18\_displacement` | 217 | 147 |
| `59\_shape\_anchor` | 78 | 50 |
| `04\_chars\_missing` | 61 | 9 |
| `23\_line\_pitch` | 61 | 17 |
| `60\_text\_column\_right\_edge` | 57 | 36 |

## The capability table

`benchmarks/GOOGLE-VS-LIBREOFFICE.md` is current against this engine: LibreOffice passes 62 of 244 documents on every check offered, Google 13 of 244. Both halves are measured on the tree engine, so every disagreement in that table is the renderer and not a stale result.

## Stage

`stage.py` now reads **fix** - the measurement stage is finished, and the next action is to fix one class at a time, with 231 documents still failing a check. Fixing is not this cron's work.
