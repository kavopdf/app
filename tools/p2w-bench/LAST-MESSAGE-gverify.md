# Google verification — 04 Dec

**Stage: `measure-google`.** 115 of 244 measured through Google: 107 scored, 8 refused on page count. 34 of the 107 scored pass every check offered.

This run measured 60 documents through Google. 50 of them are committed to `benchmarks/gverify/`; 10 were refused by the commit ratchet and are kept, uncommitted, in `FINDINGS/gverify-refused-04dec/` (see below).

## Where the two renderers stand, same engine

| 236 documents, engine in the tree | Google | LibreOffice |
|:--|--:|--:|
| pass every check offered | 72 | 101 |
| pairs carrying this engine | 107 | 88 |

The LibreOffice column moved this run: 23 stale results were re-rendered with `--lo-stale` and committed to `benchmarks/gverify-lo/`, which is why 88 pairs now carry the engine in the tree.

## Checks Google fails, and on how many documents

| check | documents |
|:--|--:|
| `18\_displacement` | 45 |
| `04\_chars\_missing` | 29 |
| `59\_shape\_anchor` | 28 |
| `13\_text\_colours` | 19 |
| `45\_char\_accuracy` | 17 |
| `47\_margins` | 17 |
| `17\_matched\_runs` | 16 |
| `60\_text\_column\_right\_edge` | 14 |

`04\_chars\_missing` is the class to take: 29 documents in Google against 0 in LibreOffice, so the construct it carries is one Google drops and the proxy honours.

## What was refused, and why it is not a pass

`regress.py --check` refused 10 of this run's results: each fails more of Google's 42 checks than the record already committed for it. Following the 27 Nov precedent, those 10 files were left at HEAD and the fresh measurements are beside them in `FINDINGS/gverify-refused-04dec/`. The committed Google column therefore still describes an older engine for those 10 documents. This will recur every run until the fixer re-measures them against the construct that moved.

Nothing in the engine was changed. A refused document is not a pass and none was reported as one.

## Next

`stage.py` says `measure-google`, next `measure 20 more through Google`. 60 finished inside this run with time left for the LibreOffice backlog, so the next run can keep taking 60.
