# gverify — measurement closed, capability table committed

Stage: **classify**. The Google side is complete and both halves carry the engine in the tree, so this run wrote the capability table, committed it and stopped.

| what | count |
|---|---:|
| corpus | 244 |
| measured through Google | 244 |
| scored | 236 |
| refused on page count | 8 |
| fail at least one check | 165 |
| pass every check offered (Google) | 71 |
| pass every check offered (LibreOffice) | 103 |

Both halves were measured on the same engine: Google 236 of 236 pairs, LibreOffice 236 of 236 pairs.

## Top failing checks

| check | docs failing |
|---|---:|
| `18_displacement` | 119 |
| `04_chars_missing` | 66 |
| `59_shape_anchor` | 55 |
| `60_text_column_right_edge` | 42 |
| `47_margins` | 41 |
| `17_matched_runs` | 41 |

## What this run did

Regenerated `benchmarks/GOOGLE-VS-LIBREOFFICE.md` from `gverify.py --matrix` and pushed it. No document needed re-measuring: the LibreOffice column was already at full coverage, so the stale backlog pass had nothing to fill.

## Next

The classifier cron groups the 165 failing documents into classes; that table is not this cron's to write. Nothing here changed engine code.
