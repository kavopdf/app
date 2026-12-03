# gverify — 03 Dec, 06:29 IST

**The Google side is finished.** `gverify.py --report` now reads **214 verified, 206 scored, 8 refused** (page count). `--plan` has nothing left to hand out.

## What the corpus looks like now

| | |
|---|---:|
| verified through Google | 214 |
| scored | 206 |
| refused (page count) | 8 |
| pass every check offered | 52 |
| fail at least one check | 154 |

## The five checks that cost the most documents

| check | documents failing |
|---|---:|
| `18\_displacement` | 107 |
| `04\_chars\_missing` | 54 |
| `59\_shape\_anchor` | 49 |
| `60\_text\_column\_right\_edge` | 48 |
| `13\_text\_colours` | 32 |

`45\_char\_accuracy` sits on the same 32.

## Stage

`stage.py` reads **classify**: measured 214 through Google, 206 scored, 8 refused, 154 failing, next is to classify those 154 failing documents.

The LibreOffice half is not a pair set yet. `--matrix` reads Google on it 206 of 206 pairs and LibreOffice on it 92 of 206 on engine `e2e92d44fae74de4`, while the committed table was written on `2d7332b40254490c` at 206 of 206. So the table was **not** regenerated this run — a 92-pair table would describe fewer documents under a header that still says 206. Three `--lo-stale` passes moved the LibreOffice side forward and each was committed; the pair count is the thing to finish before the table is rebuilt.

Across both renderers the split is LibreOffice 88 of 206 passing every check against Google 52 of 206 — the same gap the pass exists to name.
