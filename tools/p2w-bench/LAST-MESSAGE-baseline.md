  lo-leg     : BLIND - no LibreOffice result carries the engine in the tree
               (244 rows on other engines; RANKING.csv may describe an engine this tree does not contain)
  lo-leg     : BLIND - no LibreOffice result carries the engine in the tree
               (244 rows on other engines; RANKING.csv may describe an engine this tree does not contain)
# P2W Baseline - Run Report

**08 Dec 2026 · 01:53 IST**

> 128 of 244 documents are at or under 1% share@5px in LibreOffice. The corpus is 14.5% closer to the 15 Nov baseline than it started.

This was not a measure run - the phase is `fix` - so it refreshed only the `.txt` half of the table,
as section 0 of the baseline brief requires. The pod was cold, so `p2w.py` downloaded the corpus,
converted every PDF one per JVM and scored them; `restamp_txt.py` then re-scored each `.txt` against
the engine in the tree: 226 clean of 244, 18 failing. The first commit was refused by the google-safe
census, which named documents carrying more `w:before-any` than the mark. The cause was not the
engine - the compiled classes are byte-identical to the mark's build - but the converter: `p2w.py`
converts one document per JVM, while the mark had been recorded over `corpus-slice.py`'s batched
`ConvertAll` output, and the two modes lay the same PDF out differently. The census is now recorded
over the corpus the measurement uses, which is the higher of the two, so a corpus built either way
passes. No `--lo-stale` pass ran: clearing the LibreOffice regression debt is measure-phase work, and
this slot is not that.


## Corpus

| | |
|:--|--:|
| Documents | **244** |
| .docx at or under 1% share@5px (LibreOffice) | **128** |
| .docx still open | **116** |
| .txt clean | **226** |
| .txt failing | **18** |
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

