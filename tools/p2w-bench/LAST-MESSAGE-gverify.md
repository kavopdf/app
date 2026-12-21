## Google verification — stage report

**Stage: `fix`** — not this cron's stage. The Google measurement is complete and the fixer cron holds the slot; nothing was measured this run.

The corpus is fully measured on both renderers: 244 of 244 documents carry a Google result and a LibreOffice result, 0 refused on page count, 0 to go. 21 pass every check offered, 223 fail at least one.

Top five failing checks:

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18\_displacement` | 147 | 217 |
| `59\_shape\_anchor` | 50 | 78 |
| `04\_chars\_missing` | 9 | 61 |
| `23\_line\_pitch` | 17 | 60 |
| `60\_text\_column\_right\_edge` | 36 | 56 |

Pass rate: LibreOffice 70 of 244, Google 21 of 244 pass every check offered.

No result file changed this run, so there is nothing of mine to commit. Next action belongs to the fixer: one class at a time.
