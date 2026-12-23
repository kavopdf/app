# P2W Google Verify - Run Report

**24 Dec 2026 · 00:28 IST · stage fix**

> 244 of 244 measured in Google (244 scored, 0 refused on page count). Google passes every check on 28 of the 244 scored; LibreOffice on 74 of the 244 pairs measured on the same engine.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **79 of 244** |
## Measured

| | |
|:--|--:|
| scored | **244** |
| refused on page count | **0** |
| clean in Google | **28** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **74** of 244 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **208** | 148 |
| `04\_chars\_missing` | **61** | 9 |
| `45\_char\_accuracy` | **45** | 2 |
| `17\_matched\_runs` | **57** | 18 |
| `23\_line\_pitch` | **53** | 17 |
| `13\_text\_colours` | **34** | 1 |
| `59\_shape\_anchor` | **74** | 51 |
| `60\_text\_column\_right\_edge` | **55** | 36 |

The first row is the class to take: `18\_displacement`, 208 documents in Google against 148 in LibreOffice.

## What this run did, and what is next

This run's stage was `measure-google`. One document was left in the whole corpus —
`table-across-page-break-repeated-header` — and it was measured through Google in this pass
(GOOGLE 45/47, fail `18_displacement`, `44_header_footer`; LIBRE 45/47 on the same two).

The corpus is now complete on both renderers: 244 of 244 pairs measured, both halves on the tree
engine `ded5e02b6021dfbd`. That moved the stage to `fix`, which is not this cron's stage. This cron
measures; it does not change engine code.

**Clean count, from `truthnow.py`, read after the pass:** clean `0 of 244`, engine
`ded5e02b6021dfbd`, measured `0 min ago`. Carried with it: `STALE  28 row(s) carry a different
engine` — those 28 pass every check but were measured on another engine, so they are not this
engine's clean count.

Next owner: the fixer. It has 216 documents failing at least one check and `18_displacement` is the
largest class in both renderers.
