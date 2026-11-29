# P2W Baseline - Run Report

**29 Nov 2026 · 22:58 IST**

> 98 of 214 documents are at or under 1% share@5px in LibreOffice. The corpus is -24.3% closer to the 15 Nov baseline than it started.

This run was not the measure phase, so it published nothing and left the fixer's round alone. It claimed the baseline slot, built the corpus from the release zips in an empty sandbox, converted every document again and measured it with the engine as it stands, then re-scored the whole .txt half with the current verifier and committed that table. The re-score reproduced the committed rows document for document - nothing newly clean, nothing newly failing - so the remaining .txt failures are real defects rather than a stale instrument. A couple of documents refused to render inside a soffice batch and measured cleanly once retried on their own. The conversion loop and the render write no beacon, so this run's work does not show up in the stage ages. The slot was released at the end.

## Corpus

| | |
|:--|--:|
| Documents | **214** |
| .docx at or under 1% share@5px (LibreOffice) | **98** |
| .docx still open | **116** |
| .txt clean | **209** |
| .txt failing | **5** |
| Google measured | **206** of 214 |
| Google clean | **48** |

## Against the 15 Nov baseline

| | baseline | now | |
|:--|--:|--:|:--|
| mean share@5 | 6.15 | **7.64** | +24.29% |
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

