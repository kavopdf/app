# P2W Google Verify - Run Report

**07 Dec 2026 · stage measure-google**

> 68 of 244 measured through Google: 11 scored, 57 refused on page count. LibreOffice passes every check on 72 of 187 pairs, Google on 41.

## Where the measurement stands

| | |
|:--|--:|
| corpus | **244** |
| measured on the engine in the tree | **68** |
| scored | **11** |
| refused on page count | **57** |
| pass every check offered | **0** |
| LibreOffice pairs on the same engine | **13** of **187** |

## Checks Google fails

| check | documents |
|:--|--:|
| `18\_displacement` | **11** |
| `23\_line\_pitch` | **9** |
| `44\_header\_footer` | **4** |
| `04\_chars\_missing` | **3** |
| `17\_matched\_runs` | **3** |
| `45\_char\_accuracy` | **3** |
| `25\_invisible\_text` | **3** |
| `60\_text\_column\_right\_edge` | **2** |
| `13\_text\_colours` | **2** |
| `47\_margins` | **1** |
| `42\_justification\_edges` | **1** |
| `51\_field\_values` | **1** |
| `10\_font\_sizes` | **1** |

## What this run did

This run measured a fresh batch through Google and committed every result, then closed part of the LibreOffice backlog with a stale re-measure pass. The dominant outcome is a refusal, not a score: Google lays these documents out onto more pages than the source, so the page-count guard records them as refused and they cannot be scored. One stamp document was rendered both ways to check it - LibreOffice keeps it on one page, Google puts the last lines on a second - so the refusal is Google's reflow, not a bad export. The check table above is drawn only from the scored minority and should be read as a floor, not as the state of the corpus.

Next: the stage is still measure-google, and the LibreOffice half is behind the engine in the tree, so the next run takes another batch through Google and another stale re-measure pass.
