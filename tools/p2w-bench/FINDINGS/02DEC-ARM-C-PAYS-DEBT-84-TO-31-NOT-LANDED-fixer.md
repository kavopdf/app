# Arm C: disabling the cell-fill block alone pays the debt 84 -> 31 and regresses nothing measured; not landed for want of the txt leg

**02 Dec 2026, fixer slot 07:20. Three arms measured. Arm C is the fix. It is not committed.**

## The three arms

The 29 Nov study blamed all 84 documents worse than the 15 Nov baseline on two hunks of
`DocxWriter.java`. The 05:59 run reverted both and the gate refused it on 8 documents. This run
split the two hunks and measured each.

| arm | hunk 1 `ROW_RUNG_UNDER_TW` | hunk 2 cell-fill | docs whose bytes moved | LibreOffice verdict |
|:--|:--|:--|--:|:--|
| joint (05:59 run) | 10 -> 0 | disabled | 214 | refused, 8 documents up |
| **B** | 10 -> 0 | kept | 61 | refused, 3 documents up |
| **C** | 10 | **disabled** | 71 | **clean, 0 worse measured** |

## Arm C, the measurement

Patch: `02DEC-ARM-C-CELLFILL-DISABLED.patch` (5 comment lines and `if (false && ...)`).

- `verify-change.py --before <HEAD docx> --after <arm C docx>`, 27 of 71 moved documents measured in
  the slot: **24 better, 0 worse, 3 same**.
- Full corpus, 213/213 scored on engine `0b930c84d8717c6f`, `rank.py`:
  **`OK: no regressions against baseline`**.
- Debt against the 15 Nov baseline: **84 -> 31** documents. Mean share5 over the 212 common
  documents **7.2034 -> 6.6982** (published table) / **6.2667** over the same 212 the baseline holds
  (baseline 6.1506). 46 documents now beat their baseline; 72 documents are at share5 0.00.
- The table is kept as `benchmarks/RANKING-ARMC-02DEC.csv`.

Arm C also clears whole other classes, which is why it is worth more than its row count: the ten
stamp documents (`01_`..`10_`, 1.27/3.68/0.96/6.90/4.68 share5 -> 0.00) and the `_txtpos` set.

## RESOLVED 04 Dec: refuted in Google. This arm must NOT be landed.

`probe-docx.sh` rendered it on the documents that decide it, and Arm C takes two documents that are
**clean today** to 41/42 on `18_displacement`:

| document | HEAD | Arm C |
|:--|:--|:--|
| `362_price_list_dense` | **42/42 PASS** | 41/42 FAIL |
| `16_right_aligned_amounts_txtpos` | **42/42 PASS** | 41/42 FAIL |
| `74_balance_sheet_indented_subitems` | 41/42 FAIL | **42/42 PASS** |

Net **−1 clean document** in Google, against a LibreOffice table claiming +23. The debt 84 → 31 is a
proxy artefact: most of it is paid on documents that are already 42/42 in Google, where it cannot
help. See `ARMC-REFUTED-IN-GOOGLE-TWO-CLEAN-DOCUMENTS-REGRESS-04DEC-fixer.md`.

## The gate refusal, for the record

`regress.py --check` refused on two legs, and both are instrument, not engine:

1. **txt leg.** Editing `DocxWriter.java` moves the *txt* engine fingerprint too
   (`e0388ef4306576d8 -> c13b94255fbd98a3`), so the gate says "an unmeasured change" for the txt
   table even though no `.txt` byte can come from that file. The docx leg was stamped and passes;
   the txt leg needs either a txt re-measure or a scope.py rule that a `DocxWriter`-only edit cannot
   move the txt table. **That is the next run's first job, and it is small.**
2. **A stale Google row.** The 8 joint-revert Google results written into `benchmarks/gverify/`
   earlier in this run describe engine `c3d683` (the joint revert), not the tree. The gate reads them
   anyway and refused on `text-held-twice-shadow-text 3 -> 4`. They were restored to HEAD; the
   measurements are kept under `FINDINGS/02dec-jointrevert-google/`.

## The joint revert's Google leg, measured (closes the 05:59 lead)

Eight documents uploaded to a probe folder, converted by Drive, exported, scored on engine
`c3d683fab13bc32b`:

| document | failing Google checks, HEAD | on the joint revert |
|:--|--:|--:|
| 68_journal_wide_table_spanning | 2 | 2 |
| table-inside-two-column-page | 1 | 1 |
| 600_reviewed_invoice_with_annotations | 6 | 6 |
| 76_devanagari_table | 3 | 3 |
| 64_newspaper_uneven_columns_ad_boxes | 3 | 3 |
| 77_arabic_rtl_document | 7 | 7 |
| text-held-twice-shadow-text | 3 | **4** |
| itr-computation-with-slab-table | page_count_refused | 7 (01_page_count among them) |

**0 of 8 strictly improve, 1 strictly worsens.** `regress.py:367-381` needs `g_after < g_before`, so
the escape the 05:59 run left for itself does not exist. The joint revert is dead as a landing; do
not re-run it. Its LibreOffice "regressions" are invisible to Google on 6 of the 8.

## What the next run does, in order

    git apply tools/p2w-bench/FINDINGS/02DEC-ARM-C-CELLFILL-DISABLED.patch
    bash tools/p2w-bench/build-engine.sh
    python3 tools/p2w-bench/corpus-convert.py --ensure -j 8
    python3 tools/p2w-bench/score-slice.py --budget 250      # x5 until DONE (55,57,80,18,3 docs)
    python3 tools/p2w-bench/rank.py
    # txt leg: re-measure or fix scope.py, then regress.py --stamp --only txt
    python3 tools/p2w-bench/regress.py --stamp --only docx
    python3 tools/p2w-bench/regress.py --check

Measured cost this run: build 36 s, convert 1.1 min at `-j 8` (3.2 min once on a cold pod), full
score 5 slices 55/57/80/18/3 documents, about 21 min, rank 1 min. A run that starts the score at
minute 10 finishes it with 30 minutes to spare for the txt leg.
