# P2W Baseline - Run Report

**11 Dec 2026 · 07:18 IST**

> 89 of 244 documents are at or under 1% share@5px in LibreOffice. The corpus is 118.9% FURTHER from the 15 Nov baseline than it started.

This run took no measure round: the phase was `fix`, so it refreshed the `.txt` half instead. It rebuilt the corpus in a fresh pod, restamped every document with the verifier on the engine in the tree, and changed no verdict - the table now carries a current stamp over the same clean and failing sets. The LibreOffice regression queue came back already clean, so there was no debt left for the fixer to inherit.


## Corpus

| | |
|:--|--:|
| Documents | **244** |
| .docx at or under 1% share@5px (LibreOffice) | **89** |
| .docx still open | **155** |
| .txt clean | **233** |
| .txt failing | **11** |
| Google measured | **216** of 244 |
| Google clean | **13** |

## Against the 15 Nov baseline

| | baseline | now | change |
|:--|--:|--:|--:|
| mean share@5 | 6.71 | **14.69** | +118.85% |
| documents improved at all (any fall) | | **45** | |
| documents worse than the 15 Nov baseline (frozen debt) | | **142** | LOOK |
| of those, new since the last measurement (what the gate refuses) | | **28** | STOP |

Regressions are a defect, not a result:

* `Prakashan_Print_Fidelity_Handbook` 98.19 -> 100.00
* `Account_Opening_Form_Fillable_filled` 97.62 -> 98.65
* `legal-indian-court-03` 0.01 -> 94.04
* `newsletter-3col-header-footer` 3.45 -> 90.37
* `newspaper-2col-fullwidth-headline` 3.46 -> 89.20
* `itr-computation-with-slab-table` 68.82 -> 80.81
* `77_arabic_rtl_document` 11.89 -> 79.59
* `script-tamil-01` 4.04 -> 75.64
* `eq-mixed-06` 11.38 -> 70.67
* `product-catalogue-code-left-price-right` 1.71 -> 70.44

