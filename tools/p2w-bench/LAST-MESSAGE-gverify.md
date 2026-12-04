# P2W Google Verify - Run Report

**04 Dec 2026 · 09:52 IST · stage measure-google**

> 72 of 244 measured in Google (64 scored, 8 refused on page count). Google passes every check on 18 of the 64 scored.

This run measured 60 documents through Google: staged each .docx from the engine in the tree, uploaded it, converted it to a Google Doc, exported the render and scored source against render. The 60 are committed in `benchmarks/gverify/`, so a run cut off next hour starts from 72, not from the beginning.

| what happened to the batch | documents |
|:--|--:|
| uploaded, converted and exported | 60 |
| scored by the checks | 60 |

## Measured

| | |
|:--|--:|
| scored | **64** |
| refused on page count | **8** |
| clean in Google | **18** |
| of those, clean against the full current set | **2** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **0** of 0 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **28** | 0 |
| `04\_chars\_missing` | **22** | 0 |
| `13\_text\_colours` | **18** | 0 |
| `59\_shape\_anchor` | **16** | 0 |
| `45\_char\_accuracy` | **14** | 0 |
| `35\_rotation` | **11** | 0 |
| `60\_text\_column\_right\_edge` | **11** | 0 |
| `17\_matched\_runs` | **11** | 0 |

The first row is the class to take: `18\_displacement`, 28 documents in Google against 0 in LibreOffice.

## The capability table, both renderers

| | LibreOffice | Google |
|:--|--:|--:|
| documents passing every check offered | 94 of 236 | 64 of 236 |
| measured on the engine in the tree | 0 of 236 | 64 of 236 |

Where the two renderers disagree, on the same source and the same instrument: `04\_chars\_missing` 7 against 67, `17\_matched\_runs` 7 against 41, `45\_char\_accuracy` 10 against 42, `13\_text\_colours` 1 against 32, `18\_displacement` 95 against 122. The LibreOffice column still describes an older engine for most rows, so read a row as a construct Google drops only where both halves are on the engine in the tree.

## Stage and what is next

Stage is `measure-google`, computed by `stage.py` from the results on disk: 72 of 244 measured, so the stage is not finished. `stage.py` asks for 20 more; 60 fitted this run inside the slot with time to spare, so the next run takes 60 again. When the corpus is fully measured the work moves to the capability table.

One document went the wrong way and is worth the fixer's attention: `324\_loan\_amortisation\_schedule` fails one more check in Google than its committed result, on the same engine. The commit gate accepted it by name because the batch was a net improvement in Google.
