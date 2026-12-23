# P2W Classifier - Run Report

**23 Dec 2026 · 06:53 IST**

> 38 classes cover 217 failing documents across 241 measured in Google.

The phase was `fix`, not `classify`, so nothing was classified this run. The Google capability table had drifted behind the hourly gverify measurements, so it was regenerated from the current results and is now current.

## Classes, biggest first

| class | documents | also failing in LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **212** | 147 |
| `59\_shape\_anchor` | **74** | 49 |
| `23\_line\_pitch` | **62** | 17 |
| `04\_chars\_missing` | **60** | 9 |
| `60\_text\_column\_right\_edge` | **56** | 34 |
| `17\_matched\_runs` | **55** | 17 |
| `45\_char\_accuracy` | **44** | 2 |
| `47\_margins` | **43** | 39 |
| `13\_text\_colours` | **33** | 1 |
| `44\_header\_footer` | **31** | 12 |
| `43\_within\_10pt\_x` | **31** | 24 |
| `26\_text\_overlap` | **15** | 13 |
| `25\_invisible\_text` | **14** | 6 |
| `05\_chars\_extra` | **12** | 10 |
| `35\_rotation` | **12** | 12 |

## Where the measurement stands

| | |
|:--|--:|
| measured in Google | **241** |
| refused on page count | **0** |
| clean in Google | **26** |
| round | 1 of 3 |
| phase | `fix` |

The top class is `18\_displacement` at 212 documents. Take one class at a time and let the gate decide.

