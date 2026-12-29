# P2W Classifier - Run Report

**25 Dec 2026 · 10:49 IST**

> 36 classes cover 216 failing documents across 244 measured in Google.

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
| `26\_text\_overlap` | **15** | 13 |
| `05\_chars\_extra` | **12** | 10 |
| `10\_font\_sizes` | **10** | 5 |

## Where the measurement stands

| | |
|:--|--:|
| measured in Google | **244** |
| refused on page count | **0** |
| clean in Google | **28** |
| round | 1 of 3 |
| phase | `fix` |

The top class is `18\_displacement` at 208 documents. Take one class at a time and let the gate decide.

## 25 Dec 12:50 IST - stood down: phase is fix. Nothing classified this run; the Google table was checked and is current.
## 25 Dec 19:46 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the table is current.
## 26 Dec 03:48 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current.
## 26 Dec 04:46 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current.
## 26 Dec 06:44 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current.
## 26 Dec 08:53 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (36 rows).
## 26 Dec 13:47 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (36 rows).
## 26 Dec 15:51 IST - stood down: phase is fix. The Google table was stale; claimed the classifier slot, regenerated DEFECT-CLASSES-GOOGLE.md and DOCS-RANKING-GOOGLE.md, released the slot. Nothing else classified.
## 26 Dec 19:52 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (36 rows).
## 26 Dec 22:46 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (36 rows).
## 27 Dec 00:49 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (36 rows).
## 27 Dec 02:45 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (36 rows).
## 27 Dec 04:51 IST - stood down: phase is fix. The Google table was stale (35 rows); claimed the classifier slot, regenerated DEFECT-CLASSES-GOOGLE.md and DOCS-RANKING-GOOGLE.md, released the slot. Nothing else classified.
## 27 Dec 09:47 IST - stood down: phase is fix. The Google table was stale (35 rows); claimed the classifier slot, regenerated DEFECT-CLASSES-GOOGLE.md, released the slot. Nothing else classified.
## 27 Dec 12:53 IST - stood down: phase is fix. The Google table was stale (35 rows); claimed the classifier slot, regenerated DEFECT-CLASSES-GOOGLE.md and DOCS-RANKING-GOOGLE.md, released the slot. Nothing else classified.
## 27 Dec 13:49 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 27 Dec 20:52 IST - stood down: phase is fix. The Google table was stale (35 rows); claimed the classifier slot, regenerated DEFECT-CLASSES-GOOGLE.md and DOCS-RANKING-GOOGLE.md, released the slot. Nothing else classified.
## 27 Dec 21:44 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 27 Dec 22:53 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 28 Dec 00:53 IST - stood down: phase is fix. Nothing classified this run; the Google capability table was stale (35 rows) and was regenerated.
## 28 Dec 02:50 IST - stood down: phase is fix. The Google capability table was stale (35 rows); claimed the classifier slot, regenerated DEFECT-CLASSES-GOOGLE.md and DOCS-RANKING-GOOGLE.md, released the slot. Nothing else classified.
## 28 Dec 03:45 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 28 Dec 04:46 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 28 Dec 06:45 IST - stood down: phase is fix. The Google capability table was stale (35 rows); claimed the classifier slot, regenerated DEFECT-CLASSES-GOOGLE.md, released the slot. Nothing else classified.
## 28 Dec 08:49 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 28 Dec 11:48 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 28 Dec 15:53 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 28 Dec 17:45 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 28 Dec 18:51 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 28 Dec 22:51 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 29 Dec 00:47 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 29 Dec 03:54 IST - stood down: phase is fix. Nothing classified this run.
## 29 Dec 06:44 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 29 Dec 09:46 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 29 Dec 10:52 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 29 Dec 15:49 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 29 Dec 16:48 IST - stood down: phase is fix. The Google capability table was stale (35 rows); claimed the classifier slot, regenerated DEFECT-CLASSES-GOOGLE.md, released the slot. Nothing else classified.
