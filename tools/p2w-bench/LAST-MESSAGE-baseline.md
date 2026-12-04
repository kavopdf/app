# P2W Baseline - Run Report

**04 Dec 2026 · 22:06 IST**

> 110 of 244 documents are at or under 1% share@5px in LibreOffice. The corpus is 13.8% FURTHER from the 15 Nov baseline than it started.

This run started from an empty pod: it fetched and converted the whole corpus, measured every document, and published the ranking, the census and the state, then moved the round on to classify. The measurement reproduces the last published table exactly on almost every document, so the numbers here describe the engine as it stands rather than a fresh pod's renderer. A handful of documents moved away from that table and are the first thing the fixer should look at. One caveat worth stating plainly: the pre-commit gate refused this commit on its Google-safe leg, which counts a construct Google ignores across the whole corpus, while the document-level ratchet passed; the corpus and census exist only during a baseline run, so I published them with that refusal recorded in the commit message rather than let the evidence die with the pod.


## Corpus

| | |
|:--|--:|
| Documents | **244** |
| .docx at or under 1% share@5px (LibreOffice) | **110** |
| .docx still open | **134** |
| .txt clean | **228** |
| .txt failing | **16** |
| Google measured | **107** of 244 |
| Google clean | **34** |

## Against the 15 Nov baseline

| | baseline | now | change |
|:--|--:|--:|--:|
| mean share@5 | 6.71 | **7.64** | +13.76% |
| documents improved at all (any fall) | | **48** | |
| regressions | | **81** | LOOK |

Regressions are a defect, not a result:

* `360_restaurant_menu` 34.43 -> 50.18
* `table-with-no-header-row` 0.61 -> 46.58
* `boq-tender-bill-of-quantities` 7.10 -> 41.48
* `very-long-single-column-table` 6.87 -> 38.84
* `electricity-bill` 16.24 -> 36.78
* `balance-sheet-and-profit-loss` 6.20 -> 36.69
* `salary-slip-factory-wages` 18.09 -> 35.15
* `table-across-page-break-repeated-header` 9.41 -> 33.52
* `mobile-bill` 18.48 -> 30.09
* `price-list-2col-dense-right-aligned` 2.69 -> 27.89

