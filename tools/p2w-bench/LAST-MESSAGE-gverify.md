# gverify — measurement complete, capability table regenerated

Stage is **classify**. The Google side is finished, the LibreOffice side is finished, and the capability table is written and committed. Nothing is left to measure, so this cron stops here: it does not classify and does not touch engine code.

## Measured, both renderers

| | count |
|---|---:|
| documents in the corpus | 244 |
| measured through Google | 244 |
| scored | 222 |
| refused on page count | 22 |
| pass every check offered | 13 |
| fail at least one check | 209 |

Both halves are on the engine in the tree: Google 244 of 244, LibreOffice 244 of 244, and 222 of 222 pairs carry the same stamp, so every pair is a real pair.

## The capability table, same source, same instrument

| renderer | passes every check |
|---|---:|
| LibreOffice | 64 of 222 |
| Google Docs | 13 of 222 |

## Failing checks, most documents first

| check | documents |
|---|---:|
| `18\_displacement` | 196 |
| `23\_line\_pitch` | 104 |
| `59\_shape\_anchor` | 71 |
| `04\_chars\_missing` | 57 |
| `17\_matched\_runs` | 49 |
| `60\_text\_column\_right\_edge` | 49 |
| `45\_char\_accuracy` | 43 |
| `13\_text\_colours` | 39 |
| `47\_margins` | 39 |
| `44\_header\_footer` | 30 |

## What happens next

Next is the classifier cron: it groups the 209 failing documents into classes, and the fixer takes one class at a time. The capability table at `benchmarks/GOOGLE-VS-LIBREOFFICE.md` is the input both of them read.
