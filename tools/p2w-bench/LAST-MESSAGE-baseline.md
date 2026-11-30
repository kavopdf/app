# P2W Baseline - Run Report

**30 Nov 2026 · 11:58 IST**

> 127 of 214 documents are at or under 1% share@5px in LibreOffice. The corpus is -9.1% closer to the 15 Nov baseline than it started.

This run built the corpus from the release zips, converted every PDF with the engine as it stands in the tree, and measured the whole corpus rather than a chunk of it - the census ran on the same run, because the source PDFs and the produced .docx files only exist while it is measuring. The measurement is complete, and the commit gate then refused to publish it: against the table already in the repository some documents read worse, and that gate has no override. So the fresh tables are here and in the Drive copy instead of the repository, and this run did not fix, revert or re-classify anything - measuring is its whole job.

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

