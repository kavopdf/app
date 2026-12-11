# P2W Baseline - Run Report

**12 Dec 2026 · 05:24 IST**

> 87 of 244 documents are at or under 1% share@5px in LibreOffice. The corpus is 116.5% FURTHER from the 15 Nov baseline than it started.

**This run was a `.txt` refresh, not a measure round.** The phase was `fix`, so the baseline slot was claimed for section 0 only. `p2w.py` rebuilt the corpus in a fresh pod (`corpus 244/244  docx 244/244  measured 243/243  remaining 0`) and `restamp_txt.py` re-scored all 244 rows: `244 scored | 0 documents newly clean, 0 newly failing, 244 unchanged`, `233 of 244 clean (95.5%), 0 not measured`. Nothing in the `.txt` table moved, because it had already been restamped and committed on engine `d4a98ed8996f9fa1` earlier that hour and health.py reported `current: True`; only §0's test, which read `state == 'superseded'` (unreachable while any document fails), disagreed. That test now reads `current`, the same field `round.py --release-baseline` reads, so the next run in a `fix` phase stands down instead of rebuilding the corpus to learn nothing. No LibreOffice regression debt was touched: `gverify.py --lo-stale` is a measure-phase step and this run measured nothing new for it to clear.


## Corpus

| | |
|:--|--:|
| Documents | **244** |
| .docx at or under 1% share@5px (LibreOffice) | **87** |
| .docx still open | **157** |
| .txt clean | **233** |
| .txt failing | **11** |
| Google measured | **221** of 244 |
| Google clean | **13** |

## Against the 15 Nov baseline

| | baseline | now | change |
|:--|--:|--:|--:|
| mean share@5 | 6.71 | **14.53** | +116.47% |
| documents improved at all (any fall) | | **45** | |
| documents worse than the 15 Nov baseline (frozen debt) | | **144** | LOOK |
| of those, new since the last measurement (what the gate refuses) | | **23** | STOP |

Regressions are a defect, not a result:

* `Account_Opening_Form_Fillable_filled` 97.62 -> 98.65
* `legal-indian-court-03` 0.01 -> 94.04
* `newsletter-3col-header-footer` 3.45 -> 90.37
* `newspaper-2col-fullwidth-headline` 3.46 -> 89.20
* `itr-computation-with-slab-table` 68.82 -> 80.81
* `77_arabic_rtl_document` 11.89 -> 79.59
* `script-tamil-01` 4.04 -> 75.64
* `eq-mixed-06` 11.38 -> 70.67
* `product-catalogue-code-left-price-right` 1.71 -> 70.44
* `78_mixed_english_devanagari_line` 13.51 -> 68.11

