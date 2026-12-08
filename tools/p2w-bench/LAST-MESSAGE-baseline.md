# P2W Baseline - Run Report

**08 Dec 2026 · 20:22 IST**

> 144 of 244 documents are at or under 1% share@5px in LibreOffice. The corpus is 22.3% closer to the 15 Nov baseline than it started.

This was a `fix`-phase run, not a measure: the .txt row read `moving`, so the corpus was rebuilt from empty with `p2w.py` after its own gate self-test passed, and every .txt file was re-scored on the engine now in the tree. Nothing moved - 0 newly clean, 0 newly failing - and the new STATE-TXT.json names the engine the table was measured on. The `--lo-stale` regression pass did not run, because that debt belongs to a measure phase. Release needed `--force`: `health.py` can only print `superseded` when no .txt check fails, and 11 still do.

## Corpus

| | |
|:--|--:|
| Documents | **244** |
| .docx at or under 1% share@5px (LibreOffice) | **144** |
| .docx still open | **100** |
| .txt clean | **233** |
| .txt failing | **11** |
| Google measured | **54** of 244 |
| Google clean | **0** |

## Against the 15 Nov baseline

| | baseline | now | change |
|:--|--:|--:|--:|
| mean share@5 | 6.71 | **5.22** | -22.32% |
| documents improved at all (any fall) | | **74** | |
| documents worse than the 15 Nov baseline (frozen debt) | | **45** | LOOK |
| of those, new since the last measurement (what the gate refuses) | | **0** | none |

Regressions are a defect, not a result:

* `Prakashan_Print_Fidelity_Handbook` 98.19 -> 100.00
* `360_restaurant_menu` 34.43 -> 43.78
* `salary-slip-factory-wages` 18.09 -> 35.15
* `eq-fraction-03` 31.73 -> 31.75
* `marksheet-university-consolidated` 16.78 -> 27.14
* `03_stamp_vertical_90deg` 16.98 -> 22.32
* `mobile-bill` 18.48 -> 20.22
* `marksheet-subject-left-marks-right` 4.55 -> 16.80
* `41_coloured_headings_white_bg` 0.00 -> 14.14
* `365_recipe_card` 0.02 -> 13.84

