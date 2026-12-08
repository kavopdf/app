# Progress - one row per day

Written by `tools/p2w-bench/progress.py`, which the watchdog runs. Each row is the committed state of
the corpus on that date; nothing here is typed by hand.

`docx open` is the number of documents whose share@5px is above 1.0 in RANKING.csv. `txt failing` is
the number whose .txt fails a check. `google` is how many documents have been measured through Google's
own renderer, and `google clean` how many of those pass all 42 checks.

A row that does not move is the signal: it means a day of the pipeline produced no change, and the
watchdog's job is to find out why.

| date | docx open | txt failing | google | google clean | note |
|---|---:|---:|---:|---:|---|
| 2026-11-19 | 65 | 47 | 84 | 7 |  |
| 2026-11-20 | 60 | 46 | 192 | 7 |  |
| 2026-11-21 | 59 | 23 | 192 | 6 | amended: was docx 59, txt 27, google 192/6 |
| 2026-11-22 | 59 | 16 | 192 | 23 |  |
| 2026-11-23 | 59 | 14 | 190 | 30 | amended: was docx 59, txt 16, google 190/28 |
| 2026-11-24 | 59 | 14 | 190 | 35 | amended: was docx 59, txt 14, google 190/29 |
| 2026-11-25 | 59 | 9 | 213 | 42 | amended: was docx 59, txt 11, google 213/42 |
| 2026-11-26 | 60 | 8 | 205 | 47 | amended: was docx 59, txt 8, google 208/42 |
| 2026-11-27 | 116 | 6 | 206 | 46 | amended: was docx 59, txt 8, google 212/42 |
| 2026-11-28 | 116 | 5 | 206 | 50 | amended: was docx 116, txt 5, google 206/48 |
| 2026-11-29 | 116 | 5 | 206 | 48 | amended: was docx 116, txt 5, google 206/50 |
| 2026-11-30 | 116 | 5 | 206 | 48 |  |
| 2026-12-01 | 116 | 5 | 206 | 52 | amended: was docx 116, txt 5, google 206/51 |
| 2026-12-02 | 116 | 3 | 206 | 52 |  |
| 2026-12-03 | 136 | 16 | 236 | 60 | amended: was docx 136, txt 16, google 236/54 |
| 2026-12-04 | 136 | 16 | 236 | 60 |  |
| 2026-12-05 | 134 | 16 | 236 | 71 | amended: was docx 134, txt 19, google 236/71 |
| 2026-12-06 | 134 | 11 | 236 | 62 | amended: was docx 134, txt 11, google 236/71 |
| 2026-12-07 | 116 | 18 | 53 | 0 | amended: was docx 116, txt 11, google 53/0 |
| 2026-12-08 | 116 | 11 | 54 | 0 | amended: was docx 116, txt 11, google 53/0 |
