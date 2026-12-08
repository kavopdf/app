# P2W Google Verify - Run Report

**08 Dec 2026 · 18:40 IST · stage classify**

> 244 of 244 measured in Google (54 scored, 190 refused on page count). Google passes every check on 0 of the 54 scored; LibreOffice on 25 of the 54 pairs measured on the same engine.

## What this run did

The Google measurement is finished: every document in the corpus now has a result on the engine in the
tree, and the results are committed. This run took the documents that were still unmeasured and
collected them through Google, scored where the render matched the source and refused where the page
count did not - the totals are below.

It also filled the LibreOffice half: every one of the 54 scored documents was re-measured with
`gverify.py --lo-stale` until 0 were left stale, so the capability table is no longer a two-engine
table. All 54 of 54 pairs are on the engine in the tree.

## Capability table - committed

`benchmarks/GOOGLE-VS-LIBREOFFICE.md`, written by `gverify.py --matrix`:

- LibreOffice: 25 of 54 pass every check offered.
- Google Docs: 0 of 54 pass every check offered.
- Google on the tree engine: 54 of 54 pairs. LibreOffice on the tree engine: 54 of 54 pairs.

## Measured

| | |
|:--|--:|
| scored | **54** |
| refused on page count | **190** |
| clean in Google | **0** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **25** of 54 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **45** | 7 |
| `23\_line\_pitch` | **33** | 0 |
| `04\_chars\_missing` | **20** | 1 |
| `17\_matched\_runs` | **19** | 2 |
| `45\_char\_accuracy` | **16** | 1 |
| `60\_text\_column\_right\_edge` | **15** | 4 |
| `13\_text\_colours` | **18** | 8 |
| `44\_header\_footer` | **14** | 1 |
| `47\_margins` | **14** | 9 |
| `05\_chars\_extra` | **13** | 11 |
| `59\_shape\_anchor` | **11** | 4 |
| `25\_invisible\_text` | **8** | 0 |
| `43\_within\_10pt\_x` | **8** | 6 |
| `10\_font\_sizes` | **6** | 0 |
| `31\_pages\_lost\_their\_text` | **1** | 0 |
| `38\_list\_markers` | **1** | 0 |

The first row is the class to take: `18\_displacement`, 45 documents in Google against 7 in LibreOffice.

## What is next

Stage is `classify`: classify 54 failing documents - the table is older than the results. The
deliverable of that stage is the capability table, and it is written and committed above. This run
stops here.
