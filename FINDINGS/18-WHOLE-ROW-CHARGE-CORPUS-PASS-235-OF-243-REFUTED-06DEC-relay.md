# 18_displacement: the whole-row-charge patch measured on 235 of 243 documents - 42 improve, 6 get worse, REFUTED

**06 Dec 2026 · relay fixer slot 12:27 IST · engine in tree + the 05 Dec patch · 235-document corpus pass · REVERTED**

## Why this run existed

`FINDINGS/18-WHOLE-ROW-CHARGE-PATCH-VERIFIED-AND-THE-SCORE-STORE-MIXES-ENGINES-06DEC-relay.md` left one job:
apply `patches/whole-row-charge-paid-below-baseline-05dec.patch`, convert the corpus, score it until every
record is fresh, `rank.py`, `regress.py --stamp`, `regress.py --check`, commit. Twelve documents had been
measured before and after; the corpus had not. This run did that corpus pass.

## What was done

1. `git apply tools/p2w-bench/patches/whole-row-charge-paid-below-baseline-05dec.patch` - clean.
2. `pod-prep.sh` recompiled 12 engine sources into `out/`; the corpus converted 244/244 on the new engine
   `a2d2f9e350011f02` (stamp written 07:17).
3. `score-slice.py` in eight slices: 0 -> 42 -> 82 -> 138 -> 186 -> 223 -> 235 of 243.
4. The last 8 would not render inside any budget this slot had left (below).

## The result, over the 235 documents that carry a score on both engines

`share5` is the fraction of text pixels more than 5 pt from where the source put them. A fall is improvement.
Before = `benchmarks/RANKING.csv` (engine `ebbffd9f8191d9ca`); after = `dist2/` on `a2d2f9e350011f02`.

| | documents |
|:--|--:|
| improved by more than 0.005 | **42** |
| unchanged | 187 |
| **worse by more than 0.005** | **6** |

Corpus mean `share5` over those 235: **6.385 -> 5.740** (-0.645).

### The six that get worse

| document | before | after | delta |
|:--|--:|--:|--:|
| `marksheet-subject-left-marks-right` | 10.71 | **17.93** | **+7.22** |
| `68_journal_wide_table_spanning` | 5.29 | **9.60** | +4.31 |
| `salary-slip-corporate` | 2.45 | **4.04** | +1.59 |
| `326_itr_computation` | 2.38 | **3.81** | +1.43 |
| `purchase-order` | 14.34 | **15.14** | +0.80 |
| `600_reviewed_invoice_with_annotations` | 51.25 | **51.95** | +0.70 |

### The wins the patch is worth, reproduced at corpus scale

| document | before | after |
|:--|--:|--:|
| `price-list-2col-dense-right-aligned` | 27.89 | **2.69** |
| `bus-timetable-station-left-times-right` | 11.40 | **0.27** |
| `74_balance_sheet_indented_subitems` | 4.80 | **0.03** |

The three numbers the 05 Dec finding published reproduce to the decimal on a corpus pass, so the patch does
what it claims. It also costs 7.22 share-points on one document, and that is the whole verdict.

## The verdict: REFUTED as written, and it is the `marksheet` class that refutes it

`regress.py --check` is a corpus claim and the patch fails it: `marksheet-subject-left-marks-right`
10.71 -> 17.93 is a rise, not a fall. The 06:58 run had already seen 10.71 -> 18.42 on the same document in
one-document isolation; the corpus pass confirms it is not a render accident. The patch was reverted
(`git checkout -- app/`, engine recompiled), and nothing was committed.

What is left is a real and separable question, and it is now cheap to ask: the branch fires on
`cellPlaced && t.parasAt(r,c).size() < 2`. `marksheet` and `price-list` are both single-paragraph,
page-placed cells, so the condition does not separate them. Whatever distinguishes a marksheet row from a
price-list row - the number of rungs, whether the cell's own line box already fills the row, or the row's
`w:trHeight` source - is the next thing to measure, and it is a one-document probe now that the two
populations are named.

## Why it is not a commit

`rank.py` refused with `measured 235 document(s), the corpus expects 243`, so the published table was never
written and `regress.py --stamp` was never run. Even had it published, the six rises above are what the gate
exists to refuse.

## The last 8, named

`041122-Account_Opening_Form` rendered in 230 s on its own and scored. These did not render inside a 230 s
launch, in this order: `Prakashan_Print_Fidelity_Handbook`, `Account_Opening_Form_Fillable_filled`,
`very-long-single-column-table`, `bank-statement-5-pages`, `gst-invoice-multipage-item-table`,
`324_loan_amortisation_schedule`, `412_page_labels_roman`, `416_many_tiny_pages`. Each is a multi-page
document whose soffice render exceeds a quarter of an hour in total; a slot that wants 243/243 must start the
scoring pass in its first ten minutes, not its thirtieth.

## Pod state left behind

The engine is reverted and recompiled (`pod-prep.sh` step 6 ran). `pod-prep.sh` then began reconverting the
corpus on the base engine and was cut off by the slot; `corpus-slice.py` finishes it idempotently, and the
stamp names whichever engine it finished on. Nothing in `benchmarks/` was written by this run.
