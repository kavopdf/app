# P2W Baseline - Run Report

**14 Dec 2026 · 10:21 IST**

> 86 of 244 documents are at or under 1% share@5px in LibreOffice. The corpus is 112.4% FURTHER from the 15 Nov baseline than it started.


**This run was a `.txt` refresh, not a measure round.** The phase was `fix`, so the baseline slot was claimed for brief section 0 only: `p2w.py` rebuilt the corpus from the corpus-v1 release in this fresh pod and converted every document, `restamp_txt.py` then re-scored the whole `.txt` table and reported no verdict changed, and `health.py` now reads the table as current against the engine in the tree. Nothing was fixed and no LibreOffice regression debt was touched - `gverify.py --lo-stale` belongs to a measure round, and this run added no new evidence for it to clear. The one instrument change: `cronreport.py` was leaking the gate's own console lines above this report's title because it imported `regress` without capturing what that prints; a previous run had deleted the lines from the message by hand and they came straight back, so the generator now captures them at the source.

## Corpus

| | |
|:--|--:|
| Documents | **244** |
| .docx at or under 1% share@5px (LibreOffice) | **86** |
| .docx still open | **158** |
| .txt clean | **233** |
| .txt failing | **11** |
| Google measured | **229** of 244 |
| Google clean | **13** |

## Against the 15 Nov baseline

| | baseline | now | change |
|:--|--:|--:|--:|
| mean share@5 | 6.71 | **14.26** | +112.38% |
| documents improved at all (any fall) | | **45** | |
| documents worse than the 15 Nov baseline (frozen debt) | | **146** | LOOK |
| of those, new since the last measurement (what the gate refuses) | | **15** | STOP |

Regressions are a defect, not a result:

* `Account_Opening_Form_Fillable_filled` 97.62 -> 98.65
* `legal-indian-court-03` 0.01 -> 94.04
* `newspaper-2col-fullwidth-headline` 3.46 -> 89.20
* `itr-computation-with-slab-table` 68.82 -> 80.81
* `script-tamil-01` 4.04 -> 75.64
* `77_arabic_rtl_document` 11.89 -> 73.70
* `eq-mixed-06` 11.38 -> 70.67
* `product-catalogue-code-left-price-right` 1.71 -> 70.44
* `78_mixed_english_devanagari_line` 13.51 -> 68.11
* `312_affidavit_stamp_paper` 1.07 -> 64.13

