# P2W Baseline - Run Report

**20 Dec 2026 · 19:09 IST**

> 83 of 244 documents are at or under 1% share@5px in LibreOffice. The corpus is 123.5% FURTHER from the 15 Nov baseline than it started.

This run measured nothing and fixed nothing, because it is not the baseline's turn: the phase came back `fix`, so the corpus belongs to the fixer. The one thing a stand-down run still owes is a current `.txt` table, and `health.py` reports it current against the engine in the tree, so there was nothing to refresh and no conversion loop or LibreOffice re-measurement was run. The regression-debt pass was not run either, since it needs a corpus this pod does not build. The conversion loop and any soffice render write no beacon, so their absence here is the honest reading, not a skipped step.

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
| mean share@5 | 6.71 | **15.01** | +123.49% |
| documents improved at all (any fall) | | **40** | |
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


## 20 Dec 19:09 IST - stood down: phase is fix. Nothing measured this run; the .txt table came back current, so there was nothing to refresh.

## 20 Dec 22:12 IST - stood down: phase is fix. Nothing measured this run; the .txt table is current (health.py stages.txt.current=True), so there was nothing to refresh.
