# P2W Google Verify - Run Report

**30 Nov 2026 · 20:28 IST · stage classify**

> Every one of the 214 documents carries a Google result taken on the engine in the tree: 206 scored, 8 refused on page count. The capability table regenerated from those results is byte-identical to the committed copy, and the LibreOffice half sits on the same engine for every scored pair, so this run had nothing left to measure and changed no number.

## Measured

| | |
|:--|--:|
| corpus | **214** |
| Google results on the engine in the tree | **214** |
| scored | **206** |
| refused on page count | **8** |
| clean in Google | **48** |
| clean in LibreOffice, same documents | **112** |
| still failing at least one check in Google | **158** |

## Where the two renderers disagree

| check | Google fails | LibreOffice fails |
|:--|--:|--:|
| `18\_displacement` | **111** | 51 |
| `04\_chars\_missing` | **54** | 2 |
| `59\_shape\_anchor` | **51** | 16 |
| `60\_text\_column\_right\_edge` | **48** | 15 |
| `45\_char\_accuracy` | **33** | 2 |
| `13\_text\_colours` | **32** | 1 |
| `47\_margins` | **27** | 15 |
| `17\_matched\_runs` | **26** | 2 |
| `44\_header\_footer` | **19** | 0 |
| `26\_text\_overlap` | **18** | 3 |
| `27\_text\_off\_page` | **17** | 2 |
| `43\_within\_10pt\_x` | **13** | 7 |

The first row is the class worth the most documents: `18\_displacement`, 111 in Google against 51 in LibreOffice. The pair is what names the construct - a check LibreOffice passes and Google fails is a construct Google drops, and it appears in no LibreOffice-only table.

## Constructs LibreOffice honours and Google drops

`44\_header\_footer` 19 documents, `10\_font\_sizes` 6, `32\_stroke\_lines` 4, `23\_line\_pitch` 3, `46\_text\_crossing\_rule` 3, `31\_pages\_lost\_their\_text` 1, `42\_justification\_edges` 1.

## What is next

stage.py reads classify: 158 documents still fail a check, and the class table is older than the results it summarises. That table is written by classify_google.py on the classifier cron, not by this one. This cron's own product, the pair table, is current - the next measurement it owes is the re-measure that follows the next engine change.
