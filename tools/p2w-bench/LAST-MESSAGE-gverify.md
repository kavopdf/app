# P2W Google Verify - Run Report

**29 Nov 2026 · 07:03 IST · stage measure-google**

> 58 verified through Google on the engine in the tree: 9 pass every check offered, 41 fail at least one, 8 refused on page count. LibreOffice carries a partner result on 40 of 206 pairs.

This run took the .txt half of the corpus through Google Docs. The platform staging upload would not carry a batch - every key after the first came back dead - so the .docx files went up from a temporary public branch and Drive fetched them itself; every one of them converted and exported. The LibreOffice half was then re-measured on the engine in the tree, so today's documents carry a pair and not a Google number on its own. No engine code was touched; the branch is deleted.

## Measured, on the engine in the tree

| | |
|:--|--:|
| verified through Google | **58** |
| pass every check offered | **9** |
| fail at least one check | **41** |
| refused on page count | **8** |

## The pair, across the corpus

| | |
|:--|--:|
| documents in the table | **206** |
| Google passes every check | **49** of 206 |
| LibreOffice passes every check | **94** of 206 |
| Google on the engine in the tree | **50** of 206 pairs |
| LibreOffice on the engine in the tree | **40** of 206 pairs |

## Checks Google fails most, of the 50 scored

| check | documents |
|:--|--:|
| `18\_displacement` | 22 |
| `04\_chars\_missing` | 20 |
| `13\_text\_colours` | 17 |
| `60\_text\_column\_right\_edge` | 16 |
| `59\_shape\_anchor` | 14 |
| `45\_char\_accuracy` | 12 |
| `35\_rotation` | 11 |
| `17\_matched\_runs` | 10 |

## Next

`stage.py` says measure-google, corpus 214 documents, 58 measured: measure 20 more through Google. A refused document stays a hole, not a pass.
