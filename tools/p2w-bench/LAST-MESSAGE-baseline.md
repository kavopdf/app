  lo-leg     : BLIND - no LibreOffice result carries the engine in the tree
               (244 rows on other engines; RANKING.csv may describe an engine this tree does not contain)
  lo-leg     : BLIND - no LibreOffice result carries the engine in the tree
               (244 rows on other engines; RANKING.csv may describe an engine this tree does not contain)
# P2W Baseline - Run Report

**08 Dec 2026 · 04:30 IST**

> 128 of 244 documents are at or under 1% share@5px in LibreOffice. The corpus is 14.5% closer to the 15 Nov baseline than it started.

This run built nothing new - the corpus was already 244 of 244 PDFs and .docx - and measured every applicable document to completion; the verdict is `OK: no regressions against baseline`. The .txt half was restamped on the engine in the tree: 233 of 244 clean, 11 still failing, 0 newly failing. The `--lo-stale` pass then re-measured the LibreOffice half until every document carried the engine in the tree, 0 still stale, so that debt closed by measurement rather than by a fix, and the fixer's queue is shorter by that many rows. The two `lo-leg : BLIND` lines above are a false alarm, and I tested it before believing it: the stored rows carry the .docx engine hash, which equals `engine_fingerprint(fmt='docx')`, while the check compares them with the all-`.java` hash - two different quantities under one name, so no row is stale. That one-argument mismatch in regress.py is an instrument defect for the fixer or the watchdog, not something this run touches.

## Corpus

| | |
|:--|--:|
| Documents | **244** |
| .docx at or under 1% share@5px (LibreOffice) | **128** |
| .docx still open | **116** |
| .txt clean | **233** |
| .txt failing | **11** |
| Google measured | **53** of 244 |
| Google clean | **0** |

## Against the 15 Nov baseline

| | baseline | now | change |
|:--|--:|--:|--:|
| mean share@5 | 6.71 | **5.74** | -14.48% |
| documents improved at all (any fall) | | **72** | |
| documents worse than the 15 Nov baseline (frozen debt) | | **63** | LOOK |
| of those, new since the last measurement (what the gate refuses) | | **0** | none |

Regressions are a defect, not a result:

* `360_restaurant_menu` 34.43 -> 50.18
* `salary-slip-factory-wages` 18.09 -> 35.15
* `eq-fraction-03` 31.73 -> 31.83
* `price-list-2col-dense-right-aligned` 2.69 -> 27.89
* `marksheet-university-consolidated` 16.78 -> 27.14
* `03_stamp_vertical_90deg` 16.98 -> 23.28
* `mobile-bill` 18.48 -> 20.22
* `41_coloured_headings_white_bg` 0.00 -> 14.14
* `365_recipe_card` 0.02 -> 13.84
* `363_warranty_card` 10.58 -> 13.29

