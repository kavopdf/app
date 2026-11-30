**gverify - classify stage, table regenerated and committed**

`stage.py` read `classify` at the start of this run and reads `fix` now. Nothing was re-measured: the corpus is fully measured on the engine in the tree (`f4ce54f257d15f1c`), so this run's work was the table.

| | |
|---|---:|
| verified through Google | 214 |
| pass every check offered | 48 |
| fail at least one | 158 |
| refused (page count) | 8 |
| scored, both renders present | 206 |

**Capability table - the pair is what names a construct.** Same source PDF, same instrument, only the renderer differs.

| | LibreOffice | Google Docs |
|---|---:|---:|
| documents passing every check offered | 112 | 48 |

Where the two renderers disagree, LibreOffice fails against Google fails:

| check | LibreOffice | Google |
|---|---:|---:|
| `18\_displacement` | 51 | 111 |
| `04\_chars\_missing` | 2 | 54 |
| `59\_shape\_anchor` | 16 | 51 |
| `60\_text\_column\_right\_edge` | 15 | 48 |
| `45\_char\_accuracy` | 2 | 33 |
| `13\_text\_colours` | 1 | 32 |
| `47\_margins` | 15 | 27 |
| `17\_matched\_runs` | 2 | 26 |
| `44\_header\_footer` | 0 | 19 |
| `26\_text\_overlap` | 3 | 18 |
| `27\_text\_off\_page` | 2 | 17 |

The class table has a row for every failing check, and every one of the 158 failing documents is named by at least one OPEN row - checked against the results, not assumed. `benchmarks/GOOGLE-VS-LIBREOFFICE.md` was already byte-identical to what `--matrix` prints, so the only file that changed is `benchmarks/DEFECT-CLASSES-GOOGLE.md`; the numbers in it did not move since the last regeneration, only the stamp.

Committed as `9086c17a` and pushed. Next stage is `fix`, which is the fixer's turn, not this cron's - stopping here.
