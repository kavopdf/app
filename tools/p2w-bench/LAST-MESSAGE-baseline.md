# P2W Baseline - Run Report

**22 Dec 2026 · 15:07 IST**

> 83 of 244 documents are at or under 1% share@5px in LibreOffice. The corpus is 121.7% FURTHER from the 15 Nov baseline than it started.

This run stood down. The phase on the clock was `fix`, not `measure`, so the slot is not mine; before standing down I checked whether the .txt half of the table was still current against the engine and the verifier in the tree, and it was - so there was nothing to convert, nothing to re-score and nothing to commit beyond this report. No documents were measured by this pass and no LibreOffice regression rows were cleared by it; the regression list below is the frozen debt the fixer owns, unchanged by me.

## Corpus

| | |
|:--|--:|
| Documents | **244** |
| .docx at or under 1% share@5px (LibreOffice) | **83** |
| .docx still open | **161** |
| .txt clean | **233** |
| .txt failing | **11** |
| Google measured | **244** of 244 |
| Google clean | **21** |

## Against the 15 Nov baseline

| | baseline | now | change |
|:--|--:|--:|--:|
| mean share@5 | 6.71 | **14.88** | +121.68% |
| documents improved at all (any fall) | | **37** | |
| documents worse than the 15 Nov baseline (frozen debt) | | **154** | LOOK |
| of those, new since the last measurement (what the gate refuses) | | **0** | none |

Regressions are a defect, not a result:

* `Account_Opening_Form_Fillable_filled` 97.62 -> 99.02
* `041122-Account_Opening_Form` 98.65 -> 99.02
* `66_two_col_footnotes_bottom` 13.03 -> 78.06
* `itr-computation-with-slab-table` 68.82 -> 77.77
* `77_arabic_rtl_document` 11.89 -> 73.12
* `legal-indian-court-03` 0.01 -> 71.50
* `script-tamil-01` 4.04 -> 71.03
* `eq-mixed-06` 11.38 -> 70.67
* `product-catalogue-code-left-price-right` 1.71 -> 70.44
* `78_mixed_english_devanagari_line` 13.51 -> 67.24

