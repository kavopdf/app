# Progress - one row per day

Written by `tools/p2w-bench/progress.py`, which the watchdog runs. Each row is the committed state of
the corpus on that date; nothing here is typed by hand.

Google is the official and primary docx renderer - it is what the user opens - so it leads the row.
`google clean` is how many documents pass every check offered in Google's own renderer, and
`google measured` is how many have been measured through it at all; a document with no verdict is
neither clean nor failing.

`docx open` is the LibreOffice proxy: the number whose share@5px is above 1.0 in RANKING.csv. It is
shown after Google, never instead of it, because LibreOffice draws constructs Google drops and reads
better than the phone does. `txt failing` is the number whose .txt fails a check, and .txt is not a
Google measurement at all.

A row that does not move is the signal: it means a day of the pipeline produced no change, and the
watchdog's job is to find out why.

| date | google clean | google measured | docx open (proxy) | txt failing | note |
|---|---:|---:|---:|---:|---|
| 2026-11-19 | 7 | 84 | 65 | 47 |  |
| 2026-11-20 | 7 | 192 | 60 | 46 |  |
| 2026-11-21 | 6 | 192 | 59 | 23 | amended: was docx 59, txt 27, google 192/6 |
| 2026-11-22 | 23 | 192 | 59 | 16 |  |
| 2026-11-23 | 30 | 190 | 59 | 14 | amended: was docx 59, txt 16, google 190/28 |
| 2026-11-24 | 35 | 190 | 59 | 14 | amended: was docx 59, txt 14, google 190/29 |
| 2026-11-25 | 42 | 213 | 59 | 9 | amended: was docx 59, txt 11, google 213/42 |
| 2026-11-26 | 47 | 205 | 60 | 8 | amended: was docx 59, txt 8, google 208/42 |
| 2026-11-27 | 46 | 206 | 116 | 6 | amended: was docx 59, txt 8, google 212/42 |
| 2026-11-28 | 50 | 206 | 116 | 5 | amended: was docx 116, txt 5, google 206/48 |
| 2026-11-29 | 48 | 206 | 116 | 5 | amended: was docx 116, txt 5, google 206/50 |
| 2026-11-30 | 48 | 206 | 116 | 5 |  |
| 2026-12-01 | 52 | 206 | 116 | 5 | amended: was docx 116, txt 5, google 206/51 |
| 2026-12-02 | 52 | 206 | 116 | 3 |  |
| 2026-12-03 | 60 | 236 | 136 | 16 | amended: was docx 136, txt 16, google 236/54 |
| 2026-12-04 | 60 | 236 | 136 | 16 |  |
| 2026-12-05 | 71 | 236 | 134 | 16 | amended: was docx 134, txt 19, google 236/71 |
| 2026-12-06 | 62 | 236 | 134 | 11 | amended: was docx 134, txt 11, google 236/71 |
| 2026-12-07 | 0 | 53 | 116 | 18 | amended: was docx 116, txt 11, google 53/0 |
| 2026-12-08 | 0 | 54 | 100 | 11 | amended: was docx 116, txt 11, google 75/6 |
| 2026-12-09 | 10 | 123 | 96 | 11 | amended: was google 11/6, docx 96, txt 92 |
| 2026-12-10 | 13 | 222 | 155 | 11 | amended: was google 11/10, docx 154, txt 192 |
| 2026-12-11 | 13 | 221 | 157 | 11 | amended: was google 11/13, docx 156, txt 218 |
| 2026-12-12 | 13 | 224 | 157 | 11 | amended: was google 11/13, docx 157, txt 223 |
| 2026-12-13 | 13 | 228 | 158 | 11 | amended: was google 11/13, docx 157, txt 224 |
| 2026-12-14 | 13 | 229 | 158 | 11 | amended: was google 11/13, docx 158, txt 228 |
| 2026-12-15 | 13 | 235 | 157 | 11 | amended: was google 11/13, docx 157, txt 231 |
| 2026-12-16 | 13 | 237 | 157 | 11 | amended: was google 11/13, docx 157, txt 235 |
| 2026-12-17 | 13 | 239 | 157 | 11 | amended: was google 11/13, docx 157, txt 238 |
| 2026-12-18 | 13 | 241 | 157 | 11 | amended: was google 11/13, docx 157, txt 240 |
| 2026-12-19 | 13 | 244 | 161 | 11 | amended: was google 11/13, docx 161, txt 241 |
| 2026-12-20 | 21 | 244 | 161 | 11 | amended: was google 11/13, docx 161, txt 244 |
| 2026-12-21 | 21 | 244 | 161 | 11 |  |
| 2026-12-22 | 26 | 244 | 161 | 9 | amended: was google 9/21, docx 161, txt 244 |
| 2026-12-23 | 28 | 244 | 161 | 4 | amended: was google 9/28, docx 161, txt 244 |
| 2026-12-24 | 28 | 244 | 161 | 4 | amended: was google 4/28, docx 161, txt 243 |
| 2026-12-25 | 28 | 244 | 161 | 4 |  |
| 2026-12-26 | 28 | 244 | 160 | 2 | amended: was google 3/28, docx 160, txt 244 |
| 2026-12-27 | 30 | 244 | 160 | 2 | amended: was google 2/28, docx 160, txt 244 |
| 2026-12-28 | 30 | 244 | 158 | 2 | amended: was google 2/30, docx 160, txt 244 |
| 2026-12-29 | 38 | 244 | 161 | 2 | amended: was google 2/38, docx 159, txt 244 |
| 2026-12-30 | 42 | 244 | 162 | 1 | amended: was google 1/41, docx 162, txt 244 |
| 2026-12-31 | 46 | 244 | 161 | 1 | amended: was google 1/45, docx 161, txt 244 |
| 2027-01-01 | 48 | 244 | 161 | 1 | amended: was google 1/47, docx 161, txt 244 |
| 2027-01-02 | 49 | 244 | 161 | 1 | amended: was google 1/48, docx 161, txt 244 |
