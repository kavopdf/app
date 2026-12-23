# gverify — the Google side is complete

**Stage: fix.** Not this cron's stage. The measurement is finished; the next move belongs to the fixer.

The corpus is 244 documents and all 244 now have a Google result on the engine in the tree
(64b0ff96fafdab9b): 244 scored, 0 refused on page count. This run measured the last 3.

## Where the corpus stands

27 documents pass every check offered. 217 fail at least one. LibreOffice passes 70 of 244 pairs,
Google 27 of 244 — the same source, the same instrument, only the renderer differs.

## The classes, by how many documents each costs in Google

| check | Google | LibreOffice |
|---|---:|---:|
| `18\_displacement` | 208 | 148 |
| `59\_shape\_anchor` | 74 | 50 |
| `04\_chars\_missing` | 61 | 9 |
| `17\_matched\_runs` | 57 | 18 |
| `60\_text\_column\_right\_edge` | 55 | 36 |
| `23\_line\_pitch` | 53 | 17 |
| `45\_char\_accuracy` | 45 | 2 |
| `47\_margins` | 44 | 40 |
| `13\_text\_colours` | 34 | 1 |
| `43\_within\_10pt\_x` | 33 | 25 |
| `44\_header\_footer` | 30 | 12 |

Google is the stricter renderer on all of these. Nothing was changed in the engine: this run measured
and committed, nothing else.
