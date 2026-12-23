# P2W Classifier - Run Report

**23 Dec 2026 · 11:46 IST**

> 38 classes cover 217 failing documents across 244 measured in Google.

## Classes, biggest first

| class | documents | also failing in LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **208** | 148 |
| `59\_shape\_anchor` | **75** | 50 |
| `04\_chars\_missing` | **61** | 9 |
| `17\_matched\_runs` | **57** | 18 |
| `60\_text\_column\_right\_edge` | **55** | 36 |
| `23\_line\_pitch` | **53** | 17 |
| `45\_char\_accuracy` | **45** | 2 |
| `47\_margins` | **44** | 40 |
| `13\_text\_colours` | **34** | 1 |
| `43\_within\_10pt\_x` | **33** | 25 |
| `44\_header\_footer` | **30** | 12 |
| `25\_invisible\_text` | **15** | 6 |
| `26\_text\_overlap` | **15** | 13 |
| `05\_chars\_extra` | **12** | 10 |
| `35\_rotation` | **12** | 12 |

## Where the measurement stands

| | |
|:--|--:|
| measured in Google | **244** |
| refused on page count | **0** |
| clean in Google | **27** |
| round | 1 of 3 |
| phase | `fix` |

The top class is `18\_displacement` at 208 documents. Take one class at a time and let the gate decide.

## 23 Dec 11:46 IST - stood down: phase is fix. Nothing classified this run; the Google capability table checked current, so there was no table to regenerate. The report was rebuilt from the current measurement and the slot was never claimed.
## 23 Dec 14:55 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check reported the capability table up to date, so there was nothing to regenerate.
