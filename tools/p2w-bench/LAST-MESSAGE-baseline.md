# P2W Baseline - Run Report

**01 Dec 2026 · 15:59 IST**

> 98 of 214 documents are at or under 1% share@5px in LibreOffice. The corpus is 23.5% FURTHER from the 15 Nov baseline than it started.

This run started from an empty pod: it converted the corpus with the engine in the tree, measured every document on both axes, rebuilt the census, and moved the round out of measure into classify. No engine code was touched - measuring is the whole job here - and the regression list below is exactly what the fixer inherits. One caveat on the trail: the conversion loop and the soffice renders write no beacon, so the timeline understates what this run did.

## Corpus

| | |
|:--|--:|
| Documents | **214** |
| .docx at or under 1% share@5px (LibreOffice) | **98** |
| .docx still open | **116** |
| .txt clean | **210** |
| .txt failing | **4** |
| Google measured | **206** of 214 |
| Google clean | **52** |

## Against the 15 Nov baseline

| | baseline | now | change |
|:--|--:|--:|--:|
| mean share@5 | 6.15 | **7.59** | +23.48% |
| documents improved at all (any fall) | | **47** | |
| regressions | | **84** | LOOK |

Regressions are a defect, not a result:

* `360_restaurant_menu` 34.43 -> 50.18
* `table-with-no-header-row` 0.61 -> 47.48
* `boq-tender-bill-of-quantities` 7.10 -> 41.95
* `very-long-single-column-table` 6.87 -> 41.14
* `electricity-bill` 16.24 -> 36.78
* `balance-sheet-and-profit-loss` 6.20 -> 36.69
* `salary-slip-factory-wages` 18.09 -> 35.15
* `03_stamp_vertical_90deg` 16.98 -> 34.38
* `table-across-page-break-repeated-header` 9.41 -> 33.52
* `mobile-bill` 18.48 -> 30.09

