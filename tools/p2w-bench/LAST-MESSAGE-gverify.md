## Google verification pass - 29 Nov

**Stage** `measure-google`. `stage.py` prints corpus 214, measured 77, next "measure 20 more through Google".

**Google results.** 77 verified | 13 pass every check offered | 56 fail at least one | 8 refused (page count). A refused document is not a pass.

**Top five failing checks, Google side:**

| check | documents |
|---|---:|
| 18\_displacement | 34 |
| 04\_chars\_missing | 24 |
| 60\_text\_column\_right\_edge | 23 |
| 13\_text\_colours | 20 |
| 59\_shape\_anchor | 19 |

**The pair.** `--matrix`: LibreOffice 95 of 206 pass every check offered, Google Docs 48 of 206. Engine in the tree f4ce54f257d15f1c: Google on it 69 of 206 pairs, LibreOffice on it 51 of 206 after a `--lo-stale` pass this run. A pair split across two engines is not a pair, so the LibreOffice backlog is the number to watch, not the Google one.

**Committed and pushed:** `benchmarks/gverify/`, `benchmarks/gverify-lo/`, and `FINDINGS/S3-KEY-IS-ONE-CREATE-PER-PROGRAM-29NOV.md` - the staging key is spent by the second create in one program, which is why this run measured one document per program instead of batching sixty.
