  lo-leg     : BLIND - no LibreOffice result carries the engine in the tree
               (244 rows on other engines; RANKING.csv may describe an engine this tree does not contain)
  lo-leg     : BLIND - no LibreOffice result carries the engine in the tree
               (244 rows on other engines; RANKING.csv may describe an engine this tree does not contain)
# P2W Baseline - Run Report

**07 Dec 2026 · 09:39 IST**

> 110 of 244 documents are at or under 1% share@5px in LibreOffice. The corpus is 13.5% FURTHER from the 15 Nov baseline than it started.

**This run.** It started on an empty pod, so the instrument came first: `p2w.py --validate` printed GATE PASS, then the corpus was downloaded, converted and measured across ten passes until nothing was left unmeasured. The `--lo-stale 69` pass ran after it, and the rows it reached now carry the engine in the tree instead of a retired one - which is why the lo-leg line above still names the rows this pass did not reach; the pass is resumable and those rows are the next run's work. One commit landed from this run: the construct mark re-based onto this engine's own output, because six of its per-document counts had been recorded over a mixed store and the gate was refusing engine commits for a spread that was the mark's error rather than the diff's. The .txt restamp taken here did not land - origin moved the engine to 27973b1ea511bf00 while the pass was running, and its own restamp is the 233 clean in the table.


## Corpus

| | |
|:--|--:|
| Documents | **244** |
| .docx at or under 1% share@5px (LibreOffice) | **110** |
| .docx still open | **134** |
| .txt clean | **233** |
| .txt failing | **11** |
| Google measured | **171** of 244 |
| Google clean | **54** |

## Against the 15 Nov baseline

| | baseline | now | change |
|:--|--:|--:|--:|
| mean share@5 | 6.71 | **7.62** | +13.50% |
| documents improved at all (any fall) | | **56** | |
| documents worse than the 15 Nov baseline (frozen debt) | | **84** | LOOK |
| of those, new since the last measurement (what the gate refuses) | | **0** | none |

Regressions are a defect, not a result:

* `360_restaurant_menu` 34.43 -> 50.18
* `table-with-no-header-row` 0.61 -> 46.58
* `boq-tender-bill-of-quantities` 7.10 -> 41.48
* `very-long-single-column-table` 6.87 -> 38.84
* `electricity-bill` 16.24 -> 36.78
* `balance-sheet-and-profit-loss` 6.20 -> 36.69
* `salary-slip-factory-wages` 18.09 -> 35.15
* `table-across-page-break-repeated-header` 9.41 -> 33.52
* `eq-fraction-03` 31.73 -> 31.83
* `mobile-bill` 18.48 -> 30.09

