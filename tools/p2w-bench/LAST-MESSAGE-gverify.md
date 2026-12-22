# gverify — 22 Dec 2026

**The Google side is complete.** `gverify.py --plan` reads 244 of 244 documents with a Google result, 0 to go. `gverify.py --report` reads 244 verified, 21 pass every check offered, 223 fail at least one, 0 refused (page count).

**The stage has moved.** `stage.py` now reads `fix` (changed from `measure-google`), with 223 documents still failing a check — not this cron's stage, so this run stops here. The LibreOffice half needed no catch-up: `--lo-stale` reads LibreOffice on it 244 of 244, re-measuring 0 of 0 stale.

## Top five failing checks

| check | documents |
|---|---:|
| 18\_displacement | 217 |
| 59\_shape\_anchor | 78 |
| 04\_chars\_missing | 61 |
| 23\_line\_pitch | 60 |
| 60\_text\_column\_right\_edge | 56 |

## The two renderers, same documents

| renderer | pass every check offered | of documents |
|---|---:|---:|
| Google Docs | 21 | 244 |
| LibreOffice | 70 | 244 |

## What this run did

Measured the documents still outstanding on the Google side — stage, upload, create, export, `--collect` — and committed `benchmarks/gverify/` and `benchmarks/gverify-lo/` to main. Engine code untouched.
