# The third leg was measured for the first time — and P-A fails it

**29 Nov 2026 · relay fixer slot 19:22 IST · engine `4fa5e1e4e9352264` = HEAD `f4ce54f257d15f1c` + `29NOV-PA-FIT-RESERVE.patch` · patch REVERTED, not committed**

Two things were unknown when this run started, and both are now measured:

1. **Can the docx score table be produced inside a slot at all?** Yes. Conversion 214/214 in 4
   `corpus-slice.py -j 4` calls (about 14 min), scoring 203/213 in 9 `p2w.py --budget 250` calls
   (about 43 min). Total **~57 minutes of pure work**, which is most of a 90-minute slot. `rank.py`
   and the `gate.py` extractions committed earlier today are sufficient plumbing; nothing was missing
   but time and a corpus.
2. **Does P-A (fit-reserve) survive a corpus-wide score?** **No.** Against the committed table on the
   same instrument, **137 of 203 documents reproduce to ±0.01, 10 improve, and 56 get worse** — a net
   **−222.7 share5 points** (gains +113.7) with a median delta of exactly 0.00. No document changed its page count on
   either engine. So the patch's squeeze fires on 56 documents and prevents no page break in the
   LibreOffice proxy: it buys its two Google page-count wins by moving body text on a quarter of the
   corpus.

## The measurement, in full

| step | command | measured |
|:--|:--|:--|
| patch applied | `git apply FINDINGS/29NOV-PA-FIT-RESERVE.patch` | clean, 9+/5− in `DocxWriter.java` |
| engine built | `build-engine.sh` | 44 s |
| corpus converted | `corpus-slice.py --budget 230 -j 4` × 4 | **214/214, 0 failed**, stamp `4fa5e1e4e9352264`, 51/51/51/26 per slice |
| corpus scored | `p2w.py --budget 250` × 9 | **203 of 213** (`416_many_tiny_pages` is EXEMPT) |
| compared | `dist2/*.json` vs `benchmarks/RANKING.csv` | table below; every row in `PA-PATCH-CORPUS-SCORE-29NOV.csv` |

Score rate measured, not quoted: the first call scored 26 documents in 250 s because it spent 115 s
building the engine; after that, **20–59 documents per call**, mean ≈23. The 48–72 per 250 s figure at
`p2w.py:658` is optimistic on this pod by about 2x, and a slot must plan on ~9 scoring calls.

### The ten worst, and the shape of them

| document | share5 | max_pt |
|:--|--:|--:|
| `price-list-2col-dense-right-aligned` | 27.89 → **2.69** | 8.64 → 7.20 |
| `75_merged_header_cell_three_columns` | 26.77 → **7.56** | 20.16 → 20.16 |
| `03_stamp_vertical_90deg` | 34.38 → **16.98** | 8.16 → 5.76 |
| `360_restaurant_menu` | 50.18 → **34.43** | 46.08 → 45.60 |
| `bus-timetable-station-left-times-right` | 11.40 → **0.27** | 12.96 → 12.96 |
| `price-list-right-aligned-amounts` | 12.37 → **1.79** | 6.24 → 5.76 |
| `73_marksheet_subject_marks_grade` | 7.95 → **0.00** | 4.32 → 1.44 |
| `79_inr_indian_digit_grouping_table` | 7.77 → **0.74** | 9.12 → 9.12 |
| `35_four_typefaces_one_page` | 9.10 → **2.19** | 36.48 → 36.48 |
| `06_rect_paid_stamp_red_transparent` | 6.90 → **0.00** | 4.32 → 1.92 |

**`max_pt` falling while `share5` collapses is the signature of a uniform shift, not of more error.**
Every pixel that was inside 5 pt leaves the tolerance together and the worst single outlier gets
closer. That is what a squeeze does: the page's content moves bodily, the worst offender is pulled in.
The largest improvement in the same run is the same signature in reverse — `350_question_paper`
0.11 → 83.51.

### Why this comparison is comparable, and what it is not

The committed table was measured on `f4ce54f257d15f1c` and this one on `4fa5e1e4e9352264` — the same
corpus PDFs, the same pod cache, the same instrument (`scipy`, exact EDT, printed at the top of every
run). **137 documents land within ±0.01 share5**, which is the control: if the instrument or the corpus
had moved, the identical set would not exist. The 56 are the patch.

What this is not: a Google measurement. It is the LibreOffice-proxy score, which is the number the
docx content leg reads (`regress.py:238`). A share5 loss of 25 points on `price-list-2col-dense-right-aligned`
is the kind of thing Google may or may not punish, but the gate does not have to guess: `rank.py`
would refuse this table, correctly.

## The blocker that is left, named

`rank.py` cannot publish, so the stamp cannot be earned, so **no docx engine change can commit** —
and the reason is now ten specific documents, not "the gate":

| | |
|:--|:--|
| 10 documents have no score | `041122-Account_Opening_Form`, `324_loan_amortisation_schedule`, `412_page_labels_roman`, `Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook`, `bank-statement-5-pages`, `gst-invoice-multipage-item-table`, `landscape-page-inside-portrait-document`, `table-across-page-break-repeated-header`, `very-long-single-column-table` |
| why | `soffice` gives no render in 90 s, twice, and `p2w.py:766` retires the document permanently in `PRE/.soffice-fail` |
| consequence | `rank.py` R4/R6 refuse a table with 10 missing rows; the third leg stays unearnable |

**That is the next run's work, and it is worth more than any class**: a render timeout that permanently
retires a document makes the whole engine-change path unclosable. Two candidate causes are worth one
probe each — a 90 s ceiling that a 300-page table document cannot meet in one call, and a soffice
process left wedged by the previous batch (the log shows the *same* batch of 12 "no render in 0s" once,
which is a batch-level failure, not a per-document one). Neither was tested this slot.

## Left behind

- `PA-PATCH-CORPUS-SCORE-29NOV.csv` — all 203 rows, committed.
- The 203 `dist2/*.json` files are in `/scratch/work/p2w/dist2` on this pod. They belong to engine
  `4fa5e1e4e9352264`; `p2w.py` wipes them when the engine changes, so the CSV is the durable copy.
- The patch is **not** committed. `git checkout -- app/` restored `DocxWriter.java`.
- `benchmarks/RANKING.csv` is untouched; no stamp was written; the slot's engine is back at HEAD.
