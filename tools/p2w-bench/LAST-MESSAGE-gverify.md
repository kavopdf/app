# P2W Google Verify - Run Report

**11 Dec 2026 · 14:30 IST · stage classify**

> 244 of 244 measured in Google (217 scored, 27 refused on page count). Google passes every check on 13 of the 217 scored; LibreOffice on 64 of the 217 pairs measured on the same engine.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **66 of 217** |
## Measured

| | |
|:--|--:|
| scored | **217** |
| refused on page count | **27** |
| clean in Google | **13** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **64** of 217 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `23\_line\_pitch` | **99** | 14 |
| `18\_displacement` | **191** | 117 |
| `04\_chars\_missing` | **51** | 6 |
| `45\_char\_accuracy` | **37** | 1 |
| `13\_text\_colours` | **40** | 9 |
| `17\_matched\_runs` | **42** | 11 |
| `59\_shape\_anchor` | **69** | 44 |
| `60\_text\_column\_right\_edge` | **45** | 23 |

The first row is the class to take: `23\_line\_pitch`, 99 documents in Google against 14 in LibreOffice.


## What this run did

The Google side had two documents left, both carrying the previous engine's stamp rather than the
tree's: `360_restaurant_menu` and `payslip-label-left-amount-right`. Both went through a real Drive
round trip - staged .docx on a throwaway branch, uploaded as a Google Doc, exported as PDF, scored by
`--collect` - and both came back **refused on page count**: Google lays each onto a second page the
source does not have, and LibreOffice does not. Neither is a pass.

`payslip-label-left-amount-right` is the one to read. At HEAD its record was a scored result; on the
engine in the tree it is a page-count refusal. So an engine change between the two fingerprints cost
this payslip its Google page, and the LibreOffice half does not see it. That is a Google-side
regression that already landed, recorded in `BLOCKERS.md` with the measurement; nothing in this run
touches `app/`, `RANKING.csv` or the engine stamp, and the gate's refusal of this commit is the same
one it has raised on every measurement-only commit since the class grew.

## Stage

| | |
|:--|:--|
| stage | **classify** |
| corpus | **244** |
| measured through Google | **244** |
| scored | **217** |
| refused on page count | **27** |
| documents failing at least one check | **204** |
| next | classify the 204 failing documents - the table is older than the results |

The capability table is regenerated from the committed JSON and committed with this run. Measuring is
finished on this cron; the classifier takes it from here.
