# P2W Baseline - Run Report

**30 Nov 2026 · 10:50 IST**

> 127 of 214 documents are at or under 1% share@5px in LibreOffice. The corpus is -9.1% closer to the 15 Nov baseline than it started.

This run converted the corpus from the four release zips and measured every document with the engine as it stands in the tree, and the measurement is complete. The commit gate then refused the publish: against the table already in the repository the engine moves several documents further from the baseline, and the gate does not let a table that records a regression become the new reference. So the fresh tables sit in this report and in the Drive copy rather than in the repository; nothing was fixed, reverted or re-classified here, because measuring is this run's whole job. The slot is released for the next run.

## Corpus

| | |
|:--|--:|
| Documents | **214** |
| .docx at or under 1% share@5px (LibreOffice) | **127** |
| .docx still open | **87** |
| .txt clean | **209** |
| .txt failing | **5** |
| Google measured | **206** of 214 |
| Google clean | **48** |

## Against the 15 Nov baseline

| | baseline | now | |
|:--|--:|--:|:--|
| mean share@5 | 6.15 | **6.71** | +9.12% |
| documents improved at all (any fall) | | **46** | |
| regressions | | **31** | LOOK |

Regressions are a defect, not a result:

* `table-with-no-header-row` 0.61 -> 47.48
* `boq-tender-bill-of-quantities` 7.10 -> 41.95
* `very-long-single-column-table` 6.87 -> 41.14
* `electricity-bill` 16.24 -> 36.78
* `balance-sheet-and-profit-loss` 6.20 -> 36.69
* `salary-slip-factory-wages` 18.09 -> 35.15
* `table-across-page-break-repeated-header` 9.41 -> 33.52
* `mobile-bill` 18.48 -> 30.09
* `mutual-fund-statement` 12.05 -> 27.80
* `property-tax-receipt` 10.78 -> 27.45

