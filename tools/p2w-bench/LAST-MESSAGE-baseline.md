# P2W Baseline - Run Report

**10 Dec 2026 · 12:18 IST**

> 90 of 244 documents are at or under 1% share@5px in LibreOffice. The corpus is 117.6% FURTHER from the 15 Nov baseline than it started.

This was a fix-phase run: nothing was claimed for fixing and no engine code was touched. The corpus was rebuilt from an empty pod and every document converted and measured, and the resulting .docx table matched the one already committed row for row, so the numbers above reproduce on the engine in the tree. The .txt half was then re-scored on that same engine and came back with every verdict where it already was - the open .txt failures are real work for the fixer, not an artefact of a retired instrument.

## Corpus

| | |
|:--|--:|
| Documents | **244** |
| .docx at or under 1% share@5px (LibreOffice) | **90** |
| .docx still open | **154** |
| .txt clean | **233** |
| .txt failing | **11** |
| Google measured | **184** of 244 |
| Google clean | **10** |

## Against the 15 Nov baseline

| | baseline | now | change |
|:--|--:|--:|--:|
| mean share@5 | 6.71 | **14.61** | +117.55% |
| documents improved at all (any fall) | | **46** | |
| documents worse than the 15 Nov baseline (frozen debt) | | **139** | LOOK |
| of those, new since the last measurement (what the gate refuses) | | **60** | STOP |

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

