# P2W Classifier - Run Report

**29 Dec 2026 · 20:46 IST**

> 35 classes cover 208 failing documents across 244 measured in Google.

This run stood down: the phase is fix, not classify. The Google capability table was stale, so the classifier slot was claimed, the table regenerated from the latest Google measurements, and the slot released. Nothing else was classified.

## Classes, biggest first

| class | documents | also failing in LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **200** | 144 |
| `59\_shape\_anchor` | **74** | 49 |
| `04\_chars\_missing` | **61** | 10 |
| `17\_matched\_runs` | **51** | 17 |
| `23\_line\_pitch` | **49** | 17 |
| `45\_char\_accuracy` | **45** | 2 |
| `47\_margins` | **39** | 34 |
| `60\_text\_column\_right\_edge` | **36** | 29 |
| `13\_text\_colours` | **32** | 0 |
| `44\_header\_footer` | **29** | 12 |
| `43\_within\_10pt\_x` | **29** | 24 |
| `26\_text\_overlap` | **15** | 12 |
| `05\_chars\_extra` | **12** | 10 |
| `25\_invisible\_text` | **11** | 5 |
| `10\_font\_sizes` | **9** | 4 |

## Where the measurement stands

| | |
|:--|--:|
| measured in Google | **244** |
| refused on page count | **0** |
| clean in Google | **36** |
| round | 1 of 3 |
| phase | `fix` |

The top class is `18\_displacement` at 200 documents. Take one class at a time and let the gate decide.

## 29 Dec 22:53 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 30 Dec 00:50 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current.
## 30 Dec 04:46 IST - stood down: phase is fix. Nothing classified this run.
## 30 Dec 06:54 IST - stood down: phase is fix. Classify_google table was stale, so the Google capability table was regenerated and committed; nothing else classified this run.
## 30 Dec 09:50 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current.
## 30 Dec 11:53 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current.
## 30 Dec 21:50 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current.
## 30 Dec 23:46 IST - stood down: phase is fix. Classify_google table was stale, so the Google capability table was regenerated and committed; nothing else classified this run.
## 31 Dec 03:50 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current.
## 31 Dec 09:53 IST - stood down: phase is fix. Classify_google table was stale, so the Google capability table was regenerated and committed; nothing else classified this run.
## 31 Dec 12:49 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current.
## 31 Dec 14:52 IST - stood down: phase is fix. Classify_google table was stale, so the Google capability table was regenerated and committed; nothing else classified this run.
## 31 Dec 22:52 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 01 Jan 02:49 IST - stood down: phase is fix. Classify_google table was stale, so the Google capability table was regenerated and committed; nothing else classified this run.
## 01 Jan 03:45 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current.
## 01 Jan 12:51 IST - stood down: phase is fix. Classify_google table was stale, so the Google capability table was regenerated and committed; nothing else classified this run.
## 01 Jan 15:52 IST - stood down: phase is fix. Nothing classified this run.
## 01 Jan 17:46 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 01 Jan 23:50 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 02 Jan 00:50 IST - stood down: phase is fix. Classify_google table was stale, so the Google capability table was regenerated and committed; nothing else classified this run.
## 02 Jan 01:51 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 02 Jan 04:51 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 02 Jan 05:44 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 02 Jan 06:48 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 02 Jan 15:53 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
## 02 Jan 17:45 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current.
## 02 Jan 22:52 IST - stood down: phase is fix. Nothing classified this run; classify_google.py --check says the Google table is current (35 rows).
