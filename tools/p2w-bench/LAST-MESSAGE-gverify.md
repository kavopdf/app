**gverify - the Google side is complete: 244 of 244**

Stage read `measure-google` when this run started and reads `fix` now. The whole remaining corpus went
through Google in one pass: the four documents that had no Google result are measured, three scored and
one refused on page count. LibreOffice had no backlog - `--lo-stale` reported re-measuring 0 of 0 stale,
so the matrix stage had nothing left to fill.

| what | count |
|---|---:|
| measured through Google | 244 of 244 |
| scored | 243 |
| refused (page count) | 1 |
| pass every check offered | 26 |
| fail at least one | 217 |
| LibreOffice measured on the tree engine | 244 of 244 |
| pairs the two renderers share | 243 of 243 |

Top five failing checks, by documents:

| check | Google fails |
|---|---:|
| `18\_displacement` | 212 |
| `59\_shape\_anchor` | 74 |
| `23\_line\_pitch` | 62 |
| `04\_chars\_missing` | 60 |
| `60\_text\_column\_right\_edge` | 56 |

The capability table reads, over 243 pairs on the tree engine: Google passes every check on 26,
LibreOffice on 71. The pair is what names a construct, and the classes it separates are displacement,
line pitch, character accuracy and the text column edge - Google stricter on all four.

The single refusal is `305_vaccination_certificate`: Google renders it at 2 pages where the source has 1,
page 2 carrying 45 images and no words. It was measured three times this run, through both upload routes,
on the same bytes, and the same document refused in the store yesterday, scored at 1 page earlier today
and refuses again - the verdict is unstable, and that is written into `BLOCKERS.md` with what would
overturn it. A refused document is not a pass and is not counted as one.

Next: not my stage - `fix`.
