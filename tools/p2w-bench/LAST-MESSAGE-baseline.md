  docx bytes : 240 of 243 .docx unchanged in this build (engine fd52b32025558764, 3 of 244 moved)
  google-leg : all 244 results carry the engine in the tree
  docx bytes : 240 of 243 .docx unchanged in this build (engine fd52b32025558764, 3 of 244 moved)
  google-leg : all 244 results carry the engine in the tree
# P2W Baseline - Run Report

**12 Dec 2026 · 03:18 IST**

> 87 of 244 documents are at or under 1% share@5px in LibreOffice. The corpus is 116.5% FURTHER from the 15 Nov baseline than it started.

This run took no measure round: the phase was `fix`, so it rebuilt the corpus from the
release in a fresh pod, re-scored every `.txt` row against the verifier on the engine in the tree,
and reproduced the published table exactly - nothing moved, and the stamp now names that engine.
The LibreOffice regression queue the fixer inherits came back with nothing stale, so the debt pass
had no rows left to clear. The `.txt` row reads `stopped` in health.py only because the table's own
bytes have not changed for a while, not because the table is out of date.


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

