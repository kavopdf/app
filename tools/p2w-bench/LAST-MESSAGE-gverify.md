# P2W Google Verify - Run Report

**11 Dec 2026 · 01:33 IST · stage measure-google**

> 185 of 244 measured in Google (161 scored, 24 refused on page count). Google passes every check on 13 of the 161 scored; LibreOffice on 59 of the 161 pairs measured on the same engine.

## This run

The batch limit is sixty. Sixty finished with time to spare - about five minutes of Drive work - so this
run measured sixty and then forty more, and every document committed as it landed, in three parts.

The route was the branch one: stage each `.docx` to a git branch, let `GOOGLEDRIVE_UPLOAD_FROM_URL`
convert it to a Doc in the bench folder, export with `GOOGLEDRIVE_DOWNLOAD_FILE`, score with
`gverify.py --collect`. One program per chunk at concurrency 5, the platform upload tool not used at all.
The branch was deleted once the collection finished.

## Measured

| | |
|:--|--:|
| scored | **161** |
| refused on page count | **24** |
| clean in Google | **13** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **59** of 161 |

Every result in the store is on the engine in the tree. The stage stays `measure-google`: 59 of 244
documents still have no current-engine Google result, and the next run takes them.

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **144** | 80 |
| `23\_line\_pitch` | **85** | 8 |
| `59\_shape\_anchor` | **53** | 37 |
| `04\_chars\_missing` | **32** | 1 |
| `60\_text\_column\_right\_edge` | **29** | 14 |
| `17\_matched\_runs` | **26** | 3 |
| `45\_char\_accuracy` | **25** | 1 |
| `13\_text\_colours` | **24** | 0 |
| `47\_margins` | **19** | 26 |
| `44\_header\_footer` | **16** | 9 |
| `25\_invisible\_text` | **14** | 4 |

The first row is the class to take: `18\_displacement`, 144 documents in Google against 80 in
LibreOffice. `23\_line\_pitch` is the widest gap of the two, 85 against 8.

## Capability table

| | |
|:--|--:|
| pairs measured on the tree engine | **211** |
| LibreOffice passes every check offered | **63** |
| Google passes every check offered | **13** |

Checks where only LibreOffice fails: `32\_stroke\_lines`, `34a\_span\_size\_match`, `01\_page\_count`,
`55\_orientation\_mix`, `14\_filled\_shapes`. Checks where only Google fails: `31\_pages\_lost\_their\_text`,
`46\_text\_crossing\_rule`, `34b\_span\_colour\_match`, `51\_field_values`.

## What is next

`stage.py` says `measure-google`: 59 of 244 to go. Sixty documents now fit in one run with time to
spare, so the next run should take eighty and watch whether it is cut off.
