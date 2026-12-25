# P2W Classifier - Run Report

**25 Dec 2026 · 03:55 IST**

> 36 classes cover 215 failing documents across 241 measured in Google.

This run was not the classify phase - the fixer holds it. It stood in only for the stale-table refresh the brief requires outside classify: the Google capability table had drifted behind the measurements arriving through the hour, so it was regenerated from the current gverify record and nothing else was touched. No class was regrouped, no document was re-ranked, and the phase was left where the fixer found it.

## Classes, biggest first

| class | documents | also failing in LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **207** | 147 |
| `59\_shape\_anchor` | **75** | 50 |
| `04\_chars\_missing` | **60** | 9 |
| `17\_matched\_runs` | **55** | 17 |
| `60\_text\_column\_right\_edge` | **55** | 34 |
| `23\_line\_pitch` | **53** | 17 |
| `45\_char\_accuracy` | **44** | 2 |
| `47\_margins` | **43** | 39 |
| `13\_text\_colours` | **33** | 1 |
| `43\_within\_10pt\_x` | **31** | 25 |
| `44\_header\_footer` | **30** | 12 |
| `26\_text\_overlap` | **15** | 13 |
| `25\_invisible\_text` | **14** | 6 |
| `05\_chars\_extra` | **12** | 10 |
| `10\_font\_sizes` | **10** | 5 |

## Where the measurement stands

| | |
|:--|--:|
| measured in Google | **241** |
| refused on page count | **0** |
| clean in Google | **28** |
| round | 1 of 3 |
| phase | `fix` |

The top class is `18\_displacement` at 207 documents. Take one class at a time and let the gate decide.

## 25 Dec 06:49 IST - stood down: phase is fix. Nothing classified this run. Google table current (classify_google.py --check exit 0, 36 rows).
