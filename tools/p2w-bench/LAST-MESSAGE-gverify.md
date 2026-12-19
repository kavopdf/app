# gverify — classify stage, done

The evidence put this run in **classify**, and classify is finished. Both tables were regenerated from the
244 Google results and the 244 LibreOffice results now on disk, committed, and pushed. The stage has
moved on to **fix**, which is the fixer cron's, so this run stops here.

## Where the corpus stands

    244 verified | 13 pass every check offered | 231 fail at least one | 0 refused (page count)
    stage: fix - fix one class at a time; 231 documents still fail a check

Same source PDF, same instrument, only the renderer differs: **LibreOffice 62 of 244** pass every check
offered, **Google 13 of 244**. The pair is what names a defect — a check LibreOffice passes and Google
fails is a construct Google drops.

Page count is **unknown, not clean**: 0 of 244 Google rows carry a page number at all, so 0 refused is a
missing field and not a passed comparison. That gate stays open until the documents are page-counted.

## Which check costs how many documents

| check | LibreOffice fails | Google fails | who is stricter |
|---|---:|---:|---|
| `18\_displacement` | 147 | 217 | **Google** |
| `59\_shape\_anchor` | 50 | 78 | **Google** |
| `04\_chars\_missing` | 9 | 61 | **Google** |
| `23\_line\_pitch` | 17 | 61 | **Google** |
| `60\_text\_column\_right\_edge` | 36 | 57 | **Google** |
| `17\_matched\_runs` | 18 | 53 | **Google** |
| `45\_char\_accuracy` | 2 | 45 | **Google** |
| `13\_text\_colours` | 9 | 41 | **Google** |
| `44\_header\_footer` | 12 | 31 | **Google** |
| `25\_invisible\_text` | 7 | 16 | **Google** |

Full 42-check table: `benchmarks/GOOGLE-VS-LIBREOFFICE.md`. Class table the fixer reads:
`benchmarks/DEFECT-CLASSES-GOOGLE.md`.

## What changed this run

* `benchmarks/GOOGLE-VS-LIBREOFFICE.md` was stale - its counts described an older corpus; regenerated to 244.
* `benchmarks/DEFECT-CLASSES-GOOGLE.md` regenerated against the newest results. The class table moved one
  row: `26\_text\_overlap` reordered, and its LibreOffice count now reads 13, off newly committed
  LibreOffice results. No class changed what it means.
* No engine code touched. Both commits passed the commit gate.

## Next

The fixer picks one class and changes one construct. `18\_displacement` is the largest at 217 documents,
and `59\_shape\_anchor` and `04\_chars\_missing` are the next two by gap.
