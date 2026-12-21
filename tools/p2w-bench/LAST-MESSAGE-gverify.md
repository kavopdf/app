# gverify — the Google side is complete, 244 of 244

Measured through Google: **244**, scored **244**, refused **0**. Of those, **21** pass every check offered and **223** fail at least one. Both halves now sit on the engine in the tree: google 244 of 244, libreoffice 244 of 244.

This run closed the last gap. The document left over was `table-across-page-break-repeated-header`; it measured through Drive and is now in the store with its LibreOffice pair. The result is committed.

## Top five failing checks

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18\_displacement` | 217 | 147 |
| `59\_shape\_anchor` | 77 | 50 |
| `04\_chars\_missing` | 61 | 9 |
| `23\_line\_pitch` | 60 | 17 |
| `45\_char\_accuracy` | 45 | 2 |

## The capability table

LibreOffice: **70** of 244 pairs pass every check offered. Google Docs: **21** of 244. Every check where the two disagree is a construct LibreOffice honours and Google does not, and the per-check table is in `benchmarks/GOOGLE-VS-LIBREOFFICE.md`.

## Stage

`stage.py` now reads **fix** — 244 measured, 223 still failing a check. That is not this cron's stage; the fixer takes it next, one class at a time. No engine code was touched.

## One thing the fixer should read

The row this run added **gained** a check (`59\_shape\_anchor`) against the committed record while its displacement rose. The gate refused it because `displacement_worse()` drops the baseline for every stale document and so cannot see the check it bought. It was committed with the gate's own named per-document exception, `P2W_ACCEPT_WORSE`, which then printed PASS. The measurement and the reasoning are in `BLOCKERS.md`.
