# gverify — the class table is current, and the stage has moved to fix

The classifier ran on the committed measurements and rewrote `benchmarks/DEFECT-CLASSES-GOOGLE.md` from `benchmarks/gverify/` and `benchmarks/gverify-lo/`. It is committed and pushed, and `stage.py` now reads `fix` (it read `classify` when the run started, because the table's last commit was older than the results).

    documents in the corpus      214
    measured through Google      214   (206 scored, 8 refused on page count)
    still failing a check        158
    LibreOffice passes all       112 of 206
    Google Docs passes all        48 of 206
    engine in the tree           f4ce54f257d15f1c, and both halves were measured on it

## Where the two renderers disagree

Documents failing each check. A check LibreOffice passes and Google fails appears in no other table.

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18\_displacement` | 51 | 111 |
| `04\_chars\_missing` | 2 | 54 |
| `59\_shape\_anchor` | 16 | 51 |
| `60\_text\_column\_right\_edge` | 15 | 48 |
| `45\_char\_accuracy` | 2 | 33 |
| `13\_text\_colours` | 1 | 32 |
| `17\_matched\_runs` | 2 | 26 |
| `44\_header\_footer` | 0 | 19 |
| `26\_text\_overlap` | 3 | 18 |
| `27\_text\_off\_page` | 2 | 17 |
| `47\_margins` | 15 | 27 |

## Constructs LibreOffice honours and Google drops

`44\_header\_footer` 19 documents, `10\_font\_sizes` 6, `32\_stroke\_lines` 4, `23\_line\_pitch` 3, `46\_text\_crossing\_rule` 3, `31\_pages\_lost\_their\_text` 1, `42\_justification\_edges` 1.

## Next

Not my stage. The fixer works one class at a time, starting from the top of this table; `classpick.py` ranks it by how many documents each class costs in Google.
