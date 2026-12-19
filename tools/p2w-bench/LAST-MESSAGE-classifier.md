# P2W Classifier - Run Report

**19 Dec 2026 · 13:51 IST**

> 39 classes cover 231 failing documents across 244 measured in Google.

This run found the phase was already `fix`, so it did not re-sort the corpus or advance anything. It did the one job a standing-down classifier still owes: the Google table had drifted out of date as new measurements landed, so the capability table was regenerated from the store, committed on its own, and the slot released. The movement since the last table is coverage, not repair - documents that had only been checked on page count were measured on the full check set, so more of them now show up failing. Nothing was fixed this run.

## Classes, biggest first

| class | documents | also failing in LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **217** | 147 |
| `59\_shape\_anchor` | **78** | 50 |
| `04\_chars\_missing` | **61** | 9 |
| `23\_line\_pitch` | **61** | 17 |
| `60\_text\_column\_right\_edge` | **57** | 36 |
| `17\_matched\_runs` | **53** | 18 |
| `47\_margins` | **46** | 40 |
| `45\_char\_accuracy` | **45** | 2 |
| `13\_text\_colours` | **41** | 9 |
| `43\_within\_10pt\_x` | **32** | 25 |
| `44\_header\_footer` | **31** | 12 |
| `05\_chars\_extra` | **20** | 18 |
| `25\_invisible\_text` | **16** | 7 |
| `26\_text\_overlap` | **13** | 14 |
| `35\_rotation` | **12** | 12 |

## Where the measurement stands

| | |
|:--|--:|
| measured in Google | **244** |
| refused on page count | **0** |
| clean in Google | **13** |
| round | 1 of 3 |
| phase | `fix` |

The top class is `18\_displacement` at 217 documents. Take one class at a time and let the gate decide.

