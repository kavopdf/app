# P2W Baseline - Run Report

**23 Dec 2026 · 22:12 IST**

> 83 of 244 documents are at or under 1% share@5px in LibreOffice. The corpus is 121.8% FURTHER from the 15 Nov baseline than it started.


This run found the phase in `fix`, not `measure`, so it converted nothing and re-scored nothing. The .txt table was already current against the engine and verifier in the tree, so no refresh was owed either, and no regression row came back new since the last measurement. The run stood down and left the measurement untouched for the fixer.

## Corpus

| | |
|:--|--:|
| Documents | **244** |
| .docx at or under 1% share@5px (LibreOffice) | **83** |
| .docx still open | **161** |
| .txt clean | **240** |
| .txt failing | **4** |
| Google measured | **244** of 244 |
| Google clean | **28** |

## Against the 15 Nov baseline

| | baseline | now | change |
|:--|--:|--:|--:|
| mean share@5 | 6.71 | **14.89** | +121.80% |
| documents improved at all (any fall) | | **36** | |
| documents worse than the 15 Nov baseline (frozen debt) | | **155** | LOOK |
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

