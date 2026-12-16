# P2W Baseline - Run Report

**17 Dec 2026 · 01:22 IST**

> 87 of 244 documents are at or under 1% share@5px in LibreOffice. The corpus is 106.5% FURTHER from the 15 Nov baseline than it started.

**This run was a `.txt` refresh, not a measure round.** The phase was `fix`, so the baseline slot was claimed for brief section 0 only. `p2w.py --validate` printed `GATE PASS`; the pod's corpus was already converted 244 of 244, and `p2w.py` then measured the whole corpus minus its one exempt document across three budget passes, one of which the call cap killed after it had saved its progress. `restamp_txt.py` re-scored the whole `.txt` table and printed `244 scored | 0 documents newly clean, 0 newly failing, 244 unchanged`, `233 of 244 clean (95.5%)`; `health.py` now reads the table as current against the engine in the tree. The `--lo-stale` pass this prompt asks for printed `re-measuring 0 of 0 stale` - the LibreOffice debt it exists to clear was already clear, so no regression row was cleared by measurement because none was stale. Nothing was fixed and no engine code was touched. No document's share@5px moved outside the noise floor against the committed table (`rank.py --dry-run`: `OK: no regressions against baseline`); the rows the table above marks STOP are the page-count refusals, which `gverify.py --report` counts as `refused (page count), both gates: google 7 of 244, libreoffice 0 of 244` - stage A debt, not movement from this run. One instrument correction: `cronreport.py` counted Google coverage by engine stamp alone and printed `Google measured 0 of 244` over a store `gverify.py --report` read as 244 of 244 current by docx bytes; it now delegates that rule to `gverify.py:_record_current`, so the two counters of one store agree.

## Corpus

| | |
|:--|--:|
| Documents | **244** |
| .docx at or under 1% share@5px (LibreOffice) | **87** |
| .docx still open | **157** |
| .txt clean | **233** |
| .txt failing | **11** |
| Google measured | **237** of 244 |
| Google clean | **13** |

## Against the 15 Nov baseline

| | baseline | now | change |
|:--|--:|--:|--:|
| mean share@5 | 6.71 | **13.86** | +106.49% |
| documents improved at all (any fall) | | **45** | |
| documents worse than the 15 Nov baseline (frozen debt) | | **146** | LOOK |
| of those, new since the last measurement (what the gate refuses) | | **7** | STOP |

Regressions are a defect, not a result:

* `Account_Opening_Form_Fillable_filled` 97.62 -> 99.02
* `041122-Account_Opening_Form` 98.65 -> 99.02
* `itr-computation-with-slab-table` 68.82 -> 80.12
* `77_arabic_rtl_document` 11.89 -> 73.12
* `legal-indian-court-03` 0.01 -> 71.50
* `script-tamil-01` 4.04 -> 71.03
* `eq-mixed-06` 11.38 -> 70.67
* `product-catalogue-code-left-price-right` 1.71 -> 70.44
* `78_mixed_english_devanagari_line` 13.51 -> 67.24
* `312_affidavit_stamp_paper` 1.07 -> 64.13

