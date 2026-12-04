# P2W Google Verify - Run Report

**05 Dec 2026 · 03:14 IST · stage classify**

> 244 of 244 measured in Google (236 scored, 8 refused on page count). Google passes every check on 71 of the 236 scored; LibreOffice on 103 of the 236 pairs measured on the same engine.

| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **75 of 236** |
## Measured

| | |
|:--|--:|
| scored | **236** |
| refused on page count | **8** |
| clean in Google | **71** |
| of those, clean against the full current set | **14** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **103** of 236 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `04\_chars\_missing` | **66** | 5 |
| `45\_char\_accuracy` | **41** | 2 |
| `17\_matched\_runs` | **41** | 9 |
| `13\_text\_colours` | **32** | 1 |
| `18\_displacement` | **119** | 95 |
| `44\_header\_footer` | **22** | 1 |
| `59\_shape\_anchor` | **55** | 36 |
| `60\_text\_column\_right\_edge` | **42** | 23 |

The first row is the class to take: `04\_chars\_missing`, 66 documents in Google against 5 in LibreOffice.


## What this run did

* Closed the Google measurement. `--plan` now prints an empty queue: every document in the corpus has a
  Google result on the engine in the tree, `ea8e0248e6d72c51`.
* Filled the LibreOffice half of every pair. `--matrix` reports 236 of 236 pairs measured on that same
  engine, so each row now compares two renders of the same .docx instead of one render and one archive.
  Before this run the LibreOffice column described an older engine for most documents.
* Wrote `benchmarks/GOOGLE-VS-LIBREOFFICE.md` from `--matrix` and committed it with both result stores,
  `benchmarks/gverify/` and `benchmarks/gverify-lo/`.

## What is next, and whose stage it is

Stage is `classify`: 165 documents fail at least one check and the class table is older than the results.
That is the classifier cron's work. This cron stops here - it measures, it does not group or fix.

The whole remaining queue fitted inside this run with time left over, so the batch size was not the
constraint this time. Nothing was cut off and nothing was lost.
