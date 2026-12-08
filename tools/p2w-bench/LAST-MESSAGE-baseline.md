# P2W Baseline - Run Report

**09 Dec 2026 · 01:21 IST**

> 144 of 244 documents are at or under 1% share@5px in LibreOffice. The corpus is 25.5% closer to the 15 Nov baseline than it started.


This run came up in the `fix` phase, so it measured no new work of its own: it rebuilt the corpus from the four release zips (244 of 244) and measured the .docx side to completion, with nothing left remaining. It restamped the .txt half (244 scored, 233 clean, 11 failing, 244 unchanged) and committed only those .txt files. It also spent the run on the regression debt: `gverify.py --lo-stale` re-measured the LibreOffice side of the corpus onto the engine in the tree, pass after pass until 0 were still stale, with 0 failed. The gate no longer reads the LO leg as blind, no document got worse, and no new one joined the debt.

## Corpus

| | |
|:--|--:|
| Documents | **244** |
| .docx at or under 1% share@5px (LibreOffice) | **144** |
| .docx still open | **100** |
| .txt clean | **233** |
| .txt failing | **11** |
| Google measured | **0** of 244 |
| Google clean | **0** |

## Against the 15 Nov baseline

| | baseline | now | change |
|:--|--:|--:|--:|
| mean share@5 | 6.71 | **5.00** | -25.48% |
| documents improved at all (any fall) | | **78** | |
| documents worse than the 15 Nov baseline (frozen debt) | | **41** | LOOK |
| of those, new since the last measurement (what the gate refuses) | | **0** | none |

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

