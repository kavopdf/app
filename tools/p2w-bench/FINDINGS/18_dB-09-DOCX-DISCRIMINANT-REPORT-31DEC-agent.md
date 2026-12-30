# Discriminant search over .docx features: 50 `18_displacement`-only vs 41 clean

Corpus: 244 .docx in `tools/engine-verify/--help/`; groups from `benchmarks/gverify/*.json`.
Fail group = `failed == ['18_displacement']` (n=50); clean = `failed == []` (n=41).
Features read from `word/document.xml` + `word/styles.xml` only. 131 numeric features computed,
ranked by |AUC-0.5|; full table in `docx_discriminant_features.csv`.

## (1) Ranked features (top 30 of 131)

| # | feature | nF | nC | fail q1/med/q3 | clean q1/med/q3 | AUC | best-acc | thr | dir |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `n_tr` | 50 | 41 | 5 / 12 / 21 | 0 / 0 / 0 | 0.9656 | 0.9451 | 1.5 | > |
| 2 | `n_trHeight` | 50 | 41 | 5 / 12 / 21 | 0 / 0 / 0 | 0.9656 | 0.9451 | 1.5 | > |
| 3 | `n_cantSplit` | 50 | 41 | 5 / 12 / 21 | 0 / 0 / 0 | 0.9656 | 0.9451 | 1.5 | > |
| 4 | `n_tc` | 50 | 41 | 17 / 65 / 97.5 | 0 / 0 / 0 | 0.9651 | 0.9451 | 3 | > |
| 5 | `n_gridCol` | 50 | 41 | 4 / 6.5 / 9.75 | 0 / 0 / 0 | 0.9607 | 0.9231 | 1 | > |
| 6 | `n_para` | 50 | 41 | 42.25 / 82.5 / 111.5 | 3 / 18 / 26 | 0.9546 | 0.9231 | 34.5 | > |
| 7 | `after_n` | 50 | 41 | 42.25 / 82.5 / 111.5 | 3 / 18 / 26 | 0.9546 | 0.9231 | 34.5 | > |
| 8 | `style_use_any` | 50 | 41 | 21 / 66.5 / 100.2 | 0 / 2 / 2 | 0.9485 | 0.9231 | 10 | > |
| 9 | `n_para_nonempty` | 50 | 41 | 39 / 72.5 / 105.5 | 2 / 18 / 26 | 0.9473 | 0.8901 | 35.5 | > |
| 10 | `style_use_frac` | 50 | 41 | 0.5212 / 0.8442 / 0.9284 | 0 / 0.0625 / 0.1111 | 0.9463 | 0.9231 | 0.3253 | > |
| 11 | `n_tbl` | 50 | 41 | 1 / 1 / 2 | 0 / 0 / 0 | 0.9407 | 0.9231 | 0.5 | > |
| 12 | `n_tblBorders` | 50 | 41 | 1 / 1 / 2 | 0 / 0 / 0 | 0.9407 | 0.9231 | 0.5 | > |
| 13 | `n_insideH` | 50 | 41 | 1 / 1 / 2 | 0 / 0 / 0 | 0.9407 | 0.9231 | 0.5 | > |
| 14 | `n_tblLayout` | 50 | 41 | 1 / 1 / 2 | 0 / 0 / 0 | 0.9407 | 0.9231 | 0.5 | > |
| 15 | `n_tblInd` | 50 | 41 | 1 / 1 / 2 | 0 / 0 / 0 | 0.9407 | 0.9231 | 0.5 | > |
| 16 | `n_tblGrid` | 50 | 41 | 1 / 1 / 2 | 0 / 0 / 0 | 0.9407 | 0.9231 | 0.5 | > |
| 17 | `sp_exact` | 50 | 41 | 22.25 / 66 / 100.8 | 0 / 1 / 1 | 0.9307 | 0.8791 | 2.5 | > |
| 18 | `line_n_exact` | 50 | 41 | 22.25 / 66 / 100.8 | 0 / 1 / 1 | 0.9307 | 0.8791 | 2.5 | > |
| 19 | `trHeight_atLeast` | 50 | 41 | 5 / 12 / 21 | 0 / 0 / 0 | 0.93 | 0.9231 | 1.5 | > |
| 20 | `exact_n` | 50 | 41 | 22.25 / 60 / 88.25 | 0 / 1 / 1 | 0.93 | 0.8791 | 2.5 | > |
| 21 | `n_para_empty` | 50 | 41 | 1 / 3 / 6.75 | 0 / 0 / 1 | 0.9288 | 0.8352 | 1.5 | > |
| 22 | `line_mean_exact` | 48 | 23 | 64.77 / 149.3 / 171.9 | 1 / 1 / 12.02 | 0.923 | 0.9014 | 13.01 | > |
| 23 | `sz_n` | 50 | 41 | 44.25 / 75 / 117.2 | 2 / 22 / 31 | 0.919 | 0.8352 | 30.5 | > |
| 24 | `trHeight_sum` | 50 | 41 | 2972 / 4400 / 7309 | 0 / 0 / 0 | 0.9154 | 0.9231 | 210 | > |
| 25 | `pmark_sz_n` | 50 | 41 | 1 / 1 / 3 | 0 / 0 / 1 | 0.8912 | 0.8242 | 0.5 | > |
| 26 | `style_distinct` | 50 | 41 | 2 / 2 / 3 | 0 / 1 / 1 | 0.891 | 0.8571 | 1.5 | > |
| 27 | `ind_count` | 50 | 41 | 31 / 63 / 84.75 | 2 / 18 / 26 | 0.8863 | 0.8352 | 35 | > |
| 28 | `line_med_exact` | 48 | 23 | 10 / 170 / 184 | 1 / 1 / 13 | 0.87 | 0.8028 | 5 | > |
| 29 | `sz_mean` | 50 | 33 | 14.3 / 15.23 / 17.89 | 19 / 20.05 / 20.61 | 0.1691 | 0.8313 | 18.95 | < |
| 30 | `para_med_sz_med` | 50 | 33 | 14 / 15 / 17.75 | 18 / 20 / 21 | 0.1779 | 0.7952 | 17.5 | < |

## (2) Best feature

`n_tr` (count of `w:tr`) > 1.5 → fail.
TP 46, FN 4, FP 1, TN 40 → 86/91 = 0.9451 accuracy. AUC 0.9656.

## (3) Mechanism verdict

No table feature is a mechanism. 85.1% of displaced runs sit in table cells, but body runs in the
same documents are displaced by the same amount (34/34 docs same sign, median |difference| 2.63 pt),
so the shift is page-wide, not table-localised.

The one mechanism-shaped feature is exact line spacing (`fsp_exact`, `sp_exact`), which correlates
with displacement magnitude (med_dy) at partial r = +0.58 controlling for paragraph and row count.
