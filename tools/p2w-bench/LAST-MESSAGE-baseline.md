# P2W Baseline - Run Report

**02 Dec 2026 · 11:57 IST**

> 98 of 214 documents are at or under 1% share@5px in LibreOffice. The corpus is 23.5% FURTHER from the 15 Nov baseline than it started.

The phase was `fix`, so this run did the `.txt` refresh the brief asks for outside a measure phase rather than claiming the round: it rebuilt the whole corpus on the engine in the tree, re-scored every `.txt` with the current verifier, and nothing moved - the table the repository already carries is the one this engine and this verifier reproduce, so the only change to commit is the engine stamp the `.txt` score now carries. Because that rebuild produced the full corpus anyway, the run also measured all of it; the result matches the committed table document for document, so the `.docx` table was left alone as the brief requires, and the commit gate passed. The three `.txt` failures are unchanged and remain the fixer's to close.

## Corpus

| | |
|:--|--:|
| Documents | **214** |
| .docx at or under 1% share@5px (LibreOffice) | **98** |
| .docx still open | **116** |
| .txt clean | **211** |
| .txt failing | **3** |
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

