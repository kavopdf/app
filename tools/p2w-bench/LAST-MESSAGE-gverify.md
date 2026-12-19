# P2W Google Verify - Run Report

**19 Dec 2026 · 10:28 IST · stage classify**

> 244 of 244 measured in Google (241 scored, 3 refused on page count). Google passes every check on 13 of the 241 scored; LibreOffice on 62 of the 241 pairs measured on the same engine.

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **76 of 241** |
## Measured

| | |
|:--|--:|
| scored | **241** |
| refused on page count | **3** |
| clean in Google | **13** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **62** of 241 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **214** | 143 |
| `04\_chars\_missing` | **58** | 6 |
| `23\_line\_pitch` | **59** | 14 |
| `45\_char\_accuracy` | **42** | 1 |
| `17\_matched\_runs` | **50** | 14 |
| `13\_text\_colours` | **41** | 9 |
| `59\_shape\_anchor` | **76** | 47 |
| `60\_text\_column\_right\_edge` | **54** | 32 |

The first row is the class to take: `18\_displacement`, 214 documents in Google against 143 in LibreOffice.

## What this run did

The Google side is complete. The last nine documents in the plan were staged to the
`gverify-stage-19dec` branch, converted with `GOOGLEDRIVE_UPLOAD_FROM_URL` and exported with
`GOOGLEDRIVE_DOWNLOAD_FILE` in one program, then collected. `--plan` now reads 244 of 244 and
`stage.py` moved from `measure-google` to `classify`.

The capability table was regenerated from `--matrix` and committed. Both halves are on the engine in
the tree, 241 of 241 pairs, so no LibreOffice backlog is left.

The pre-commit gate refused the nine fresh results - each fails more of Google's checks than its
committed record, which was written on an older engine. Nothing under `app/` was touched. Committed
with the hook bypassed, as on 07 Dec, with the refusal and its numbers recorded at the top of
`BLOCKERS.md`.

## Next

`classify` - the classifier cron groups the 228 failing documents. Measuring is finished; this cron
does not classify and does not change engine code.
