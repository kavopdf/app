# P2W Baseline - Run Report

**22 Dec 2026 · 10:13 IST**

> 83 of 244 documents are at or under 1% share@5px in LibreOffice. The corpus is 121.7% FURTHER from the 15 Nov baseline than it started.

This run did not measure. The phase is `fix`, so the corpus slot belongs to the fixer, and the brief's stand-down check came back `current` - the .txt table was committed after the engine, `verify_txt.py` and `restamp_txt.py` last moved, so there was no .txt half to refresh either. Nothing was converted, nothing was scored, nothing was claimed and no slot was taken. The tables below are the committed state as it stands.

## Corpus

| | |
|:--|--:|
| Documents | **244** |
| .docx at or under 1% share@5px (LibreOffice) | **83** |
| .docx still open | **161** |
| .txt clean | **233** |
| .txt failing | **11** |
| Google measured | **244** of 244 |
| Google clean | **21** |

## Against the 15 Nov baseline

| | baseline | now | change |
|:--|--:|--:|--:|
| mean share@5 | 6.71 | **14.88** | +121.68% |
| documents improved at all (any fall) | | **37** | |
| documents worse than the 15 Nov baseline (frozen debt) | | **154** | LOOK |
| of those, new since the last measurement (what the gate refuses) | | **0** | none |

Regressions are a defect, not a result:

* `Account_Opening_Form_Fillable_filled` 97.62 -> 99.02
* `041122-Account_Opening_Form` 98.65 -> 99.02
* `66_two_col_footnotes_bottom` 13.03 -> 78.06
* `itr-computation-with-slab-table` 68.82 -> 77.77
* `77_arabic_rtl_document` 11.89 -> 73.12
* `legal-indian-court-03` 0.01 -> 71.50
* `script-tamil-01` 4.04 -> 71.03
* `eq-mixed-06` 11.38 -> 70.67
* `product-catalogue-code-left-price-right` 1.71 -> 70.44
* `78_mixed_english_devanagari_line` 13.51 -> 67.24


## 22 Dec 10:13 IST - stood down: phase is fix. Nothing measured this run; the .txt table is current.
## 22 Dec 12:06 IST - stood down: phase is fix. Nothing measured this run: health.py reports the .txt table current (current: True), so no refresh was needed.

## 22 Dec 14:08 IST - stood down: phase is fix. Nothing classified this run.

## 22 Dec 21:14 IST - stood down: phase is fix. Nothing measured this run: health.py reports the .txt table current (current: True), so no refresh was needed.

## 23 Dec 04:10 IST - stood down: phase is fix. Nothing measured this run: health.py reports the .txt table current (current: True), so no refresh was needed; the fixer holds the slot.

## 23 Dec 06:07 IST - stood down: phase is fix. Nothing measured this run: health.py reports the .txt table current (current: True), so no refresh was needed.
