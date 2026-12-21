# P2W Classifier - Run Report

**21 Dec 2026 · 05:54 IST**

> 38 classes cover 223 failing documents across 243 measured in Google.

This run found the pipeline already in the fix phase, checked the Google capability table against the measurement, found it behind the results and regenerated it before standing down. No document was reclassified and no class was re-sorted; the slot was claimed for the regeneration and released clean.

## Classes, biggest first

| class | documents | also failing in LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **217** | 147 |
| `59\_shape\_anchor` | **77** | 50 |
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

## 21 Dec 06:49 IST - stood down: phase is fix. Nothing classified this run. Google capability table checked and current (38 rows), so no refresh was needed.
