# P2W Classifier - Run Report

**24 Dec 2026 · 14:55 IST**

> 36 classes cover 216 failing documents across 243 measured in Google.

This run was not the classify phase - the fixer holds it. It stood in only for the stale-table refresh the brief requires outside classify: the Google capability table had drifted behind the measurements arriving through the hour, so it was regenerated from the current gverify record and nothing else was touched. No class was regrouped, no document was re-ranked, and the phase was left where the fixer found it.

## Classes, biggest first

| class | documents | also failing in LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **208** | 148 |
| `59\_shape\_anchor` | **75** | 51 |
| `04\_chars\_missing` | **61** | 9 |
| `17\_matched\_runs` | **57** | 18 |
| `60\_text\_column\_right\_edge` | **55** | 36 |
| `23\_line\_pitch` | **53** | 17 |
| `45\_char\_accuracy` | **45** | 2 |
| `47\_margins` | **44** | 40 |
| `13\_text\_colours` | **34** | 1 |
| `43\_within\_10pt\_x` | **33** | 26 |
| `44\_header\_footer` | **30** | 12 |
| `25\_invisible\_text` | **15** | 6 |
| `26\_text\_overlap` | **15** | 14 |
| `05\_chars\_extra` | **12** | 10 |
| `10\_font\_sizes` | **10** | 5 |

## Where the measurement stands

| | |
|:--|--:|
| measured in Google | **243** |
| refused on page count | **0** |
| clean in Google | **28** |
| round | 1 of 3 |
| phase | `fix` |

The top class is `18\_displacement` at 208 documents. Take one class at a time and let the gate decide.


## 24 Dec 17:53 IST - stood down: phase is fix. Nothing classified this run. Google table current (classify_google.py --check exit 0).

## 24 Dec 18:53 IST - stood down: phase is fix. Nothing classified this run. Google table current (classify_google.py --check exit 0, 36 rows).
## 24 Dec 19:49 IST - stood down: phase is fix. Nothing classified this run. Google table current (classify_google.py --check exit 0, 36 rows).
## 24 Dec 20:50 IST - stood down: phase is fix. Nothing classified this run. Google table current (classify_google.py --check exit 0, 36 rows).
