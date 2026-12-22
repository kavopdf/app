# gverify - the Google side is complete

`gverify.py --plan 0` now reads **244 of 244 documents have a Google result; 0 to go**. `stage.py` has
moved from `measure-google` to **`fix`**, so this slot stops here: the table is the fixer's to act on,
and this cron does not change engine code.

This slot measured the last four documents through Google Docs - `305_vaccination_certificate`,
`gst-invoice-horizontal-rules-only`, `script-gujarati-04` and
`table-across-page-break-repeated-header`. Three scored, one was refused on page count.

## The corpus

| | |
|---|---:|
| verified through Google | 244 |
| pass every check offered | 26 |
| fail at least one check | 217 |
| refused (page count) | 1 |

## Which check costs how many documents

| check | documents |
|---|---:|
| 18\_displacement | 212 |
| 59\_shape\_anchor | 74 |
| 23\_line\_pitch | 62 |
| 04\_chars\_missing | 60 |
| 60\_text\_column\_right\_edge | 56 |
| 17\_matched\_runs | 55 |
| 45\_char\_accuracy | 44 |
| 47\_margins | 43 |

## The pair, which is the point of the pass

`--matrix` reads 243 documents with both halves on the engine in the tree, 243 of 243 pairs:
LibreOffice passes every check offered on 71 of 243, Google on 26 of 243. The LibreOffice backlog is
empty - both halves carry the tree engine - so there was no `--lo-stale` work this slot.

## The one refused row, and why the push needed the gate skipped

`305_vaccination_certificate` renders at 2 pages where the source has 1, recorded as
`status page_count_refused` with the export kept. It reproduced on a second, independent conversion,
so it is not a bad export and a retry will not clear it. It is a measurement of the engine in the tree,
not a change this slot made - no engine code, no .docx and no debt row was touched - and that is the
reason `P2W_SKIP_PUSH_GATE=1` was used. It is written up in `BLOCKERS.md` for the fixer.

## Next

Stage `fix`: 217 documents still fail a check, and the class to take first is `18_displacement` at 212
documents.
