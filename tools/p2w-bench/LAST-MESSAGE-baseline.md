# P2W Baseline - Run Report

**09 Dec 2026 · 11:22 IST**

> 148 of 244 documents are at or under 1% share@5px in LibreOffice. The corpus is 39.2% closer to the 15 Nov baseline than it started.

This run did not measure. The phase is `fix`, so the baseline slot was taken only to refresh the `.txt` half: the corpus was already complete on the engine in the tree, so no .docx score moved. All 244 .txt files were re-scored against the verifier in the tree - 0 newly clean, 0 newly failing, 244 unchanged, 233 clean and 11 failing - and only the .txt files were committed. No `--lo-stale` pass runs outside a measure phase, so 0 regression rows were cleared this run.

## Corpus

| | |
|:--|--:|
| Documents | **244** |
| .docx at or under 1% share@5px (LibreOffice) | **148** |
| .docx still open | **96** |
| .txt clean | **233** |
| .txt failing | **11** |
| Google measured | **54** of 244 |
| Google clean | **0** |

## Against the 15 Nov baseline

| | baseline | now | change |
|:--|--:|--:|--:|
| mean share@5 | 6.71 | **4.08** | -39.24% |
| documents improved at all (any fall) | | **82** | |
| documents worse than the 15 Nov baseline (frozen debt) | | **38** | LOOK |
| of those, new since the last measurement (what the gate refuses) | | **190** | STOP |

Regressions are a defect, not a result:

* `Prakashan_Print_Fidelity_Handbook` 98.19 -> 100.00
* `360_restaurant_menu` 34.43 -> 43.78
* `salary-slip-factory-wages` 18.09 -> 35.15
* `marksheet-university-consolidated` 16.78 -> 27.14
* `03_stamp_vertical_90deg` 16.98 -> 22.32
* `mobile-bill` 18.48 -> 20.22
* `marksheet-subject-left-marks-right` 4.55 -> 16.80
* `41_coloured_headings_white_bg` 0.00 -> 14.14
* `365_recipe_card` 0.02 -> 13.84
* `370_offer_letter` 3.47 -> 8.58

