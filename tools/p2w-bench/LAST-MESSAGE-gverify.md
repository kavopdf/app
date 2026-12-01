# P2W Google Verify - Run Report

**01 Dec 2026 · 10:35 IST · stage classify**

> 214 of 214 measured in Google (206 scored, 8 refused on page count). Google passes every check on 52 of the 206 scored; LibreOffice on 88 of the 206 pairs measured on the same engine.

## What this run did

- `gverify.py --plan` printed `214 of 214 documents have a Google result; 0 to go` - the Google measurement is finished, so nothing was uploaded, converted or exported this run.
- `gverify.py --lo-stale` re-measured 0 of 0 stale: both halves sit on the engine in the tree, `a05b20eb05fe0fc8`, at 206 of 206 pairs.
- The capability table was regenerated from `gverify.py --matrix` and is identical to the committed `benchmarks/GOOGLE-VS-LIBREOFFICE.md`, so there was no table change to commit.
- No engine change, no Drive writes, nothing deleted.

## Measured

| | |
|:--|--:|
| scored | **206** |
| refused on page count | **8** |
| clean in Google | **52** |
| of those, clean against the full current set | **7** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **88** of 206 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `04\_chars\_missing` | **54** | 2 |
| `60\_text\_column\_right\_edge` | **48** | 15 |
| `13\_text\_colours` | **32** | 1 |
| `45\_char\_accuracy` | **33** | 2 |
| `17\_matched\_runs` | **26** | 2 |
| `44\_header\_footer` | **19** | 0 |
| `18\_displacement` | **107** | 89 |
| `26\_text\_overlap` | **19** | 3 |

The first row is the class to take: `04\_chars\_missing`, 54 documents in Google against 2 in LibreOffice.

## Stage and what is next

| | |
|:--|:--|
| stage | **classify** |
| corpus | **214** documents |
| failing in Google | **154** documents |
| next | classify the 154 failing documents - `DEFECT-CLASSES-GOOGLE.md` is older than the results |

The capability table is current, so this cron's measuring work is done. The classifier cron takes over from here, and nothing is fixed from this slot.
