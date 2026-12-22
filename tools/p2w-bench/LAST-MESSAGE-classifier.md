# P2W Classifier - Run Report

**21 Dec 2026 · 07:56 IST**

> 38 classes cover 223 failing documents across 243 measured in Google.

This run found the pipeline already in the fix phase, so it classified nothing new. It did check the Google capability table against the measurement that keeps arriving, found it behind the newest results on the shape-anchor class, and regenerated it before standing down. No document was re-sorted and no class was written by hand; the slot was claimed for the regeneration and released clean.

## Classes, biggest first

| class | documents | also failing in LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **217** | 147 |
| `59\_shape\_anchor` | **78** | 50 |
| `04\_chars\_missing` | **61** | 9 |
| `23\_line\_pitch` | **60** | 17 |
| `60\_text\_column\_right\_edge` | **56** | 36 |
| `17\_matched\_runs` | **53** | 18 |
| `47\_margins` | **46** | 40 |
| `45\_char\_accuracy` | **45** | 2 |
| `13\_text\_colours` | **33** | 1 |
| `43\_within\_10pt\_x` | **32** | 25 |
| `44\_header\_footer` | **30** | 12 |
| `25\_invisible\_text` | **15** | 7 |
| `26\_text\_overlap` | **13** | 13 |
| `05\_chars\_extra` | **12** | 10 |
| `35\_rotation` | **12** | 12 |

## Where the measurement stands

| | |
|:--|--:|
| measured in Google | **243** |
| refused on page count | **0** |
| clean in Google | **21** |
| round | 1 of 3 |
| phase | `fix` |

The top class is `18\_displacement` at 217 documents. Take one class at a time and let the gate decide.


## 21 Dec 16:57 IST - stood down: phase is fix. Nothing classified this run; the Google capability table was stale and has been regenerated before standing down.

## 22 Dec 19:48 IST - stood down: phase is fix. Nothing classified this run; the Google capability table checked current (up to date - 38 rows).
