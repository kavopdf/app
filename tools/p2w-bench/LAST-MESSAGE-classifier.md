# P2W Classifier - Run Report

**19 Dec 2026 · 21:05 IST**

> 39 classes cover 231 failing documents across 244 measured in Google.

This run found the pipeline already in the fix phase, with the Google capability table current against the measurement, so it stood down instead of re-sorting a table the fixer is already working from. Nothing was reclassified; the slot was released clean.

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
| `26\_text\_overlap` | **13** | 13 |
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

## 20 Dec 03:45 IST - stood down: phase is fix. Nothing classified this run.

## 20 Dec 17:46 IST - stood down: phase is fix. Nothing classified this run; Google capability table checked and already current.
## 20 Dec 20:50 IST - stood down: phase is fix. Nothing classified this run; Google capability table checked and already current.
## 21 Dec 02:48 IST - stood down: phase is fix. Nothing classified this run; Google capability table checked and already current.
