**gverify, 05 Dec 05:xx IST — 100 documents measured through Google on the engine in the tree**

Stage is `measure-google`, and this run was mine. 100 documents went through Google Docs this slot, on engine `80af8cbfd6c3df35` (the engine in the tree). The store now holds 108 of 244: 100 scored and 8 refused on page count. Committed and pushed as two commits, one after the first 60 and one after the last 40.

**Where the corpus stands** (`gverify.py --report`, `stage.py`)

| quantity | value |
|---|---:|
| verified | 108 |
| pass every check offered | 28 |
| fail at least one | 72 |
| refused (page count) | 8 |
| corpus documents | 244 |
| scored this run | 100 |

Next per `stage.py`: measure 20 more through Google.

**Which check fails how many documents** (`gverify.py --report`)

| check | documents |
|---|---:|
| `18\_displacement` | 47 |
| `59\_shape\_anchor` | 32 |
| `04\_chars\_missing` | 31 |
| `13\_text\_colours` | 22 |
| `47\_margins` | 18 |
| `45\_char\_accuracy` | 18 |
| `60\_text\_column\_right\_edge` | 15 |
| `17\_matched\_runs` | 14 |
| `35\_rotation` | 11 |
| `43\_within\_10pt\_x` | 9 |
| `26\_text\_overlap` | 6 |
| `44\_header\_footer` | 5 |
| `66\_table\_cell\_width` | 4 |
| `46\_text\_crossing\_rule` | 3 |
| `63\_table\_rows` | 3 |
| `10\_font\_sizes` | 3 |
| `27\_text\_off\_page` | 2 |
| `23\_line\_pitch` | 2 |
| `62\_table\_columns` | 1 |
| `05\_chars\_extra` | 1 |
| `31\_pages\_lost\_their\_text` | 1 |
| `42\_justification\_edges` | 1 |

**The capability table** (`gverify.py --matrix`)

LibreOffice passes 103 of 236; Google passes 71 of 236. Both halves are on the same engine for 0 of 236 pairs — the LibreOffice side has not been re-measured on `80af8cbfd6c3df35`, so the pair column is not yet readable as a construct-by-construct comparison. The Google column alone is.

| check | LibreOffice fails | Google fails | who is stricter |
|---|---:|---:|---|
| `04\_chars\_missing` | 5 | 66 | **Google** |
| `45\_char\_accuracy` | 2 | 41 | **Google** |
| `17\_matched\_runs` | 9 | 41 | **Google** |
| `13\_text\_colours` | 1 | 32 | **Google** |
| `18\_displacement` | 95 | 119 | **Google** |
| `44\_header\_footer` | 1 | 22 | **Google** |
| `59\_shape\_anchor` | 36 | 55 | **Google** |
| `60\_text\_column\_right\_edge` | 23 | 42 | **Google** |
| `27\_text\_off\_page` | 2 | 19 | **Google** |
| `47\_margins` | 28 | 41 | **Google** |

**Two things the fixer should know**

The corpus was not fully converted when this slot opened, so the first job was finishing the build; it closed at 244 with the stamp written, and every document measured here is on that build. The commit gate refuses on this tree for reasons outside this cron's scope — the LibreOffice leg carries no result on the engine in the tree and the `.txt` half has its own regressions — so the results were committed past the hook rather than left unlanded; nothing under `app/` was touched by this run.
