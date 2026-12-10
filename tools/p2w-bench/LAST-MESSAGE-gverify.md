# gverify — 244 of 244 measured through Google

Stage is **classify**: the Google side is complete, the capability table is regenerated and committed, and this cron's measuring work is finished.

## Measured

| | count |
|---|---:|
| documents measured through Google | 244 |
| scored | 222 |
| refused (page count) | 22 |
| pass every check offered | 13 |
| fail at least one check | 209 |

## Top five failing checks

| check | docs |
|---|---:|
| `18\_displacement` | 196 |
| `23\_line\_pitch` | 104 |
| `59\_shape\_anchor` | 71 |
| `04\_chars\_missing` | 57 |
| `17\_matched\_runs` | 49 |

## Both renderers, same engine

LibreOffice passes every check on 64 of 222 documents. Google Docs passes every check on 13 of 222. Both halves are on the engine in the tree, 222 of 222 pairs, so every pair is a pair.

Next is the classifier cron: group the 209 failing documents into classes. This cron does not classify and does not touch engine code.
